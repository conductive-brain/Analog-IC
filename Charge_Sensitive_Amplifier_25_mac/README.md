# Folded-Cascode Charge-Sensitive Amplifier: Design

**Report:** [Charge_Sensitive_Amplifier_25_mac.pdf](Charge_Sensitive_Amplifier_25_mac.pdf) (Part 1 of 2)

A folded-cascode charge-sensitive amplifier (CSA) for the readout channel of a silicon PIN or strip detector, in the 2.5 V thick-oxide devices of a TSMC 65 nm process on a ±1.25 V supply.

Version 1 takes the topology of a published CSA, measured in silicon in a 0.35 µm process at ±1.65 V (Noulis, 2009), as its base. It keeps the 200 fF feedback capacitor and the single-PMOS reset and sizes every transistor again from a headroom budget at the lower supply. Its first simulations gave 44 % of the ideal conversion gain. Version 2 makes four changes: a separate reference branch for the follower's current source, the bulk of the follower on its source, hole collection, and a larger feedback resistance. The report explains why each change was made and what it did.

A PMOS transistor in weak inversion forms the feedback resistor (about 42 MΩ). After a large charge it discharges the feedback capacitor at a constant current and then acts as a resistor; the report models both regimes and checks the model against the simulated recovery.

This part covers the hand analysis and the schematic simulations in Cadence Spectre: conversion gain, open-loop and loop gain, phase margin, the MOS reset, transimpedance, noise, the equivalent noise charge (ENC) for a CR-(RC)^3 shaper, Monte Carlo and temperature. Every key result appears as a hand value next to the simulated value, and each derivation states the small-signal values it uses. The report gives no table of transistor sizes or operating points. Part 2 (layout, DRC/LVS, post-layout simulation) will follow in a separate repository.

## Key results (schematic simulation: nominal devices, ±1.25 V, C_d = 2 pF, C_L = 1 pF)

| | Simulation | Hand |
|---|---|---|
| Conversion gain | 4.95 mV/fC | 4.950 mV/fC |
| Output swing for 54.42 fC | 269.4 mV | |
| Recovery after full scale (to 0.6 mV) | 127 µs | 126.5 µs |
| Feedback resistance R_f | 41.95 MΩ (DC sweep) | 42.57 MΩ (1/g_ds) |
| Low-frequency loop gain | 79.5 dB (read from the plot) | 77.9 dB |
| Phase margin, C_d = 2 / 10 pF | 76.3° / 85.6° | - / 86.6° |
| Unity-gain frequency, C_d = 2 / 10 pF | 20.41 / 5.03 MHz | - / 5.01 MHz |
| Input-referred white noise | 8.708 nV/√Hz | 7.29 nV/√Hz |
| ENC, CR-(RC)^3, T_S = 1.1 µs | | 172 e⁻ (from the simulated noise) |
| σ/µ of the phase margin / of R_f (200 Monte Carlo runs) | 0.30 % / 4.39 % | |
| R_f(-40 °C) / R_f(60 °C) | 1.99 | |
| Power, (VDD - VSS) × I_VDD | 97.8 µW (operating point) | |

The hand phase margin at 2 pF is blank because the hand model takes its second pole from that simulation. The report lists the differences between hand and simulation that remain open, the largest being the loop gain between 2 kHz and 50 kHz.

## Contents

| Folder | Content |
|---|---|
| `report/` | LaTeX source of the report and its figures |
| `Plots_CSA/` | Simulation setups and plots, one subfolder per simulation, with a README that lists each file |
| `data/` | Simulation results used in the report (CSV): noise, loop gain, transient, Monte Carlo, temperature |

## Build

```
cd report
latexmk
```

Needs a LaTeX distribution with biber (for example TeX Live). The PDF appears in `report/build/`.
