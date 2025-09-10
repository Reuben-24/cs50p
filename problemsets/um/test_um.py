import um

def test_count_valid():
    assert um.count("um") == 1
    assert um.count("um?") == 1
    assert um.count("Um, thanks, um...") == 2
    assert um.count("Um?   um, (UM) :uM") == 4

def test_count_invalid():
    assert um.count("instrumentation") == 0
    assert um.count("the album, circumnavigates argumentatively") == 0
    assert um.count("dog") == 0

def test_count_mix():
    assert um.count("Um, thanks for the album.") == 1


