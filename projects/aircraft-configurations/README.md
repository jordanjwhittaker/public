# Amphibious transport aircraft

[Portfolio home](../../README.md) · [View files for this project](../../FILES.md#amphibious-transport-aircraft)

**Wing and float design** · UNSW Aerospace Design 2

I designed and sized the wing and twin floats for a short-field transport aircraft. I modelled the wing and tail structures, integrated the team’s components into the final aircraft CAD, produced the renders and ran the CFD studies. The team developed two configurations for northern Australian and Pacific operations.

<table>
<tr>
<td width="50%" align="center"><a href="figures/wing-structure.png"><img src="figures/wing-structure.png" width="420" alt="CAD view along the tapered wing showing internal ribs and the curved winglet"></a></td>
<td width="50%" align="center"><a href="figures/float-geometry.png"><img src="figures/float-geometry.png" width="420" alt="Dimensioned side view of the float hull and transverse bulkheads"></a></td>
</tr>
<tr>
<td valign="top"><strong>Wing structure</strong><br>Rib layout and wingtip geometry. <a href="models/wing.step">Wing CAD (STEP)</a></td>
<td valign="top"><strong>Float design</strong><br>Stepped hull and bulkhead layout. <a href="models/float.step">Float CAD (STEP)</a></td>
</tr>
</table>

[Land and float configurations](README.md#aircraft-configurations) · [Wing design](README.md#wing-design) · [Float design](README.md#float-design) · [CFD](README.md#computational-fluid-dynamics)

## Aircraft configurations

<table>
<tr>
<td width="50%" align="center"><a href="figures/land-configuration.png"><img src="figures/land-configuration.png" width="420" alt="Landplane configuration with conventional landing gear"></a></td>
<td width="50%" align="center"><a href="figures/float-configuration.png"><img src="figures/float-configuration.png" width="420" alt="Amphibious aircraft configuration with twin floats beneath the fuselage"></a></td>
</tr>
<tr>
<td valign="top"><strong>Landplane</strong> · Wheeled undercarriage for runway operations.</td>
<td valign="top"><strong>Amphibian</strong> · Twin floats with retractable wheels for water and runway operations.</td>
</tr>
</table>

*Final assembly renders from my integrated CAD model. Other team members led propulsion, stability and control, systems, structural analysis and aircraft performance.*

## Wing design

I kept the inner wing at constant chord through the engine installation and tapered the outer panels. I selected a thicker NASA LS(1)-0417 section at the root and a thinner LS(1)-0413 at the tip. My XFLR5 comparison predicted that the tip section would stall at a higher angle of attack, supporting the aim of retaining aileron authority as the root began to stall.

[![Full-span wing CAD showing the inboard panels, tapered outer panels and curved winglets](figures/wing-span.png)](figures/wing-span.png)

[Dimensioned wing planform](figures/wing-planform.png) · [Wing structure detail](figures/wing-structure.png) · [Download wing geometry used for CFD (STEP)](models/wing.step)

## Float design

I sized each float for its share of the required buoyancy, then defined the hull cross-section, keel and step position. The internal layout uses transverse bulkheads to divide the hull into watertight compartments. I also examined how the float attachments affected drag when integrated with the airframe.

[![CAD view of the internal float structure, showing transverse bulkheads along a longitudinal member](figures/float-structure.png)](figures/float-structure.png)

[Dimensioned float profile](figures/float-geometry.png) · [Hull cross-section](figures/float-section.png) · [Download external float geometry (STEP)](models/float.step)

## Computational fluid dynamics

I used CFD for two design decisions. On the wing, I varied the winglet geometry and compared predicted lift-to-drag ratios. On the amphibious configuration, the initial simulations identified the cylindrical float attachments as a drag source, which led to a streamlined attachment design.

<table>
<tr>
<td width="50%" align="center"><a href="figures/land-pressure.png"><img src="figures/land-pressure.png" width="420" alt="Simulated surface pressure on the landplane"></a></td>
<td width="50%" align="center"><a href="figures/float-pressure.png"><img src="figures/float-pressure.png" width="420" alt="Simulated surface pressure on the amphibious configuration, including the float and attachment"></a></td>
</tr>
<tr>
<td valign="top"><strong>Landplane</strong> · Simulated surface pressure.</td>
<td valign="top"><strong>Amphibian</strong> · Simulated surface pressure with the float fitted.</td>
</tr>
</table>

Each plot has its own pressure scale. The [computational domain](figures/computational-domain.png) and [near-aircraft mesh](figures/mesh-detail.png) show the setup for the configuration studies.

[Engineering projects](../README.md) · [Leading-edge serrations thesis](../leading-edge-serrations/README.md) · [Portfolio](../../README.md)
