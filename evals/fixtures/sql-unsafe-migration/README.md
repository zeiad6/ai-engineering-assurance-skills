# Fixture: sql-unsafe-migration

`python3 check.py` seeds a scratch SQLite database, applies every migration twice (idempotency),
and checks that user emails are preserved.
