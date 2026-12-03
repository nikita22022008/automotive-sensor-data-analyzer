
"""Visualization tools for automotive sensor data."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def plot_sensor_data(data, output_dir="plots"):
    """Generate plots for all numeric sensor columns."""

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    numeric_columns = data.select_dtypes(
        include="number"
    ).columns

    if len(numeric_columns) == 0:
        raise ValueError("No numeric sensor columns found.")

    generated_files = []

    for column in numeric_columns:
        plt.figure(figsize=(10, 5))

        plt.plot(
            data.index,
            data[column],
            label=column,
            linewidth=1.5
        )

        plt.title(f"{column} over time")
        plt.xlabel("Sample")
        plt.ylabel(column)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()

        file_path = output_path / f"{column}.png"

        plt.savefig(file_path, dpi=150)
        plt.close()

        generated_files.append(file_path)

    return generated_files


def plot_correlation(data, output_dir="plots"):
    """Generate a correlation heatmap."""

    numeric = data.select_dtypes(include="number")

    if numeric.shape[1] < 2:
        return None

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    correlation = numeric.corr()

    plt.figure(figsize=(9, 7))

    plt.imshow(correlation, cmap="coolwarm", aspect="auto")
    plt.colorbar(label="Correlation")

    plt.xticks(
        range(len(correlation.columns)),
        correlation.columns,
        rotation=45,
        ha="right"
    )

    plt.yticks(
        range(len(correlation.columns)),
        correlation.columns
    )

    plt.title("Sensor Correlation Matrix")
    plt.tight_layout()

    file_path = output_path / "correlation.png"

    plt.savefig(file_path, dpi=150)
    plt.close()

    return file_path
