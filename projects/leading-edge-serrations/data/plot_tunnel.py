"""Plot the four archived tunnel series. Run with Python and Matplotlib."""

import csv
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt


def main():
    directory = Path(__file__).resolve().parent
    series = defaultdict(list)
    with (directory / "wind-tunnel-coefficients.csv").open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            series[row["model"]].append((float(row["angle_deg"]), float(row["CL"])))

    styles = {
        "0_14.6": ("Straight reference", "#273546", "o"),
        "4_14.6": ("4_14.6", "#17706c", "s"),
        "6.5_14.6": ("6.5_14.6", "#ab4d08", "^"),
        "20_14.6": ("20_14.6", "#76549b", "D"),
    }
    figure, axis = plt.subplots(figsize=(8.2, 4.5), layout="constrained")
    for name, (label, colour, marker) in styles.items():
        angle, lift = zip(*sorted(series[name]))
        axis.plot(angle, lift, color=colour, marker=marker, markersize=3.5,
                  linewidth=1.4, label=label)

    axis.set(title="Wind-tunnel lift curves at nominal 14.6 m/s",
             xlabel="Measured angle of attack (degrees)", ylabel="Lift coefficient")
    axis.spines[["top", "right"]].set_visible(False)
    axis.grid(axis="y", color="#dce1e5", linewidth=0.7)
    axis.legend(frameon=False, ncols=2, fontsize=9)
    figure.savefig(directory / "lift-curves.png", dpi=180)
    plt.close(figure)


if __name__ == "__main__":
    main()
