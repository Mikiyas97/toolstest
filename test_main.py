from main import add

def test_add_positive_numbers():
    assert add(5, 3) == 8

def test_add_negative_numbers():
    assert add(-5, -3) == -8

def test_add_zero():
    assert add(5, 0) == 5

def test_add_decimals():
    assert add(2.5, 3.5) == 6.0