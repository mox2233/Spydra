import sqlite3
import logging
import json
from typing import List, Dict, Any, Optional, Union

DB_PATH = "network.db"

logger = logging.getLogger("inmids.database")
logger.setLevel(logging.DEBUG)
if not logger.handlers:
    ch = logging.StreamHandler()
    ch.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
    logger.addHandler(ch)

class DatabaseManager:

    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self._init_db()

    def _get_conn(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path, check_same_thread=False, timeout=15.0)
        conn.execute("PRAGMA journal_mode = WAL;")
        conn.execute("PRAGMA synchronous = NORMAL;")
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()

                c.execute("""
                    CREATE TABLE IF NOT EXISTS flows (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        src_ip TEXT,
                        dst_ip TEXT,
                        protocol TEXT,
                        src_port INTEGER,
                        dst_port INTEGER,
                        packet_count INTEGER,
                        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                        byte_count INTEGER,
                        duration REAL,
                        flow_id TEXT,
                        label TEXT,
                        flags TEXT,
                        ttl INTEGER,
                        window INTEGER,
                        src_mac TEXT,
                        dst_mac TEXT,
                        interface TEXT,
                        is_control_packet BOOLEAN,
                        agent_id INTEGER,
                        FOREIGN KEY(agent_id) REFERENCES agents(id) ON DELETE SET NULL
                    )
                """)

                c.execute("""
                    CREATE TABLE IF NOT EXISTS alerts (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        flow_id INTEGER,
                        attack_type TEXT,
                        severity INTEGER,
                        message TEXT,
                        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                        agent_id INTEGER,
                        ip_involved TEXT,
                        FOREIGN KEY(flow_id) REFERENCES flows(id) ON DELETE SET NULL,
                        FOREIGN KEY(agent_id) REFERENCES agents(id) ON DELETE SET NULL
                    )
                """)

                c.execute("""
                    CREATE TABLE IF NOT EXISTS agents (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        hostname TEXT,
                        ip TEXT UNIQUE,
                        os TEXT,
                        username TEXT,
                        status TEXT,
                        token TEXT,
                        last_seen DATETIME DEFAULT CURRENT_TIMESTAMP,
                        mac TEXT,
                        version TEXT,
                        cpu_usage REAL,
                        memory_usage REAL
                    )
                """)

                c.execute("""
                    CREATE TABLE IF NOT EXISTS devices (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT,
                        ip TEXT UNIQUE,
                        mac TEXT,
                        status TEXT,
                        last_seen DATETIME DEFAULT CURRENT_TIMESTAMP
                    )
                """)

                c.execute("""
                    CREATE TABLE IF NOT EXISTS commands (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        agent_id INTEGER,
                        type TEXT,
                        parameters TEXT,
                        status TEXT DEFAULT 'pending',
                        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                        completed_at DATETIME,
                        output TEXT,
                        source TEXT,
                        timestamp TEXT,
                        execution_time REAL,
                        FOREIGN KEY(agent_id) REFERENCES agents(id) ON DELETE CASCADE
                    )
                """)

                expected_columns = {
                    "flows": ["byte_count", "duration", "flow_id", "label", "flags", "ttl", "window", "src_mac",
                              "dst_mac", "interface", "is_control_packet", "agent_id"],
                    "alerts": ["agent_id", "ip_involved"],
                    "agents": ["mac", "version", "cpu_usage", "memory_usage"],
                    "commands": ["output", "source", "timestamp", "execution_time"]
                }

                for table, cols in expected_columns.items():
                    c.execute(f"PRAGMA table_info({table})")
                    existing_cols = [row[1] for row in c.fetchall()]

                    for col in cols:
                        if col not in existing_cols:
                            if col in ["byte_count", "ttl", "window", "agent_id"]:
                                col_type = "INTEGER"
                            elif col in ["duration", "cpu_usage", "memory_usage", "execution_time"]:
                                col_type = "REAL"
                            elif col in ["is_control_packet"]:
                                col_type = "BOOLEAN"
                            else:
                                col_type = "TEXT"

                            c.execute(f"ALTER TABLE {table} ADD COLUMN {col} {col_type}")

                c.execute("CREATE INDEX IF NOT EXISTS idx_flows_timestamp ON flows(timestamp)")
                c.execute("CREATE INDEX IF NOT EXISTS idx_alerts_flow_id ON alerts(flow_id)")
                c.execute("CREATE INDEX IF NOT EXISTS idx_agents_ip ON agents(ip)")
                c.execute("CREATE INDEX IF NOT EXISTS idx_devices_ip ON devices(ip)")
                c.execute("CREATE INDEX IF NOT EXISTS idx_commands_agent_id ON commands(agent_id)")
                c.execute("CREATE INDEX IF NOT EXISTS idx_commands_status ON commands(status)")
                c.execute("CREATE INDEX IF NOT EXISTS idx_flows_agent_id ON flows(agent_id)")
                c.execute("CREATE INDEX IF NOT EXISTS idx_flows_label ON flows(label)")
                c.execute("CREATE INDEX IF NOT EXISTS idx_alerts_agent_id ON alerts(agent_id)")

                conn.commit()

        except Exception as e:
            logger.exception(f"Failed to initialize DB: {e}")
            raise

    def _get_agent_id_from_identifier(self, c: sqlite3.Cursor, identifier: Union[str, int]) -> Optional[int]:
        if isinstance(identifier, int):
            return identifier

        try:
            return int(identifier)
        except ValueError:
            pass

        c.execute("SELECT id FROM agents WHERE ip = ?", (identifier,))
        row = c.fetchone()
        return row['id'] if row else None

    def _row_to_flow_dict(self, row: sqlite3.Row) -> Dict[str, Any]:
        return {
            "id": row["id"],
            "src_ip": row["src_ip"],
            "dst_ip": row["dst_ip"],
            "protocol": row["protocol"],
            "src_port": row["src_port"],
            "dst_port": row["dst_port"],
            "packet_count": row["packet_count"],
            "timestamp": row["timestamp"],
        }

    def _row_to_alert_dict(self, row: sqlite3.Row) -> Dict[str, Any]:
        return {
            "id": row["id"],
            "flow_id": row["flow_id"],
            "type": row["attack_type"],
            "severity": row["severity"],
            "message": row["message"],
            "timestamp": row["timestamp"],
        }

    def _row_to_agent_dict(self, row: sqlite3.Row) -> Dict[str, Any]:
        return {
            "id": row["id"],
            "hostname": row["hostname"],
            "ip": row["ip"],
            "os": row["os"],
            "username": row["username"],
            "status": row["status"],
            "last_seen": row["last_seen"],
        }

    def _row_to_device_dict(self, row: sqlite3.Row) -> Dict[str, Any]:
        return {
            "id": row["id"],
            "name": row["name"],
            "ip": row["ip"],
            "mac": row["mac"],
            "status": row["status"],
            "last_seen": row["last_seen"],
        }

    def _row_to_command_dict(self, row: sqlite3.Row) -> Dict[str, Any]:
        return {
            "id": row["id"],
            "type": row["type"],
            "parameters": json.loads(row["parameters"]) if row["parameters"] else {},
            "created_at": row["created_at"],
            "status": row["status"],
            "output": row["output"]
        }

    def save_flow(self, flow_data: Dict[str, Any]) -> int:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                c.execute(
                    """
                    INSERT INTO flows (src_ip, dst_ip, protocol, src_port, dst_port, packet_count)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        flow_data.get("src_ip"),
                        flow_data.get("dst_ip"),
                        flow_data.get("protocol"),
                        flow_data.get("src_port"),
                        flow_data.get("dst_port"),
                        flow_data.get("packet_count"),
                    ),
                )
                conn.commit()
                return c.lastrowid
        except Exception as e:
            logger.exception("Failed to save flow: %s", e)
            raise

    def fetch_flows(self, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                c.execute("SELECT * FROM flows ORDER BY id DESC LIMIT ? OFFSET ?", (limit, offset))
                rows = c.fetchall()
                return [self._row_to_flow_dict(r) for r in rows]
        except Exception as e:
            logger.exception("Failed to fetch flows: %s", e)
            return []

    def fetch_all_flows(self, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
        return self.fetch_flows(limit, offset)

    def insert_alert(self, alert: Dict[str, Any]) -> int:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                c.execute(
                    """
                    INSERT INTO alerts (flow_id, attack_type, severity, message)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        alert.get("flow_id"),
                        alert.get("type") or alert.get("attack_type"),
                        alert.get("severity"),
                        alert.get("message"),
                    ),
                )
                conn.commit()
                return c.lastrowid
        except Exception as e:
            logger.exception("Failed to insert alert: %s", e)
            raise

    def get_alerts(self, limit: int = 10, offset: int = 0) -> List[Dict[str, Any]]:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                c.execute("SELECT * FROM alerts ORDER BY timestamp DESC LIMIT ? OFFSET ?", (limit, offset))
                rows = c.fetchall()
                return [self._row_to_alert_dict(r) for r in rows]
        except Exception as e:
            logger.exception("Failed to get alerts: %s", e)
            return []

    def update_agent_status(self, identifier: Union[str, int], status: str,
                            cpu_usage: Optional[float] = None,
                            memory_usage: Optional[float] = None,
                            version: Optional[str] = None) -> None:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                agent_id_to_use = self._get_agent_id_from_identifier(c, identifier)

                if agent_id_to_use is None:
                    return

                update_fields = ["status = ?", "last_seen = CURRENT_TIMESTAMP"]
                params = [status]

                if cpu_usage is not None:
                    update_fields.append("cpu_usage = ?")
                    params.append(cpu_usage)
                if memory_usage is not None:
                    update_fields.append("memory_usage = ?")
                    params.append(memory_usage)
                if version is not None:
                    update_fields.append("version = ?")
                    params.append(version)

                query = f"UPDATE agents SET {', '.join(update_fields)} WHERE id = ?"
                params.append(agent_id_to_use)

                c.execute(query, tuple(params))
                conn.commit()

        except Exception as e:
            logger.exception("Failed to update agent status: %s", e)
            raise

    def save_agent(self, agent_info: Dict[str, Any]) -> int:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                c.execute(
                    """
                    INSERT INTO agents (hostname, ip, os, username, status, last_seen, 
                                        mac, version, cpu_usage, memory_usage, token)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        agent_info.get("hostname"),
                        agent_info.get("ip"),
                        agent_info.get("os"),
                        agent_info.get("username"),
                        agent_info.get("status", "online"),
                        agent_info.get("last_seen"),
                        agent_info.get("mac"),
                        agent_info.get("version"),
                        agent_info.get("cpu_usage"),
                        agent_info.get("memory_usage"),
                        agent_info.get("token")
                    ),
                )
                conn.commit()
                return c.lastrowid
        except Exception as e:
            logger.exception("Failed to save agent: %s", e)
            raise

    def get_agents(self) -> List[Dict[str, Any]]:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                c.execute("SELECT * FROM agents ORDER BY last_seen DESC")
                rows = c.fetchall()
                return [self._row_to_agent_dict(r) for r in rows]
        except Exception as e:
            logger.exception("Failed to get agents: %s", e)
            return []

    def update_agent_last_seen(self, agent_id: int) -> None:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                c.execute(
                    "UPDATE agents SET last_seen = CURRENT_TIMESTAMP WHERE id = ?",
                    (agent_id,)
                )
                conn.commit()
        except Exception as e:
            logger.exception("Failed to update agent last seen: %s", e)
            raise

    def upsert_device(self, device: Dict[str, Any]) -> None:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                c.execute(
                    "UPDATE devices SET name=?, mac=?, status=?, last_seen=CURRENT_TIMESTAMP WHERE ip=?",
                    (device.get("name"), device.get("mac"), device.get("status"), device.get("ip")),
                )
                if c.rowcount == 0:
                    c.execute(
                        "INSERT INTO devices (name, ip, mac, status) VALUES (?, ?, ?, ?)",
                        (device.get("name"), device.get("ip"), device.get("mac"), device.get("status")),
                    )
                conn.commit()
        except Exception as e:
            logger.exception("Failed to upsert device: %s", e)
            raise

    def get_devices(self) -> List[Dict[str, Any]]:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                c.execute("SELECT * FROM devices ORDER BY last_seen DESC")
                rows = c.fetchall()
                return [self._row_to_device_dict(r) for r in rows]
        except Exception as e:
            logger.exception("Failed to get devices: %s", e)
            return []

    def get_pending_commands(self, agent_identifier: Union[str, int]) -> List[Dict[str, Any]]:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                final_agent_id = self._get_agent_id_from_identifier(c, agent_identifier)

                if final_agent_id is None:
                    return []

                c.execute("""
                    SELECT id, type, parameters, created_at, status, output 
                    FROM commands 
                    WHERE agent_id = ? AND status = 'pending'
                """, (final_agent_id,))

                rows = c.fetchall()
                return [self._row_to_command_dict(r) for r in rows]

        except Exception as e:
            logger.exception("Failed to get pending commands: %s", e)
            return []

    def mark_command_completed(self, command_id: int) -> None:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                c.execute("""
                    UPDATE commands 
                    SET status = 'completed', completed_at = CURRENT_TIMESTAMP 
                    WHERE id = ?
                """, (command_id,))
                conn.commit()
        except Exception as e:
            logger.exception("Failed to mark command completed: %s", e)
            raise

    def update_command_status(self, command_id: str, status: str, output: str) -> None:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                c.execute("""
                    UPDATE commands 
                    SET status = ?, output = ?, completed_at = CURRENT_TIMESTAMP
                    WHERE id = ?
                """, (status, output, command_id))
                conn.commit()
        except Exception as e:
            logger.exception("Failed to update command status: %s", e)
            raise

    def save_new_command(self, cmd_info: Dict[str, Any]) -> None:
        try:
            with self._get_conn() as conn:
                c = conn.cursor()
                c.execute("""
                    INSERT INTO commands (id, agent_id, type, parameters, status, source, timestamp, output)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    cmd_info.get("id"),
                    cmd_info.get("agent_id"),
                    cmd_info.get("command_type"),
                    json.dumps(cmd_info.get("parameters", {})),
                    cmd_info.get("status", "QUEUED"),
                    cmd_info.get("source", "Frontend"),
                    cmd_info.get("timestamp"),
                    cmd_info.get("output", "")
                ))
                conn.commit()
        except Exception as e:
            logger.exception("Failed to save new command: %s", e)
            raise

