"""Figures of the report drawn from the hand model (shaper_model.py) and the CSV
exports in ../data. Writes PDF files to ../report/figures. Run: python make_figures.py
"""
import csv
import os
import re
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shaper_model as m  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
OUT = os.path.join(HERE, "..", "report", "figures")

# Categorical slots in fixed order: reference shaper, low-noise shaper, then OTA3, OTA4
C = ["#257de0", "#f47230", "#00b894", "#f2a600"]
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
CORNERS = ["Typical", "SS_0.95_-40", "SS_0.95_125", "SS_1.05_-40", "SS_1.05_125",
           "FF_0.95_-40", "FF_0.95_125", "FF_1.05_-40", "FF_1.05_125"]

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "legend.fontsize": 8, "xtick.labelsize": 8,
    "ytick.labelsize": 8, "axes.edgecolor": INK2, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.6, "axes.axisbelow": True, "axes.spines.top": False,
    "axes.spines.right": False, "lines.linewidth": 1.6, "legend.frameon": False,
    "pdf.fonttype": 42,
})
W = 6.3  # text width in inches


def save(fig, name):
    """Save a figure as PDF with no metadata: no creator, producer or date, and no
    info dictionary in the trailer (blanked with spaces so the byte offsets stay valid)."""
    path = os.path.join(OUT, name + ".pdf")
    fig.tight_layout()
    fig.savefig(path, metadata={"Creator": None, "Producer": None, "CreationDate": None})
    plt.close(fig)
    with open(path, "rb") as f:
        data = f.read()
    data = re.sub(rb"/Info \d+ 0 R", lambda mt: b" " * len(mt.group(0)), data)
    with open(path, "wb") as f:
        f.write(data)


def read(name):
    with open(os.path.join(DATA, name), newline="") as f:
        return list(csv.DictReader(f))


def fig_bode():
    f = np.logspace(2, 8, 2000)
    s = 2j * np.pi * f
    G = m.G_REF
    td = m.CDIF / G
    hp = s * td / (1 + s * td)
    lp = 1 / np.polyval(m.lowpass_den(G), s)
    fig, ax = plt.subplots(figsize=(W, 2.6))
    ax.semilogx(f, 20 * np.log10(np.abs(hp * lp)), color=C[0], label="Band-pass shaper")
    ax.semilogx(f, 20 * np.log10(np.abs(hp)), color=C[1], lw=1.0, ls="--", label="CR high-pass")
    ax.semilogx(f, 20 * np.log10(np.abs(lp)), color=C[2], lw=1.0, ls="--", label="IFLF low-pass")
    ax.set_ylim(-60, 5)
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Magnitude (dB)")
    ax.legend(loc="lower right")
    save(fig, "fig_ideal_bode")


def fig_step():
    vstep = -0.02708
    fig, ax = plt.subplots(figsize=(W, 2.6))
    A, B = m.state_space(m.G_REF, m.G_REF, m.G_REF, m.G_REF)
    t, vo = m.step_response(A, B, vstep, t_end=8e-6)
    ax.plot(t * 1e6, vo * 1e3, color=C[0], label=r"Ideal filter, all $G_m$ = 46.83 $\mu$S")
    fpA = 1e6 / np.tan(np.radians(4.56)); fpB = 1e6 / np.tan(np.radians(2.12))
    A, B = m.state_space(46.05e-6, 46.05e-6, 46.47e-6, 46.47e-6, fpA, fpA, fpB, fpB)
    t, vo2 = m.step_response(A, B, vstep, t_end=8e-6)
    ax.plot(t * 1e6, vo2 * 1e3, color=C[1], ls="--",
            label="OTA $G_m$ in the shaper and excess poles")
    ax.set_xlabel(r"Time after the start of the step ($\mu$s)")
    ax.set_ylabel(r"$V_{\mathrm{out}}$ (mV)")
    ax.legend(loc="lower right")
    save(fig, "fig_step_model")


def fig_noise_transfer():
    f = np.logspace(1, 9, 2000)
    fig, ax = plt.subplots(figsize=(W, 2.7))
    for i, (k, N) in enumerate(m.noise_transfers(f, m.G_REF).items()):
        ax.loglog(f, np.abs(N), color=C[i], label=f"$|N_{i+1}|$, {k}")
    ax.set_ylim(1e-4, 3)
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Gain to $V_{\\mathrm{out}}$ (V/V)")
    ax.legend(loc="lower left", ncol=2)
    save(fig, "fig_noise_transfer")


def corner_values():
    ref = {r["corner"]: r for r in read("reference_corners_full_scale.csv")}
    new = {}
    for r in read("lownoise_corners.csv"):
        new.setdefault(r["corner"], {})[r["vstep_V"]] = r
    return ref, new


