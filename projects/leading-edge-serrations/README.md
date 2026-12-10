# Aerodynamics of leading-edge serrations

[Portfolio home](../../README.md) · [View files for this project](../../FILES.md#leading-edge-serrations)

**Aerospace honours thesis, UNSW Sydney** · Supervisor: Professor Con Doolan

I used large-eddy simulations to study how leading-edge geometry affects lift and drag on a NACA 2412 wing section at Reynolds numbers of 100,000 and 500,000. I tested selected low-Reynolds-number cases in the UNSW wind tunnel. Smaller serrations limited the drag penalty before stall, while larger amplitudes gave the clearest benefit after stall.

[ICAS 2026 paper](../../publications/icas-2026-0723.pdf) · [ICAS presentation (21 slides)](../../publications/icas-2026-slides.pdf) · [AIAA 2025 paper](../../publications/aiaa-2025-106570.pdf) · [Full thesis](reports/honours-thesis.pdf)

<table>
<tr>
<td width="50%" align="center"><a href="figures/vorticity-cross-sections.png"><img src="figures/vorticity-cross-sections.png" alt="Computed vorticity on successive planes downstream of a serrated leading edge" width="420"></a></td>
<td width="50%" align="center"><a href="figures/wind-tunnel.jpg"><img src="figures/wind-tunnel.jpg" alt="Wing section mounted in the UNSW wind tunnel for force measurements" width="420"></a></td>
</tr>
<tr>
<td valign="top"><strong><a href="README.md#aerodynamic-results">CFD results</a></strong><br>Vorticity magnitude downstream of the leading edge.</td>
<td valign="top"><strong><a href="README.md#wind-tunnel-testing">Wind-tunnel testing</a></strong><br>The rig used to measure lift and drag on the test sections.</td>
</tr>
</table>

## Wind-tunnel testing

I measured lift and drag through a range of angles of attack for the straight reference section and three serrated models. The four series shown below were run at a nominal 14.6 m/s. The measured airspeed is recorded for each point.

[![Measured lift coefficient against angle of attack for the reference section and three serrated models](data/lift-curves.png)](data/lift-curves.png)

[Wind-tunnel measurements and analysis](data/README.md) · [Lift and drag data (85 measurements, CSV)](data/wind-tunnel-coefficients.csv)

## Aerodynamic results

At Re = 100,000, the straight leading edge retained a small pre-stall advantage. After stall, the stronger performance of large-amplitude serrations coincided with vortices that persisted farther downstream. One geometry stayed within 8% of the best normalised lift-to-drag ratio at all three operating points. At Re = 500,000, the preferred geometry depended more strongly on the stall regime.

[![ICAS results for Re = 100,000 comparing serration geometries before stall, at stall and after stall](figures/low-reynolds-results.png)](figures/low-reynolds-results.png)

*Low-Reynolds-number design sweep. Slides 15 and 16 of the [ICAS presentation](../../publications/icas-2026-slides.pdf) show the corresponding results at both Reynolds numbers.*

## Wing geometry

I varied the wavelength, amplitude and termination distance of the serrations relative to the average chord.

![Four CAD wing sections showing how the serration spacing and amplitude vary](figures/serration-geometries.png)

*The CAD family. Wavelength sets the spacing along the span, amplitude sets the depth of the waviness, and termination distance sets how far the modification extends downstream.* [Dimensioned geometry](figures/serration-dimensions.png)

[Inspect one print-ready wind-tunnel section (STL)](models/serrated-tunnel-model.stl). The archived model is labelled W6.5, A0.05, T0.35. It is one member of the experimental family.

## Computational model and mesh convergence

I automated geometry cases, Fluent runs and results processing with Python and ANSYS Workbench on the Gadi and Katana clusters. Individual LES meshes contained approximately 5–20 million cells. The [computational domain](figures/computational-domain.png) gives the far-field context for the near-wing mesh below.

<img src="figures/computational-mesh.png" alt="Computational mesh around the serrated leading edge and wing surface" width="640">

I compared three mesh fidelities before committing to the parameter sweep. The straight reference wing at 25° is a good example: the coarse mesh gave a lift coefficient of 0.7100, the medium mesh 0.6231 and the fine mesh 0.6229. I chose the medium surface settings, which put roughly 40 cells across the smallest serration wavelength. Table 2 on PDF page 30 of the [thesis](reports/honours-thesis.pdf) gives the corresponding values for the serrated cases.

[Archived scripts and example job](cfd-workflow/README.md) · [Velocity-field animation](figures/velocity-field.mp4)

## Publications and supporting material

| Document | What it covers |
|---|---|
| [ICAS 2026 paper](../../publications/icas-2026-0723.pdf) · [DOI](https://doi.org/10.71945/icas2026_0723) · [Presentation PDF](../../publications/icas-2026-slides.pdf) | Parametric study across two Reynolds numbers, with the associated conference presentation. |
| [AIAA student conference paper](../../publications/aiaa-2025-106570.pdf) · [DOI](https://doi.org/10.2514/6.2025-106570) | Earlier paper, awarded first place in the undergraduate category at the 2025 AIAA Region VII Student Conference. |
| [Final honours thesis](reports/honours-thesis.pdf) | Full methods, parameter study, comparison with experiment and limitations. |
| [Interim report](reports/interim-thesis.pdf) | Earlier problem definition and planned methodology. |

[Project index](../README.md)
