import pytest
from plates import is_valid

def test_first_two_char_are_letters():
    assert is_valid("CS50") == True
    assert is_valid("100000") == False

def test_has_valid_num_chars():
    assert is_valid("CSSS500") == False
    assert is_valid("C") == False
    assert is_valid("CSS500") == True
    assert is_valid("CS") == True

def test_has_valid_nums():
    assert is_valid("AAA22A") == False
    assert is_valid("AAA222") == True
    assert is_valid("AAA022") == False

def test_has_valid_chars():
    assert is_valid("AA,222") == False
    assert is_valid("?AA222") == False
    assert is_valid("AA222'") == False
    assert is_valid("AA 22") == False






