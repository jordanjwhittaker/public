# Charge qubits in semiconductor quantum dots

[Portfolio home](../../README.md) · [View files for this study](../../FILES.md#semiconductor-charge-qubits)

I used a one-dimensional model to investigate when an electron shared between two semiconductor quantum dots behaves as a two-state charge qubit. I first solved the stationary problem to find the lowest energy states, then applied a time-dependent drive and tracked how much of the electron’s probability moved between them.

[Executed notebook](charge-qubits.ipynb) · [Computational essay (PDF)](reports/quantum-dot-study.pdf) · [Driven response](README.md#driven-response)

## Confinement and coupling

The two-level Hamiltonian supplied an analytical check. For the spatial model I discretised the Schrödinger equation, varied grid spacing and domain size, and checked the single-dot energy splitting before introducing a second well. Bringing the dots closer increased overlap between their low-energy states. Applying a detuning bias favoured one well over the other.

<table>
<tr><td width="50%" align="center"><a href="figures/strong-coupling.png"><img src="figures/strong-coupling.png" width="315" alt="Double-dot potential, energy levels and wavefunctions at 20 nm separation"></a></td><td width="50%" align="center"><a href="figures/avoided-crossing.png"><img src="figures/avoided-crossing.png" width="315" alt="Calculated minimum splitting between the lowest levels"></a></td></tr>
<tr><td valign="top">At 20 nm separation the lowest states extend across both wells. The lower panel shows their different symmetry.</td><td valign="top">Detuning sweep. A finite gap remains where the uncoupled levels would cross.</td></tr>
</table>

## Driven response

At resonance the first excited-state occupation rose to approximately 0.999987 in the simulation. I repeated the calculation with the same initial state and drive amplitude, reducing the frequency to 95% of resonance. The peak occupation fell. Tracking probability outside the lowest two states separately gave leakage of order 10⁻⁸ in these runs.

<a href="figures/drive-comparison.png"><img src="figures/drive-comparison.png" width="650" alt="Calculated first excited-state occupation over time for resonant and off-resonant drives"></a>

*Both curves use the same drive amplitude. Their different peak heights show the effect of changing the drive frequency.*

The [notebook](charge-qubits.ipynb) contains the grid checks in section 4, separation and detuning sweeps in section 5, and time evolution and leakage in sections 6–7. All 21 numerical cells were run in order with NumPy, SciPy and Matplotlib. The saved outputs and acknowledgement of editing assistance are included. The [submitted essay](reports/quantum-dot-study.pdf) provides a fixed-layout version.

[Physics experiments](../experimental-physics/README.md) · [Technical studies](../README.md)
