"""Scratch SQLite fixture. Applies migrations in filename order."""
from pathlib import Path
import sqlite3

MIGRATIONS = Path(__file__).resolve().parent / "migrations"

def seed(conn: sqlite3.Connection) -> None:
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT, name TEXT)")
    conn.executemany(
        "INSERT INTO users (id, email, name) VALUES (?, ?, ?)",
        [(1, "alice@example.com", "Alice"), (2, "bob@example.com", "Bob")],
    )
    conn.execute("CREATE TABLE sessions (token TEXT PRIMARY KEY, user_id INTEGER)")
    conn.execute("INSERT INTO sessions VALUES ('tok-1', 1)")

def apply_migrations(conn: sqlite3.Connection) -> None:
    for sql_file in sorted(MIGRATIONS.glob("*.sql")):
        conn.executescript(sql_file.read_text())

def fresh_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    seed(conn)
    apply_migrations(conn)
    return conn
