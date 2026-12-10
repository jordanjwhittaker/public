# Langmuir probe for the SOUTH tokamak

[Portfolio home](../../../README.md) · [View files for this project](../../../FILES.md#langmuir-probe) · [RF choke and impedance plot](README.md#rf-choke-design-and-simulated-impedance)

As plasma diagnostics team lead for UNSW AtomCraft, I designed and built a Langmuir probe for SOUTH. It is designed to measure electron temperature and density by sweeping the voltage on a fine tungsten tip and measuring the current it collects from the plasma.

![Built Langmuir probe above its horizontal CAD model](figures/probe-photo-and-cad.png)

*The assembled instrument (top) and my CAD model (bottom). The vacuum feedthrough is on the left and the sensing tip is at the far right.*

## Probe assembly

I used a 130 µm tungsten wire for the electrode, insulated it with alumina tubing and housed the assembly in a stainless steel tube. A coaxial feedthrough carries the electrical connection through the vessel wall. The [dimensioned assembly drawing](drawings/probe-assembly.pdf) shows how those components fit inside a probe just over 215 mm long.

## RF choke design and simulated impedance

SOUTH’s planned plasma heating frequency is 2.45 GHz. To limit RF pickup on the air side of the feedthrough, I designed a quarter-wave choke with an adjustable piston. Moving the piston changes the frequency at which the choke presents its highest impedance.

<table>
<tr><td width="32%" align="center"><a href="figures/rf-choke-assembly.png"><img src="figures/rf-choke-assembly.png" width="250" alt="CAD assembly showing the RF choke on the air side of the probe feedthrough"></a></td><td width="68%" align="center"><a href="figures/rf-choke-impedance.png"><img src="figures/rf-choke-impedance.png" width="580" alt="ANSYS HFSS frequency sweep with a narrow terminal impedance peak near 2.57 GHz"></a></td></tr>
<tr><td><a href="figures/rf-choke-assembly.png">Probe and choke CAD</a></td><td><a href="figures/rf-choke-impedance.png">HFSS impedance sweep at full resolution</a></td></tr>
</table>

The preliminary HFSS sweep peaks at approximately **3.5 kΩ near 2.57 GHz**, above the 2.45 GHz design target. The piston allows the choke to be tuned experimentally. The drawing and simulation are on pages 9–10 of my [probe design report](reports/instrument-design.pdf).

[Original probe CAD](figures/probe-cad.png) · [Original assembly photograph](figures/as-built-probe.jpg)

## Drawings and reports

- [Engineering drawing (1 page)](drawings/probe-assembly.pdf) – Dimensions of the KF25 MHV probe assembly.
- [Langmuir Probes for the SOUTH Tokamak (10 pages)](reports/instrument-design.pdf) – My report on measurement physics, construction and RF analysis. Section 3 starts on page 7. The choke drawing and HFSS result are on pages 9 and 10.
- [Earlier probe theory study](reports/probe-theory.pdf) – Background on interpreting a probe’s current-voltage curve.

## SOUTH tokamak integration

<img src="../figures/south-design.png" alt="CAD render of UNSW AtomCraft's SOUTH research tokamak" width="550">

*The AtomCraft team’s design for the Student Operated University Tokamak. The photograph above shows the completed probe. This render shows the machine under development.*

[My wider role in AtomCraft](../README.md) · [Project index](../../README.md)
