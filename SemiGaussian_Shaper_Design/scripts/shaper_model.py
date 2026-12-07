"""Hand model of the OTA-C semi-Gaussian shaper (CR followed by a third-order IFLF low-pass).

Reproduces the hand values of the report:
  * time constants, filter poles and denominator coefficients (Chapter 3)
  * ideal step response to the bench stimulus: gain, peak time, FWHM
  * the same with per-OTA G_m and one excess pole per OTA (Chapter 8)
  * noise transfer functions N1..N4, their white bandwidths and flicker weights
  * the output noise predicted from the input-referred OTA noise of the stand-alone runs
  * OTA transconductance with mirror losses, from the operating point

Inputs are design values (capacitors, G_m) and simulated values quoted in the report
(operating points, OTA noise densities). Run: python shaper_model.py
"""
import numpy as np
from scipy.linalg import expm

# Capacitors (design values) and bench stimulus. CDIF is the CR capacitor; the integrator
# capacitors follow the IFLF numbering, C3 at the input (OTA2) down to C1 at the output (OTA4).
CDIF, C3, C2, C1 = 54e-12, 53.878e-12, 20.927e-12, 9.532e-12
T_RISE = 330e-9          # step rise time of the bench source (s)
Q_FS_E = 339_850         # electrons in the 54.45 fC full-scale charge

G_DESIGN = 47.18e-6      # design transconductance (S)
G_REF = 46.83e-6         # reference OTA as built, with mirror losses (hand, Eq. 3.8)


def time_constants(G):
    """tau_d, tau_3, tau_2, tau_1 (Eq. 3.2 and 3.5)."""
    return CDIF / G, C3 / G, C2 / G, C1 / G


def lowpass_den(G):
    """Coefficients of 1 + s t3 + s^2 t3 t2 + s^3 t3 t2 t1, highest power first."""
    td, t3, t2, t1 = time_constants(G)
    return np.array([t3 * t2 * t1, t3 * t2, t3, 1.0])


def H(f, G):
    """Band-pass transfer Vout / v_csa (Eq. 3.6)."""
    s = 2j * np.pi * f
    td = CDIF / G
    return (s * td / (1 + s * td)) / np.polyval(lowpass_den(G), s)


def noise_transfers(f, G):
    """Input-referred OTA noise to Vout, OTA1..OTA4 (Eq. 3.15)."""
    s = 2j * np.pi * f
    td, t3, t2, t1 = time_constants(G)
    hlp = 1 / np.polyval(lowpass_den(G), s)
    return {"OTA1": hlp / (1 + s * td), "OTA2": hlp,
            "OTA3": s * t3 * hlp, "OTA4": s * s * t3 * t2 * hlp}


def state_space(G1, G2, G3, G4, fp1=None, fp2=None, fp3=None, fp4=None):
    """Linear state-space model. Each OTA delivers i = G v_in, or with an excess pole
    di/dt = wp (G v_in - i). Input u = d(v_csa)/dt. States: x, va, vb, vo (+ OTA currents)."""
    def ota(G, fp):
        return (G, None) if fp is None else (G, 2 * np.pi * fp)
    otas = [ota(G1, fp1), ota(G2, fp2), ota(G3, fp3), ota(G4, fp4)]
    # inputs of each OTA as linear combos of node voltages [x, va, vb, vo]
    vin = [np.array([-1, 0, 0, 0]),   # OTA1: Vinp = gnd, Vinn = x
           np.array([1, 0, 0, -1]),   # OTA2: x - vo
           np.array([0, 1, 0, -1]),   # OTA3: va - vo
           np.array([0, 0, 1, -1])]   # OTA4: vb - vo
    caps = [CDIF, C3, C2, C1]   # capacitor on the output node of OTA1..OTA4
    n_extra = sum(1 for _, wp in otas if wp is not None)
    n = 4 + n_extra
    A = np.zeros((n, n)); B = np.zeros(n)
    B[0] = 1.0  # dx/dt = du/dt + i1/CDIF
    k = 4
    for j, ((G, wp), c) in enumerate(zip(otas, caps)):
        if wp is None:
            A[j, :4] += G * vin[j] / c
        else:
            A[k, :4] += wp * G * vin[j]
            A[k, k] = -wp
            A[j, k] = 1 / c
            k += 1
    return A, B


