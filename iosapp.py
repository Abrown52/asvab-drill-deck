"""ASVAB Drill Deck local web server.

Run:
    python3 iosapp.py
Then open http://127.0.0.1:8000
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import secrets
import socket
import threading
from datetime import datetime, timezone
from http import HTTPStatus
from http.cookies import SimpleCookie
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

HOST = os.getenv("HOST", "0.0.0.0")
try:
    PORT = int(os.getenv("PORT", "8000"))
except ValueError:
    PORT = 8000
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
USERS_FILE = DATA_DIR / "users.json"
SESSION_COOKIE = "asvab_sid"
PBKDF2_ITERATIONS = 120_000


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def local_ips() -> list[str]:
    ips: set[str] = set()
    try:
        _, _, addr_list = socket.gethostbyname_ex(socket.gethostname())
        for ip in addr_list:
            if ip and not ip.startswith("127."):
                ips.add(ip)
    except OSError:
        pass

    # Fallback route to discover primary outbound interface.
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
            probe.connect(("8.8.8.8", 80))
            ip = probe.getsockname()[0]
            if ip and not ip.startswith("127."):
                ips.add(ip)
    except OSError:
        pass

    return sorted(ips)


class UserStore:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.lock = threading.Lock()
        self._data: dict[str, list[dict[str, object]]] = {"users": []}
        self._load()

    def _load(self) -> None:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self._save()
            return

        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
            users = raw.get("users", []) if isinstance(raw, dict) else []
            self._data = {"users": users if isinstance(users, list) else []}
        except json.JSONDecodeError:
            self._data = {"users": []}
            self._save()

    def _save(self) -> None:
        self.path.write_text(json.dumps(self._data, indent=2), encoding="utf-8")

    def _find_user(self, username: str) -> dict[str, object] | None:
        for user in self._data["users"]:
            if user.get("username") == username:
                return user
        return None

    def _hash_password(self, password: str, salt_hex: str) -> str:
        salt = bytes.fromhex(salt_hex)
        digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PBKDF2_ITERATIONS)
        return digest.hex()

    def register(self, username: str, password: str) -> tuple[bool, str]:
        with self.lock:
            if self._find_user(username):
                return False, "Username already exists."

            salt = secrets.token_hex(16)
            user = {
                "username": username,
                "password_salt": salt,
                "password_hash": self._hash_password(password, salt),
                "created_at": now_iso(),
                "history": [],
            }
            self._data["users"].append(user)
            self._save()
            return True, "Account created."

    def verify(self, username: str, password: str) -> bool:
        with self.lock:
            user = self._find_user(username)
            if not user:
                return False
            stored_hash = str(user.get("password_hash", ""))
            salt = str(user.get("password_salt", ""))
            candidate_hash = self._hash_password(password, salt)
            return hmac.compare_digest(stored_hash, candidate_hash)

    def get_history(self, username: str) -> list[dict[str, object]]:
        with self.lock:
            user = self._find_user(username)
            if not user:
                return []
            history = user.get("history", [])
            if not isinstance(history, list):
                return []
            return [item for item in history if isinstance(item, dict)]

    def add_history(self, username: str, entry: dict[str, object]) -> bool:
        with self.lock:
            user = self._find_user(username)
            if not user:
                return False

            history = user.get("history")
            if not isinstance(history, list):
                history = []
                user["history"] = history

            history.insert(0, entry)
            user["history"] = history[:50]
            self._save()
            return True


STORE = UserStore(USERS_FILE)
SESSIONS: dict[str, str] = {}
SESSIONS_LOCK = threading.Lock()


class AppHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def _json_body(self) -> dict[str, object]:
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if length <= 0:
            return {}

        payload = self.rfile.read(length)
        try:
            data = json.loads(payload.decode("utf-8"))
            return data if isinstance(data, dict) else {}
        except json.JSONDecodeError:
            return {}

    def _send_json(
        self,
        payload: dict[str, object],
        status: int = HTTPStatus.OK,
        cookie_header: str | None = None,
    ) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        if cookie_header:
            self.send_header("Set-Cookie", cookie_header)
        self.end_headers()
        self.wfile.write(raw)

    def _session_id(self) -> str | None:
        cookie = self.headers.get("Cookie")
        if not cookie:
            return None

        parsed = SimpleCookie()
        parsed.load(cookie)
        morsel = parsed.get(SESSION_COOKIE)
        if morsel is None:
            return None
        return morsel.value

    def _username_from_session(self) -> str | None:
        sid = self._session_id()
        if not sid:
            return None
        with SESSIONS_LOCK:
            return SESSIONS.get(sid)

    def _create_session(self, username: str) -> str:
        sid = secrets.token_urlsafe(24)
        with SESSIONS_LOCK:
            SESSIONS[sid] = username
        return sid

    def _clear_session(self) -> None:
        sid = self._session_id()
        if not sid:
            return
        with SESSIONS_LOCK:
            SESSIONS.pop(sid, None)

    def do_GET(self) -> None:  # noqa: N802
        path = urlparse(self.path).path

        if path == "/api/me":
            username = self._username_from_session()
            self._send_json({"authenticated": bool(username), "username": username})
            return

        if path == "/api/history":
            username = self._username_from_session()
            if not username:
                self._send_json({"error": "Unauthorized"}, status=HTTPStatus.UNAUTHORIZED)
                return

            history = STORE.get_history(username)
            self._send_json({"history": history})
            return

        if path in {"/", ""}:
            self.path = "/index.html"
        return super().do_GET()

    def do_POST(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        body = self._json_body()

        if path == "/api/register":
            username = str(body.get("username", "")).strip()
            password = str(body.get("password", "")).strip()

            if len(username) < 3 or len(password) < 6:
                self._send_json(
                    {"error": "Username must be 3+ chars and password 6+ chars."},
                    status=HTTPStatus.BAD_REQUEST,
                )
                return

            ok, message = STORE.register(username, password)
            if not ok:
                self._send_json({"error": message}, status=HTTPStatus.CONFLICT)
                return

            sid = self._create_session(username)
            self._send_json(
                {"ok": True, "username": username, "message": message},
                cookie_header=f"{SESSION_COOKIE}={sid}; Path=/; HttpOnly; SameSite=Lax",
            )
            return

        if path == "/api/login":
            username = str(body.get("username", "")).strip()
            password = str(body.get("password", "")).strip()
            if not STORE.verify(username, password):
                self._send_json({"error": "Invalid username or password."}, status=HTTPStatus.UNAUTHORIZED)
                return

            sid = self._create_session(username)
            self._send_json(
                {"ok": True, "username": username},
                cookie_header=f"{SESSION_COOKIE}={sid}; Path=/; HttpOnly; SameSite=Lax",
            )
            return

        if path == "/api/logout":
            self._clear_session()
            self._send_json(
                {"ok": True},
                cookie_header=f"{SESSION_COOKIE}=; Path=/; Max-Age=0; HttpOnly; SameSite=Lax",
            )
            return

        if path == "/api/history":
            username = self._username_from_session()
            if not username:
                self._send_json({"error": "Unauthorized"}, status=HTTPStatus.UNAUTHORIZED)
                return

            def as_int(value: object, fallback: int = 0) -> int:
                try:
                    return int(value)
                except (TypeError, ValueError):
                    return fallback

            entry = {
                "section": str(body.get("section", "Unknown"))[:64],
                "score": as_int(body.get("score"), 0),
                "percent": as_int(body.get("percent"), 0),
                "time": str(body.get("time", "00:00"))[:16],
                "when": str(body.get("when", now_iso()))[:64],
            }
            STORE.add_history(username, entry)
            self._send_json({"ok": True})
            return

        self._send_json({"error": "Not found"}, status=HTTPStatus.NOT_FOUND)


def run() -> None:
    ThreadingHTTPServer.allow_reuse_address = True
    with ThreadingHTTPServer((HOST, PORT), AppHandler) as server:
        print(f"ASVAB app running on {HOST}:{PORT}")
        print(f"Local:   http://127.0.0.1:{PORT}")
        for ip in local_ips():
            print(f"Network: http://{ip}:{PORT}")
        server.serve_forever()


if __name__ == "__main__":
    run()
