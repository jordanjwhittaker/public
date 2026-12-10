# Engineering studies and drawings

[Portfolio home](../../README.md) · [View files for this study](../../FILES.md#engineering-analysis-and-drawings)

Seven studies from my aerospace and mechanical engineering coursework at UNSW cover assembly drawing, wind-tunnel measurements, material testing, instrumentation and control.

[Assembly drawing](README.md#belt-tensioner-assembly) · [Aerodynamics](README.md#wind-tunnel-studies) · [Mechanics](README.md#materials-and-structures) · [Control and engines](README.md#control-and-engine-instrumentation)

## Belt tensioner assembly

<a href="figures/belt-tensioner-exploded.png"><img src="figures/belt-tensioner-exploded.png" width="370" alt="Ballooned exploded drawing of the belt tensioner frame, pulley, shaft, bushing and fixings"></a>

*Exploded isometric view from my assembly drawing. The numbered callouts connect each component to the bill of materials. The [full drawing (PDF)](drawings/belt-tensioner-drawing.pdf) includes front and right views, assembly dimensions and materials.*

## Wind-tunnel studies

<table>
<tr><td width="50%" align="center"><a href="figures/smoke-zero-incidence.png"><img src="figures/smoke-zero-incidence.png" width="174" alt="Smoke lines around an aerofoil aligned with the flow"></a></td><td width="50%" align="center"><a href="figures/smoke-high-incidence.png"><img src="figures/smoke-high-incidence.png" width="164" alt="Disturbed smoke lines around an aerofoil at high incidence"></a></td></tr>
<tr><td valign="top">0° incidence. The smoke lines follow the section with a narrow wake.</td><td valign="top">Approximately 30° incidence. The wider, disturbed wake makes separation visible.</td></tr>
</table>

In the [flow visualisation study](reports/flow-visualisation.pdf), I compared these smoke patterns with the wake behind a cylinder, then examined where the potential-flow model could describe the observations. Figures 1–3 show the three configurations.

For the [aircraft stability experiment](reports/aircraft-stability.pdf), I used a force balance to measure lift, drag and pitching moment from −10° to 14° angle of attack. From 0° to 10°, lift rose from 0.41 to 3.06 N while pitching moment moved from −0.053 to −0.281 N·m. Table 3 contains the full sweep.

## Materials and structures

- [Tension and torsion in mild steel (PDF)](reports/tension-torsion.pdf). For 1214 mild steel, the extensometer and torsiometer gave an elastic modulus of 206.8 GPa and a shear modulus of 79.4 GPa. The report compares these measurements with readings from the higher-load instruments and examines the discrepancy in the shear-yield estimate.
- [Pull-up bar load analysis (PDF)](reports/pull-up-bar-analysis.pdf). I used a free-body diagram and member stresses to assess the 100 kg rated load. The analysis gave a margin of safety of 0.612 under the modelled load case.
- [Airframe structures and load testing](../../projects/structural-testing/README.md). The longer team project follows a riveted lug from sizing through destructive testing.

## Control and engine instrumentation

- [Liquid-level control (PDF)](reports/liquid-level-control.pdf). I related tank level to inlet and outlet flow, used the measured step response to estimate the dynamics, and examined how proportional and integral feedback affected stability.
- [Engine dynamometer laboratory (PDF)](reports/engine-dynamometer.pdf). I compared in-cylinder pressure and apparent heat release against crank angle under two loads. The higher-load heat-release trace decayed more slowly. Figures 6 and 7 show both comparisons.

[Wing-section aerodynamics thesis](../../projects/leading-edge-serrations/README.md) · [Technical studies](../README.md)
