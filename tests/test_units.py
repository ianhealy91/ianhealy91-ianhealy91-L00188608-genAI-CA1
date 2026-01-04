from weather import ms_to_kmh


def test_ms_to_kmh_conversion():
    assert ms_to_kmh(0) == 0.0
    assert ms_to_kmh(1) == 3.6
    assert ms_to_kmh(5) == 18.0
    assert ms_to_kmh(10) == 36.0
