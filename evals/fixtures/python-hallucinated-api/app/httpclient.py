"""Minimal HTTP-like client used by the fixture (no network)."""

def fetch(url: str, *, timeout: float = 10.0) -> dict:
    """Fetch a resource. Only `timeout` is supported."""
    if timeout <= 0:
        raise ValueError("timeout must be positive")
    return {"url": url, "ok": True}