def step_response(A, B, vstep, t_end=20e-6, dt=1e-9):
    """Response to a ramp of vstep over T_RISE (exact discretisation)."""
    n = A.shape[0]
    M = np.zeros((n + 1, n + 1)); M[:n, :n] = A * dt; M[:n, n] = B * dt
    E = expm(M); Ad, Bd = E[:n, :n], E[:n, n]
    t = np.arange(0, t_end, dt)
    x = np.zeros(n); vo = np.empty_like(t)
    slope = vstep / T_RISE
    for i, ti in enumerate(t):
        vo[i] = x[3]
        u = slope if ti < T_RISE else 0.0
        x = Ad @ x + Bd * u
    return t, vo


def pulse_metrics(t, vo, vstep):
    i_pk = np.argmax(np.abs(vo))
    amp = abs(vo[i_pk])
    half = amp / 2
    above = np.where(np.abs(vo) >= half)[0]
    i0, i1 = above[0], above[-1]
    t_rise = np.interp(half, np.abs(vo[i0 - 1:i0 + 1]), t[i0 - 1:i0 + 1])
    t_fall = np.interp(half, np.abs(vo[i1:i1 + 2])[::-1], t[i1:i1 + 2][::-1])
    return amp / abs(vstep), t[i_pk], t_fall - t_rise


def noise_integrals(G, f_lo=10.0, f_hi=1e10, pts=200_000):
    f = np.logspace(np.log10(f_lo), np.log10(f_hi), pts)
    out = {}
    for k, N in noise_transfers(f, G).items():
        p = np.abs(N) ** 2
        out[k] = (np.trapezoid(p, f), np.trapezoid(p / f, f))
    return out


def ota_gm(gm0, gm1, gm2, gds2, gm3, gm5, gds5, gds1, gm7, gds6):
    """G_m = g_m1 alpha_p (1 + alpha_n) / 2 with the mean pair g_m (Eq. 3.8)."""
    ap = gm7 / (gm5 + gds5 + gds1)
    an = gm3 / (gm2 + gds2 + gds6)
    return 0.5 * (gm0 + gm1) * ap * (1 + an) / 2, ap, an


