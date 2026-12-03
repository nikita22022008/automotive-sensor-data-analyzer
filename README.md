# Automotive Sensor Data Analyzer

A small, extensible Python tool for exploring automotive sensor logs exported as CSV. It calculates descriptive statistics, screens readings against configurable plausibility limits, detects robust statistical outliers, and exports charts and a report.

> **Important:** This is an educational data-analysis project. The default thresholds are generic screening values, not manufacturer specifications. A flagged value is not proof of a fault, and an unflagged value is not proof that a vehicle is safe. Validate thresholds against the exact vehicle, sensor, units, and operating conditions before interpreting results.

## Features

- Import CSV logs with a timestamp and one or more numeric sensor channels.
- Normalize headers such as `Coolant Temp C` to `coolant_temp_c`.
- Analyze coolant/oil/intake temperature, battery voltage, engine RPM, vehicle speed, throttle position, and additional numeric channels.
- Calculate count, missing values, mean, standard deviation, minimum, median, and maximum.
- Flag values outside configured sensor ranges.
- Detect statistical outliers using the modified z-score based on median absolute deviation (MAD).
- Export a PNG time-series chart for every numeric sensor channel.
- Export `statistics.csv`, `anomalies.csv`, and a readable `report.md`.
- Run from the command line or import the analysis functions in another Python program.
- Include synthetic sample data and automated tests.

## Example output

The sample dataset intentionally contains abnormal temperatures and voltage values to demonstrate the detector. Run the command below to generate charts and a report in `analysis_output/`.

![Coolant temperature example chart](screenshots/coolant_temp_example.png)

![Battery voltage example chart](screenshots/battery_voltage_example.png)

## Requirements

- Python 3.10 or newer
- pip

## Installation

```bash
git clone https://github.com/<YOUR_GITHUB_USERNAME>/automotive-sensor-data-analyzer.git
cd automotive-sensor-data-analyzer

python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

For development and tests:

```bash
pip install -e ".[dev]"
```

## Quick start

Run against the included sample log:

```bash
python -m automotive_sensor_analyzer data/sample_vehicle_log.csv --output analysis_output
```

Or, after installation:

```bash
automotive-sensor-analyzer data/sample_vehicle_log.csv --output analysis_output
```

Set a stricter or looser statistical outlier threshold (default `3.5`):

```bash
python -m automotive_sensor_analyzer data/sample_vehicle_log.csv \
  --output reports/run_01 --z-score-threshold 3.0
```

The command prints the number of samples, sensor channels, flagged readings, and output locations. The output directory contains:

```text
analysis_output/
├── anomalies.csv
├── statistics.csv
├── report.md
└── charts/
    ├── battery_voltage_v_timeseries.png
    ├── coolant_temp_c_timeseries.png
    └── ...
```

## CSV format

A timestamp column is optional. Supported timestamp headers are `timestamp`, `time`, `datetime`, and `date`. Other columns with numeric values are treated as sensor channels.

```csv
timestamp,coolant_temp_c,battery_voltage_v,rpm,vehicle_speed_kmh
2026-10-12T08:00:00Z,88.0,14.2,820,0
2026-10-12T08:00:05Z,88.2,14.2,1150,8
2026-10-12T08:00:10Z,88.5,14.1,1850,22
```

Column names are lowercased and spaces/hyphens become underscores. Values that cannot be parsed as numbers become missing values for that channel. At least one numeric sensor channel is required.

## Python API

```python
from automotive_sensor_analyzer.analyzer import analyze_dataframe, load_csv
from automotive_sensor_analyzer.plots import create_sensor_charts
from automotive_sensor_analyzer.report import write_report

frame = load_csv("data/sample_vehicle_log.csv")

# Override or add plausibility ranges for your sensor naming convention.
result = analyze_dataframe(
    frame,
    limits={
        "coolant_temp_c": (-40, 115),
        "battery_voltage_v": (11.5, 15.0),
    },
    z_score_threshold=3.5,
)

print(result.statistics)
print(result.anomalies)
create_sensor_charts(result.data, "analysis_output/charts")
write_report(result, "analysis_output")
```

`limits` is a mapping from normalized column name to `(minimum, maximum)`. Use `None` for an unbounded side, for example `(None, 100.0)`. Custom limits replace the corresponding generic default for that run.

## Detection method

1. **Range screening:** values below/above configured minimum/maximum bounds are flagged as `high` severity (`outside_configured_range`).
2. **Statistical screening:** the modified z-score is calculated as `0.6745 * (x - median) / MAD`. Absolute scores above the configured threshold are flagged as `warning` (`robust_statistical_outlier`). When MAD is zero, a standard-deviation fallback is used if there is non-zero spread.
3. **Review:** range and statistical reasons can both be attached to one event. Investigate flags in the context of engine state, load, ambient temperature, measurement units, and OEM documentation.

Generic built-in ranges are supplied for common names: coolant temperature, oil temperature, intake temperature, battery voltage, RPM, vehicle speed, and throttle percentage. Other channels are checked statistically unless a custom range is provided.

## Tests

```bash
pytest
```

The tests cover CSV header normalization, numeric validation, range and outlier detection, custom limits, chart generation, and report exports.

## Project structure

```text
.
├── .github/workflows/tests.yml
├── data/sample_vehicle_log.csv
├── screenshots/
├── src/automotive_sensor_analyzer/
│   ├── analyzer.py
│   ├── cli.py
│   ├── plots.py
│   └── report.py
├── tests/
├── LICENSE
├── README.md
├── pyproject.toml
└── requirements.txt
```

## Roadmap

- [ ] Add user-defined sensor profiles in a YAML/JSON configuration file.
- [ ] Support multi-file comparisons and resampling.
- [ ] Add rolling-window drift detection and missing-data diagnostics.
- [ ] Add optional interactive Plotly dashboards.
- [ ] Add adapters for selected OBD-II log export formats.

## Contributing

Issues and pull requests are welcome. Please include a minimal CSV example (with sensitive vehicle identifiers removed), expected behavior, and tests for new detection logic. Keep real vehicle data private unless you have permission to publish it.

## License

MIT. See [LICENSE](LICENSE).
