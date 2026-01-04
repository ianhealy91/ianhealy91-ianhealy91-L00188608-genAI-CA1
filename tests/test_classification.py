from weather import classify_conditions


def test_great_idea_conditions():
    weather = {
        "wind_speed": 10,
        "wind_gust": 20,
        "temperature": 12,
        "wind_chill": 10,
        "precipitation": 0.0,
    }

    assert classify_conditions(weather) == "Great idea"


def test_ok_idea_winter_conditions():
    # This mirrors your screenshot
    weather = {
        "wind_speed": 17.6,
        "wind_gust": 28.2,
        "temperature": 0.0,
        "wind_chill": -4.9,
        "precipitation": 0.3,
    }

    assert classify_conditions(weather) == "OK idea"


def test_poor_idea_due_to_wind():
    weather = {
        "wind_speed": 50,
        "wind_gust": 70,
        "temperature": 8,
        "wind_chill": 3,
        "precipitation": 0.2,
    }

    assert classify_conditions(weather) == "Poor idea"


def test_poor_idea_due_to_wind_chill():
    weather = {
        "wind_speed": 15,
        "wind_gust": 25,
        "temperature": -2,
        "wind_chill": -8,
        "precipitation": 0.0,
    }

    assert classify_conditions(weather) == "Poor idea"
