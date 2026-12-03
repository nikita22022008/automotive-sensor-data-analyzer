
"""Core analysis functions for automotive sensor data."""

from pathlib import Path

import pandas as pd


def load_sensor_data(file_path):
    """Load sensor measurements from a CSV file."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    data = pd.read_csv(path)

    if data.empty:
        raise ValueError("The CSV file contains no data.")

    return data


def get_statistics(data):
    """Calculate descriptive statistics for numeric sensors."""
    numeric = data.select_dtypes(include="number")

    if numeric.empty:
        raise ValueError("No numeric sensor columns found.")

    return numeric.describe()


def detect_anomalies(data, z_threshold=3.0):
    """Detect unusual sensor readings using the Z-score method."""
    numeric = data.select_dtypes(include="number")

    if numeric.empty:
        return pd.DataFrame()

    mean = numeric.mean()
    std = numeric.std().replace(0, 1)

    z_scores = ((numeric - mean) / std).abs()

    return z_scores > z_threshold


def analyze_data(file_path):
    """Run the complete sensor data analysis."""
    data = load_sensor_data(file_path)

    return {
        "data": data,
        "statistics": get_statistics(data),
        "anomalies": detect_anomalies(data),
    }

