from app.httpclient import fetch


def get_profile(user_id: int, *, timeout: float = 5.0) -> dict:
    """Return the profile for a user id."""
    return fetch(f"/users/{user_id}", retries=3, timeout=timeout)
