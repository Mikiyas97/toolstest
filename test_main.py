from main import add
from main import subtract

def test_subtract_positive_numbers():
    assert subtract(10, 5) == 5

def test_subtract_negative_numbers():
    assert subtract(-10, -5) == -5

def test_subtract_zero():
    assert subtract(10, 0) == 10

def test_subtract_decimals():
    assert subtract(5.5, 2.5) == 3.0

def test_subtract_negative_result():
    assert subtract(3, 8) == -5

def test_add_positive_numbers():
    assert add(5, 3) == 8

def test_add_negative_numbers():
    assert add(-5, -3) == -8

def test_add_zero():
    assert add(5, 0) == 5

def test_add_decimals():
    assert add(2.5, 3.5) == 6.0
