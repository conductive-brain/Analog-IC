# Plots: reference shaper

The reference shaper: four identical symmetrical OTAs (cell `OTA`, I_b 14.37 µA each) and the bias block `I_bias_4input` at I_bias = 17.5 µA. OTA1 is I10, OTA2 I0, OTA3 I1 and OTA4 I2.

Every plot here comes from a Cadence Spectre schematic (pre-layout) simulation. Conditions: VDD = -VSS = 1.25 V × VDDA; Typical is nominal devices, VDDA 1, 27 °C. The input is a voltage step on the input capacitor Cdif at 10 µs with a 330 ns ramp; the full-scale step is -270.8 mV (54.45 fC at 4.97 mV/fC).

The report `SemiGaussian_Shaper_Design.pdf` shows a selection of these plots.

## `00_circuit/`: Circuit

| File | Shows |
|---|---|
| `R_00_shaper_schematic.png` | Shaper cell: four OTAs and the bias block. The parameter labels of a spare NMOS at the lower right are masked |

## `01_transient/`: Full-scale step response

| File | Shows |
|---|---|
| `R_01_vout_typical.png` | Vout for the full-scale step, Typical |
| `R_01_vout_corners.png` | Vout for the full-scale step in the nine corners (Typical and SS, FF × VDDA 0.95, 1.05 × -40 °C, 125 °C) |

## `02_step_sweep/`: Step sweep

| File | Shows |
|---|---|
| `R_02_vout_step_sweep.png` | Vout for the -2.708 mV, -27.08 mV and -270.8 mV steps (1 %, 10 % and 100 % of full scale), Typical |

## `03_noise/`: Output noise

| File | Shows |
|---|---|
| `R_03_noise_density_typical.png` | Output noise density, 10 Hz to 10 GHz, Typical |
| `R_03_noise_density_corners.png` | Output noise density in the nine corners |
