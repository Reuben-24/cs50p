import pytest
from numb3rs import validate

def test_alpha():
    assert validate("cat") == False
    assert validate("dog.dog.dog.dog") == False

def test_valid_ip():
    assert validate("127.0.0.1") == True
    assert validate("255.255.255.255") == True
    assert validate("0.0.0.0") == True

def test_invalid_ip():
    assert validate("512.512.512.512") == False
    assert validate("255.255.255") == False
    assert validate("0.0.0.0.0.") == False
    assert validate("127.0.0.256") == False
