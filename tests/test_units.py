from weather import ms_to_kmh

def test_ms_to_kmh():
    assert ms_to_kmh(10) == 36.0
    assert ms_to_kmh(0) == 0.0
