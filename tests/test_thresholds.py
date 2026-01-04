"""
Tests for hiking decision thresholds.

These tests ensure that the classification logic behaves sensibly
for typical Donegal mountain conditions and catches regressions.
"""

from weather import classify_conditions


def test_great_idea_conditions():
    """
    Calm, dry, mild conditions should be a Great idea.
    """
    weather = {
        "wind_speed": 10.0,      # km/h
        "wind_gust": 20.0,       # km/h
        "temperature": 12.0,     # °C
        "wind_chill": 10.0,      # °C
        "precipitation": 0.0,   # mm
    }

    assert classify_conditions(weather) == "Great idea"


def test_ok_idea_winter_conditions():
    """
    Cold but manageable winter conditions should be OK, not Poor.
    Mirrors a realistic Errigal scenario.
    """
    weather = {
        "wind_speed": 17.6,      # km/h
        "wind_gust": 28.2,       # km/h
        "temperature": 0.0,      # °C
        "wind_chill": -4.9,      # °C
        "precipitation": 0.3,   # mm
    }

    assert classify_conditions(weather) == "OK idea"


def test_poor_idea_due_to_high_wind():
    """
    High winds or gusts should always result in a Poor idea.
    """
    weather = {
        "wind_speed": 50.0,      # km/h
        "wind_gust": 70.0,       # km/h
        "temperature": 8.0,      # °C
        "wind_chill": 3.0,       # °C
        "precipitation": 0.2,   # mm
    }

    assert classify_conditions(weather) == "Poor idea"


def test_poor_idea_due_to_dangerous_wind_chill():
    """
    Extreme wind chill is dangerous even if other conditions look fine.
    """
    weather = {
        "wind_speed": 15.0,      # km/h
        "wind_gust": 25.0,       # km/h
        "temperature": -2.0,     # °C
        "wind_chill": -8.0,      # °C
        "precipitation": 0.0,   # mm
    }

    assert classify_conditions(weather) == "Poor idea"
