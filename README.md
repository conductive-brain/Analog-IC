# Analog IC

Analog integrated circuits designed with the 2.5 V devices of a TSMC 65 nm process, in Cadence Virtuoso and Spectre. Each design has its own folder with its own README.

- **[CMOS_OpAmp_Design](CMOS_OpAmp_Design)**: one op-amp input stage with two output stages, an NMOS source follower (op-amp A) and a Miller-compensated PMOS common-source stage (op-amp B). The report checks a hand analysis against schematic simulation and explains why the two op-amps differ. The layouts follow in a separate repository.
- **[Charge_Sensitive_Amplifier_25_mac](Charge_Sensitive_Amplifier_25_mac)**: a folded-cascode charge-sensitive amplifier, ported from a measured 0.35 µm design to a ±1.25 V supply, with a PMOS transistor in weak inversion as the feedback resistor. The report checks a hand analysis of the conversion gain, loop gain, MOS reset, noise and equivalent noise charge against schematic simulation. The layout follows in a separate repository.
- **[SemiGaussian_Shaper_Design](SemiGaussian_Shaper_Design)**: a fourth-order CR-(RC)^3 semi-Gaussian pulse shaper built from OTAs and capacitors, redesigned for lower noise with the same filter, transfer function and OTA topology. The report checks a hand analysis of noise, peaking time and power against schematic simulation, corners and Monte Carlo: the output noise falls from 78.45 µV to 48.83 µV at 239.1 µW. The layout follows in a separate repository.

License: [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International), see [LICENSE](LICENSE). You may share the reports with credit, but not for commercial purposes and not in modified form.
