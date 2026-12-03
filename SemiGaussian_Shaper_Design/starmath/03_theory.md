# Chapter 3: Theory, StarMath code

Equation numbers match the PDF. Paste each code block into LibreOffice Writer through Insert > Object > Formula.

### (3.1) OTA output current
```
I_{out} = G_m left( V_{inp} - V_{inn} right)
```

### (3.2) CR high-pass
```
{V_x} over {v_{csa}} = {s %tau_d} over {1 + s %tau_d} ~~~~ %tau_d = {C_8} over {G_m}
```

### (3.3) Node equations of the IFLF low-pass
```
stack{ s C_1 V_a = G_m left( V_x - V_{out} right) # s C_2 V_b = G_m left( V_a - V_{out} right) # s C_3 V_{out} = G_m left( V_b - V_{out} right) }
```

### (3.4) Low-pass transfer function
```
H_{LP}(s) = {V_{out}} over {V_x} = 1 over {1 + s %tau_a + s^2 %tau_a %tau_b + s^3 %tau_a %tau_b %tau_c}
```

### (3.5) Time constants
```
%tau_a = {C_1} over {G_m} ~~~~ %tau_b = {C_2} over {G_m} ~~~~ %tau_c = {C_3} over {G_m}
```

### (3.6) Shaper transfer function
```
H(s) = {V_{out}} over {v_{csa}} = {s %tau_d} over {1 + s %tau_d} cdot 1 over {1 + s %tau_a + s^2 %tau_a %tau_b + s^3 %tau_a %tau_b %tau_c}
```

### (3.7) Step gain
```
G_{"step"} = A over abs{V_{"step"}}
```

### (3.8) OTA transconductance
```
G_m = {bar g}_{m1} %alpha_p {1 + %alpha_n} over 2
```

### (3.9) Mirror gains
```
%alpha_p = {g_{m7}} over {g_{m5} + g_{ds5} + g_{ds1}} ~~~~ %alpha_n = {g_{m3}} over {g_{m2} + g_{ds2} + g_{ds6}}
```

### (3.10) Output resistance and DC gain
```
R_{out} = 1 over {g_{ds7} + g_{ds3}} ~~~~ A_0 = G_m R_{out}
```

### (3.11) Thermal noise of one transistor
```
overline{i_d^2} = 4 k T %gamma g_m %DELTA f
```

### (3.12) Flicker noise of one transistor
```
S_{vg}(f) = {K_F} over {C_{ox} W L} cdot 1 over f
```

### (3.13) Input-referred thermal noise of the OTA
```
overline{e_w^2} = {8 k T %gamma} over {g_{m1}} left( 1 + {2 g_{mp}} over {g_{m1}} + {g_{mn}} over {g_{m1}} right)
```

### (3.14) Input-referred flicker noise of the OTA
```
overline{e_f^2}(f) = 2 S_{vg,1} + 4 left( {g_{mp}} over {g_{m1}} right)^2 S_{vg,p} + 2 left( {g_{mn}} over {g_{m1}} right)^2 S_{vg,n}
```

### (3.15) Noise transfers from each OTA to the output
```
N_1 = {H_{LP}} over {1 + s %tau_d} ~~~ N_2 = H_{LP} ~~~ N_3 = s %tau_a H_{LP} ~~~ N_4 = s^2 %tau_a %tau_b H_{LP}
```

### (3.16) Output noise
```
overline{v_n^2} = sum from {k=1} to 4 int from {f_1} to {f_2} abs{ N_k (j 2 %pi f) }^2 overline{e_k^2}(f) d f
```

### (3.17) White bandwidth and flicker weight
```
B_k = int from {f_1} to {f_2} abs{N_k}^2 d f ~~~~ F_k = int from {f_1} to {f_2} {abs{N_k}^2} over f d f
```

### (3.18) Equivalent noise charge, bench scale
```
"ENC" = v_{n,"rms"} {N_{FS}} over {A_{FS}}
```

### (3.19) Linearity
```
%varepsilon = {G_{"step"}("100 %")} over {G_{"step"}("10 %")} - 1
```

### (3.20) Linear input range of the pair
```
V^"*" = {2 I_D} over {g_m} = {I_b} over {g_{m1}}
```

### (3.21) OTA compression
```
c(v_d) = {I_{out}(v_d)} over {G_m v_d} - 1
```

### (3.22) Output baseline
```
V_{base} = V_{os,1} + V_{os,2} ~~~~ %sigma_{base} = sqrt{ %sigma_{os,1}^2 + %sigma_{os,2}^2 }
```

### (3.23) Power
```
P = left( V_{DD} - V_{SS} right) left( sum from {k=1} to 4 2 I_{b,k} + I_{"bias"} right)
```
