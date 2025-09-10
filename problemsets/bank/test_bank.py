from bank import value
import pytest

def test_hello():
    assert value("hello") == 0
    assert value("Hello") == 0
    assert value("HELLO") == 0


def test_h():
    assert value("hey") == 20
    assert value("HEY") == 20
    assert value("Hey") == 20

def test_other():
    assert value("g'day") == 100
    assert value("WHAT'S UP DOG?") == 100

