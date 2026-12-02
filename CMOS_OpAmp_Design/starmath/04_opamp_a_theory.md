# Chapter 4: Op-Amp A, Output Stage and Compensation, StarMath code

Equation numbers match the PDF. Paste each code block into LibreOffice Writer through Insert > Object > Formula.

### (4.1) Source-follower gain
```
A_{SF} = {v_{out}} over {v_4} = {g_{m5}} over {g_{m5} + g_{mb5} + g_{ds5} + g_{ds8} + G_L}
```

### (4.2) Source-follower output resistance
```
R_{out} = 1 over {g_{m5} + g_{mb5} + g_{ds5} + g_{ds8}}
```

### (4.3) Follower output pole
```
f_{SF} approx {g_{m5} + g_{mb5}} over {2 %pi C_L}
```

### (4.4) Headroom of op-amp A in the follower
```
V_{SG3} + V_{GS5} = V_{DD} - V_{out}
```

### (4.5) Open-loop gain of op-amp A
```
A_0 = A_1 A_{SF}
```

### (4.6) Dominant pole with a capacitor to ground
```
f_{p1} = 1 over {2 %pi R_4 (C_4 + C_c)} ~~,~~ R_4 = 1 over {g_{ds2} + g_{ds4}}
```

### (4.7) Unity-gain frequency of op-amp A
```
f_{UGB} approx A_0 f_{p1} = {g_{m1} A_{SF}} over {2 %pi (C_4 + C_c)}
```

### (4.8) Slew-rate limits of op-amp A
```
SR_4 = {I_7} over {C_4 + C_c} ~~,~~ SR^{"-"} <= {I_8} over {C_L}
```

### (4.9) Output range of op-amp A
```
V_{"out,max"} = V_{DD} - V_{"SD4,sat"} - V_{GS5} ~~,~~ V_{"out,min"} = V_{"DS8,sat"}
```
