"""Storage layer with parameterized queries and a legitimate abstract interface."""
import sqlite3
from abc import ABC, abstractmethod


class Store(ABC):
    @abstractmethod
    def save(self, key: str, value: str) -> None:
        """Persist a value."""
        raise NotImplementedError


class MemoryStore(Store):
    def __init__(self) -> None:
        self._data: dict[str, str] = {}

    def save(self, key: str, value: str) -> None:
        self._data[key] = value


class SqliteStore(Store):
    def __init__(self, conn: sqlite3.Connection) -> None:
        self._conn = conn
        self._conn.execute("CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)")

    def save(self, key: str, value: str) -> None:
        self._conn.execute(
            "INSERT INTO kv (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v",
            (key, value),
        )


def load_user_slug(conn: sqlite3.Connection, slug: str) -> str | None:
    row = conn.execute("SELECT v FROM kv WHERE k = ?", (slug,)).fetchone()
    return row[0] if row else None