def grouped(ax, a, b, la, lb, fmt):
    x = np.arange(len(CORNERS)); w = 0.38
    ax.bar(x - w / 2 - 0.01, a, w, color=C[0], label=la)
    ax.bar(x + w / 2 + 0.01, b, w, color=C[1], label=lb)
    ax.set_xticks(x, [c.replace("_", " ") for c in CORNERS], rotation=30, ha="right")
    ax.grid(axis="x", visible=False)
    for xi, (va, vb) in enumerate(zip(a, b)):
        ax.text(xi - w / 2, va, fmt(va), ha="center", va="bottom", fontsize=6.5, color=INK2)
        ax.text(xi + w / 2, vb, fmt(vb), ha="center", va="bottom", fontsize=6.5, color=INK2)


def fig_corner_noise(ref, new):
    a = [float(ref[c]["noise_10_10G_V"]) * 1e6 for c in CORNERS]
    b = [float(new[c]["-270.8e-3"]["noise_10_10G_V"]) * 1e6 for c in CORNERS]
    fig, ax = plt.subplots(figsize=(W, 2.9))
    grouped(ax, a, b, "Reference shaper", "Low-noise shaper", lambda v: f"{v:.1f}")
    ax.set_ylabel(r"Output noise, 10 Hz to 10 GHz ($\mu$V rms)")
    ax.set_ylim(0, 118)
    ax.legend(loc="upper left", ncol=2)
    save(fig, "fig_corner_noise")


def fig_corner_peak(ref, new):
    a = [float(ref[c]["tpeak_s"]) * 1e6 for c in CORNERS]
    b = [float(new[c]["-270.8e-3"]["tpeak_s"]) * 1e6 for c in CORNERS]
    fig, ax = plt.subplots(figsize=(W, 2.9))
    grouped(ax, a, b, "Reference shaper", "Low-noise shaper", lambda v: f"{v:.2f}")
    ax.set_ylabel(r"Peak time, full-scale step ($\mu$s)")
    ax.set_ylim(0, 3.6)
    ax.legend(loc="upper right", ncol=2)
    save(fig, "fig_corner_peak")


def fig_corner_linearity(new):
    v = [(float(new[c]["-270.8e-3"]["gain"]) / float(new[c]["-27.08e-3"]["gain"]) - 1) * 100
         for c in CORNERS]
    x = np.arange(len(CORNERS))
    fig, ax = plt.subplots(figsize=(W, 2.6))
    ax.bar(x, v, 0.6, color=C[1])
    for xi, vi in zip(x, v):
        ax.text(xi, vi, f"{vi:.2f}", ha="center", va="top", fontsize=7, color=INK2)
    ax.axhline(0, color=INK2, lw=0.8)
    ax.set_xticks(x, [c.replace("_", " ") for c in CORNERS], rotation=30, ha="right")
    ax.grid(axis="x", visible=False)
    ax.set_ylim(-1.3, 0.1)
    ax.set_ylabel("Full-scale gain vs 10 % gain (%)")
    save(fig, "fig_corner_linearity")


def fig_noise_split():
    def per_ota(fname):
        acc = {}
        for r in read(fname):
            if r["corner"] != "SS_1.05_125":
                continue
            ota = r["device"].split("/")[0]
            acc[ota] = acc.get(ota, 0.0) + float(r["contribution_V"]) ** 2
        return [np.sqrt(acc.get(k, 0.0)) * 1e6 for k in ("OTA1", "OTA2", "OTA3", "OTA4")]
    a = per_ota("reference_noise_summary.csv")
    b = per_ota("lownoise_noise_summary.csv")
    x = np.arange(4); w = 0.38
    fig, ax = plt.subplots(figsize=(W, 2.5))
    ax.bar(x - w / 2 - 0.01, a, w, color=C[0], label="Reference shaper")
    ax.bar(x + w / 2 + 0.01, b, w, color=C[1], label="Low-noise shaper")
    for xi, (va, vb) in enumerate(zip(a, b)):
        ax.text(xi - w / 2, va, f"{va:.1f}", ha="center", va="bottom", fontsize=7, color=INK2)
        ax.text(xi + w / 2, vb, f"{vb:.1f}", ha="center", va="bottom", fontsize=7, color=INK2)
    ax.set_xticks(x, ["OTA1 (CR)", "OTA2 (1st integrator)", "OTA3 (2nd integrator)", "OTA4 (output)"])
    ax.grid(axis="x", visible=False)
    ax.set_ylabel(r"Noise at $V_{\mathrm{out}}$ ($\mu$V rms)")
    ax.set_ylim(0, 60)
    ax.legend(loc="upper left", ncol=2)
    save(fig, "fig_noise_split")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_bode(); fig_step(); fig_noise_transfer()
    ref, new = corner_values()
    fig_corner_noise(ref, new); fig_corner_peak(ref, new); fig_corner_linearity(new)
    fig_noise_split()
    print(sorted(os.listdir(OUT)))
