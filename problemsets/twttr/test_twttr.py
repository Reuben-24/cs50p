import pytest
from twttr import shorten

def test_words():
    assert shorten("twitt,er") == "twtt,r"
    assert shorten("1assert") == "1ssrt"
    assert shorten("ALPHABET") == "LPHBT"

