# Chapter 3: Shared Theory, StarMath code

Equation numbers match the PDF. Paste each code block into LibreOffice Writer through Insert > Object > Formula.

### (3.1) Bias mirror currents
```
I_7 = {W_7} over {W_6} I_B ~~,~~ I_8 = {W_8} over {W_6} I_B
```

### (3.2) Mirror ratio with channel-length modulation
```
{I_7} over {I_6} = {W_7} over {W_6} cdot {1 + %lambda V_{DS7}} over {1 + %lambda V_{DS6}}
```

### (3.3) First-stage differential gain
```
A_1 = {v_4} over {v_{id}} = {g_{m1}} over {g_{ds2} + g_{ds4}} = g_{m1} (r_{ds2} parallel r_{ds4})
```

### (3.4) Node 3 swing, differential input
```
{v_3} over {v_{id}} approx {g_{m1}} over {2 g_{m3}} cdot {g_{ds4}} over {g_{ds2} + g_{ds4}}
```

### (3.5) Node 2 swing, differential input
```
{v_2} over {v_{id}} approx {g_{ds2}} over {2 (g_{ds2} + g_{ds4})} cdot {g_{m1}} over {g_{m1} + g_{mb1}}
```

### (3.6) First-stage common-mode gain
```
A_{cm1} = {v_4} over {v_{ic}} approx - {g_{ds7}} over {2 g_{m3}} cdot {g_{m1}} over {g_{m1} + g_{mb1}}
```

### (3.7) CMRR
```
"CMRR" = abs{ {A_1} over {A_{cm1}} } approx {2 g_{m3} (g_{m1} + g_{mb1})} over {g_{ds7} (g_{ds2} + g_{ds4})}
```

### (3.8) Mirror pole and zero
```
p_3 = - {g_{m3}} over {C_3} ~~,~~ z_3 = - {2 g_{m3}} over {C_3}
```

### (3.9) Input common-mode range
```
V_{"in,max"} = V_{DD} - V_{SG3} + V_{th1} ~~,~~ V_{"in,min"} = V_{GS1} + V_{"DS7,sat"}
```

### (3.10) Open-loop gain
```
A_0 = A_1 A_{out}
```

### (3.11) Follower gain and closed-loop output resistance
```
{v_{out}} over {v_{in}} = {A_0} over {1 + A_0} ~~,~~ R_{"out,cl"} = {R_{out}} over {1 + A_0}
```

### (3.12) Input-referred offset
```
V_{os} = {%DELTA V_{out}} over {A_0}
```

### (3.13) Phase margin
```
"PM" = "arg" left[ L(j %omega_{0dB}) right] = %varphi (f_{UGB})
```

### (3.14) Phase margin and overshoot
```
"PM" = arccos left( sqrt{4 %zeta^4 + 1} - 2 %zeta^2 right) ~~,~~ "OS" = 100 exp left( - {%zeta %pi} over {sqrt{1 - %zeta^2}} right) "%"
```
