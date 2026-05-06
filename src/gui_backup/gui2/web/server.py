#!/usr/bin/env python3
"""FastAPI server for dexbot arm-hand web GUI."""

import subprocess, asyncio, json, sys
from pathlib import Path

WEB_DIR = Path(__file__).parent
TEMPLATES_DIR = WEB_DIR / "templates"
GUI_SERVICES_DIR = Path(__file__).parent.parent / "services"

sys.path.insert(0, str(GUI_SERVICES_DIR))

import db, auth
from fastapi import FastAPI, Request, Response, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse, Response as FastAPIResponse

app = FastAPI()

db.init_db()

STATIC_DIR = WEB_DIR


@app.get("/app.js")
def serve_app_js():
    content = (STATIC_DIR / "app.js").read_bytes()
    return FastAPIResponse(content=content, media_type="application/javascript")


@app.get("/style.css")
def serve_style_css():
    content = (STATIC_DIR / "style.css").read_bytes()
    return FastAPIResponse(content=content, media_type="text/css")


def render_template(filename: str, **kwargs) -> HTMLResponse:
    content = (TEMPLATES_DIR / filename).read_text(encoding="utf-8")
    for k, v in kwargs.items():
        content = content.replace("{{" + k + "}}", str(v))
    return HTMLResponse(content)


@app.get("/")
def root():
    return RedirectResponse(url="/login")


@app.get("/login")
def login_page(request: Request):
    error = request.query_params.get("error", "")
    registered = request.query_params.get("registered", "")
    user = auth.get_session_user(request)
    if user:
        return RedirectResponse(url="/index")
    return render_template("login.html", error=error, registered=registered)


@app.get("/register")
def register_page(request: Request):
    error = request.query_params.get("error", "")
    user = auth.get_session_user(request)
    if user:
        return RedirectResponse(url="/index")
    return render_template("register.html", error=error)


@app.get("/settings")
def settings_page(request: Request):
    try:
        username = auth.require_auth(request)
    except Exception:
        return RedirectResponse(url="/login")
    settings = db.get_user_settings(username)
    if settings is None:
        return RedirectResponse(url="/login")
    needs_setup = not settings["arm_ip_left"] and not settings["arm_ip_right"]
    return render_template(
        "settings.html",
        username=username,
        needs_setup=str(needs_setup).lower(),
        arm_ip_left=settings["arm_ip_left"],
        arm_ip_right=settings["arm_ip_right"],
        default_side=settings["default_side"],
        session_token=request.cookies.get(auth.COOKIE_NAME, ""),
    )


@app.get("/index")
def index_page(request: Request):
    try:
        username = auth.require_auth(request)
    except Exception:
        return RedirectResponse(url="/login")
    token = request.cookies.get(auth.COOKIE_NAME, "")
    return render_template("index.html", username=username, session_token=token)


@app.post("/api/register")
async def register(request: Request):
    form = await request.json()
    username = form.get("username", "").strip()
    password = form.get("password", "")
    confirm = form.get("confirm_password", "")

    if not username or not password:
        return JSONResponse({"ok": False, "error": "Username and password required"}, status_code=400)
    if len(username) < 3:
        return JSONResponse({"ok": False, "error": "Username must be at least 3 characters"}, status_code=400)
    if len(username) > 32:
        return JSONResponse({"ok": False, "error": "Username must be at most 32 characters"}, status_code=400)
    if len(password) < 4:
        return JSONResponse({"ok": False, "error": "Password must be at least 4 characters"}, status_code=400)
    if password != confirm:
        return JSONResponse({"ok": False, "error": "Passwords do not match"}, status_code=400)

    ok = db.register_user(username, password)
    if not ok:
        return JSONResponse({"ok": False, "error": "Username already exists"}, status_code=409)
    return JSONResponse({"ok": True})


@app.post("/api/login")
async def login(request: Request, response: Response):
    form = await request.json()
    username = form.get("username", "").strip()
    password = form.get("password", "")

    if not db.verify_login(username, password):
        return JSONResponse({"ok": False, "error": "Invalid username or password"}, status_code=401)

    token = db.create_session(username)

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
    token = request.cookies.get(auth.COOKIE_NAME)
    if token:
        db.delete_session(token)
    resp = RedirectResponse(url="/login", status_code=307)
    resp.delete_cookie(key=auth.COOKIE_NAME)
    return resp


@app.get("/api/me")
def get_me(request: Request):
    username = auth.require_auth(request)
    settings = db.get_user_settings(username)
    if settings is None:
        return JSONResponse({"error": "User not found"}, status_code=404)
    return JSONResponse(settings)


@app.post("/api/me")
def update_me(request: Request, response: Response):
    username = auth.require_auth(request)
    form = request.json()
    arm_ip_left = form.get("arm_ip_left", "").strip()
    arm_ip_right = form.get("arm_ip_right", "").strip()
    default_side = form.get("default_side", "right").strip()
    if default_side not in ("left", "right"):
        default_side = "right"
    ok = db.update_user_settings(username, arm_ip_left, arm_ip_right, default_side)
    if not ok:
        return JSONResponse({"error": "Update failed"}, status_code=400)
    return JSONResponse({"ok": True})


class WebSocketBridge:
    def __init__(self, websocket: WebSocket, worker_stdin, worker_stdout):
        self.ws = websocket
        self.stdin = worker_stdin
        self.stdout = worker_stdout
        self._task: asyncio.Task | None = None

    async def _read_worker(self):
        loop = asyncio.get_event_loop()
        while True:
            try:
                line = await loop.run_in_executor(None, self.stdout.readline)
                if not line:
                    break
                await self.ws.send_text(line.decode().strip())
            except Exception:
                break

    async def start(self):
        self._task = asyncio.create_task(self._read_worker())

    async def send_to_worker(self, data: dict):
        line = json.dumps(data).encode() + b"\n"

        def _write():
            self.stdin.write(line)
            self.stdin.flush()

        await asyncio.get_event_loop().run_in_executor(None, _write)

    async def close(self):
        if self._task:
            self._task.cancel()


@app.websocket("/ws")
async def ws_endpoint(websocket: WebSocket):
    # Note: httpOnly cookies are not forwarded in WebSocket handshake, so auth is via query param.
    # Token is passed as ?token=<session_token> in the WebSocket URL.
    token = websocket.query_params.get("token", "")
    if not token:
        await websocket.close(code=4001)
        return
    username = db.get_session(token)
    if not username:
        await websocket.close(code=4001)
        return

    settings = db.get_user_settings(username)
    if not settings:
        await websocket.close(code=4001)
        return

    arm_ip = settings.get("arm_ip_left") if settings["default_side"] == "left" else settings.get("arm_ip_right")
    if not arm_ip:
        await websocket.close(code=4002, reason="arm_ip_not_set")
        return

    proc = subprocess.Popen(
        [sys.executable, str(WEB_DIR / "worker.py"), arm_ip, settings["default_side"]],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    bridge = WebSocketBridge(websocket, proc.stdin, proc.stdout)

    try:
        await websocket.accept()
        await bridge.start()
        while True:
            data = await websocket.receive_text()
            try:
                msg = json.loads(data)
                await bridge.send_to_worker(msg)
            except Exception:
                pass
    except WebSocketDisconnect:
        pass
    finally:
        await bridge.close()
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()