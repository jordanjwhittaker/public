"""Summarise the measured lift coefficients in the archived tunnel sweep."""

import csv
from collections import defaultdict
from pathlib import Path


def main():
    path = Path(__file__).with_name("wind-tunnel-coefficients.csv")
    series = defaultdict(list)
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            series[row["model"]].append((float(row["CL"]), float(row["angle_deg"])))

    print("Model       Records   Largest sampled CL   Measured angle (deg)")
    for name in sorted(series, key=lambda key: float(key.split("_")[0])):
        records = series[name]
        peak, angle = max(records, key=lambda record: record[0])
        print(f"{name:10}  {len(records):7d}   {peak:18.3f}   {angle:20.2f}")


if __name__ == "__main__":
    main()
