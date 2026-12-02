# Chapter 6: Op-Amp B, Output Stage and Miller Compensation, StarMath code

Equation numbers match the PDF. Paste each code block into LibreOffice Writer through Insert > Object > Formula.

### (6.1) Common-source gain and output resistance
```
A_2 = {v_{out}} over {v_4} = - {g_{m5}} over {g_{ds5} + g_{ds8} + G_L} ~~,~~ R_{out} = 1 over {g_{ds5} + g_{ds8}}
```

### (6.2) Zero systematic offset of op-amp B
```
{(W/L)_5} over {(W/L)_4} = {I_5} over {I_4} = {2 I_8} over {I_7}
```

### (6.3) Open-loop gain of op-amp B
```
A_0 = A_1 abs{A_2}
```

### (6.4) Miller dominant pole
```
p_1 approx - 1 over {g_{m5} R_I R_{II} C_c}
```

### (6.5) Output pole after pole splitting
```
p_2 approx - {g_{m5} C_c} over {C_I C_{II} + C_c C_I + C_c C_{II}} approx - {g_{m5}} over {C_{II}}
```

### (6.6) Right-half-plane zero
```
z_1 = {g_{m5}} over {C_c}
```

### (6.7) Unity-gain bandwidth (rad/s)
```
GB = A_0 abs{p_1} = {g_{m1}} over {C_c}
```

### (6.8) Zero with nulling resistor
```
z_1 = 1 over {C_c (1 / g_{m5} - R_z)}
```

### (6.9) Pole added by the nulling resistor
```
p_4 = - 1 over {R_z C_I}
```

### (6.10) Nulling resistor that cancels p2
```
R_z = {C_c + C_{II}} over {C_c} cdot 1 over {g_{m5}}
```

### (6.11) Rule for 60 degree phase margin
```
abs{p_2} >= 2.2 GB ~~ drarrow ~~ C_c > 0.22 C_{II}
```

### (6.12) Slew rate of op-amp B
```
SR = {I_7} over {C_c}
```

### (6.13) Negative slew-rate limit of op-amp B
```
SR^{"-"} <= {I_8} over {C_L + C_c}
```

### (6.14) Output range of op-amp B
```
V_{"out,min"} = V_{"DS8,sat"} ~~,~~ V_{"out,max"} = V_{DD} - V_{"SD5,sat"}
```
