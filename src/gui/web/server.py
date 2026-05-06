#!/usr/bin/env python3
"""FastAPI server for dexbot arm-hand web GUI."""

import asyncio, json, logging, os, subprocess, sys
from datetime import datetime
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path


def _setup_web_log() -> logging.Logger:
    LOG_DIR = Path(__file__).parent.parent / "logs"
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    today = datetime.now().strftime("%Y-%m-%d")
    log_file = LOG_DIR / f"web_{today}.log"
    for old in LOG_DIR.glob("web_*.log"):
        if old.name != log_file.name:
            try:
                old.unlink()
            except OSError:
                pass
    logger = logging.getLogger("dexbot.server")
    if logger.hasHandlers():
        return logger
    logger.setLevel(logging.DEBUG)
    formatter = logging.Formatter(
        fmt="[{levelname}|{asctime}] [{name}] {message}",
        datefmt="%Y-%m-%d %H:%M:%S.%f",
        style="{",
    )
    console = logging.StreamHandler(sys.stderr)
    console.setLevel(logging.DEBUG)
    console.setFormatter(formatter)
    logger.addHandler(console)
    fh = TimedRotatingFileHandler(
        filename=str(log_file),
        when="midnight",
        interval=1,
        backupCount=0,
        encoding="utf-8",
    )
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(formatter)
    logger.addHandler(fh)
    return logger


log = _setup_web_log()

WEB_DIR = Path(__file__).parent
TEMPLATES_DIR = WEB_DIR / "templates"
GUI_SERVICES_DIR = Path(__file__).parent.parent / "services"

sys.path.insert(0, str(GUI_SERVICES_DIR))

import db, auth
from fastapi import FastAPI, Request, Response, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse, Response as FastAPIResponse

app = FastAPI()
log.info("app initialised")

db.init_db()
log.info("db.init_db done")

STATIC_DIR = WEB_DIR


@app.get("/app.js")
def serve_app_js():
    log.debug("GET /app.js")
    content = (STATIC_DIR / "app.js").read_bytes()
    return FastAPIResponse(content=content, media_type="application/javascript")


@app.get("/style.css")
def serve_style_css():
    log.debug("GET /style.css")
    content = (STATIC_DIR / "style.css").read_bytes()
    return FastAPIResponse(content=content, media_type="text/css")


def render_template(filename: str, **kwargs) -> HTMLResponse:
    content = (TEMPLATES_DIR / filename).read_text(encoding="utf-8")
    for k, v in kwargs.items():
        content = content.replace("{{" + k + "}}", str(v))
    return HTMLResponse(content)


@app.get("/")
def root():
    log.debug("GET / → redirect to /login")
    return RedirectResponse(url="/login")


@app.get("/login")
def login_page(request: Request):
    log.info("GET /login ip=%s", request.client.host if request.client else "unknown")
    error = request.query_params.get("error", "")
    registered = request.query_params.get("registered", "")
    user = auth.get_session_user(request)
    if user:
        log.info("GET /login: already logged in as %s → redirect", user)
        return RedirectResponse(url="/index")
    return render_template("login.html", error=error, registered=registered)


@app.get("/register")
def register_page(request: Request):
    log.info("GET /register ip=%s", request.client.host if request.client else "unknown")
    error = request.query_params.get("error", "")
    user = auth.get_session_user(request)
    if user:
        log.info("GET /register: already logged in as %s → redirect", user)
        return RedirectResponse(url="/index")
    return render_template("register.html", error=error)


@app.get("/settings")
def settings_page(request: Request):
    try:
        username = auth.require_auth(request)
    except Exception:
        log.warning("GET /settings: auth failed → redirect to /login")
        return RedirectResponse(url="/login")
    settings = db.get_user_settings(username)
    if settings is None:
        log.warning("GET /settings: user %s not found → redirect", username)
        return RedirectResponse(url="/login")
    needs_setup = not settings["arm_ip_left"] and not settings["arm_ip_right"]
    log.info("GET /settings: user=%s needs_setup=%s", username, needs_setup)
    return render_template(
        "settings.html",
        username=username,
        needs_setup=str(needs_setup).lower(),
        arm_ip_left=settings["arm_ip_left"],
        arm_ip_right=settings["arm_ip_right"],
        default_side=settings["default_side"],
        model=settings["model"],
        iface=settings["iface"],
        arm_class=settings["arm_class"],
        session_token=request.cookies.get(auth.COOKIE_NAME, ""),
    )


@app.get("/index")
def index_page(request: Request):
    try:
        username = auth.require_auth(request)
    except Exception:
        log.warning("GET /index: auth failed → redirect to /login")
        return RedirectResponse(url="/login")
    token = request.cookies.get(auth.COOKIE_NAME, "")
    settings = db.get_user_settings(username)
    if settings is None:
        log.warning("GET /index: user %s not found → redirect", username)
        return RedirectResponse(url="/login")
    log.info("GET /index: user=%s arm_ip_left=%r arm_ip_right=%r", username, settings["arm_ip_left"], settings["arm_ip_right"])
    return render_template(
        "index.html",
        username=username,
        session_token=token,
        arm_ip_left=settings["arm_ip_left"],
        arm_ip_right=settings["arm_ip_right"],
        default_side=settings["default_side"],
        model=settings["model"],
        iface=settings["iface"],
        arm_class=settings["arm_class"],
    )


