from fuel import gauge
from fuel import convert
import pytest

def test_gauge():
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge(100) == "F"
    assert gauge(50) == "50%"
    assert gauge(2) == "2%"
    assert gauge(98) == "98%"

def test_convert():
    with pytest.raises(ValueError):
        convert("7/6")
    with pytest.raises(ValueError):
        convert("cat")
    with pytest.raises(ZeroDivisionError):
        convert("0/0")
    assert convert("3/4") == 75
    assert convert("7/7") == 100
    assert convert("0/3") == 0




