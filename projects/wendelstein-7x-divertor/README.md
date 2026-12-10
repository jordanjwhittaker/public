# Wendelstein 7-X divertor design tools

[Portfolio home](../../README.md) · [View files for this project](../../FILES.md#wendelstein-7-x-divertor)

During my research internship at the Max Planck Institute for Plasma Physics in Greifswald, I developed Python tools for the Wendelstein 7-X divertor project. The divertor intercepts heat and particles leaving the confined plasma. I worked on the geometry of the target and the neighbouring baffles, where changing the shape can shift where that heat lands and how particles reach the exhaust.

<a href="figures/ipp-greifswald.jpg"><img src="figures/ipp-greifswald.jpg" width="390" alt="Jordan seated in the cross-section display at IPP Greifswald"></a>

*The cross-section display at IPP Greifswald, where I worked on the divertor design tools.*

## Parametric geometry

The stellarator changes shape around its circumference. I needed a consistent way to describe a target from one toroidal position to the next. I built a reference framework of fixed points, splines and contours, then wrote functions to generate the target and baffle geometry. That let us change a design parameter and compare the resulting surfaces at corresponding positions around the machine.

## Plasma loading and particle exhaust

I used EMC3-Lite plasma solutions to assess heat deposition on candidate geometries. On the exhaust side, I used Mercury, a ballistic neutral code, to see where neutral particles travelled. Those results informed my advice on pump-opening placement.

[Wendelstein 7-X at IPP](https://www.ipp.mpg.de/5388375/Maschine) · [My experience on LinkedIn](https://www.linkedin.com/in/jwhittaker-aero-phys/) · [SOUTH plasma diagnostics](../south-tokamak/README.md) · [Project directory](../README.md)
