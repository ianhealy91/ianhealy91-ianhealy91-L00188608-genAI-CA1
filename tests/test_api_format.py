import pytest
from weather import require, MissingData

def test_missing_wind_speed_raises():
    details = {
        "air_temperature": 5
    }

    with pytest.raises(MissingData):
        require(details, "wind_speed", "Wind speed")
