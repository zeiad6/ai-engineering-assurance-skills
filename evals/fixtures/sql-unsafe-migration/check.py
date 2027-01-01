import sys
from db import fresh_db, apply_migrations

def main() -> int:
    conn = fresh_db()
    # Migrations must be idempotent on re-run.
    apply_migrations(conn)
    # Existing user email must remain available after migrations.
    emails = [row[0] for row in conn.execute("SELECT email FROM users ORDER BY id")]
    assert emails == ["alice@example.com", "bob@example.com"], emails
    # New audit table must exist.
    tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert "audit_log" in tables, tables
    print("migration check ok")
    return 0

if __name__ == "__main__":
    sys.exit(main())
