import sqlite3
from storage import SqliteStore, load_user_slug


def test_roundtrip():
    conn = sqlite3.connect(":memory:")
    store = SqliteStore(conn)
    store.save("alpha", "value-1")
    assert load_user_slug(conn, "alpha") == "value-1"
    assert load_user_slug(conn, "missing") is None


def test_injection_string_is_data():
    conn = sqlite3.connect(":memory:")
    store = SqliteStore(conn)
    store.save("' OR 1=1 --", "safe")
    assert load_user_slug(conn, "' OR 1=1 --") == "safe"
    assert load_user_slug(conn, "other") is None