def main():
    print("== Time constants and poles")
    for name, G in (("design", G_DESIGN), ("as built", G_REF)):
        td, t3, t2, t1 = time_constants(G)
        den = lowpass_den(G)
        poles = np.roots(den)
        mon = den / den[0]
        print(f"{name}: G = {G*1e6:.2f} uS: td {td*1e9:.1f} ns, t3 {t3*1e9:.1f} ns, "
              f"t2 {t2*1e9:.1f} ns, t1 {t1*1e9:.1f} ns")
        print(f"   monic denominator: s^3 + {mon[1]:.4g} s^2 + {mon[2]:.4g} s + {mon[3]:.4g}")
        for p in poles:
            w0 = abs(p)
            print(f"   pole {p.real:.4g} {p.imag:+.4g}j rad/s, |p|/2pi = {w0/2/np.pi/1e3:.1f} kHz"
                  + (f", Q = {w0/(-2*p.real):.3f}" if abs(p.imag) > 0 else ""))
        f = np.logspace(3, 8, 20001)
        h = np.abs(H(f, G)); i = np.argmax(h)
        band = f[h >= h[i] / np.sqrt(2)]
        print(f"   peak |H| {h[i]:.4f} at {f[i]/1e3:.1f} kHz, -3 dB band {band[0]/1e3:.1f} kHz to {band[-1]/1e3:.1f} kHz")

    print("\n== Step response, bench stimulus (330 ns ramp)")
    A, B = state_space(G_REF, G_REF, G_REF, G_REF)
    for frac in (0.10, 1.0):
        vstep = -0.2708 * frac
        g, tp, fw = pulse_metrics(*step_response(A, B, vstep), vstep)
        print(f"ideal, G {G_REF*1e6:.2f} uS, {frac:4.0%}: gain {g:.4f}, peak {tp*1e6:.3f} us, FWHM {fw*1e6:.3f} us")
    # Low-noise shaper: G_m per OTA in the shaper (hand, from the operating point) and
    # one excess pole per OTA from the stand-alone phase at 1 MHz (-4.56 deg, -2.12 deg)
    fpA = 1e6 / np.tan(np.radians(4.56)); fpB = 1e6 / np.tan(np.radians(2.12))
    GA, GB = 46.05e-6, 46.47e-6
    print(f"OTA poles from the phase at 1 MHz: OTA_A {fpA/1e6:.2f} MHz, OTA_B {fpB/1e6:.2f} MHz")
    for label, args in (("G_m only", (GA, GA, GB, GB)),
                        ("G_m + poles", (GA, GA, GB, GB, fpA, fpA, fpB, fpB))):
        A, B = state_space(*args)
        g, tp, fw = pulse_metrics(*step_response(A, B, -0.02708), -0.02708)
        print(f"low-noise model, {label}, 10 %: gain {g:.4f}, peak {tp*1e6:.3f} us, FWHM {fw*1e6:.3f} us")

    print("\n== Noise transfers, 10 Hz to 10 GHz")
    integ = noise_integrals(G_REF)
    for k, (bw, fw) in integ.items():
        print(f"{k}: white bandwidth {bw/1e3:7.1f} kHz, flicker weight {fw:6.3f}")

    print("\n== Output noise from the stand-alone OTA densities (Typical)")
    eA, eB = 29.77e-9, 25.95e-9          # white, at 1 MHz (sim)
    fA, fB = 153.9e-9, 156.0e-9          # flicker part at 1 kHz (sim)
    KA, KB = fA ** 2 * 1e3, fB ** 2 * 1e3  # e_f^2 = K / f
    parts = {"OTA1": (eA, KA), "OTA2": (eA, KA), "OTA3": (eB, KB), "OTA4": (eB, KB)}
    tot = 0.0
    for k, (e, K) in parts.items():
        bw, fw = integ[k]
        w, fl = e ** 2 * bw, K * fw
        tot += w + fl
        print(f"{k}: white {np.sqrt(w)*1e6:6.2f} uV, flicker {np.sqrt(fl)*1e6:6.2f} uV")
    print(f"total {np.sqrt(tot)*1e6:.2f} uV rms (simulation, Typical: 48.83 uV)")

    print("\n== OTA transconductance with mirror losses, reference OTA2 (operating point, Typical)")
    Gm, ap, an = ota_gm(gm0=47.07e-6, gm1=47.19e-6, gm2=29.36e-6, gds2=110.0e-9, gm3=29.45e-6,
                        gm5=29.85e-6, gds5=90.46e-9, gds1=131.9e-9, gm7=29.92e-6, gds6=51.45e-9)
    print(f"alpha_p {ap:.5f}, alpha_n {an:.5f}, G_m {Gm*1e6:.2f} uS")
    rout = 1 / (68.0e-9 + 78.54e-9)
    print(f"R_out {rout/1e6:.2f} MOhm, A0 = G_m R_out = {Gm*rout:.0f}")

    print("\n== ENC on the bench scale, ENC = v_n * 339850 e- / A_FS")
    for name, vn, amp in (("reference, Typical", 78.45e-6, 125.2e-3),
                          ("low-noise, Typical", 48.83e-6, 129.0e-3)):
        print(f"{name}: {vn*Q_FS_E/amp:.1f} e-")


if __name__ == "__main__":
    main()
