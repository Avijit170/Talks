import sqlite3
import logging
import threading

logger = logging.getLogger("server")

class DatabaseError(Exception):
    """Custom exception class for database layer errors."""
    pass

class DatabaseManager:
    def __init__(self, db_path="chat_room.db"):
        self.db_path = db_path
        self.lock = threading.Lock()
        self.init_db()

    def _get_connection(self):
        """Creates and returns a connection. Sets row factory for dictionary-like results."""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            # Enable WAL mode for high concurrency
            conn.execute("PRAGMA journal_mode=WAL;")
            # Enable foreign keys enforcement
            conn.execute("PRAGMA foreign_keys=ON;")
            return conn
        except sqlite3.Error as e:
            logger.error(f"Failed to open database connection: {e}")
            raise DatabaseError(f"Database connection error: {e}")

    def init_db(self):
        """Executes table creation queries inside a single initialization transaction."""
        schema_queries = [
            # 1. Users Table
            ("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Offline',
                is_banned INTEGER NOT NULL DEFAULT 0,
                last_seen DATETIME DEFAULT CURRENT_TIMESTAMP,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            );
            """, None),
            # 2. Rooms Table
            ("""
            CREATE TABLE IF NOT EXISTS rooms (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                type TEXT NOT NULL DEFAULT 'Public',
                creator_id INTEGER,
                invite_code TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (creator_id) REFERENCES users(id) ON DELETE SET NULL
            );
            """, None),
            # 3. Messages Table
            ("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                room_id INTEGER,
                sender_id INTEGER NOT NULL,
                recipient_id INTEGER,
                content TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'sent',
                is_edited INTEGER NOT NULL DEFAULT 0,
                sent_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (room_id) REFERENCES rooms(id) ON DELETE CASCADE,
                FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (recipient_id) REFERENCES users(id) ON DELETE CASCADE
            );
            """, None),
            # 5. Logs Table
            ("""
            CREATE TABLE IF NOT EXISTS logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                level TEXT NOT NULL,
                source TEXT NOT NULL,
                message TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            );
            """, None),
            # 6. Permissions Table
            ("""
            CREATE TABLE IF NOT EXISTS permissions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER UNIQUE NOT NULL,
                role TEXT NOT NULL DEFAULT 'User',
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );
            """, None),
            # 7. Room Members Table
            ("""
            CREATE TABLE IF NOT EXISTS room_members (
                room_id INTEGER,
                user_id INTEGER,
                joined_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (room_id, user_id),
                FOREIGN KEY (room_id) REFERENCES rooms(id) ON DELETE CASCADE,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );
            """, None)
        ]
        
        try:
            self.execute_transaction(schema_queries)
            cols = [row["name"] for row in self.fetch_all("PRAGMA table_info(rooms);")]
            if "invite_code" not in cols:
                self.execute("ALTER TABLE rooms ADD COLUMN invite_code TEXT;")
            self.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_rooms_invite_code ON rooms(invite_code);")
            self._migrate_columns()
            logger.info("Database schemas initialized successfully.")
        except DatabaseError as e:
            logger.critical(f"Critical error during database schema initialization: {e}")
            raise

    # ================= GENERIC CRUD & PARAMETERIZED QUERIES =================

    def execute(self, query, params=None):
        """
        Executes a single write operation (INSERT, UPDATE, DELETE).
        Returns the lastrowid for INSERTs, or rowcount for updates/deletes.
        """
        if params is None:
            params = ()
            
        with self.lock:
            conn = self._get_connection()
            cursor = conn.cursor()
            try:
                cursor.execute(query, params)
                conn.commit()
                if query.strip().upper().startswith("INSERT"):
                    result = cursor.lastrowid
                else:
                    result = cursor.rowcount
                return result
            except sqlite3.Error as e:
                logger.error(f"Query execution failed: {query} with params {params}. Error: {e}")
                raise DatabaseError(f"Database write execution error: {e}")
            finally:
                conn.close()

    def fetch_all(self, query, params=None):
        """
        Executes a parameterized read query and returns all matching rows as dictionaries.
        """
        if params is None:
            params = ()

        with self.lock:
            conn = self._get_connection()
            cursor = conn.cursor()
            try:
                cursor.execute(query, params)
                rows = cursor.fetchall()
                return [dict(row) for row in rows]
            except sqlite3.Error as e:
                logger.error(f"Read query execution failed: {query} with params {params}. Error: {e}")
                raise DatabaseError(f"Database read query error: {e}")
            finally:
                conn.close()

    def fetch_one(self, query, params=None):
        """
        Executes a parameterized read query and returns a single matching row as a dictionary,
        or None if no rows match.
        """
        if params is None:
            params = ()

        with self.lock:
            conn = self._get_connection()
            cursor = conn.cursor()
            try:
                cursor.execute(query, params)
                row = cursor.fetchone()
                return dict(row) if row else None
            except sqlite3.Error as e:
                logger.error(f"Read query execution failed: {query} with params {params}. Error: {e}")
                raise DatabaseError(f"Database read query error: {e}")
            finally:
                conn.close()

    # ================= TRANSACTION MANAGEMENT =================

    def execute_transaction(self, operations):
        """
        Executes multiple database write operations within a single SQL transaction.
        If any query fails, the entire transaction is rolled back.
        
        Args:
            operations (list): List of tuples in the format (query_string, params_tuple)
        """
        with self.lock:
            conn = self._get_connection()
            cursor = conn.cursor()
            try:
                # Begin explicit transaction block
                conn.execute("BEGIN TRANSACTION;")
                for query, params in operations:
                    if params is None:
                        params = ()
                    cursor.execute(query, params)
                conn.commit()
                return True
            except sqlite3.Error as e:
                logger.error(f"Transaction failed. Rolling back database operations. Error: {e}")
                try:
                    conn.rollback()
                except sqlite3.Error as rollback_err:
                    logger.error(f"Failed to rollback transaction: {rollback_err}")
                raise DatabaseError(f"Database transaction error: {e}")
            finally:
                conn.close()

    # ================= ROOM MEMBERSHIP HELPERS =================

    def is_room_member(self, room_name, user_id):
        """Returns True if the user is a member of room_name (or if room_name is 'General')."""
        if room_name == "General":
            return True
        row = self.fetch_one(
            """
            SELECT 1 FROM room_members rm
            JOIN rooms r ON r.id = rm.room_id
            WHERE r.name = ? AND rm.user_id = ?;
            """,
            (room_name, user_id),
        )
        return row is not None

    def add_room_member(self, room_name, user_id):
        """Adds user_id to room_name in room_members. Returns False if room does not exist."""
        room = self.fetch_one("SELECT id FROM rooms WHERE name = ?;", (room_name,))
        if not room:
            return False
        self.execute(
            "INSERT OR IGNORE INTO room_members (room_id, user_id) VALUES (?, ?);",
            (room["id"], user_id),
        )
        return True

    def _migrate_columns(self):
        user_cols = [row["name"] for row in self.fetch_all("PRAGMA table_info(users);")]
        if "is_banned" not in user_cols:
            self.execute("ALTER TABLE users ADD COLUMN is_banned INTEGER NOT NULL DEFAULT 0;")

        msg_cols = [row["name"] for row in self.fetch_all("PRAGMA table_info(messages);")]
        if "status" not in msg_cols:
            self.execute("ALTER TABLE messages ADD COLUMN status TEXT NOT NULL DEFAULT 'sent';")
        if "is_edited" not in msg_cols:
            self.execute("ALTER TABLE messages ADD COLUMN is_edited INTEGER NOT NULL DEFAULT 0;")

    def get_user_role(self, username):
        row = self.fetch_one(
            """
            SELECT COALESCE(p.role, 'User') AS role
            FROM users u
            LEFT JOIN permissions p ON p.user_id = u.id
            WHERE u.username = ?;
            """,
            (username,),
        )
        return row["role"] if row else "User"

    def edit_message(self, msg_id, username, new_text):
        row = self.fetch_one(
            """
            SELECT m.id, m.room_id, r.name AS room_name, u.username AS sender, rec.username AS receiver
            FROM messages m
            JOIN users u ON u.id = m.sender_id
            LEFT JOIN rooms r ON r.id = m.room_id
            LEFT JOIN users rec ON rec.id = m.recipient_id
            WHERE m.id = ?;
            """,
            (msg_id,),
        )
        if not row or row["sender"] != username:
            return None
        self.execute(
            "UPDATE messages SET content = ?, is_edited = 1 WHERE id = ?;",
            (new_text, msg_id),
        )
        return {
            "id": row["id"],
            "room": row["room_name"],
            "sender": row["sender"],
            "receiver": row["receiver"],
            "text": new_text,
            "is_edited": True,
        }

    def delete_message(self, msg_id, username, is_staff=False):
        row = self.fetch_one(
            """
            SELECT m.id, m.room_id, r.name AS room_name, u.username AS sender, rec.username AS receiver
            FROM messages m
            JOIN users u ON u.id = m.sender_id
            LEFT JOIN rooms r ON r.id = m.room_id
            LEFT JOIN users rec ON rec.id = m.recipient_id
            WHERE m.id = ?;
            """,
            (msg_id,),
        )
        if not row:
            return None
        if row["sender"] != username and not is_staff:
            return None
        self.execute("DELETE FROM messages WHERE id = ?;", (msg_id,))
        return {
            "id": row["id"],
            "room": row["room_name"],
            "sender": row["sender"],
            "receiver": row["receiver"],
        }

    def update_message_status(self, msg_ids, status):
        """status: 'delivered' or 'seen'. Returns list of (msg_id, sender_username)."""
        if not msg_ids or status not in ("delivered", "seen"):
            return []
        placeholders = ",".join("?" for _ in msg_ids)
        cond = "m.status = 'sent'" if status == "delivered" else "m.status IN ('sent', 'delivered')"
        rows = self.fetch_all(
            f"""
            SELECT m.id, u.username AS sender
            FROM messages m
            JOIN users u ON u.id = m.sender_id
            WHERE m.id IN ({placeholders}) AND {cond};
            """,
            tuple(msg_ids),
        )
        if rows:
            valid_ids = [r["id"] for r in rows]
            ph2 = ",".join("?" for _ in valid_ids)
            self.execute(
                f"UPDATE messages SET status = ? WHERE id IN ({ph2});",
                tuple([status] + valid_ids),
            )
        return [(r["id"], r["sender"]) for r in rows]

    def get_admin_overview(self):
        users = self.fetch_all(
            """
            SELECT u.id, u.username, u.status, COALESCE(p.role, 'User') AS role, COALESCE(u.is_banned, 0) AS is_banned
            FROM users u
            LEFT JOIN permissions p ON p.user_id = u.id
            ORDER BY u.id ASC;
            """
        )
        rooms = self.fetch_all("SELECT id, name, invite_code FROM rooms ORDER BY id ASC;")
        total_row = self.fetch_one("SELECT COUNT(*) AS cnt FROM messages;")
        return {
            "users": [
                {
                    "id": u["id"],
                    "username": u["username"],
                    "status": u["status"],
                    "role": u["role"],
                    "is_banned": bool(u["is_banned"]),
                }
                for u in users
            ],
            "rooms": [{"id": r["id"], "name": r["name"], "invite_code": r["invite_code"]} for r in rooms],
            "total_messages": total_row["cnt"] if total_row else 0,
        }

    def set_user_ban(self, target_username, banned):
        new_status = "Banned" if banned else "Offline"
        rowcount = self.execute(
            "UPDATE users SET is_banned = ?, status = ? WHERE username = ?;",
            (1 if banned else 0, new_status, target_username),
        )
        return rowcount > 0

    def set_user_role(self, target_username, role):
        primary_admin = os.environ.get("ADMIN_USERNAME", "admin").strip() or "admin"
        if target_username == primary_admin:
            return False  # Primary Admin role cannot be changed
        if role not in ("User", "Moderator"):
            return False  # Only the single primary Admin account can hold the Admin role
        row = self.fetch_one("SELECT id FROM users WHERE username = ?;", (target_username,))
        if not row:
            return False
        self.execute(
            """
            INSERT INTO permissions (user_id, role) VALUES (?, ?)
            ON CONFLICT(user_id) DO UPDATE SET role = excluded.role;
            """,
            (row["id"], role),
        )
        return True

    def join_room_by_code(self, invite_code, user_id):
        """Looks up a room by invite_code (case-insensitive), adds user_id, and returns room name or None."""
        row = self.fetch_one(
            "SELECT id, name FROM rooms WHERE UPPER(invite_code) = UPPER(?);",
            ((invite_code or "").strip(),),
        )
        if not row:
            return None
        self.execute(
            "INSERT OR IGNORE INTO room_members (room_id, user_id) VALUES (?, ?);",
            (row["id"], user_id),
        )
        return row["name"]