@app.post("/api/register")
async def register(request: Request):
    log.info("POST /api/register ip=%s", request.client.host if request.client else "unknown")
    form = await request.json()
    username = form.get("username", "").strip()
    password = form.get("password", "")
    confirm = form.get("confirm_password", "")

    if not username or not password:
        log.warning("/api/register: missing fields username=%s password=%s", bool(username), bool(password))
        return JSONResponse({"ok": False, "error": "Username and password required"}, status_code=400)
    if len(username) < 3:
        log.warning("/api/register: username too short len=%d", len(username))
        return JSONResponse({"ok": False, "error": "Username must be at least 3 characters"}, status_code=400)
    if len(username) > 32:
        log.warning("/api/register: username too long len=%d", len(username))
        return JSONResponse({"ok": False, "error": "Username must be at most 32 characters"}, status_code=400)
    if len(password) < 4:
        log.warning("/api/register: password too short len=%d", len(password))
        return JSONResponse({"ok": False, "error": "Password must be at least 4 characters"}, status_code=400)
    if password != confirm:
        log.warning("/api/register: password mismatch")
        return JSONResponse({"ok": False, "error": "Passwords do not match"}, status_code=400)

    ok = db.register_user(username, password)
    if not ok:
        log.warning("/api/register: username already exists: %r", username)
        return JSONResponse({"ok": False, "error": "Username already exists"}, status_code=409)
    log.info("/api/register: user registered: %r", username)
    return JSONResponse({"ok": True})


@app.post("/api/login")
async def login(request: Request, response: Response):
    form = await request.json()
    username = form.get("username", "").strip()
    password = form.get("password", "")

    if not db.verify_login(username, password):
        log.warning("/api/login: invalid credentials for %r", username)
        return JSONResponse({"ok": False, "error": "Invalid username or password"}, status_code=401)

    token = db.create_session(username)
    log.info("/api/login: user=%r token=%s...", username, token[:16])

    settings = db.get_user_settings(username)
    if settings and (settings["arm_ip_left"] or settings["arm_ip_right"]):
        redirect_url = f"/index?token={token}"
    else:
        redirect_url = f"/settings?token={token}"

    resp = RedirectResponse(url=redirect_url, status_code=303)
    resp.set_cookie(
        key=auth.COOKIE_NAME,
        value=token,
        max_age=auth.COOKIE_MAX_AGE,
        httponly=True,
        samesite="lax",
    )
    return resp


@app.post("/api/logout")
def logout(request: Request, response: Response):
    log.info("POST /api/logout ip=%s", request.client.host if request.client else "unknown")
    token = request.cookies.get(auth.COOKIE_NAME)
    if token:
        db.delete_session(token)
        log.info(f"/api/logout: deleted token")
    else:
        log.debug("/api/logout: no token found")
    resp = RedirectResponse(url="/login", status_code=307)
    resp.delete_cookie(key=auth.COOKIE_NAME)
    return resp


@app.get("/api/me")
def get_me(request: Request):
    log.debug("GET /api/me")
    username = auth.require_auth(request)
    settings = db.get_user_settings(username)
    if settings is None:
        log.warning(f"/api/me: user not found {username!r}")
        return JSONResponse({"error": "User not found"}, status_code=404)
    log.debug(f"/api/me: returning settings for {username!r}")
    return JSONResponse(settings)


@app.post("/api/me")
async def update_me(request: Request, response: Response):
    log.debug("POST /api/me")
    username = auth.require_auth(request)
    form = await request.json()
    arm_ip_left = form.get("arm_ip_left", "").strip()
    arm_ip_right = form.get("arm_ip_right", "").strip()
    default_side = form.get("default_side", "right").strip()
    if default_side not in ("left", "right"):
        default_side = "right"
    model = form.get("model", "o6").strip()
    iface = form.get("iface", "can0").strip()
    arm_class = form.get("arm_class", "xMateErProRobot").strip()
    log.info(f"/api/me: user={username!r} arm_ip_left={arm_ip_left!r} arm_ip_right={arm_ip_right!r} "
             f"side={default_side} model={model} iface={iface} arm_class={arm_class}")
    ok = db.update_user_settings(username, arm_ip_left, arm_ip_right, default_side, model, iface, arm_class)
    if not ok:
        log.error(f"/api/me: update failed for {username!r}")
        return JSONResponse({"error": "Update failed"}, status_code=400)
    return JSONResponse({"ok": True})


