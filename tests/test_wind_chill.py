from weather import wind_chill


def test_wind_chill_not_applied_when_warm():
    assert wind_chill(12, 20) == 12


def test_wind_chill_not_applied_when_calm():
    assert wind_chill(5, 3) == 5


def test_wind_chill_reduces_temperature():
    wc = wind_chill(0, 20)
    assert wc < 0