_db_instance: Optional[DatabaseManager] = None

def _ensure_db():
    global _db_instance
    if _db_instance is None:
        _db_instance = DatabaseManager(DB_PATH)

def init_db() -> None:
    _ensure_db()

def get_connections(limit: int = 100) -> List[Dict[str, Any]]:
    _ensure_db()
    return _db_instance.fetch_flows(limit, 0)

def save_flow(flow_data: Dict[str, Any]) -> int:
    _ensure_db()
    return _db_instance.save_flow(flow_data)

def fetch_flows(limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
    _ensure_db()
    return _db_instance.fetch_flows(limit, offset)

def fetch_all_flows(limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
    return fetch_flows(limit, offset)

def get_alerts(limit: int = 10, offset: int = 0) -> List[Dict[str, Any]]:
    _ensure_db()
    return _db_instance.get_alerts(limit, offset)

def get_devices() -> List[Dict[str, Any]]:
    _ensure_db()
    return _db_instance.get_devices()

def insert_alert(alert: Dict[str, Any]) -> int:
    _ensure_db()
    return _db_instance.insert_alert(alert)

def upsert_device(device: Dict[str, Any]) -> None:
    _ensure_db()
    _db_instance.upsert_device(device)

def get_agents() -> List[Dict[str, Any]]:
    _ensure_db()
    return _db_instance.get_agents()

def get_pending_commands(agent_identifier: Union[str, int]) -> List[Dict[str, Any]]:
    _ensure_db()
    return _db_instance.get_pending_commands(agent_identifier)

def mark_command_completed(command_id: int) -> None:
    _ensure_db()
    _db_instance.mark_command_completed(command_id)

def update_agent_last_seen(agent_id: int) -> None:
    _ensure_db()
    _db_instance.update_agent_last_seen(agent_id)

def update_command_status(command_id: str, status: str, output: str) -> None:
    _ensure_db()
    _db_instance.update_command_status(command_id, status, output)

def save_new_command(cmd_info: Dict[str, Any]) -> None:
    _ensure_db()
    _db_instance.save_new_command(cmd_info)