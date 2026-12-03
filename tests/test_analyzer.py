import pandas as pd
import pytest

from automotive_sensor_analyzer.analyzer import (
    calculate_statistics,
    detect_anomalies,
)


def test_calculate_statistics():
    data = pd.Series([10, 20, 30])

    result = calculate_statistics(data)

    assert result["mean"] == pytest.approx(20)
    assert result["min"] == 10
    assert result["max"] == 30


def test_detect_anomalies():
    data = pd.Series([10, 11, 10, 12, 100])

    result = detect_anomalies(data)

    assert len(result) > 0
