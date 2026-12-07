# Plots: folded-cascode CSA

Screenshots of the simulation setups and results of the CSA, version 2 (M12 at 1 µA), and of the first transient of version 1.

Every plot here comes from a Cadence Spectre schematic (pre-layout) simulation. Conditions: VDD = 1.25 V, VSS = -1.25 V, nominal device models, I_bias = 5 µA, V_b1 = 270 mV, C_f = 200 fF, C_d = 2 pF, C_L = 1 pF and a -10 pA DC leakage at the input. The single-point runs did not record their temperature; the Monte Carlo runs used 25 °C.

The screenshots use the device names of the simulations: M11 is the reset transistor and M12 the diode that biases M9. The CSA sits in the testbench as instance `I0`.

The report `Charge_Sensitive_Amplifier_25_mac.pdf` shows a selection of these plots. Its Appendix A (Testbenches) describes each setup, and Chapter 2 (Version 1) uses `07_early/tran_10fC_cursors.png`.

## `00_setup/`: Testbench and analysis setup

| File | Shows |
|---|---|
| `testbench_symbol_CL_1pF.png` | Testbench: the CSA symbol with the 1 pF load capacitor at the output |
| `input_setup_pulse_leakage_Cd_2pF.png` | Input network: signal current source, -10 pA leakage source and C_d = 2 pF in parallel |
| `ipulse_full_scale_165nA_330ns.png` | Settings of the full-scale current pulse: 0 to -165 nA, 100 ns delay, 1 ns edges, 330 ns width |
| `leakage_source_10pA.png` | Settings of the DC leakage source, -10 pA |
| `noise_setup_V0_at_M1_gate.png` | Noise testbench: voltage source V0 in series with the gate of M1 as the input-referral source |
| `noise_V0_settings.png` | Settings of V0: DC 0 V, AC magnitude 1 V |
| `noise_analysis_form_0p1Hz_1GHz.png` | Noise analysis form: 0.1 Hz to 1 GHz, logarithmic, 50 points per decade |
| `stb_probe_at_M1_gate.png` | CSA schematic with the STB probe between the input node and the gate of M1 |
| `stb_probe_at_M1_gate_close_up.png` | Close-up of the probe. The feedback capacitor shows a stale label of 80.02 fF; C_f is 200 fF in every run |
| `schematic_drawing_later_names.png` | A later drawing of the schematic. It swaps the names of M11 and M12, leaves out the reset and draws other bulk connections. Figure 3.1 of the report shows the circuit as simulated |

## `01_transient/`: Full-scale transient

| File | Shows |
|---|---|
| `tran_full_scale_54fC.png` | Input current and output for the full-scale charge, 54.42 fC, with the leakage present. Swing 269.4 mV, recovery to within 0.6 mV in 126.8 µs |

## `02_ac/`: Transimpedance

| File | Shows |
|---|---|
| `ac_transimpedance.png` | Magnitude and phase of the transimpedance from the input current to the output: 152.42 dBΩ plateau, -3 dB at 18.528 kHz |

## `03_stb/`: Loop gain

| File | Shows |
|---|---|
| `stb_loop_gain_Cd_2pF.png` | Loop gain, magnitude and phase, at C_d = 2 pF: unity-gain frequency 20.41 MHz, phase margin 76.3° (phaseMargin() + 180°) |

## `04_noise/`: Noise

Run A replaces M11 with an ideal 50 MΩ resistor; run B uses M11. Both run from 0.1 Hz to 1 GHz.

| File | Shows |
|---|---|
| `output_noise_resistor_50MOhm.png` | Output noise density, run A |
| `input_noise_resistor_50MOhm.png` | Input-referred noise density, run A |
| `output_noise_mos_reset.png` | Output noise density, run B, markers at 100 kHz and 4.786 MHz |
| `input_noise_mos_reset.png` | Input-referred noise density, run B, markers at 100 kHz and 4.786 MHz |
| `noise_summary_resistor_50MOhm.png` | Integrated noise summary by device, run A |
| `noise_summary_mos_reset.png` | Integrated noise summary by device, run B: 359.5 µV total, M1 36.3 %, M6 23.1 %, M11 13.2 %, M8 10.2 % |

The "total input referred noise" line of the two summaries is not a valid number; Section 5.4.2 of the report explains why.

## `05_monte_carlo/`: Monte Carlo

200 points, process and mismatch variation, 25 °C, C_d = 2 pF.

| File | Shows |
|---|---|
| `mc_phase_margin_200.png` | Histogram of the phase margin: mean 76.26°, σ 0.231° |
| `mc_rf_200.png` | Histogram of R_f from the DC sweep: mean 41.97 MΩ, σ 1.84 MΩ |

## `06_temperature/`: Temperature

| File | Shows |
|---|---|
| `rf_vs_temperature_table.png` | Result table of R_f from -40 °C to 60 °C in 20 °C steps, nominal models and supply |

## `07_early/`: Early state of the circuit

These runs used version 1 of the circuit: R_f about 1.23 MΩ, the bulk of M10 on VDD, M9 on the shared pbias without M12, and a detector that collected electrons, so the output rose. Chapter 3 of the report describes the changes that led to version 2.

| File | Shows |
|---|---|
| `input_setup_ipulse_Cd_2pF.png` | Early input network: pulse current source and C_d = 2 pF, no leakage source |
| `tran_10fC_cursors.png` | Response to 335 nA for 30 ns (10.05 fC) with cursors: the output rises by 22.32 mV |
| `tran_10fC_two_events.png` | The same charge twice, 10 µs apart, over 20 µs |
| `ac_transimpedance_phase_unwrapped.png` | First AC run: output magnitude in dB and unwrapped phase, plateau about 118 dB (read from the plot). The window title reads "Loop Gain"; the traces are the AC output voltage |
| `ac_transimpedance_phasedeg_wrapped.png` | The same run with the phase wrapped to ±180° |
| `stb_analysis_form_1Hz_100MHz.png` | STB analysis form of the early runs: 1 Hz to 100 MHz, 50 points per decade |
| `stb_wrong_probe_X_to_M10.png` | Loop gain with the probe between node X and the gate of M10. This cut leaves the C_f path closed, so the curve is not a valid loop gain |
| `noise_summary_with_Cd_2pF.png` | Integrated output noise summary with C_d = 2 pF: 240.7 µV, M1 40.2 %, M6 20.4 % |
| `noise_summary_without_Cd.png` | The same without C_d: 136.9 µV, reset 49.9 % |
