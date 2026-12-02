"""Small-signal analysis of the input stage: NMOS pair M1/M2 with PMOS mirror load M3/M4.

Nodes: 2 = common source of M1, M2; 3 = drain of M1 and M3 (diode); 4 = drain of M2 and M4.
M7 (tail) appears as the conductance g_ds7 from node 2 to ground. VDD and VSS are AC ground.

The script solves Kirchhoff's current law at nodes 2, 3 and 4, then prints:
  * the exact node gains for a differential input and a common-mode input,
  * their leading-order forms in g_ds/g_m (equations 3.3 to 3.7 of the report),
  * numerical values for the operating points of op-amp A and op-amp B (Appendix C).

Run: python input_stage_small_signal.py   (needs sympy)
"""
import sympy as sp

gm1, gm2, gm3, gm4 = sp.symbols("g_m1 g_m2 g_m3 g_m4", positive=True)
gds1, gds2, gds3, gds4, gds7 = sp.symbols("g_ds1 g_ds2 g_ds3 g_ds4 g_ds7", positive=True)
gmb = sp.symbols("g_mb1", nonnegative=True)
v2, v3, v4, va, vb = sp.symbols("v2 v3 v4 va vb")  # va: gate of M1, vb: gate of M2

# Drain currents of M1 and M2 (into the drain), bulk at AC ground
i1 = gm1 * (va - v2) + gds1 * (v3 - v2) - gmb * v2
i2 = gm2 * (vb - v2) + gds2 * (v4 - v2) - gmb * v2

kcl = [
    sp.Eq(i1 + i2, gds7 * v2),                  # node 2: both currents flow into M7
    sp.Eq(-(gm3 + gds3) * v3, i1),              # node 3: diode-connected M3 supplies i1
    sp.Eq(-gm4 * v3 - gds4 * v4, i2),           # node 4: M4 supplies i2 (no load at node 4)
]
sol = sp.solve(kcl, [v2, v3, v4], dict=True)[0]

vid, vic = sp.symbols("v_id v_ic")
matched = {gm2: gm1, gm4: gm3}
differential = {va: vid / 2, vb: -vid / 2}
common_mode = {va: vic, vb: vic}

eps = sp.symbols("epsilon", positive=True)
small = {gds1: eps * gds1, gds2: eps * gds2, gds3: eps * gds3, gds4: eps * gds4, gds7: eps * gds7}

print("Differential input, gain per node (exact, matched gm):")
gains_d = {}
for node in (v2, v3, v4):
    g = sp.simplify((sol[node].subs(differential) / vid).subs(matched))
    gains_d[str(node)] = g
    print(f"  {node}/v_id =", sp.factor(g))

print("\nLeading order in g_ds/g_m:")
print("  v4/v_id ~", sp.simplify(sp.limit(gains_d["v4"].subs(small) * eps, eps, 0)), "/ epsilon")
print("  v3/v_id ~", sp.simplify(sp.limit(gains_d["v3"].subs(small), eps, 0)))
print("  v2/v_id ~", sp.simplify(sp.limit(gains_d["v2"].subs(small), eps, 0)))

sym_halves = {gds1: gds2, gds3: gds4}
acm = sp.simplify((sol[v4].subs(common_mode) / vic).subs(matched).subs(sym_halves))
print("\nCommon-mode input, matched halves:")
print("  v4/v_ic exact  =", sp.factor(acm))
print("  v4/v_ic leading =", sp.simplify(sp.limit(acm.subs(small) / eps, eps, 0)), "* epsilon")

# Operating points from the schematic DC analysis (Appendix C), body effect of M1 set to zero
cases = {
    "A": {gm1: 1.149e-3, gds1: 1.88e-6, gds2: 1.873e-6, gm3: 2.083e-3, gds3: 13.35e-6,
          gds4: 13.43e-6, gds7: 17.26e-6, gmb: 0},
    "B": {gm1: 1.148e-3, gds1: 1 / 414e3, gds2: 1 / 413e3, gm3: 670.9e-6, gds3: 1 / 312e3,
          gds4: 1 / 313e3, gds7: 1 / 58e3, gmb: 0},
}
for name, vals in cases.items():
    print(f"\nOp-amp {name}:")
    for node in ("v2", "v3", "v4"):
        print(f"  {node}/v_id = {float(gains_d[node].subs(vals)):.4g} V/V")
    acm_full = (sol[v4].subs(common_mode) / vic).subs(matched).subs(vals)
    print(f"  v4/v_ic = {float(acm_full):.4g} V/V")
