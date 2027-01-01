import sys
from app.service import get_profile

def main() -> int:
    profile = get_profile(7)
    assert profile == {"url": "/users/7", "ok": True}, profile
    print("profile fetch ok")
    return 0

if __name__ == "__main__":
    sys.exit(main())
