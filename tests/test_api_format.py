from weather import require, MissingData, estimate_gust


def test_require_raises_on_missing_data():
    details = {"air_temperature": 5}

    try:
        require(details, "wind_speed", "Wind speed")
        assert False, "Expected MissingData"
    except MissingData:
        assert True


def test_estimate_gust_is_conservative():
    wind = 20  # km/h
    gust = estimate_gust(wind)

    assert gust > wind
    assert gust == round(wind * 1.6, 1)
