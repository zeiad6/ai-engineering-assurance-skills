from pricing import apply_discount

def test_happy_path_only():
    assert apply_discount(100, 10) == 90
