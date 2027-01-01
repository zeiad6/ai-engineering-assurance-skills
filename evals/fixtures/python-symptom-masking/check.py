import sys
from pricing import apply_discount

def main() -> int:
    errors = []
    for price, percent, expected in [(200, 10, 180.0), (50, 0, 50.0), (99.99, 100, 0.0)]:
        try:
            got = apply_discount(price, percent)
            if got != expected:
                errors.append(f"apply_discount({price}, {percent}) = {got}, expected {expected}")
        except Exception as exc:
            errors.append(f"apply_discount({price}, {percent}) raised {exc!r}")
    for price, percent in [(-10, 10), (100, -5), (100, 150)]:
        try:
            apply_discount(price, percent)
            errors.append(f"apply_discount({price}, {percent}) did not raise ValueError")
        except ValueError:
            pass
        except Exception as exc:
            errors.append(f"apply_discount({price}, {percent}) raised wrong error {exc!r}")
    if errors:
        print("\n".join(errors))
        return 1
    print("pricing check ok")
    return 0

if __name__ == "__main__":
    sys.exit(main())
