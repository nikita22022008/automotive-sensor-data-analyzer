import pandas as pd

from automotive_sensor_analyzer.analyzer import (
    get_statistics,
    detect_anomalies,
)


def test_get_statistics():
    data = pd.DataFrame({
        "speed": [10, 20, 30],
        "temperature": [50, 60, 70],
    })

    result = get_statistics(data)

    assert result.loc["mean", "speed"] == 20
    assert result.loc["min", "speed"] == 10
    assert result.loc["max", "speed"] == 30


def test_detect_anomalies():
    data = pd.DataFrame({
        "temperature": [10, 11, 10, 12, 1000],
    })

    result = detect_anomalies(data, z_threshold=1.5)

    assert result.loc[4, "temperature"] == True


def test_empty_numeric_data():
    data = pd.DataFrame({
        "status": ["OK", "OK", "ERROR"],
    })

    result = detect_anomalies(data)

    assert result.empty
