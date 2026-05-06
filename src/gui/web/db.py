#!/usr/bin/env python3
"""SQLite user database for dexbot web GUI."""

from __future__ import annotations

import sqlite3, hashlib
from pathlib import Path

DB_PATH = Path(__file__).parent / "users.db"

def _get_db() -> sqlite3.Connection:
    conn = sqlite3.connect(str(DB_PATH), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    conn = _get_db()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password_hash TEXT NOT NULL,
                arm_ip_left TEXT NOT NULL DEFAULT '',
                arm_ip_right TEXT NOT NULL DEFAULT '',
                default_side TEXT NOT NULL DEFAULT 'right',
                model TEXT NOT NULL DEFAULT 'o6',
                iface TEXT NOT NULL DEFAULT 'can0',
                arm_class TEXT NOT NULL DEFAULT 'xMateErProRobot',
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        # Add new columns if they don't exist (for existing DBs)
        for col, default in [
            ("model", "'o6'"),
            ("iface", "'can0'"),
            ("arm_class", "'xMateErProRobot'"),
            ("arm_ip_left", "''"),
            ("arm_ip_right", "''"),
            ("default_side", "'right'"),
        ]:
            try:
                conn.execute(f"ALTER TABLE users ADD COLUMN {col} TEXT NOT NULL DEFAULT {default}")
            except sqlite3.OperationalError:
                pass
        conn.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                session_token TEXT PRIMARY KEY,
                username TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (username) REFERENCES users(username)
            )
        """)
        conn.commit()
    finally:
        conn.close()

def register_user(username: str, password: str) -> bool:
    conn = _get_db()
    try:
        pw_hash = hashlib.sha256(password.encode()).hexdigest()
        cursor = conn.execute(
            "INSERT INTO users (username, password_hash, arm_ip_left, arm_ip_right, default_side) VALUES (?, ?, '', '', 'right')",
            (username, pw_hash)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def verify_login(username: str, password: str) -> bool:
    conn = _get_db()
    try:
        row = conn.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,)
        ).fetchone()
        if row is None:
            return False
        pw_hash = hashlib.sha256(password.encode()).hexdigest()
        return row["password_hash"] == pw_hash
    finally:
        conn.close()

def create_session(username: str) -> str:
    import secrets
    token = secrets.token_hex(32)
    conn = _get_db()
    try:
        conn.execute(
            "INSERT INTO sessions (session_token, username) VALUES (?, ?)",
            (token, username)
        )
        conn.commit()
        return token
    finally:
        conn.close()

def get_session(session_token: str) -> str | None:
    if not session_token:
        return None
    conn = _get_db()
    try:
        row = conn.execute(
            "SELECT username FROM sessions WHERE session_token = ?",
            (session_token,)
        ).fetchone()
        return row["username"] if row else None
    finally:
        conn.close()

def delete_session(session_token: str) -> None:
    conn = _get_db()
    try:
        conn.execute("DELETE FROM sessions WHERE session_token = ?", (session_token,))
        conn.commit()
    finally:
        conn.close()

def get_user_settings(username: str) -> dict | None:
    conn = _get_db()
    try:
        row = conn.execute(
            "SELECT arm_ip_left, arm_ip_right, default_side, model, iface, arm_class FROM users WHERE username = ?",
            (username,)
        ).fetchone()
        if row is None:
            return None
        return {
            "arm_ip_left": row["arm_ip_left"],
            "arm_ip_right": row["arm_ip_right"],
            "default_side": row["default_side"],
            "model": row["model"],
            "iface": row["iface"],
            "arm_class": row["arm_class"],
        }
    finally:
        conn.close()

def update_user_settings(username: str, arm_ip_left: str, arm_ip_right: str, default_side: str, model: str, iface: str, arm_class: str) -> bool:
    conn = _get_db()
    try:
        cursor = conn.execute(
            """UPDATE users
               SET arm_ip_left = ?, arm_ip_right = ?, default_side = ?, model = ?, iface = ?, arm_class = ?, updated_at = CURRENT_TIMESTAMP
               WHERE username = ?""",
            (arm_ip_left, arm_ip_right, default_side, model, iface, arm_class, username)
        )
        conn.commit()
        return cursor.rowcount > 0
    finally:
        conn.close()
