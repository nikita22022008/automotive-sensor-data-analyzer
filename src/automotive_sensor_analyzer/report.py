
"""Reporting utilities for automotive sensor analysis."""

from pathlib import Path
import json

import pandas as pd


def generate_report(data, statistics, anomalies, output_file="report.txt"):
    """Generate a text report with sensor analysis results."""

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    anomaly_rows = anomalies.any(axis=1)
    anomaly_count = int(anomaly_rows.sum())

    with output_path.open("w", encoding="utf-8") as file:
        file.write("AUTOMOTIVE SENSOR DATA ANALYSIS REPORT\n")
        file.write("=" * 45 + "\n\n")

        file.write(f"Total records: {len(data)}\n")
        file.write(f"Total columns: {len(data.columns)}\n")
        file.write(f"Detected anomalous rows: {anomaly_count}\n\n")

        file.write("DESCRIPTIVE STATISTICS\n")
        file.write("-" * 45 + "\n")
        file.write(statistics.to_string())
        file.write("\n\n")

        file.write("ANOMALY SUMMARY\n")
        file.write("-" * 45 + "\n")

        if anomaly_count:
            file.write(
                data.loc[anomaly_rows].to_string()
            )
        else:
            file.write("No anomalies detected.")

        file.write("\n\nREPORT COMPLETED\n")

    return output_path


def export_statistics(statistics, output_file="statistics.csv"):
    """Export descriptive statistics to CSV."""

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    statistics.to_csv(output_path)

    return output_path


def export_anomalies(anomalies, output_file="anomalies.csv"):
    """Export anomaly detection results to CSV."""

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    anomalies.to_csv(output_path, index=False)

    return output_path
