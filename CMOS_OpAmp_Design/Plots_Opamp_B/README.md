# Plots: op-amp B

Op-amp B: the same input stage, PMOS common-source second stage, Miller capacitor Cc with nulling resistor Rz (final: Cc = 2.745 pF, Rz = 157.3 Ω).

Every plot here comes from a Cadence Spectre schematic (pre-layout) simulation at nominal conditions: VDD = 2.5 V, bias current IB = 100 µA, load capacitance CL = 2 pF, input common-mode voltage 1.25 V. File names give the compensation capacitor (cc...) and the 100 Ω load (rl100) where a simulation varied them.

Node names: node 2 is the common source of the input pair, node 3 the diode side of the mirror load, node 4 the first-stage output.

The report `CMOS_OpAmp_Design.pdf` shows a selection of these plots. Post-layout plots are not here: the layouts were redone, and Part 2 (`Analog Layout Design/CMOS_OpAmp_Layout`) holds the new post-layout results.

## `00_circuit/`: Circuit

| File | Shows |
|---|---|
| `B_00_opamp_schematic_dc_op.png` | Transistor-level schematic of op-amp B with DC operating-point annotations |

## `01_open_loop_dc/`: Open-loop DC sweep

| File | Shows |
|---|---|
| `B_01_testbench.png` | Open-loop DC testbench: Vin.n swept from 0 V to 2.5 V, Vin.p = 1.25 V |
| `B_01_vout_vs_vin.png` | Vout against the swept input |
| `B_01_vout_slope.png` | Slope of Vout (open-loop DC gain) |
| `B_01_v2.png` | Node 2 (pair source) voltage |
| `B_01_v3.png` | Node 3 (mirror diode) voltage |
| `B_01_v3_slope.png` | Slope of node 3 |
| `B_01_v4.png` | Node 4 (first-stage output) voltage |
| `B_01_v4_slope.png` | Slope of node 4 (first-stage gain) |
| `B_01_testbench_rl100.png` | Open-loop DC testbench with RL = 100 Ω |
| `B_01_iload_rl100.png` | Load current with RL = 100 Ω |
| `B_01_vout_rl100.png` | Vout with RL = 100 Ω |

## `02_open_loop_ac/`: Open-loop AC response and compensation sweep

| File | Shows |
|---|---|
| `B_02_testbench.png` | Open-loop AC testbench (differential AC input, CL = 2 pF) |
| `B_02_vout_gain_dB.png` | Open-loop gain at Vout in dB |
| `B_02_vout_gain_VV.png` | Open-loop gain at Vout in V/V |
| `B_02_v2_gain_dB.png` | Gain to node 2 in dB |
| `B_02_v2_gain_VV.png` | Gain to node 2 in V/V |
| `B_02_v3_gain_dB.png` | Gain to node 3 in dB |
| `B_02_v3_gain_VV.png` | Gain to node 3 in V/V |
| `B_02_v4_vout_gain_dB.png` | Gain to node 4 and Vout in dB |
| `B_02_v4_gain_dB.png` | Gain to node 4 in dB |
| `B_02_v4_gain_VV.png` | Gain to node 4 in V/V |
| `B_02_vout_phase.png` | Phase at Vout, no compensation |
| `B_02_bode_cc0p1pF.png` | Gain and phase, Cc = 0.1 pF |
| `B_02_bode_cc2pF.png` | Gain and phase, Cc = 2 pF |
| `B_02_bode_cc2p745pF.png` | Gain and phase, Cc = 2.745 pF with Rz = 157.3 Ω (final) |
| `B_02_bode_cc20pF.png` | Gain and phase, Cc = 20 pF |
| `B_02_vout_gain_dB_rl100.png` | Open-loop gain in dB, RL = 100 Ω |
| `B_02_vout_gain_VV_rl100.png` | Open-loop gain in V/V, RL = 100 Ω |

## `03_follower_dc/`: Unity-gain follower, DC sweep

| File | Shows |
|---|---|
| `B_03_testbench.png` | Unity-gain follower DC testbench, Vdc swept |
| `B_03_vout_and_vdc.png` | Vdc and Vout |
| `B_03_v2_and_vdc.png` | Vdc and node 2 |
| `B_03_vdc_minus_v2.png` | Vdc - V2 |
| `B_03_vdc_minus_vout.png` | Vdc - Vout (follower error) |
| `B_03_vdc_minus_vout_and_v3.png` | Vdc - Vout together with node 3 |
| `B_03_testbench_rl100.png` | Follower DC testbench with RL = 100 Ω |
| `B_03_vout_and_vdc_rl100.png` | Vdc and Vout, RL = 100 Ω |
| `B_03_v2_and_vdc_rl100.png` | Vdc and node 2, RL = 100 Ω |
| `B_03_vdc_minus_v2_rl100.png` | Vdc - V2, RL = 100 Ω |
| `B_03_vdc_minus_vout_rl100.png` | Vdc - Vout, RL = 100 Ω |
| `B_03_vdc_minus_vout_and_v3_rl100.png` | Vdc - Vout together with node 3, RL = 100 Ω |

## `04_common_mode/`: Common-mode gain

| File | Shows |
|---|---|
| `B_04_testbench.png` | Common-mode AC testbench |
| `B_04_cm_gain_dB.png` | Common-mode gain at Vout in dB |
| `B_04_testbench_rl100.png` | Common-mode testbench with RL = 100 Ω |
| `B_04_cm_gain_dB_rl100.png` | Common-mode gain in dB, RL = 100 Ω |

## `05_open_loop_transient/`: Open-loop transient, small sine input

| File | Shows |
|---|---|
| `B_05_testbench.png` | Open-loop transient testbench (small differential sine) |
| `B_05_vout.png` | Vout |
| `B_05_v2.png` | Node 2 |
| `B_05_v3.png` | Node 3 |
| `B_05_v4.png` | Node 4 |

## `06_follower_transient_ac/`: Unity-gain follower: sine input, bandwidth, step response

| File | Shows |
|---|---|
| `B_06_testbench.png` | Unity-gain follower testbench |
| `B_06_sine_vinn_vout.png` | Sine input: Vout and the inverting input |
| `B_06_sine_vinp_minus_vinn.png` | Sine input: Vin.p - Vin.n |
| `B_06_sine_v4.png` | Sine input: node 4 |
| `B_06_closed_loop_gain_dB.png` | Closed-loop AC gain (bandwidth) |
| `B_06_step_no_comp.png` | Step response, no compensation network |
| `B_06_step_cc0p1pF.png` | Step response, Cc = 0.1 pF |
| `B_06_step_cc2p745pF.png` | Step response, Cc = 2.745 pF with Rz (final) |
| `B_06_step_cc20pF.png` | Step response, Cc = 20 pF |
