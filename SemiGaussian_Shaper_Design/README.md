# Low-Noise Redesign of an OTA-C Semi-Gaussian Pulse Shaper: Design

**Report:** [SemiGaussian_Shaper_Design.pdf](SemiGaussian_Shaper_Design.pdf) (Part 1 of 2)

A fourth-order CR-(RC)^3 semi-Gaussian pulse shaper for the readout channel of a silicon radiation detector, built from symmetrical OTAs and capacitors (OTA-C) with the 2.5 V devices of a TSMC 65 nm process on a ±1.25 V supply. The report redesigns an earlier shaper for lower noise under four fixed rules:

- same capacitors and transfer function,
- same filter structure (CR high-pass followed by an inverse-follow-the-leader third-order low-pass),
- same OTA topology,
- only bias currents and transistor sizes change, and every OTA keeps its transconductance.

The low-noise shaper uses two OTA cells: `OTA_A` at 14 µA with large input devices for the two OTAs at the filter input, and `OTA_B` at 7 µA for the two integrators that set the white noise. A new bias block keeps every tail transistor saturated.

This part covers the hand analysis and the schematic simulations in Cadence Spectre. Every key result appears as a hand value (from formulas traced to the literature or derived in the report) next to the simulated value. The report explains each sizing choice through g_m/I_D values and size ratios and gives the small-signal values inside the calculations that use them; it has no table of device sizes or operating points. Part 2 (layouts, DRC/LVS, post-layout simulation) will follow in a separate repository.

## Key results (schematic simulation, Typical: nominal devices, ±1.25 V, 27 °C)

| | Reference shaper | Low-noise shaper |
|---|---|---|
| Output noise, 10 Hz to 10 GHz | 78.45 µV | 48.83 µV |
| Output noise, worst corner (SS, VDDA 1.05, 125 °C) | 93.76 µV | 58.34 µV |
| ENC of the shaper alone, Typical / worst corner | 212.9 / 253.5 e⁻ | 128.6 / 155.6 e⁻ |
| Peak time, 10 % step | 1.841 µs | 1.853 µs |
| FWHM, 10 % step | 2.161 µs | 2.154 µs |
| Full-scale gain against 10 % gain | -1.75 % | -0.50 % |
| Peak-time spread over nine corners, full scale | ×2.06 | ×1.55 |
| Power | 332 µW (hand) | 239.1 µW |
| Output baseline / mismatch spread (σ) | -1.48 mV / not simulated | -0.77 mV / 3.49 mV |

The ENC refers the output noise to the input charge through the full-scale step (54.45 fC at 4.97 mV/fC). It excludes the noise of the charge-sensitive amplifier.

## Contents

| Folder | Content |
|---|---|
| `report/` | LaTeX source of the report and its figures |
| `Plots_Reference_Shaper/`, `Plots_LowNoise_Shaper/` | Schematic simulation plots of each shaper, one subfolder per simulation, with a README that lists each file |
| `scripts/` | Linear model of the shaper (transfer function, step response, noise bandwidths) and the script that draws the report figures (Python, NumPy, SciPy, Matplotlib) |
| `data/` | Simulation results used in the report (CSV): corners, noise summaries, Monte Carlo, the width sweep of the `OTA_A` NMOS mirror (relative widths) |

## Build

```
cd report
latexmk
```

Needs a LaTeX distribution with biber (for example TeX Live). The PDF appears in `report/build/`.

To redraw the figures from the data:

```
python scripts/make_figures.py
```
