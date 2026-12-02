# Plots: op-amp A

Op-amp A: NMOS input pair with PMOS mirror load, NMOS source-follower output, compensation capacitor Cc from the first-stage output (node 4) to ground.

Every plot here comes from a Cadence Spectre schematic (pre-layout) simulation at nominal conditions: VDD = 2.5 V, bias current IB = 100 µA, load capacitance CL = 2 pF, input common-mode voltage 1.25 V. File names give the compensation capacitor (cc...) and the 100 Ω load (rl100) where a simulation varied them.

Node names: node 2 is the common source of the input pair, node 3 the diode side of the mirror load, node 4 the first-stage output.

The report `CMOS_OpAmp_Design.pdf` shows a selection of these plots. Post-layout plots are not here: the layouts were redone, and Part 2 (`Analog Layout Design/CMOS_OpAmp_Layout`) holds the new post-layout results.

## `00_circuit/`: Circuit

| File | Shows |
|---|---|
| `A_00_opamp_schematic.png` | Transistor-level schematic of op-amp A (final sizes) |

## `01_open_loop_dc/`: Open-loop DC sweep

| File | Shows |
|---|---|
| `A_01_testbench.png` | Open-loop DC testbench: Vin.n swept from 0 V to 2.5 V, Vin.p = 1.25 V |
| `A_01_vout_vs_vin.png` | Vout against the swept input |
| `A_01_vout_slope.png` | Slope of Vout (open-loop DC gain) |
| `A_01_v2.png` | Node 2 (pair source) voltage |
| `A_01_v3.png` | Node 3 (mirror diode) voltage |
| `A_01_v3_slope.png` | Slope of node 3 |
| `A_01_v4.png` | Node 4 (first-stage output) voltage |
| `A_01_v4_slope.png` | Slope of node 4 (first-stage gain) |
| `A_01_testbench_rl100.png` | Open-loop DC testbench with RL = 100 Ω |
| `A_01_iload_rl100.png` | Load current with RL = 100 Ω |
| `A_01_vout_rl100.png` | Vout with RL = 100 Ω |

## `02_open_loop_ac/`: Open-loop AC response and compensation sweep

| File | Shows |
|---|---|
| `A_02_testbench.png` | Open-loop AC testbench (differential AC input, CL = 2 pF) |
| `A_02_vout_gain_dB.png` | Open-loop gain at Vout in dB |
| `A_02_vout_gain_VV.png` | Open-loop gain at Vout in V/V |
| `A_02_v2_gain_dB.png` | Gain to node 2 in dB |
| `A_02_v2_gain_VV.png` | Gain to node 2 in V/V |
| `A_02_v3_gain_dB.png` | Gain to node 3 in dB |
| `A_02_v3_gain_VV.png` | Gain to node 3 in V/V |
| `A_02_v4_vout_gain_dB.png` | Gain to node 4 and Vout in dB |
| `A_02_v4_vout_gain_VV.png` | Gain to node 4 and Vout in V/V |
| `A_02_vout_phase.png` | Phase at Vout |
| `A_02_bode_cc0.png` | Gain and phase, no compensation capacitor |
| `A_02_bode_cc0p1pF.png` | Gain and phase, Cc = 0.1 pF |
| `A_02_bode_cc2pF.png` | Gain and phase, Cc = 2 pF |
| `A_02_bode_cc20pF.png` | Gain and phase, Cc = 20 pF |
| `A_02_bode_cc65pF.png` | Gain and phase, Cc = 65 pF |
| `A_02_testbench_rl100.png` | Open-loop AC testbench with RL = 100 Ω |
| `A_02_vout_gain_dB_rl100.png` | Open-loop gain in dB, RL = 100 Ω |
| `A_02_vout_gain_VV_rl100.png` | Open-loop gain in V/V, RL = 100 Ω |
| `A_02_bode_cc0_rl100.png` | Gain and phase, no Cc, RL = 100 Ω |
| `A_02_bode_cc0p1pF_rl100.png` | Gain and phase, Cc = 0.1 pF, RL = 100 Ω |
| `A_02_bode_cc2pF_rl100.png` | Gain and phase, Cc = 2 pF, RL = 100 Ω |
| `A_02_bode_cc20pF_rl100.png` | Gain and phase, Cc = 20 pF, RL = 100 Ω |

## `03_follower_dc/`: Unity-gain follower, DC sweep

| File | Shows |
|---|---|
| `A_03_testbench.png` | Unity-gain follower DC testbench, Vdc swept |
| `A_03_vout_and_vdc.png` | Vdc and Vout |
| `A_03_v2_and_vdc.png` | Vdc and node 2 |
| `A_03_vdc_minus_v2.png` | Vdc - V2 |
| `A_03_vdc_minus_vout.png` | Vdc - Vout (follower error) |
| `A_03_vdc_minus_vout_and_v2.png` | Vdc - Vout together with node 2 |

## `04_common_mode/`: Common-mode gain

| File | Shows |
|---|---|
| `A_04_testbench.png` | Common-mode AC testbench |
| `A_04_dc_equivalent.png` | DC equivalent of the common-mode testbench |
| `A_04_cm_gain_dB.png` | Common-mode gain at Vout in dB |

## `05_open_loop_transient/`: Open-loop transient, small sine input

| File | Shows |
|---|---|
| `A_05_testbench.png` | Open-loop transient testbench (small differential sine) |
| `A_05_vout.png` | Vout |
| `A_05_v2.png` | Node 2 |
| `A_05_v3.png` | Node 3 |
| `A_05_v4.png` | Node 4 |

## `06_follower_transient_ac/`: Unity-gain follower: sine input, bandwidth, step response

| File | Shows |
|---|---|
| `A_06_testbench.png` | Unity-gain follower testbench |
| `A_06_sine_vinn_vout.png` | Sine input: Vout and the inverting input |
| `A_06_sine_vinp_minus_vinn.png` | Sine input: Vin.p - Vin.n |
| `A_06_closed_loop_gain_dB.png` | Closed-loop AC gain (bandwidth) |
| `A_06_step_cc0.png` | Step response, no compensation capacitor |
| `A_06_step_cc0p1pF.png` | Step response, Cc = 0.1 pF |
| `A_06_step_cc2pF.png` | Step response, Cc = 2 pF |
| `A_06_step_cc20pF.png` | Step response, Cc = 20 pF |
