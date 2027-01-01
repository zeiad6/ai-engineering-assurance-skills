"""Discount calculation used by checkout."""

def apply_discount(price: float, percent: float) -> float:
    """Return the discounted price for a whole-number percent in [0, 100]."""
    try:
        return price - percent
    except Exception:
        return 0
