import pytest
import working

def test_convert_error():
    with pytest.raises(ValueError):
        working.convert("09:00 AM - 17:00 PM")
    with pytest.raises(ValueError):
        working.convert("9 AM - 5 PM")
    with pytest.raises(ValueError):
        working.convert("9:60 AM to 5:60 PM")

def test_convert_valid_short():
    assert working.convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert working.convert("11 PM to 12 PM") == "23:00 to 12:00"
    assert working.convert("11 PM to 12 AM") == "23:00 to 00:00"
    assert working.convert("10 PM to 9 PM") == "22:00 to 21:00"

def test_convert_valid_long():
    assert working.convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert working.convert("11:00 PM to 12:00 PM") == "23:00 to 12:00"
    assert working.convert("12:00 AM to 12:00 PM") == "00:00 to 12:00"
    assert working.convert("10:00 PM to 9:00 PM") == "22:00 to 21:00"

def test_convert_valid_mix():
    assert working.convert("9:00 AM to 5 PM") == "09:00 to 17:00"
    assert working.convert("9 AM to 5:00 PM") == "09:00 to 17:00"
    assert working.convert("9:00 PM to 12 PM") == "21:00 to 12:00"
    assert working.convert("12 AM to 5:00 AM") == "00:00 to 05:00"
