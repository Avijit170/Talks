WEB_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Talks — Secure Chat</title>
  <style>
    :root {
      --bg: #0b0d14;
      --panel: #141824;
      --card: #1a1e29;
      --border: rgba(255, 255, 255, 0.1);
      --text: #f3f4f6;
      --muted: #8a92a5;
      --accent: #6366f1;
      --green: #10b981;
      --red: #f87171;
      --yellow: #e5c07b;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: linear-gradient(135deg, #141824 0%, #0b0d14 100%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .hidden { display: none !important; }

    /* Auth Card */
    .auth-card {
      width: 390px;
      max-width: 92vw;
      background: rgba(26, 30, 41, 0.92);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 32px 28px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5);
    }
    .auth-title {
      text-align: center;
      font-size: 22px;
      font-weight: 800;
      margin-bottom: 8px;
    }
    .status-row {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      font-size: 12px;
      color: var(--muted);
      margin-bottom: 22px;
    }
    .dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--red);
      flex-shrink: 0;
    }
    .dot.ok { background: var(--green); }
    .dot.wait { background: var(--yellow); }
    label {
      display: block;
      font-size: 11px;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      color: var(--muted);
      margin-bottom: 6px;
      margin-top: 14px;
    }
    input[type="text"], input[type="password"] {
      width: 100%;
      background: rgba(15, 18, 28, 0.75);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 11px 14px;
      color: var(--text);
      font-size: 14px;
      outline: none;
    }
    input:focus { border-color: var(--accent); }
    .btn-primary {
      width: 100%;
      margin-top: 20px;
      height: 44px;
      border: none;
      border-radius: 22px;
      background: linear-gradient(90deg, #10b981, #059669);
      color: #fff;
      font-size: 15px;
      font-weight: 700;
      cursor: pointer;
    }
    .btn-primary:hover { filter: brightness(1.08); }
    .toggle-link {
      display: block;
      width: 100%;
      margin-top: 14px;
      background: none;
      border: none;
      color: #818cf8;
      text-decoration: underline;
      font-size: 13px;
      cursor: pointer;
    }
    .error-msg {
      margin-top: 12px;
      text-align: center;
      font-size: 12px;
      font-weight: 600;
      color: var(--red);
      min-height: 16px;
    }

    /* Chat App Layout */
    .chat-shell {
      width: 100vw;
      height: 100vh;
      display: grid;
      grid-template-columns: 250px 1fr 260px;
      background: var(--bg);
      position: relative;
    }
    .sidebar {
      background: var(--panel);
      border-right: 1px solid var(--border);
      display: flex;
      flex-direction: column;
      padding: 16px;
      overflow-y: auto;
    }
    .sidebar.right {
      border-right: none;
      border-left: 1px solid var(--border);
    }
    .brand {
      font-size: 18px;
      font-weight: 800;
      margin-bottom: 4px;
    }
    .user-badge {
      font-size: 12px;
      color: var(--muted);
      margin-bottom: 14px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
    }
    .btn-small {
      background: rgba(99, 102, 241, 0.2);
      border: 1px solid rgba(99, 102, 241, 0.45);
      color: #c7d2fe;
      border-radius: 8px;
      padding: 4px 10px;
      font-size: 11px;
      cursor: pointer;
      white-space: nowrap;
    }
    .btn-small:hover { background: rgba(99, 102, 241, 0.35); }
    .section-title {
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      color: var(--muted);
      margin: 14px 0 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .list-item {
      padding: 8px 10px;
      border-radius: 8px;
      font-size: 13px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      color: #d1d5db;
      margin-bottom: 3px;
    }
    .list-item:hover { background: rgba(255, 255, 255, 0.06); }
    .list-item.active {
      background: rgba(99, 102, 241, 0.25);
      color: #fff;
      font-weight: 600;
    }
    .list-item-left {
      display: flex;
      align-items: center;
      gap: 8px;
      min-width: 0;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }
    .unread-badge {
      background: var(--green);
      color: #052e16;
      font-size: 10px;
      font-weight: 800;
      padding: 2px 6px;
      border-radius: 999px;
      flex-shrink: 0;
    }
    .inline-row {
      display: flex;
      gap: 6px;
      margin-top: 6px;
      margin-bottom: 8px;
    }
    .inline-row input {
      padding: 8px 10px;
      font-size: 12px;
      border-radius: 8px;
    }

    /* Main Chat Area */
    .chat-main {
      display: flex;
      flex-direction: column;
      height: 100vh;
      min-width: 0;
    }
    .chat-header {
      padding: 14px 20px;
      border-bottom: 1px solid var(--border);
      background: rgba(20, 24, 36, 0.85);
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
    }
    .header-left {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
    }
    .chat-header h2 {
      font-size: 16px;
      font-weight: 700;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .mobile-btn {
      display: none;
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid var(--border);
      color: var(--text);
      border-radius: 8px;
      padding: 5px 10px;
      font-size: 12px;
      cursor: pointer;
    }
    .messages {
      flex: 1;
      overflow-y: auto;
      padding: 18px 20px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .msg {
      max-width: 72%;
      padding: 10px 14px;
      border-radius: 12px;
      background: var(--card);
      border: 1px solid var(--border);
      font-size: 14px;
      line-height: 1.4;
      align-self: flex-start;
      word-break: break-word;
    }
    .msg.mine {
      align-self: flex-end;
      background: rgba(99, 102, 241, 0.25);
      border-color: rgba(99, 102, 241, 0.45);
    }
    .msg.system {
      align-self: center;
      background: transparent;
      border: none;
      color: var(--muted);
      font-size: 12px;
      padding: 4px 8px;
      text-align: center;
    }
    .msg-meta {
      font-size: 11px;
      color: var(--muted);
      margin-bottom: 3px;
      font-weight: 600;
    }
    .composer {
      padding: 14px 20px;
      border-top: 1px solid var(--border);
      background: var(--panel);
      display: flex;
      gap: 10px;
    }
    .composer input { flex: 1; }
    .btn-send {
      padding: 0 20px;
      border-radius: 10px;
      border: none;
      background: var(--accent);
      color: #fff;
      font-weight: 600;
      cursor: pointer;
    }
    .tick { font-size: 12px; margin-left: 6px; font-weight: bold; letter-spacing: -2px; }
    .tick.sent      { color: #ffffff; opacity: 0.75; }
    .tick.delivered { color: #ffffff; opacity: 0.95; }
    .tick.seen      { color: #22c55e; }
    .msg-actions { display: inline-flex; gap: 6px; margin-left: 8px; opacity: 0.75; }
    .msg-actions button { background: none; border: none; color: #cbd5e1; cursor: pointer; font-size: 11px; }
    .msg-actions button:hover { color: #fff; text-decoration: underline; }
    .edited-tag { font-size: 10px; opacity: 0.65; margin-left: 4px; font-style: italic; }

    /* Admin Modal */
    #adminModal { display:none; position:fixed; inset:0; background:rgba(0,0,0,.65); z-index:999; align-items:center; justify-content:center; }
    .admin-card { background:#1e293b; color:#f8fafc; width:92%; max-width:650px; border-radius:12px; padding:20px; max-height:85vh; overflow-y:auto; border:1px solid var(--border); }
    .admin-card table { width:100%; border-collapse:collapse; margin-top:12px; font-size:13px; }
    .admin-card th, .admin-card td { padding:8px; border-bottom:1px solid #334155; text-align:left; }
    .admin-card select, .admin-card button { background:#0f172a; color:#f8fafc; border:1px solid #475569; border-radius:6px; padding:4px 8px; font-size:12px; cursor:pointer; }
    @media (max-width: 820px) {
      .chat-shell { grid-template-columns: 1fr; }
      .sidebar {
        display: none;
        position: fixed;
        top: 0;
        bottom: 0;
        width: 260px;
        z-index: 20;
        box-shadow: 0 0 30px rgba(0, 0, 0, 0.7);
      }
      .sidebar.left { left: 0; }
      .sidebar.right { right: 0; }
      .sidebar.open { display: flex; }
      .mobile-btn { display: inline-block; }
    }
  </style>
</head>
<body>

  <!-- Auth View -->
  <div id="authView" class="auth-card">
    <div id="authTitle" class="auth-title">Welcome to Talks</div>
    <div class="status-row">
      <span id="connDot" class="dot wait"></span>
      <span id="connText">Connecting to server...</span>
    </div>

    <div id="inviteBanner" class="error-msg" style="color:#a5b4fc;margin-top:0;margin-bottom:8px;"></div>
    <label for="usernameInput">Set / Enter Username</label>
    <input id="usernameInput" type="text" placeholder="e.g. avijit" autocomplete="username" />

    <label for="passwordInput">Password</label>
    <input id="passwordInput" type="password" placeholder="••••••••" autocomplete="current-password" />

    <div id="authError" class="error-msg"></div>
    <button id="authSubmitBtn" class="btn-primary">Sign in</button>
    <button id="toggleModeBtn" class="toggle-link">Don't have an account? Create one</button>
  </div>

  <!-- Chat View -->
  <div id="chatView" class="chat-shell hidden">
    <aside id="leftSidebar" class="sidebar left">
      <div class="brand">Talks</div>
      <div class="user-badge">
        <span>@<strong id="currentUserLabel"></strong></span>
        <button id="logoutBtn" class="btn-small">Logout</button>
      </div>

      <div class="section-title">
        <span>Private Chats (1-to-1)</span>
      </div>
      <div id="pmList"></div>

      <div class="section-title">
        <span>Groups / Rooms</span>
        <button id="refreshRoomsBtn" class="btn-small">↻</button>
      </div>
      <div id="roomsList"></div>

      <div class="inline-row">
        <input id="newRoomInput" type="text" placeholder="New group name..." />
        <button id="createRoomBtn" class="btn-small">+</button>
      </div>
      <div class="inline-row">
        <input id="joinCodeInput" type="text" placeholder="Invite code or link..." />
        <button id="joinCodeBtn" class="btn-small">Join</button>
      </div>
    </aside>

    <main class="chat-main">
      <div class="chat-header">
        <div class="header-left">
          <button id="toggleLeftBtn" class="mobile-btn">☰ Chats</button>
          <h2 id="activeChannelTitle">#General</h2>
          <button id="invitePanelBtn" class="btn-small hidden">Invite / Add</button>
          <button id="leaveGroupBtn" class="btn-small hidden" style="border-color:rgba(248,113,113,0.45);color:#fca5a5;">Leave Group</button>
        </div>
        <div style="display:flex;align-items:center;gap:10px;">
          <button id="adminBtn" class="btn-small hidden" onclick="openAdminPanel()">Admin Panel</button>
          <span id="liveStatus" style="font-size:12px;color:#10b981;">● Connected</span>
          <button id="toggleRightBtn" class="mobile-btn">Find User</button>
        </div>
      </div>
      <div id="invitePanel" class="hidden" style="padding:12px 20px;border-bottom:1px solid var(--border);background:rgba(26,30,41,0.95);display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;">
        <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:12px;">
          <span style="color:var(--muted);">Code:</span>
          <code id="inviteCodeDisplay" style="background:#0b0d14;padding:4px 8px;border-radius:6px;border:1px solid var(--border);color:#34d399;font-weight:700;">---</code>
          <button id="copyCodeBtn" class="btn-small">Copy Code</button>
          <button id="copyLinkBtn" class="btn-small">Copy Link</button>
          <button id="regenInviteBtn" class="btn-small">New Code</button>
        </div>
        <div style="display:flex;gap:6px;align-items:center;">
          <input id="directAddInput" type="text" placeholder="Add username directly..." style="width:170px;padding:6px 10px;font-size:12px;border-radius:8px;" />
          <button id="directAddBtn" class="btn-small">Add User</button>
        </div>
      </div>
      <div id="messagesBox" class="messages"></div>
      <form id="msgForm" class="composer">
        <input id="msgInput" type="text" placeholder="Type a message..." autocomplete="off" />
        <button type="submit" class="btn-send">Send</button>
      </form>
    </main>

    <aside id="rightSidebar" class="sidebar right">
      <div class="section-title">
        <span>Find User</span>
        <button id="refreshUsersBtn" class="btn-small">↻</button>
      </div>
      <div class="inline-row">
        <input id="userSearchInput" type="text" placeholder="Search username..." />
        <button id="userSearchBtn" class="btn-small">Find</button>
      </div>
      <div id="searchResultsList"></div>

      <div class="section-title">
        <span>Members</span>
      </div>
      <div id="usersList"></div>
    </aside>
  </div>

  <div id="adminModal">
    <div class="admin-card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <h3>Admin Control Panel</h3>
        <button onclick="document.getElementById('adminModal').style.display='none'">X</button>
      </div>
      <p id="adminStats" style="margin-top:8px;font-size:13px;color:#94a3b8;"></p>
      <table>
        <thead>
          <tr><th>User</th><th>Status</th><th>Role</th><th>Action</th></tr>
        </thead>
        <tbody id="adminUsersBody"></tbody>
      </table>
    </div>
  </div>

<script>
  const wsProto = location.protocol === "https:" ? "wss://" : "ws://";
  const wsUrl = wsProto + location.host;

  let ws = null;
  let connected = false;
  let isRegister = false;
  let currentUser = null;
  let currentRole = "User";
  let activeContext = { type: "room", name: "General" };
  let joinedRooms = new Set(["General"]);
  let allRooms = ["General"];
  const pmPeers = new Set();
  const unreadCounts = {};
  const roomUnreadCounts = {};
  const roomMessages = {};
  const pmMessages = {};
  const roomInviteCodes = {};
  let searchTimer = null;

  function extractInviteCode(raw) {
    const val = (raw || "").trim();
    if (!val) return "";
    try {
      if (val.includes("invite=")) {
        const u = new URL(val.startsWith("http") ? val : location.origin + "/" + val.replace(/^\/+/, ""));
        const c = u.searchParams.get("invite");
        if (c) return c.trim().toUpperCase();
      }
    } catch (_) {}
    return val.toUpperCase();
  }

  const urlInvite = extractInviteCode(new URLSearchParams(window.location.search).get("invite") || "");
  if (urlInvite) {
    try { localStorage.setItem("pending_invite", urlInvite); } catch (_) {}
  }
  let pendingInviteCode = urlInvite;
  if (!pendingInviteCode) {
    try { pendingInviteCode = extractInviteCode(localStorage.getItem("pending_invite") || ""); } catch (_) {}
  }
  if (pendingInviteCode) {
    document.getElementById("inviteBanner").textContent =
      `Group invite detected (${pendingInviteCode}). Sign in or sign up to join!`;
  }

  const authView = document.getElementById("authView");
  const chatView = document.getElementById("chatView");
  const connDot = document.getElementById("connDot");
  const connText = document.getElementById("connText");
  const authTitle = document.getElementById("authTitle");
  const authSubmitBtn = document.getElementById("authSubmitBtn");
  const toggleModeBtn = document.getElementById("toggleModeBtn");
  const authError = document.getElementById("authError");
  const usernameInput = document.getElementById("usernameInput");
  const passwordInput = document.getElementById("passwordInput");
  const messagesBox = document.getElementById("messagesBox");
  const roomsList = document.getElementById("roomsList");
  const pmList = document.getElementById("pmList");
  const usersList = document.getElementById("usersList");
  const searchResultsList = document.getElementById("searchResultsList");
  const userSearchInput = document.getElementById("userSearchInput");
  const activeChannelTitle = document.getElementById("activeChannelTitle");
  const leftSidebar = document.getElementById("leftSidebar");
  const rightSidebar = document.getElementById("rightSidebar");

  function connect() {
    connDot.className = "dot wait";
    connText.textContent = "Connecting to server...";
    ws = new WebSocket(wsUrl);

    ws.onopen = () => {
      connected = true;
      connDot.className = "dot ok";
      connText.textContent = location.protocol === "https:" ? "Connected (Secure WSS)" : "Connected (WebSocket)";
    };

    ws.onclose = () => {
      connected = false;
      connDot.className = "dot";
      connText.textContent = "Disconnected. Reconnecting...";
      setTimeout(connect, 3000);
    };

    ws.onmessage = (ev) => {
      try {
        const pkt = JSON.parse(ev.data);
        handlePacket(pkt);
      } catch (e) {
        console.error("Invalid packet", e);
      }
    };
  }

  function sendPacket(message_type, payload = {}, room = null, receiver = null) {
    if (!connected || !ws) return false;
    ws.send(JSON.stringify({
      message_type,
      sender: currentUser,
      receiver,
      room,
      timestamp: Date.now() / 1000,
      payload
    }));
    return true;
  }

  function handlePacket(pkt) {
    const p = pkt.payload || {};
    switch (pkt.message_type) {
      case "REGISTER_RESP":
        if (p.success) {
          authError.style.color = "#10b981";
          authError.textContent = p.message || "Account created! You can sign in now.";
          toggleMode();
        } else {
          authError.style.color = "#f87171";
          authError.textContent = p.message || "Registration failed.";
        }
        break;

      case "LOGIN_RESP":
        if (p.success) {
          currentUser = usernameInput.value.trim();
          const roleMatch = (p.message || "").match(/Role:\s*(Admin|Moderator|User)/i);
          currentRole = roleMatch ? roleMatch[1] : "User";
          const adminBtn = document.getElementById("adminBtn");
          if (currentRole === "Admin") adminBtn.classList.remove("hidden");
          else adminBtn.classList.add("hidden");

          document.getElementById("currentUserLabel").textContent = currentUser;
          authView.classList.add("hidden");
          chatView.classList.remove("hidden");
          sendPacket("GET_ROOMS_LIST");
          sendPacket("GET_ONLINE_LIST", { room: "General" });
          sendPacket("GET_ROOM_HISTORY", { room: "General" });
          sendPacket("FIND_USER", { query: "" });
          const pending = pendingInviteCode || (() => {
            try { return extractInviteCode(localStorage.getItem("pending_invite") || ""); } catch (_) { return ""; }
          })();
          if (pending) {
            sendPacket("JOIN_BY_CODE", { code: pending });
            pendingInviteCode = "";
            try { localStorage.removeItem("pending_invite"); } catch (_) {}
            try { history.replaceState({}, "", "/"); } catch (_) {}
          }
        } else {
          authError.style.color = "#f87171";
          authError.textContent = p.message || "Login failed.";
        }
        break;

      case "ROOMS_STATUS":
        joinedRooms = new Set(p.joined_rooms || ["General"]);
        renderRooms();
        break;

      case "ROOMS_LIST_RESP":
        allRooms = p.rooms || ["General"];
        renderRooms();
        break;

      case "CREATE_ROOM_RESP":
        if (p.success && p.room) {
          joinedRooms.add(p.room);
          if (!allRooms.includes(p.room)) allRooms.push(p.room);
          if (p.invite_code) roomInviteCodes[p.room] = p.invite_code;
          switchRoom(p.room);
          if (p.invite_code) {
            updateInvitePanel(p.room, p.invite_code);
            document.getElementById("invitePanel").classList.remove("hidden");
          }
        } else {
          addSystemMsg(p.message || "Could not create room.");
        }
        break;

      case "ROOM_INVITE_RESP":
        if (p.room && p.invite_code) {
          roomInviteCodes[p.room] = p.invite_code;
          if (activeContext.type === "room" && activeContext.name === p.room) {
            updateInvitePanel(p.room, p.invite_code);
          }
        }
        break;

      case "JOIN_ROOM_RESP":
        if (p.success && pkt.room) {
          joinedRooms.add(pkt.room);
          switchRoom(pkt.room);
        } else {
          addSystemMsg(p.message || "Could not join room.");
        }
        break;

      case "HISTORY":
      case "ROOM_HISTORY": {
        const r = pkt.room || "General";
        const rows = p.history || p.messages || [];
        roomMessages[r] = rows.map(m => ({
          id: m.id,
          sender: m.username || m.sender,
          text: m.text || m.content || "",
          status: m.status || "sent",
          is_edited: Boolean(m.is_edited),
          system: false
        }));
        if (activeContext.type === "room" && activeContext.name === r) {
          renderMessages();
          acknowledgeMessages(
            roomMessages[r].filter(m => m.id && m.sender !== currentUser && m.status !== "seen").map(m => m.id)
          );
        }
        break;
      }

      case "MSG": {
        const r = pkt.room || "General";
        roomMessages[r] = roomMessages[r] || [];
        const msgObj = {
          id: p.id,
          sender: pkt.sender,
          text: p.text || "",
          status: p.status || "sent",
          is_edited: Boolean(p.is_edited),
          system: false
        };
        roomMessages[r].push(msgObj);
        if (activeContext.type === "room" && activeContext.name === r) {
          renderMessages();
          if (msgObj.id && msgObj.sender !== currentUser) acknowledgeMessages([msgObj.id]);
        } else {
          roomUnreadCounts[r] = (roomUnreadCounts[r] || 0) + 1;
          renderRooms();
          if (msgObj.id && msgObj.sender !== currentUser) {
            sendPacket("MARK_DELIVERED", { msg_ids: [msgObj.id] });
          }
        }
        break;
      }

      case "LEAVE_ROOM_RESP":
        if (p.success && pkt.room) {
          joinedRooms.delete(pkt.room);
          delete roomUnreadCounts[pkt.room];
          if (activeContext.type === "room" && activeContext.name === pkt.room) {
            switchRoom("General");
          } else {
            renderRooms();
          }
        }
        break;

      case "PM": {
        const peer = pkt.sender === currentUser ? pkt.receiver : pkt.sender;
        if (!peer) break;
        pmPeers.add(peer);
        pmMessages[peer] = pmMessages[peer] || [];
        const pmObj = {
          id: p.id,
          sender: pkt.sender,
          text: p.text || "",
          status: p.status || "sent",
          is_edited: Boolean(p.is_edited),
          system: false
        };
        pmMessages[peer].push(pmObj);
        if (activeContext.type === "pm" && activeContext.name === peer) {
          renderMessages();
          if (pmObj.id && pmObj.sender !== currentUser) acknowledgeMessages([pmObj.id]);
        } else {
          unreadCounts[peer] = (unreadCounts[peer] || 0) + 1;
          if (pmObj.id && pmObj.sender !== currentUser) {
            sendPacket("MARK_DELIVERED", { msg_ids: [pmObj.id] });
          }
        }
        renderPMList();
        break;
      }

      case "PM_SENT": {
        const peer = p.receiver;
        if (!peer) break;
        pmPeers.add(peer);
        pmMessages[peer] = pmMessages[peer] || [];
        pmMessages[peer].push({
          id: p.id,
          sender: currentUser,
          text: p.text || "",
          status: p.status || "sent",
          is_edited: Boolean(p.is_edited),
          system: false
        });
        renderPMList();
        if (activeContext.type === "pm" && activeContext.name === peer) renderMessages();
        break;
      }

      case "PM_HISTORY": {
        const rows = p.history || p.messages || [];
        rows.forEach(m => {
          const peer = m.sender === currentUser ? (m.receiver || m.recipient) : m.sender;
          if (!peer) return;
          pmPeers.add(peer);
          pmMessages[peer] = pmMessages[peer] || [];
          pmMessages[peer].push({
            id: m.id,
            sender: m.sender,
            text: m.text || m.content || "",
            status: m.status || "sent",
            is_edited: Boolean(m.is_edited),
            system: false
          });
        });
        renderPMList();
        if (activeContext.type === "pm") renderMessages();
        break;
      }

      case "MSG_EDITED": {
        const mid = p.id;
        updateStoredMessage(mid, m => { m.text = p.text; m.is_edited = true; });
        const el = document.querySelector(`#msg-${mid} .msg-text`);
        if (el) el.innerText = p.text;
        const msgEl = document.getElementById(`msg-${mid}`);
        if (msgEl && !msgEl.querySelector(".edited-tag") && el) {
          el.insertAdjacentHTML("afterend", `<span class="edited-tag">(edited)</span>`);
        }
        break;
      }

      case "MSG_DELETED": {
        const mid = p.id;
        removeStoredMessage(mid);
        const el = document.getElementById(`msg-${mid}`);
        if (el) el.remove();
        break;
      }

      case "MSG_STATUS_UPDATE":
        (p.msg_ids || []).forEach(id => {
          updateStoredMessage(id, m => { m.status = p.status; });
          const tickEl = document.querySelector(`#msg-${id} .tick`);
          if (tickEl) tickEl.outerHTML = renderTick(p.status);
        });
        break;

      case "ADMIN_DATA_RESP":
        renderAdminTable(p);
        break;

      case "ONLINE_LIST_RESP":
        renderUserList(usersList, p.online_users || [], "No members");
        break;

      case "FIND_USER_RESP":
        renderUserList(searchResultsList, p.users || [], "No matching user found");
        break;

      case "PRESENCE_UPDATE":
        sendPacket("GET_ONLINE_LIST", { room: activeContext.type === "room" ? activeContext.name : "General" });
        sendPacket("FIND_USER", { query: userSearchInput.value.trim() });
        break;

      case "SYSTEM":
      case "ERROR":
        addSystemMsg(p.message || p.error || JSON.stringify(p));
        break;

      case "LOGOUT_RESP":
        location.reload();
        break;
    }
  }

  function addSystemMsg(text) {
    const key = activeContext.name;
    const store = activeContext.type === "room" ? roomMessages : pmMessages;
    store[key] = store[key] || [];
    store[key].push({ sender: "SYSTEM", text, system: true });
    renderMessages();
  }

  function escapeHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function renderTick(status) {
    if (status === "seen")      return `<span class="tick seen" title="Seen">✓✓</span>`;
    if (status === "delivered") return `<span class="tick delivered" title="Delivered">✓✓</span>`;
    return `<span class="tick sent" title="Sent">✓</span>`;
  }

  function updateStoredMessage(id, fn) {
    [roomMessages, pmMessages].forEach(store => {
      Object.values(store).forEach(arr => {
        arr.forEach(m => { if (m.id === id) fn(m); });
      });
    });
  }

  function removeStoredMessage(id) {
    [roomMessages, pmMessages].forEach(store => {
      Object.keys(store).forEach(k => {
        store[k] = store[k].filter(m => m.id !== id);
      });
    });
  }

  function editMessage(id) {
    const el = document.querySelector(`#msg-${id} .msg-text`);
    const nextText = prompt("Edit message:", el ? el.innerText : "");
    if (nextText && nextText.trim()) {
      sendPacket("EDIT_MSG", { msg_id: id, text: nextText.trim() });
    }
  }

  function deleteMessage(id) {
    if (!confirm("Delete this message?")) return;
    sendPacket("DELETE_MSG", { msg_id: id });
  }

  function acknowledgeMessages(msgIds) {
    const valid = (msgIds || []).filter(Boolean);
    if (!valid.length) return;
    sendPacket("MARK_DELIVERED", { msg_ids: valid });
    if (document.hasFocus()) {
      sendPacket("MARK_SEEN", { msg_ids: valid });
    }
  }

  function openAdminPanel() {
    document.getElementById("adminModal").style.display = "flex";
    sendPacket("ADMIN_DATA", {});
  }

  function renderAdminTable(data) {
    document.getElementById("adminStats").innerText =
      `Total Users: ${data.users.length} | Rooms: ${data.rooms.length} | Total Messages: ${data.total_messages}`;
    const tbody = document.getElementById("adminUsersBody");
    tbody.innerHTML = data.users.map(u => `
      <tr>
        <td>${escapeHtml(u.username)}</td>
        <td>${u.is_banned ? "Banned" : escapeHtml(u.status)}</td>
        <td>
          <select onchange="adminAction('role', '${escapeHtml(u.username)}', this.value)">
            <option ${u.role === "User" ? "selected" : ""}>User</option>
            <option ${u.role === "Moderator" ? "selected" : ""}>Moderator</option>
            <option ${u.role === "Admin" ? "selected" : ""}>Admin</option>
          </select>
        </td>
        <td>
          ${u.is_banned
            ? `<button onclick="adminAction('unban', '${escapeHtml(u.username)}')">Unban</button>`
            : `<button onclick="adminAction('ban', '${escapeHtml(u.username)}')">Ban</button>`}
        </td>
      </tr>
    `).join("");
  }

  function adminAction(action, target, role = null) {
    sendPacket("ADMIN_ACTION", { action, target, role });
  }

  function renderMessages() {
    messagesBox.innerHTML = "";
    const list = (activeContext.type === "room" ? roomMessages[activeContext.name] : pmMessages[activeContext.name]) || [];
    if (list.length === 0) {
      const empty = document.createElement("div");
      empty.className = "msg system";
      empty.textContent = activeContext.type === "pm"
        ? `Start a 1-to-1 private conversation with @${activeContext.name}`
        : `No messages in #${activeContext.name} yet.`;
      messagesBox.appendChild(empty);
      return;
    }
    list.forEach(m => {
      const div = document.createElement("div");
      if (m.system) {
        div.className = "msg system";
        div.textContent = m.text;
      } else {
        const isMine = m.sender === currentUser;
        const canDelete = isMine || currentRole === "Admin" || currentRole === "Moderator";
        div.className = "msg" + (isMine ? " mine" : "");
        if (m.id) div.id = `msg-${m.id}`;

        const meta = document.createElement("div");
        meta.className = "msg-meta";
        meta.textContent = m.sender;

        const bodyWrap = document.createElement("div");
        const textSpan = document.createElement("span");
        textSpan.className = "msg-text";
        textSpan.textContent = m.text;
        bodyWrap.appendChild(textSpan);

        if (m.is_edited) {
          bodyWrap.insertAdjacentHTML("beforeend", `<span class="edited-tag">(edited)</span>`);
        }
        if (isMine && m.id) {
          bodyWrap.insertAdjacentHTML("beforeend", renderTick(m.status || "sent"));
        }
        if (m.id && (isMine || canDelete)) {
          const actions = `<span class="msg-actions">${isMine ? `<button onclick="editMessage(${m.id})">Edit</button>` : ""}${canDelete ? `<button onclick="deleteMessage(${m.id})">Delete</button>` : ""}</span>`;
          bodyWrap.insertAdjacentHTML("beforeend", actions);
        }

        div.appendChild(meta);
        div.appendChild(bodyWrap);
      }
      messagesBox.appendChild(div);
    });
    messagesBox.scrollTop = messagesBox.scrollHeight;
  }

  function renderPMList() {
    pmList.innerHTML = "";
    if (pmPeers.size === 0) {
      const hint = document.createElement("div");
      hint.style.cssText = "font-size:12px;color:#8a92a5;padding:4px 6px;";
      hint.textContent = "Find a user on the right to start 1-to-1 chat.";
      pmList.appendChild(hint);
      return;
    }
    Array.from(pmPeers).sort().forEach(peer => {
      const item = document.createElement("div");
      const isActive = activeContext.type === "pm" && activeContext.name === peer;
      item.className = "list-item" + (isActive ? " active" : "");

      const left = document.createElement("div");
      left.className = "list-item-left";
      left.textContent = "@ " + peer;
      item.appendChild(left);

      const unread = unreadCounts[peer] || 0;
      if (unread > 0) {
        const badge = document.createElement("span");
        badge.className = "unread-badge";
        badge.textContent = unread;
        item.appendChild(badge);
      }

      item.onclick = () => switchPM(peer);
      pmList.appendChild(item);
    });
  }

  function renderRooms() {
    roomsList.innerHTML = "";
    const combined = Array.from(new Set(["General", ...allRooms, ...joinedRooms]));
    combined.forEach(r => {
      const item = document.createElement("div");
      const isActive = activeContext.type === "room" && activeContext.name === r;
      item.className = "list-item" + (isActive ? " active" : "");

      const left = document.createElement("div");
      left.className = "list-item-left";
      left.textContent = (joinedRooms.has(r) ? "# " : "+ ") + r;
      item.appendChild(left);

      const unread = roomUnreadCounts[r] || 0;
      if (unread > 0) {
        const badge = document.createElement("span");
        badge.className = "unread-badge";
        badge.textContent = unread;
        item.appendChild(badge);
      }

      item.onclick = () => {
        if (joinedRooms.has(r)) {
          switchRoom(r);
        } else {
          sendPacket("JOIN_ROOM", { room: r });
        }
      };
      roomsList.appendChild(item);
    });
  }

  function renderUserList(container, users, emptyText) {
    container.innerHTML = "";
    if (!users || users.length === 0) {
      const empty = document.createElement("div");
      empty.style.cssText = "font-size:12px;color:#8a92a5;padding:4px 6px;";
      empty.textContent = emptyText;
      container.appendChild(empty);
      return;
    }
    users.forEach(u => {
      const item = document.createElement("div");
      const isActive = activeContext.type === "pm" && activeContext.name === u.username;
      item.className = "list-item" + (isActive ? " active" : "");

      const left = document.createElement("div");
      left.className = "list-item-left";
      const dot = document.createElement("span");
      dot.className = "dot " + (u.status === "Online" ? "ok" : (u.status === "Idle" ? "wait" : ""));
      const name = document.createElement("span");
      name.textContent = u.username + (u.username === currentUser ? " (you)" : "");
      left.appendChild(dot);
      left.appendChild(name);
      item.appendChild(left);

      if (u.username !== currentUser) {
        const actions = document.createElement("div");
        actions.style.cssText = "display:flex;align-items:center;gap:6px;flex-shrink:0;";

        if (activeContext.type === "room" && activeContext.name !== "General") {
          const addBtn = document.createElement("button");
          addBtn.className = "btn-small";
          addBtn.style.cssText = "padding:2px 6px;font-size:10px;";
          addBtn.textContent = "+ Group";
          addBtn.title = `Add ${u.username} to #${activeContext.name}`;
          addBtn.onclick = (e) => {
            e.stopPropagation();
            sendPacket("ADD_USER_TO_ROOM", { target: u.username, room: activeContext.name });
            sendPacket("GET_ONLINE_LIST", { room: activeContext.name });
          };
          actions.appendChild(addBtn);
        }

        const tag = document.createElement("span");
        tag.style.cssText = "font-size:10px;color:#818cf8;";
        tag.textContent = "PM";
        actions.appendChild(tag);
        item.appendChild(actions);
        item.onclick = () => switchPM(u.username);
      }
      container.appendChild(item);
    });
  }

  function closeMobileDrawers() {
    leftSidebar.classList.remove("open");
    rightSidebar.classList.remove("open");
  }

  function updateInvitePanel(room, code) {
    document.getElementById("inviteCodeDisplay").textContent = code || "---";
  }

  function switchRoom(r) {
    roomUnreadCounts[r] = 0;
    activeContext = { type: "room", name: r };
    activeChannelTitle.textContent = "#" + r;
    document.getElementById("msgInput").placeholder = `Message #${r}...`;
    const leaveBtn = document.getElementById("leaveGroupBtn");
    const inviteBtn = document.getElementById("invitePanelBtn");
    const invitePanel = document.getElementById("invitePanel");
    if (r !== "General") {
      leaveBtn.classList.remove("hidden");
      inviteBtn.classList.remove("hidden");
      updateInvitePanel(r, roomInviteCodes[r] || "---");
      if (!roomInviteCodes[r]) sendPacket("GET_ROOM_INVITE", { room: r });
    } else {
      leaveBtn.classList.add("hidden");
      inviteBtn.classList.add("hidden");
      invitePanel.classList.add("hidden");
    }
    closeMobileDrawers();
    renderRooms();
    renderPMList();
    renderMessages();
    renderUserList(searchResultsList, [], "Type a username to find");
    sendPacket("FIND_USER", { query: userSearchInput.value.trim() });
    sendPacket("GET_ROOM_HISTORY", { room: r });
    sendPacket("GET_ONLINE_LIST", { room: r });
  }

  function switchPM(username) {
    pmPeers.add(username);
    unreadCounts[username] = 0;
    activeContext = { type: "pm", name: username };
    activeChannelTitle.textContent = "@" + username + " (1-to-1 Private)";
    document.getElementById("msgInput").placeholder = `Private message @${username}...`;
    document.getElementById("leaveGroupBtn").classList.add("hidden");
    document.getElementById("invitePanelBtn").classList.add("hidden");
    document.getElementById("invitePanel").classList.add("hidden");
    closeMobileDrawers();
    renderRooms();
    renderPMList();
    renderMessages();
    const unseen = (pmMessages[username] || []).filter(m => m.id && m.sender !== currentUser && m.status !== "seen").map(m => m.id);
    acknowledgeMessages(unseen);
  }

  function toggleMode() {
    isRegister = !isRegister;
    authTitle.textContent = isRegister ? "Create your account" : "Welcome to Talks";
    authSubmitBtn.textContent = isRegister ? "Sign up" : "Sign in";
    toggleModeBtn.textContent = isRegister ? "Already have an account? Sign in" : "Don't have an account? Create one";
  }

  toggleModeBtn.onclick = () => {
    authError.textContent = "";
    toggleMode();
  };

  authSubmitBtn.onclick = () => {
    const username = usernameInput.value.trim();
    const password = passwordInput.value.trim();
    if (!connected) {
      authError.style.color = "#f87171";
      authError.textContent = "Still connecting to server...";
      return;
    }
    if (!username || !password) {
      authError.style.color = "#f87171";
      authError.textContent = "Username and password are required.";
      return;
    }
    authError.textContent = "";
    sendPacket(isRegister ? "REGISTER" : "LOGIN", { username, password });
  };

  passwordInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") authSubmitBtn.click();
  });

  document.getElementById("msgForm").onsubmit = (e) => {
    e.preventDefault();
    const input = document.getElementById("msgInput");
    const text = input.value.trim();
    if (!text) return;
    if (activeContext.type === "room") {
      sendPacket("MSG", { text }, activeContext.name, null);
    } else {
      sendPacket("PM", { text }, null, activeContext.name);
    }
    input.value = "";
  };

  document.getElementById("createRoomBtn").onclick = () => {
    const inp = document.getElementById("newRoomInput");
    const name = inp.value.trim();
    if (name) {
      sendPacket("CREATE_ROOM", { room: name });
      inp.value = "";
    }
  };
  document.getElementById("newRoomInput").addEventListener("keydown", (e) => {
    if (e.key === "Enter") document.getElementById("createRoomBtn").click();
  });
  document.getElementById("leaveGroupBtn").onclick = () => {
    if (activeContext.type === "room" && activeContext.name !== "General") {
      sendPacket("LEAVE_ROOM", { room: activeContext.name });
    }
  };
  document.getElementById("invitePanelBtn").onclick = () => {
    const panel = document.getElementById("invitePanel");
    panel.classList.toggle("hidden");
    if (!panel.classList.contains("hidden") && activeContext.type === "room") {
      sendPacket("GET_ROOM_INVITE", { room: activeContext.name });
    }
  };
  document.getElementById("regenInviteBtn").onclick = () => {
    if (activeContext.type === "room" && activeContext.name !== "General") {
      sendPacket("GET_ROOM_INVITE", { room: activeContext.name, regenerate: true });
    }
  };
  document.getElementById("copyCodeBtn").onclick = async () => {
    const code = document.getElementById("inviteCodeDisplay").textContent.trim();
    if (code && code !== "---") {
      try { await navigator.clipboard.writeText(code); } catch (_) {}
      addSystemMsg(`Copied invite code: ${code}`);
    }
  };
  document.getElementById("copyLinkBtn").onclick = async () => {
    const code = document.getElementById("inviteCodeDisplay").textContent.trim();
    if (code && code !== "---") {
      const link = `${location.origin}/?invite=${encodeURIComponent(code)}`;
      try { await navigator.clipboard.writeText(link); } catch (_) {}
      addSystemMsg(`Copied invite link: ${link}`);
    }
  };
  document.getElementById("directAddBtn").onclick = () => {
    const inp = document.getElementById("directAddInput");
    const target = inp.value.trim();
    if (target && activeContext.type === "room" && activeContext.name !== "General") {
      sendPacket("ADD_USER_TO_ROOM", { target, room: activeContext.name });
      inp.value = "";
    }
  };
  document.getElementById("directAddInput").addEventListener("keydown", (e) => {
    if (e.key === "Enter") document.getElementById("directAddBtn").click();
  });
  document.getElementById("joinCodeBtn").onclick = () => {
    const inp = document.getElementById("joinCodeInput");
    const code = extractInviteCode(inp.value);
    if (code) {
      sendPacket("JOIN_BY_CODE", { code });
      inp.value = "";
    }
  };
  document.getElementById("joinCodeInput").addEventListener("keydown", (e) => {
    if (e.key === "Enter") document.getElementById("joinCodeBtn").click();
  });

  function triggerUserSearch() {
    sendPacket("FIND_USER", { query: userSearchInput.value.trim() });
  }

  userSearchInput.addEventListener("input", () => {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(triggerUserSearch, 250);
  });
  userSearchInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") triggerUserSearch();
  });
  document.getElementById("userSearchBtn").onclick = triggerUserSearch;

  document.getElementById("toggleLeftBtn").onclick = () => {
    rightSidebar.classList.remove("open");
    leftSidebar.classList.toggle("open");
  };
  document.getElementById("toggleRightBtn").onclick = () => {
    leftSidebar.classList.remove("open");
    rightSidebar.classList.toggle("open");
  };

  document.getElementById("refreshRoomsBtn").onclick = () => sendPacket("GET_ROOMS_LIST");
  document.getElementById("refreshUsersBtn").onclick = () => {
    sendPacket("GET_ONLINE_LIST", { room: activeContext.type === "room" ? activeContext.name : "General" });
    triggerUserSearch();
  };
  document.getElementById("logoutBtn").onclick = () => sendPacket("LOGOUT");

  connect();
</script>
</body>
</html>
"""
