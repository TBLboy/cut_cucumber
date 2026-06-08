# Dexbot Arm-Hand GUI

## Quick Start

### 1. 启动 ROS2 节点（终端 1）

```bash
cd /home/tbl/Project/cucumber/dexbot_ros2_ws
source install/setup.bash
ros2 launch dexbot_bringup dual_xcore_controllers.launch.py \
    arm_r_robot_ip:=192.168.2.161 \
    arm_l_robot_ip:=192.168.2.160
```

### 2. 启动 GUI（终端 2）

```bash
cd /home/tbl/Project/cucumber/dexbot_ros2_ws
source install/setup.bash
python3 src/gui/main.py
```

**默认 IP**：右臂 `192.168.2.161`，左臂 `192.168.2.160`
**默认 CAN 接口**：`can0`
**默认手爪型号**：`o6`

---

## Two Modes

| Mode | How to run | Who uses it |
|------|------------|-------------|
| **Tkinter** (local) | `python3 src/gui/main.py` | Developer / single user at the robot workstation |
| **Web** (server) | `uvicorn src/gui.web.server:app` | Multiple operators from any browser over LAN |

Both modes share the same service layer (`services/`).

| Mode | How to run | Who uses it |
|------|-----------|-------------|
| **Tkinter** (local) | `python main.py` | Developer / single user at the robot workstation |
| **Web** (server) | `uvicorn server:app` | Multiple operators from any browser over LAN |

Both modes share the same service layer (`services/`).

---

## Quick Start

### Tkinter GUI (local)

```bash
cd /home/tbl/Project/cucumber/dexbot_ros2_ws
source install/setup.bash
python src/gui/main.py
```

Requirements: ROS2 environment sourced, robot arm reachable at configured IP.

---

### Web GUI (server)

#### 1. Install dependencies

```bash
pip install fastapi uvicorn aiofiles
```

#### 2. Start the server

Development (no nginx):

```bash
cd /home/tbl/Project/cucumber/dexbot_ros2_ws/src/gui/web
uvicorn server:app --host 0.0.0.0 --port 80 --workers 1
```

Production (systemd + nginx):

```bash
# systemd service
sudo cp dexbot-web.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable dexbot-web
sudo systemctl start dexbot-web

# nginx reverse proxy
sudo apt install nginx
sudo cp nginx.conf /etc/nginx/sites-available/dexbot-web
sudo ln -s /etc/nginx/sites-available/dexbot-web /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```

#### 3. Open in browser

```
http://<server-ip>/
```

#### 4. First-time setup

1. Click **Register here** → create username + password
2. Sign in → you are prompted to the **Settings** page
3. Fill in **Left Arm IP** and/or **Right Arm IP** (depending on which arm you control)
4. Select **Default Side** (Left or Right)
5. Click **Save** → click **Skip &rarr; Main GUI** to enter the control interface

---

## For Browser Users (Client)

Anyone with a browser can use the GUI. No install, no plugin.

### What you need

- A browser: Chrome, Firefox, Edge, or Safari
- Access to the LAN where the server is running
- Your username and password (get from server admin or self-register)

### Step-by-step

**First time:**

1. Open `http://<server-ip>/` in your browser
2. Click **Register here** at the bottom
3. Enter a username and password → click **Create Account**
4. Go back to the login page and sign in with your new account
5. You land on the **Settings** page — fill in your robot arm IP(s):
   - **Left Arm IP**: IP address of your left robot arm
   - **Right Arm IP**: IP address of your right robot arm
   - **Default Side**: choose which arm to control by default (Left or Right)
6. Click **Save**, then click **Skip &rarr; Main GUI**

**Every time after:**

1. Open `http://<server-ip>/`
2. Sign in with your username + password
3. You go directly to the main control interface
4. If your arm IP has changed → click **Logout** → sign in again → go to Settings to update

### Main interface at a glance

The page has 3 columns of controls and a top bar:

| Top bar | side (L/R), model, interface, arm IP, class, Refresh, Stop |
|---------|-----------------------------------------------------------|
| **Left** | Arm Ops, State, Joints+Live Readback, World Jog, Arm Presets |
| **Middle** | Servo Mode, RT Follow, Drag, Comfort |
| **Right** | Hand, Hand Angles, Hand Poses |

Use **L** or **R** on the top bar to switch which arm you are controlling.

### Changing your arm IP

1. Click **Logout** (top right corner)
2. Sign in again
3. On the Settings page, update the IP address and click **Save**

### Supported browsers

