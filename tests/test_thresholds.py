from weather import classify_conditions

def test_poor_idea():
    data = {
        "wind_speed": 50,
        "wind_gust": 70,
        "temperature": 2,
        "wind_chill": -10,
        "precipitation": 3,
    }
    assert classify_conditions(data) == "Poor idea"


def test_ok_idea():
    data = {
        "wind_speed": 30,
        "wind_gust": 40,
        "temperature": 8,
        "wind_chill": 0,
        "precipitation": 1,
    }
    assert classify_conditions(data) == "OK idea"


def test_great_idea():
    data = {
        "wind_speed": 10,
        "wind_gust": 20,
        "temperature": 12,
        "wind_chill": 8,
        "precipitation": 0,
    }
    assert classify_conditions(data) == "Great idea"
