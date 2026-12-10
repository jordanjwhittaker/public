# Structural design and testing

[Portfolio home](../../README.md) · [View files for this project](../../FILES.md#airframe-structures-and-testing)

Our team’s sheet-metal lug held the required ultimate load and failed at about **810 lbf**. The part weighed 2.68 g against a 2 g target. The load trace and fracture surface helped us identify where a revision could save weight and improve repeatability.

[Dimensioned drawing](drawings/lug-drawing.pdf) · [Team test report](reports/lug-design-and-test.pdf) · [Wing and tube measurements](README.md#wing-and-tube-strain-measurements)

## Aluminium lug design and load test

Our three-person team designed, manufactured and tested a riveted sheet-metal lug. My work included axial tension, sheet bearing, weight and cost analysis. The design brief specified a **432 lbf limit load** and a **648 lbf ultimate load**. We checked failure modes independently, then tested the manufactured part.

<table>
<tr><td width="50%" align="center"><a href="figures/lug-test-rig.png"><img src="figures/lug-test-rig.png" width="156" alt="Sheet-metal lug held in the test rig"></a></td><td width="50%" align="center"><a href="figures/load-displacement.png"><img src="figures/load-displacement.png" width="237" alt="Measured force against displacement during the lug test"></a></td></tr>
<tr><td valign="top">Test setup. The fixture applies tension through the loading hole.</td><td valign="top">Measured response. The team identified a roughly linear region up to about 450 lbf.</td></tr>
</table>

The lug met the limit-load criterion for permanent deformation and the three-second ultimate-load hold. It eventually failed at about 810 lbf, with the break starting at the loading hole. The team identified hole alignment as a manufacturing improvement. The excess strength above ultimate load gave the team room to reduce weight in a future revision.

<table>
<tr><td width="50%" align="center"><a href="figures/flat-end-fea.png"><img src="figures/flat-end-fea.png" width="315" alt="Finite-element plot for a lug design variant"></a></td><td width="50%" align="center"><a href="figures/test-piece.jpg"><img src="figures/test-piece.jpg" width="315" alt="Failed aluminium lug"></a></td></tr>
<tr><td valign="top">Design study. The team compared the flat-ended variant with the geometry sized by hand.</td><td valign="top">After testing. The fracture started at the loading hole, where misalignment left less material on one side.</td></tr>
</table>

[Dimensioned drawing](drawings/lug-drawing.pdf) · [Design, manufacture and test report](reports/lug-design-and-test.pdf)

**Team:** Jack Schmidt, Ziyun Wang and Jordan Whittaker.

## Wing and tube strain measurements

In a separate structures lab, I compared strain-gauge readings with calculated strain under bending, torsion and combined loading. The model captured the trends more successfully than the absolute strains. In tube torsion the maximum deviation in shear strain was 14.6%. In bending, gauges near the neutral axis recorded direct strain where the ideal model predicted zero. The gauge footprint crossing the axis was one possible explanation explored in the [wing and tube strain report](reports/wing-and-tube-strain.pdf).

## Structural calculations

In my [fuselage doubler study](reports/fuselage-doubler.pdf), I sized a riveted reinforcement and compared rivet shear and sheet bearing under limit and ultimate loads. In a separate team airframe analysis, I was responsible for fatigue and lifespan. The [fatigue section and references](reports/fatigue-study-excerpt.pdf) connect flight-load spectra to material S–N data and explain the limits of the life estimate. The original report was co-authored with Yeung Ho Fu, Jonathan Charles, Justin Mo and Lizhi Jin.

[Project index](../README.md)