class WebSocketBridge:
    def __init__(self, websocket: WebSocket, worker_stdin, worker_stdout, worker_stderr):
        self.ws = websocket
        self.stdin = worker_stdin
        self.stdout = worker_stdout
        self.stderr = worker_stderr
        self._task: asyncio.Task | None = None
        self._stderr_task: asyncio.Task | None = None

    async def _read_worker_stdout(self):
        loop = asyncio.get_event_loop()
        while True:
            try:
                line = await loop.run_in_executor(None, self.stdout.readline)
                if not line:
                    log.debug("worker stdout EOF")
                    break
                text = line.decode().strip()
                log.debug(f"WS←worker: {text[:200]!r}")
                await self.ws.send_text(text)
            except Exception as ex:
                log.debug(f"_read_worker_stdout: exception {ex}")
                break

    async def _read_worker_stderr(self):
        loop = asyncio.get_event_loop()
        while True:
            try:
                line = await loop.run_in_executor(None, self.stderr.readline)
                if not line:
                    log.debug("worker stderr EOF")
                    break
                text = line.decode().strip()
                log.warning(f"[worker stderr] {text}")
            except Exception as ex:
                log.debug(f"_read_worker_stderr: exception {ex}")
                break

    async def start(self):
        self._task = asyncio.create_task(self._read_worker_stdout())
        self._stderr_task = asyncio.create_task(self._read_worker_stderr())
        log.debug("bridge: started stdout+stderr reader tasks")

    async def send_to_worker(self, data: dict):
        text = json.dumps(data)
        log.debug(f"WS→worker: {text[:300]!r}")
        line = (text + "\n").encode()
        def _write():
            self.stdin.write(line)
            self.stdin.flush()
        await asyncio.get_event_loop().run_in_executor(None, _write)

    async def close(self):
        log.debug("bridge.close: cancelling tasks")
        if self._task:
            self._task.cancel()
            try:
                await self._task
            except asyncio.CancelledError:
                pass
        if self._stderr_task:
            self._stderr_task.cancel()
            try:
                await self._stderr_task
            except asyncio.CancelledError:
                pass


@app.websocket("/ws")
async def ws_endpoint(websocket: WebSocket):
    token = websocket.query_params.get("token", "")
    log.info(f"WS /ws: incoming connection token={token[:20] if token else 'EMPTY'}...")

    if not token:
        log.warning("WS /ws: no token → close 4001")
        await websocket.close(code=4001)
        return

    username = db.get_session(token)
    if not username:
        log.warning(f"WS /ws: invalid token → close 4001")
        await websocket.close(code=4001)
        return

    settings = db.get_user_settings(username)
    if not settings:
        log.warning(f"WS /ws: user {username!r} not found → close 4001")
        await websocket.close(code=4001)
        return

    arm_ip = settings.get("arm_ip_left") if settings["default_side"] == "left" else settings.get("arm_ip_right")
    side = settings.get("default_side", "right")
    log.info(f"WS /ws: user={username!r} arm_ip={arm_ip!r} side={side}")

    if not arm_ip:
        log.warning(f"WS /ws: arm_ip not set for user {username!r} → close 4002")
        await websocket.close(code=4002, reason="arm_ip_not_set")
        return

    worker_cmd = [sys.executable, str(WEB_DIR / "worker.py")]
    worker_env = os.environ.copy()
    worker_env["DEXBOT_ARM_SIDE"] = side
    log.info(f"WS /ws: spawning worker: {' '.join(worker_cmd)} env DEXBOT_ARM_SIDE={side}")
    proc = subprocess.Popen(
        worker_cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        bufsize=0,
        env=worker_env,
    )
    log.info(f"WS /ws: worker pid={proc.pid}")

    bridge = WebSocketBridge(websocket, proc.stdin, proc.stdout, proc.stderr)

    try:
        await websocket.accept()
        log.info(f"WS /ws: accepted, starting bridge")
        await bridge.start()
        while True:
            data = await websocket.receive_text()
            log.debug(f"WS /ws: received {len(data)} bytes")
            try:
                msg = json.loads(data)
                log.debug(f"WS /ws: parsed JSON cmd={msg.get('cmd')!r} id={msg.get('params',{}).get('id')}")
                await bridge.send_to_worker(msg)
            except json.JSONDecodeError as ex:
                log.error(f"WS /ws: invalid JSON: {data[:100]!r} — {ex}")
    except WebSocketDisconnect as ex:
        log.info(f"WS /ws: client disconnected code={websocket.close_code if hasattr(websocket, 'close_code') else 'N/A'}")
    except Exception as ex:
        log.error(f"WS /ws: unexpected error {type(ex).__name__}: {ex}")
    finally:
        log.info(f"WS /ws: cleaning up worker pid={proc.pid}")
        await bridge.close()
        proc.terminate()
        try:
            proc.wait(timeout=3)
            log.info(f"WS /ws: worker exited with code={proc.returncode}")
        except subprocess.TimeoutExpired:
            log.warning(f"WS /ws: worker did not exit, killing")
            proc.kill()
            proc.wait()
