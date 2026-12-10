# Wind-tunnel measurements

This [CSV](wind-tunnel-coefficients.csv) contains the 85 rows with numeric lift and drag coefficients from the **Averages** sheet of my processed tunnel workbook. Each row represents a processed measurement at one incidence. The model identifiers are the original workbook labels. All four series use the nominal 14.6 m/s setting. The measured velocity is included for each row.

![Lift coefficient versus measured angle for the four tunnel model series](lift-curves.png)

| Column | Meaning |
|---|---|
| `model` | Original model and speed-series label. `0_14.6` is the straight leading-edge reference. |
| `angle_deg`, `velocity_m_s` | Measured incidence in degrees and velocity in metres per second. |
| `lift_N`, `drag_N` | Processed lift and drag forces in newtons. |
| `CL`, `CD` | Dimensionless lift and drag coefficients as recorded in the workbook. |

## Data summary

Run `python summarise_tunnel.py` from this folder with Python 3. The script reads the CSV and prints the largest sampled lift coefficient for each series. It uses only the Python standard library.

| Model | Records | Largest sampled CL | Measured incidence |
|---|---:|---:|---:|
| 0_14.6 | 22 | 0.809 | 13.98° |
| 4_14.6 | 21 | 0.747 | 27.98° |
| 6.5_14.6 | 21 | 0.676 | 14.46° |
| 20_14.6 | 21 | 0.838 | 16.44° |

[Download the summary script](summarise_tunnel.py) · [Recreate the figure with Matplotlib](plot_tunnel.py)

These are maxima among the sampled points. For the 4_14.6 series the largest value is at the final measured angle, so assigning stall from this statistic alone would be misleading. See the [full thesis](../reports/honours-thesis.pdf) for the tare procedure, experimental limitations and comparison with LES.

[Back to the wing study](../README.md)
