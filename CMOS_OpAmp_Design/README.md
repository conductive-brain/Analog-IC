# CMOS Operational Amplifier with Two Output-Stage Options: Design

**Report:** [CMOS_OpAmp_Design.pdf](CMOS_OpAmp_Design.pdf) (Part 1 of 2)

An operational amplifier with an NMOS input pair and a PMOS current-mirror load, designed with the 2.5 V devices of a TSMC 65 nm process, with two output stages:

- **Op-amp A:** NMOS source follower (one gain stage), compensated by a capacitor to ground.
- **Op-amp B:** PMOS common-source second stage, Miller compensation with a nulling resistor.

This part covers the hand analysis and the schematic simulations in Cadence Spectre. Every key result appears as a hand value (from formulas traced to the literature or derived in the report) next to the simulated value. The report explains the rule behind each device and gives the small-signal values inside the calculations that use them; it has no table of device sizes or operating points. Part 2 (layouts, DRC/LVS, post-layout simulation) is in [Analog-Layout-Design/CMOS_OpAmp_Layout](https://github.com/conductive-brain/Analog-Layout-Design/tree/main/CMOS_OpAmp_Layout).

## Key results (schematic simulation, nominal conditions)

| | Op-amp A | Op-amp B |
|---|---|---|
| Open-loop gain | 36.32 dB | 88.32 dB |
| Compensation | 20 pF to ground | 2.745 pF Miller, 157.3 Ω |
| Unity-gain frequency | 7.46 MHz | 58.14 MHz |
| Phase margin | 88.1° | 60.0° |
| Follower bandwidth | 7.705 MHz | 96.46 MHz |
| Follower output resistance | 0.534 Ω | 1.01 Ω |
| CMRR | 86.65 dB | 72.1 dB |
| Supply current (2.5 V) | 1.31 mA | 1.31 mA |

## Contents

| Folder | Content |
|---|---|
| `report/` | LaTeX source of the report and its figures |
| `Plots_Opamp_A/`, `Plots_Opamp_B/` | Every schematic simulation plot of each op-amp, one subfolder per simulation, with a README that lists each file |

## Build

```
cd report
latexmk
```

Needs a LaTeX distribution with biber (for example TeX Live). The PDF appears in `report/build/`.
