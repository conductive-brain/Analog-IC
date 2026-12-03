# Plots: low-noise shaper

The low-noise shaper: OTA1 (I15) and OTA2 (I23) are `OTA_A` (I_b 14 µA), OTA3 (I17) and OTA4 (I22) are `OTA_B` (I_b 7 µA), and the bias block `bias_4input_v2` (I19) runs from I_bias = 14 µA with every tail transistor saturated.

Every plot here comes from a Cadence Spectre schematic (pre-layout) simulation. Conditions: VDD = -VSS = 1.25 V × VDDA; Typical is nominal devices, VDDA 1, 27 °C. The input is a voltage step on C8 at 10 µs with a 330 ns ramp; the full-scale step is -270.8 mV (54.45 fC at 4.97 mV/fC) and the 10 % step -27.08 mV.

The report `SemiGaussian_Shaper_Design.pdf` shows a selection of these plots. The step responses, corners and noise of this shaper appear in the report as tables and as figures drawn from `data/`.

## `00_circuit/`: Circuit

| File | Shows |
|---|---|
| `L_00_shaper_schematic.png` | Shaper cell: two `OTA_A`, two `OTA_B` and the bias block |
| `L_00_bias_block_schematic.png` | Bias block `bias_4input_v2`: diode M0 on the reference input and the four tail transistors |

## `01_ota_cells/`: OTA cells alone

| File | Shows |
|---|---|
| `L_01_iout_vs_vin.png` | Output current against the differential input, -400 mV to 400 mV, `OTA_A` (first NMOS mirror, 0.9 µm) and `OTA_B`, Typical |

## `02_monte_carlo/`: Monte Carlo

Mismatch only, 200 samples, Typical. Each quantity has one histogram for the 10 % step and one for the full-scale step.

| File | Shows |
|---|---|
| `L_02_mc_base_10_percent.png`, `L_02_mc_base_100_percent.png` | Output baseline before the pulse |
| `L_02_mc_amp_10_percent.png`, `L_02_mc_amp_100_percent.png` | Pulse amplitude |
| `L_02_mc_gain_10_percent.png`, `L_02_mc_gain_100_percent.png` | Gain, amplitude over the step size |
| `L_02_mc_i_ota1_10_percent.png`, `L_02_mc_i_ota1_100_percent.png` | Tail current of OTA1 (`OTA_A`, 14 µA design) |
| `L_02_mc_i_ota3_10_percent.png`, `L_02_mc_i_ota3_100_percent.png` | Tail current of OTA3 (`OTA_B`, 7 µA design) |
| `L_02_mc_i_ota4_10_percent.png`, `L_02_mc_i_ota4_100_percent.png` | Tail current of OTA4 (`OTA_B`, 7 µA design) |
| `L_02_mc_power_10_percent.png`, `L_02_mc_power_100_percent.png` | Power drawn from the two supplies |