| Browser | Works? |
|---------|--------|
| Chrome 90+ | Yes |
| Firefox 90+ | Yes |
| Edge 90+ | Yes |
| Safari 14+ | Yes |
| iPad Safari | Yes |
| Mobile browser | Yes |

### What happens if the server goes down?

You see a loading spinner or a disconnect message. Your controls stop working. Reload the page when the server is back. No data is lost on your side — all state is on the server.

### Session expiry

Your login session lasts **7 days**. After that you need to sign in again. While logged in, you can change browser or device — just sign in again on the new device and your settings (arm IPs) are loaded automatically.

---

## Architecture

```
services/               ← shared logic (arm + hand control)
    arm/control.py
    hand/control.py
    registry.py

Tkinter GUI            Web Server
    │                     │
    └──────────┬──────────┘
               │
          services/         (same files, imported by both)
```

### Web Server Detail

```
Browser ─── HTTP/WebSocket ─── FastAPI server.py
                                   │
                                   ├── /api/login, /api/register, /api/me, ...
                                   │
                                   └── /ws ──→ spawns worker.py subprocess
                                                 │
                                                 ├── ArmControlService  →  robot arm
                                                 └── HandControlService →  CAN hand
```

Each browser WebSocket = one `worker.py` subprocess. One crash does not affect others.

---

## File Structure

```
gui/
  main.py                  Tkinter entry point
  app/shell.py             Tkinter shell (mode sidebar + tab container)
  pages/
    arm_hand.py            Tab 1: Arm + Hand (3-column layout)
    tasks.py               Tab 2: Slice Cycle
    migration.py           Tab 3: Migration Plan
    legacy.py              Tab 4: Legacy Boundary
  services/
    arm/control.py         Arm ROS control (world jog, servo, RT follow, drag, comfort)
    hand/control.py        CAN hand adapter
    registry.py            Workspace path resolver + RosServiceBridge
  config/modes.py          AppMode definitions

  web/                     Web server (Phase W)
    server.py              FastAPI entry point
    worker.py              Per-user subprocess (stdin/stdout JSON relay)
    auth.py                Login/logout, httpOnly session cookie
    db.py                  SQLite user database
    app.js                 WebSocket command routing + DOM updates
    style.css              Dark industrial theme
    dexbot-web.service     systemd unit file
    nginx.conf             nginx reverse proxy config
    templates/
      login.html
      register.html
      settings.html
      index.html           Main 3-column GUI (mirrors Tkinter layout)
```

---

## Web GUI — User Guide (technical)

For step-by-step browser instructions, see **For Browser Users (Client)** above.

### Main Interface

The web GUI mirrors the Tkinter layout in 3 columns:

| Left Column | Middle Column | Right Column |
|-------------|---------------|--------------|
| Arm Ops (Enable/Disable/Clear/E-Stop/Recover/Stop/Collision) | Servo Mode | Hand (Connect/Disconnect/Open/Close) |
| State (service/joints/pose status) | RT Follow | Hand Angles (sliders) |
| Joints + Live Readback | Drag (xCoreSDK) | Hand Poses |
| World Jog (X±/Y±/Z± buttons) | Comfort | |
| Arm Presets (Record/Prev/Next/Move-To/Run/Delete/Save-JSON/Load-JSON) | | |

Top bar: side selector (L/R), model, interface, arm IP, class, Refresh, Stop

### Changing Your Arm IP

1. Click **Logout** (top right)
2. Sign in again
3. On the Settings page, update your arm IP and click **Save**

---

## Web Server — Admin Guide

### Adding users

Users self-register via the web interface. No admin panel needed for < 50 users.

### Database

SQLite file at `web/users.db`. Tables:

```sql
users (username, password_hash, arm_ip_left, arm_ip_right, default_side, updated_at)
sessions (session_token, username, created_at)
```

### Viewing active sessions

```bash
sqlite3 web/users.db "SELECT username, created_at FROM sessions;"
```

### Restarting the service

```bash
sudo systemctl restart dexbot-web
```

### Logs

```bash
sudo journalctl -u dexbot-web -f
```

---

## Extending the GUI

New arm/hand features belong in `services/arm/control.py` or `services/hand/control.py`. Both the Tkinter GUI and the web worker import these files directly — **no duplication**.

To add a new feature:

1. Add the method to `services/arm/control.py` (or `hand/control.py`)
2. Tkinter: add a button in `pages/arm_hand.py`
3. Web: add a button in `templates/index.html` + wire it in `app.js`

---

## Requirements

- Python 3.10+
- ROS2 (for robot control)
- `pip install fastapi uvicorn aiofiles` (web server only)
- Network access to robot arm (UDP/ROS)
