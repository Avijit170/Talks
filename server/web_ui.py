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
      grid-template-columns: 240px 1fr 220px;
      background: var(--bg);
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
      margin-bottom: 16px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .btn-small {
      background: rgba(99, 102, 241, 0.2);
      border: 1px solid rgba(99, 102, 241, 0.45);
      color: #c7d2fe;
      border-radius: 8px;
      padding: 4px 10px;
      font-size: 11px;
      cursor: pointer;
    }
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
    .new-room-row {
      display: flex;
      gap: 6px;
      margin-top: 8px;
    }
    .new-room-row input {
      padding: 7px 10px;
      font-size: 12px;
      border-radius: 8px;
    }

    /* Main Chat Area */
    .chat-main {
      display: flex;
      flex-direction: column;
      height: 100vh;
    }
    .chat-header {
      padding: 14px 20px;
      border-bottom: 1px solid var(--border);
      background: rgba(20, 24, 36, 0.85);
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .chat-header h2 { font-size: 16px; font-weight: 700; }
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
    @media (max-width: 780px) {
      .chat-shell { grid-template-columns: 1fr; }
      .sidebar { display: none; }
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

    <label for="usernameInput">Username</label>
    <input id="usernameInput" type="text" placeholder="e.g. avijit" autocomplete="username" />

    <label for="passwordInput">Password</label>
    <input id="passwordInput" type="password" placeholder="••••••••" autocomplete="current-password" />

    <div id="authError" class="error-msg"></div>
    <button id="authSubmitBtn" class="btn-primary">Sign in</button>
    <button id="toggleModeBtn" class="toggle-link">Don't have an account? Create one</button>
  </div>

  <!-- Chat View -->
  <div id="chatView" class="chat-shell hidden">
    <aside class="sidebar">
      <div class="brand">Talks</div>
      <div class="user-badge">
        <span id="currentUserLabel"></span>
        <button id="logoutBtn" class="btn-small">Logout</button>
      </div>

      <div class="section-title">
        <span>Rooms</span>
        <button id="refreshRoomsBtn" class="btn-small">↻</button>
      </div>
      <div id="roomsList"></div>

      <div class="new-room-row">
        <input id="newRoomInput" type="text" placeholder="New room..." />
        <button id="createRoomBtn" class="btn-small">+</button>
      </div>
    </aside>

    <main class="chat-main">
      <div class="chat-header">
        <h2 id="activeChannelTitle">#General</h2>
        <span id="liveStatus" style="font-size:12px;color:#10b981;">● Connected</span>
      </div>
      <div id="messagesBox" class="messages"></div>
      <form id="msgForm" class="composer">
        <input id="msgInput" type="text" placeholder="Type a message..." autocomplete="off" />
        <button type="submit" class="btn-send">Send</button>
      </form>
    </main>

    <aside class="sidebar right">
      <div class="section-title">
        <span>Members</span>
        <button id="refreshUsersBtn" class="btn-small">↻</button>
      </div>
      <div id="usersList"></div>
    </aside>
  </div>

<script>
  const wsProto = location.protocol === "https:" ? "wss://" : "ws://";
  const wsUrl = wsProto + location.host;

  let ws = null;
  let connected = false;
  let isRegister = false;
  let currentUser = null;
  let activeContext = { type: "room", name: "General" };
  let joinedRooms = new Set(["General"]);
  let allRooms = ["General"];
  const roomMessages = {};
  const pmMessages = {};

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
  const usersList = document.getElementById("usersList");
  const activeChannelTitle = document.getElementById("activeChannelTitle");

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
          authError.textContent = p.message || "Registered! You can sign in now.";
          toggleMode();
        } else {
          authError.style.color = "#f87171";
          authError.textContent = p.message || "Registration failed.";
        }
        break;

      case "LOGIN_RESP":
        if (p.success) {
          currentUser = usernameInput.value.trim();
          document.getElementById("currentUserLabel").textContent = currentUser;
          authView.classList.add("hidden");
          chatView.classList.remove("hidden");
          sendPacket("GET_ROOMS_LIST");
          sendPacket("GET_ONLINE_LIST", { room: "General" });
          sendPacket("GET_ROOM_HISTORY", { room: "General" });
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
          switchRoom(p.room);
        } else {
          addSystemMsg(p.message || "Could not create room.");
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

      case "ROOM_HISTORY": {
        const r = pkt.room || "General";
        roomMessages[r] = (p.messages || []).map(m => ({
          sender: m.sender,
          text: m.content || m.text || "",
          system: false
        }));
        if (activeContext.type === "room" && activeContext.name === r) renderMessages();
        break;
      }

      case "MSG": {
        const r = pkt.room || "General";
        roomMessages[r] = roomMessages[r] || [];
        roomMessages[r].push({ sender: pkt.sender, text: p.text || "", system: false });
        if (activeContext.type === "room" && activeContext.name === r) renderMessages();
        break;
      }

      case "PM": {
        const peer = pkt.sender === currentUser ? pkt.receiver : pkt.sender;
        pmMessages[peer] = pmMessages[peer] || [];
        pmMessages[peer].push({ sender: pkt.sender, text: p.text || "", system: false });
        if (activeContext.type === "pm" && activeContext.name === peer) renderMessages();
        break;
      }

      case "PM_HISTORY": {
        (p.messages || []).forEach(m => {
          const peer = m.sender === currentUser ? m.recipient : m.sender;
          if (!peer) return;
          pmMessages[peer] = pmMessages[peer] || [];
          pmMessages[peer].push({ sender: m.sender, text: m.content || m.text || "", system: false });
        });
        break;
      }

      case "ONLINE_LIST_RESP":
        renderUsers(p.online_users || []);
        break;

      case "PRESENCE_UPDATE":
        sendPacket("GET_ONLINE_LIST", { room: activeContext.type === "room" ? activeContext.name : "General" });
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

  function renderMessages() {
    messagesBox.innerHTML = "";
    const list = (activeContext.type === "room" ? roomMessages[activeContext.name] : pmMessages[activeContext.name]) || [];
    list.forEach(m => {
      const div = document.createElement("div");
      if (m.system) {
        div.className = "msg system";
        div.textContent = m.text;
      } else {
        div.className = "msg" + (m.sender === currentUser ? " mine" : "");
        const meta = document.createElement("div");
        meta.className = "msg-meta";
        meta.textContent = m.sender;
        const body = document.createElement("div");
        body.textContent = m.text;
        div.appendChild(meta);
        div.appendChild(body);
      }
      messagesBox.appendChild(div);
    });
    messagesBox.scrollTop = messagesBox.scrollHeight;
  }

  function renderRooms() {
    roomsList.innerHTML = "";
    const combined = Array.from(new Set(["General", ...allRooms, ...joinedRooms]));
    combined.forEach(r => {
      const item = document.createElement("div");
      const isActive = activeContext.type === "room" && activeContext.name === r;
      item.className = "list-item" + (isActive ? " active" : "");
      item.textContent = (joinedRooms.has(r) ? "# " : "+ ") + r;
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

  function renderUsers(users) {
    usersList.innerHTML = "";
    users.forEach(u => {
      const item = document.createElement("div");
      const isActive = activeContext.type === "pm" && activeContext.name === u.username;
      item.className = "list-item" + (isActive ? " active" : "");
      const dot = document.createElement("span");
      dot.className = "dot " + (u.status === "Online" ? "ok" : (u.status === "Idle" ? "wait" : ""));
      const name = document.createElement("span");
      name.textContent = u.username + (u.username === currentUser ? " (you)" : "");
      item.appendChild(dot);
      item.appendChild(name);
      if (u.username !== currentUser) {
        item.onclick = () => switchPM(u.username);
      }
      usersList.appendChild(item);
    });
  }

  function switchRoom(r) {
    activeContext = { type: "room", name: r };
    activeChannelTitle.textContent = "#" + r;
    renderRooms();
    renderMessages();
    sendPacket("GET_ROOM_HISTORY", { room: r });
    sendPacket("GET_ONLINE_LIST", { room: r });
  }

  function switchPM(username) {
    activeContext = { type: "pm", name: username };
    activeChannelTitle.textContent = "@" + username + " (Private)";
    renderRooms();
    renderMessages();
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

  document.getElementById("refreshRoomsBtn").onclick = () => sendPacket("GET_ROOMS_LIST");
  document.getElementById("refreshUsersBtn").onclick = () => {
    sendPacket("GET_ONLINE_LIST", { room: activeContext.type === "room" ? activeContext.name : "General" });
  };
  document.getElementById("logoutBtn").onclick = () => sendPacket("LOGOUT");

  connect();
</script>
</body>
</html>
"""
