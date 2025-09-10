import pytest
import seasons

def test_convert():
    assert seasons.get_age_in_minutes_in_words("2024-04-28") == "five hundred twenty-five thousand, six hundred"
