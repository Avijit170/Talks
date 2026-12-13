# Talks — Complete Project Context (For AI Assistants)

This document is a complete technical overview of the **Talks** project so any AI assistant can immediately understand its architecture, file structure, network protocol, database schema, security/membership rules, and deployment setup.

---

## 1. Project Summary

**Talks** is a multithreaded Python chat application supporting:
- **Dual Transport Modes**:
  1. **WebSocket mode (`SERVER_MODE=websocket`)** for cloud deployment on **Render** (`wss://...onrender.com` behind Render's TLS reverse proxy) + an embedded **Browser Web Chat UI** served on `GET /` and an HTTP health check on `GET /health`.
  2. **TLS TCP mode (`SERVER_MODE=tcp`)** for local/LAN usage with 4-byte big-endian length-prefixed JSON framing and `ssl.PROTOCOL_TLS_SERVER` (`server.crt` / `server.key`).
- **Three Clients**:
  1. **Browser Web UI** (`server/web_ui.py` served at `https://<render-url>/`)
  2. **PySide6 Desktop GUI Client** (`client/gui/app.py`)
  3. **CLI Client** (`client/main.py`)
- **Core Features**:
  - User registration & login (`bcrypt` password hashing)
  - Username search (`FIND_USER`) & persistent 1-to-1 Private Messaging (`PM` / `PM_HISTORY`)
  - Strict invite-only Group/Room conversations (`General` default room + custom groups with 8-char `invite_code`, shareable `?invite=CODE` links, and direct `ADD_USER_TO_ROOM`)
  - Real-time presence tracking (`Online`, `Idle`, `Offline`)
  - Role-Based Access Control (`User`, `Moderator`, `Admin`) & moderation commands

---

## 2. Repository File Map

```text
Talks/
├── render.yaml                  # Render Blueprint (Web Service, Python 3.11.9, /health)
├── requirements-server.txt      # Lightweight server deps (bcrypt, websockets>=13.0)
├── requirements.txt             # Full local deps (bcrypt, PySide6, websockets>=13.0)
├── README.md                    # Architecture & Render deployment documentation
├── PROJECT_CONTEXT.md           # This AI context file
├── server.crt / server.key      # Local self-signed TLS certs (for TCP mode)
│
├── common/
│   ├── protocol.py              # Packet class, TCP 4-byte framing, WebSocketPacketTransport
│   ├── crypto.py                # Crypto helpers
│   └── logger.py                # Standard logging setup
│
├── server/
│   ├── main.py                  # Entry point; reads PORT, HOST, SERVER_MODE, RENDER, SIGTERM
│   ├── socket_server.py         # SocketServer (TCP+TLS & WebSocket), all packet handlers
│   ├── web_ui.py                # Self-contained HTML/CSS/JS Web Chat UI (WEB_HTML)
│   ├── db_manager.py            # Thread-safe SQLite DatabaseManager & schema/migrations
│   ├── auth.py                  # register_user / login_user with bcrypt
│   └── services/
│       ├── chat_service.py      # Chat service helpers
│       └── file_service.py      # File transfer service helpers
│
└── client/
    ├── socket_client.py         # SocketClient (supports wss://, ws://, and host:port TLS TCP)
    ├── main.py                  # CLI client (--server / TALKS_SERVER_URL)
    └── gui/
        ├── app.py               # PySide6 MainAppWindow (--server / TALKS_SERVER_URL)
        ├── login.py             # LoginWidget with Server Address input & Connect button
        ├── chat_room.py         # ChatRoomWidget (rooms, PMs, file transfers, moderation)
        ├── admin_dashboard.py   # Admin console UI
        └── components/          # chat_bubble.py, file_transfer.py, room_list.py
```

---

## 3. Transport & Protocol (`common/protocol.py`)

Every message is a JSON-serialized `Packet` with fields:
```json
{
  "message_type": "MSG",
  "sender": "alice",
  "receiver": null,
  "room": "General",
  "timestamp": 1700000000.0,
  "payload": {}
}
```
- **TCP mode**: `send_framed_packet` / `receive_framed_packet` use a 4-byte big-endian `uint32` length prefix + UTF-8 JSON bytes.
- **WebSocket mode**: `WebSocketPacketTransport` sends/receives raw JSON text frames over `websockets.sync` (`max_size=50 * 1024 * 1024`), delegating via `hasattr(sock, "send_packet")` / `hasattr(sock, "receive_packet")` so `SocketServer` reuses the exact same packet handlers for both transports.
- **Client Target Parsing** (`parse_server_target` in `client/socket_client.py`):
  - `wss://...`, `ws://...`, `https://...` (converted to `wss://`), `http://...` (converted to `ws://`), or `*.onrender.com` -> WebSocket mode.
  - `host:port` (default `127.0.0.1:8081`) -> TLS TCP mode.

---

## 4. Database Schema (`server/db_manager.py`)

SQLite database (`DB_PATH` env var, defaults to `chat_room.db`):
- `users (id, username UNIQUE, password_hash, status, last_seen, created_at)`
- `rooms (id, name UNIQUE, type, creator_id, invite_code UNIQUE, created_at)`
- `room_members (room_id, user_id, joined_at, PRIMARY KEY (room_id, user_id))`
- `messages (id, room_id, sender_id, recipient_id, content, sent_at)`
  - Room messages have `room_id` set and `recipient_id IS NULL`.
  - 1-to-1 private messages have `room_id IS NULL` and `recipient_id` set.
- `permissions (id, user_id UNIQUE, role)` — roles: `User`, `Moderator`, `Admin`.
- `logs (id, level, source, message, timestamp)` — audit log.

---

## 5. Packet Types & Business Rules (`server/socket_server.py`)

### Authentication
- `REGISTER` (`{username, password}`) -> `REGISTER_RESP`
- `LOGIN` (`{username, password}`) -> `LOGIN_RESP`, `ROOMS_STATUS`, `PM_HISTORY`
- `LOGOUT` -> `LOGOUT_RESP`

### User Discovery & 1-to-1 Private Messaging
- `FIND_USER` (`{query}`) -> `FIND_USER_RESP` (`{query, users: [{username, status}]}`)
- `GET_ONLINE_LIST` (`{room}`) -> `ONLINE_LIST_RESP` (`{online_users: [{username, status}]}`)
- `PM` (`receiver`, `{text}`) -> persists to `messages`, delivers `PM` packet to recipient if online (or `SYSTEM` offline notice to sender)
- `PM_HISTORY` -> `{history: [{sender, receiver, text, sent_at}]}`

### Group / Room Conversations & Strict Membership
- **Default Room**: `General` is open to all authenticated users.
- **Creating Groups (`CREATE_ROOM`)**: Any authenticated user can create a group (`{room, members?}`). Generates an 8-character uppercase `invite_code` and returns `CREATE_ROOM_RESP` (`{success, room, invite_code, message}`).
- **Invite Code & Link**:
  - `GET_ROOM_INVITE` (`{room, regenerate?}`) -> `ROOM_INVITE_RESP` (`{room, invite_code}`).
  - `JOIN_BY_CODE` (`{code}`) -> joins the room matching `invite_code`, sends `JOIN_ROOM_RESP` + `HISTORY`.
  - Web UI supports `?invite=CODE` URLs (auto-joins after login/signup).
- **Direct Add (`ADD_USER_TO_ROOM`)**: Room members (as well as `Admin` / `Moderator`) can add a user directly (`{target, room}`).
- **Strict Access Control**:
  - `GET_ROOMS_LIST` returns only `General` + rooms the user is a member of (`Admin`/`Moderator` see all).
  - `JOIN_ROOM` rejects non-members for any room other than `General` (`Access Denied: You must be added to '<room>' or join via an invite code/link.`).
  - `GET_ONLINE_LIST`, `GET_ROOM_HISTORY`, and `MSG` all reject non-members with `ERROR` (`Access Denied`).
  - `_broadcast_to_room` delivers `MSG` only to sessions that have that room in `self.client_rooms`.
- **Leaving (`LEAVE_ROOM`)**: Removes membership from `room_members` and `self.client_rooms` (cannot leave `General`).

---

## 6. Render Deployment (`render.yaml` & `server/main.py`)

- **Build Command**: `pip install -r requirements-server.txt`
- **Start Command**: `python -m server.main`
- **Health Check**: `GET /health` -> `200 OK` `{"status":"ok","service":"talks"}`
- **Web Chat UI**: `GET /` -> serves `server/web_ui.py` (`WEB_HTML`)
- **Environment Variables**:
  - `PORT` (injected by Render, e.g. `10000`)
  - `SERVER_MODE=websocket` (auto-enabled when `RENDER` or `PORT` is set)
  - `DB_PATH=chat_room.db` (or a Render Persistent Disk path if attached)
