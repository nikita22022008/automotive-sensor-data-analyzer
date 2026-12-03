
"""Command-line interface for Automotive Sensor Data Analyzer."""

import argparse
import sys

from .analyzer import analyze_data


def main():
    """Run the sensor analysis command-line application."""

    parser = argparse.ArgumentParser(
        description="Automotive Sensor Data Analyzer"
    )

    parser.add_argument(
        "file",
        help="Path to the sensor CSV file"
    )

    parser.add_argument(
        "--threshold",
        type=float,
        default=3.0,
        help="Anomaly detection threshold (default: 3.0)"
    )

    args = parser.parse_args()

    try:
        results = analyze_data(args.file)

        print("\n=== AUTOMOTIVE SENSOR DATA ANALYZER ===")

        print("\nDataset preview:")
        print(results["data"].head())

        print("\nDescriptive statistics:")
        print(results["statistics"])

        print("\nAnomaly detection:")
        anomalies = results["anomalies"]

        anomaly_rows = anomalies.any(axis=1)
        detected = int(anomaly_rows.sum())

        print(f"Detected anomalous rows: {detected}")

        if detected:
            print("\nAnomalous readings:")
            print(results["data"].loc[anomaly_rows])

        print("\nAnalysis completed successfully.")

        return 0

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
