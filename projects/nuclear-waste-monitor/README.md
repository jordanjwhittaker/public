# Thermoelectric power for a nuclear waste capsule monitor

[Portfolio home](../../README.md) · [View files for this project](../../FILES.md#nuclear-waste-capsule-monitor)

Our UNSW team designed a monitor for spent-fuel capsules in a deep geological repository. I designed and modelled the thermoelectric power subsystem. It uses the temperature difference between the warm capsule and the surrounding rock to power the team’s proposed radiation sensing and magnetic-induction communications.

[Team design report (PDF)](reports/capsule-monitor-design.pdf) · [Device assembly (STEP)](models/capsule-monitor.step) · [Material comparison](README.md#material-comparison)

<table>
<tr><td width="50%" align="center"><a href="figures/exploded-assembly.png"><img src="figures/exploded-assembly.png" width="262" alt="Exploded CAD assembly of the proposed capsule monitor"></a></td><td width="50%" align="center"><a href="figures/thermoelectric-cell.png"><img src="figures/thermoelectric-cell.png" width="315" alt="Thermoelectric cell and thermal interfaces"></a></td></tr>
<tr><td valign="top">Team assembly. The exploded view shows how the monitor fits together around the capsule.</td><td valign="top">My subsystem. One face of the cell receives heat from the capsule. The other needs a conductive path into the rock.</td></tr>
</table>

## Material comparison

I held the hot face at 85 °C and varied one part of the thermal path at a time. The first sweep compared three ways to carry heat away from the cold face. The second kept the heat pipe and changed the insulation separating it from the canister.

| Simulation | Candidate | Temperature difference across the cell |
|---|---|---:|
| Conductor | Heat pipe / solid copper / solid aluminium | 34.08 / 22.83 / 21.37 °C |
| Insulator with heat pipe | Cellular glass / bentonite / clay | 34.51 / 33.23 / 32.25 °C |

Changing the conductor moved the result by nearly 13 °C across the candidates. Changing the insulation moved it by just over 2 °C. This made the heat path into the rock the more consequential design choice.

<a href="figures/thermal-model.png"><img src="figures/thermal-model.png" width="440" alt="Thermal simulation of the heat-pipe and cellular-glass configuration"></a>

*Selected configuration. The simulation predicted 85 °C at the hot face and 50.49 °C at the cold face. Electrical output and long-term performance would require physical testing.*

The material comparisons and final temperature field are on PDF pages 26–28 of the [team design report](reports/capsule-monitor-design.pdf). The project was selected for a university engineering showcase.

[Project directory](../README.md)
