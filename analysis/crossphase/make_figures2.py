"""Figures for the second paper.  Reads results_crossphase/ (written by compare.py and the other scripts)."""
import csv
import json
import os
import sys

import numpy as np
import matplotlib.pyplot as plt

from figstyle import Style
from xphase import Line, harmonic_state

OUT = os.environ.get("XPH_FIG", "paper2/figures")
RES = os.environ.get("XPH_OUT", "results_crossphase")
os.makedirs(OUT, exist_ok=True)
DISP = {"CarbonMonoxide": "Carbon monoxide", "CycloHexane": "Cyclohexane", "CarbonDioxide": "Carbon dioxide", "n-Propane": "Propane",
        "NitrousOxide": "Nitrous oxide", "EthylBenzene": "Ethylbenzene", "IsoButene": "Isobutene", "IsoButane": "Isobutane"}
disp = lambda n: DISP.get(n, n)
TEXT = {"substance", "phase", "route", "kind", "method", "source", "url", "note", "transition", "src_calorimetry", "src_volumes", "src_dV",
        "src_dTdP", "quantity"}
BOOL = {"in_eos_range", "counted", "closest_to_Tt"}
N_A = 6.02214076e23
cell = lambda V, Z: V * 1e-24 * N_A / Z


def pct(x, k=0):
    """Signed percentage with a true minus sign; a value that rounds to zero carries no sign."""
    t = f"{100*x:+.{k}f}"
    if float(t) == 0.0:
        t = t.lstrip("+-")
    return t.replace("-", "\u2212") + " %"


def read_csv(name):
    p = f"{RES}/{name}"
    if not os.path.exists(p):
        return []
    rows = list(csv.DictReader(open(p)))
    for r in rows:
        for k, v in list(r.items()):
            if k in BOOL:
                r[k] = (v == "True")
            elif k not in TEXT:
                try:
                    r[k] = float(v)
                except Exception:
                    r[k] = float("nan")
    return rows


_lines = {}


def line(name, ratio=1.6):
    if (name, ratio) not in _lines:
        _lines[(name, ratio)] = Line(name, rho_max_ratio=ratio, n=320)
    return _lines[(name, ratio)]


def legend_once(fig, axes, **kw):
    h, l = [], []
    for ax in axes:
        for hh, ll in zip(*ax.get_legend_handles_labels()):
            if ll not in l:
                h.append(hh); l.append(ll)
    return fig.legend(h, l, **kw)


def fig1(st):
    """The master curve at work: two successes, one fair case, one failure."""
    fig, axes = plt.subplots(2, 2, figsize=(7.6, 6.0))
    specs = [
        dict(name="Argon", title="Argon at 83 K: liquid → crystal", T=None, ref="liquid", xlim=(24.2, 28.7),
             meas=[("fcc crystal (x-ray at 83.0 K)", cell(5.46612 ** 3, 4), -1180.0)], pred=[], note="density"),
        dict(name="Ethane", title="Ethane at 90 K: liquid → plastic → ordered", T=None, ref="liquid", xlim=(41.5, 46.7), ratio=1.35,
             meas=[], pred=[("plastic I", -583.0), ("ordered", -2865.0)], bracket="predicted step 2.90,\nmeasured (x-ray) 3.05 cm³/mol"),
        dict(name="Oxygen", title="Oxygen at 43.8 K: γ (plastic) → β", T=43.801, ref=23.05, xlim=(21.3, 23.4), ratio=1.35, ylim=(-1.22, 0.25),
             meas=[("β crystal", 21.87, -743.1)], pred=[]),
        dict(name="Nitrogen", title="Nitrogen at 35.6 K: β (plastic) → α", T=35.62, ref=cell(86.5 + 0.170 * 35.62, 2), xlim=(27.05, 28.1), ratio=1.35,
             meas=[("α crystal (neutron)", cell(179.484 + 8.51e-5 * 35.62 ** 3, 4), -229.7)], pred=[], ylim=(-0.4, 0.1)),
    ]
    for ax, p in zip(axes.flat, specs):
        ln = line(p["name"], p.get("ratio", 1.6))
        liquid = p["ref"] == "liquid"
        T = ln.Tt if p["T"] is None else p["T"]
        P = ln.pt if liquid else 0.0
        H = lambda V: ln.Lam(1e6 / V, T, P) + P * V * 1e-6
        Vref = 1e6 / ln.rho0 if liquid else p["ref"]
        H0 = (ln.l0["u"] + P / ln.rho0) if liquid else H(Vref)
        lo, hi = p["xlim"]
        Vs = np.linspace(max(lo, 1e6 / ln.rho_max * 1.003), min(hi, 1e6 / ln.rho0 * 0.9995), 260)
        y = (np.array([H(v) for v in Vs]) - H0) / 1e3
        inr = np.array([ln.in_eos_range(1e6 / v) for v in Vs])
        if inr.any():
            ax.plot(Vs[inr], y[inr], color=st.C1, lw=2, solid_capstyle="round", label="master curve computed from the liquid")
        if (~inr).any():
            ax.plot(Vs[~inr], y[~inr], color=st.C1, lw=1.5, ls=(0, (3, 2)), label="same, equation of state extrapolated")
        ax.plot([Vref], [0], "o", ms=7, color=st.C1, mec=st.SURF, mew=1.5, zorder=4, label="reference phase (liquid, or plastic crystal)")

        def Vof(Hrel):
            if liquid:
                return 1e6 / ln.solid_from_liquid(-Hrel)
            return 1e6 / ln.solid_from_solid(1e6 / Vref, -Hrel, T, 0.0)

        for lab, Vm, Hrel in p["meas"]:
            Vp = Vof(Hrel)
            ax.plot([Vp, Vm], [Hrel / 1e3] * 2, color=st.LINK, lw=1.6, zorder=2)
            ax.plot([Vp], [Hrel / 1e3], "o", ms=6.5, mfc=st.SURF, mec=st.C1, mew=1.6, zorder=5, label="predicted from the measured heat")
            ax.plot([Vm], [Hrel / 1e3], "D", ms=6.5, color=st.C2, mec=st.SURF, mew=1.5, zorder=6, label="measured volume, calorimetric heat")
            if p.get("note") == "density":
                err = [r["density_error"] for r in read_csv("t1_density.csv") if r["substance"] == p["name"] and r["closest_to_Tt"]][0]
                txt = f"{lab}\ndensity error {pct(err, 1)} (Table 1)"
            else:
                txt = f"{lab}\nstep predicted {Vref - Vp:.2f},\nmeasured {Vref - Vm:.2f} cm³/mol"
            ax.annotate(txt, (max(Vp, Vm), Hrel / 1e3), xytext=(10, -9), textcoords="offset points",
                        fontsize=7.6, color=st.INK2, va="top", ha="left", linespacing=1.35)
        pv = []
        for lab, Hrel in p["pred"]:
            Vp = Vof(Hrel); pv.append((Vp, Hrel))
            ax.plot([Vp], [Hrel / 1e3], "o", ms=6.5, mfc=st.SURF, mec=st.C1, mew=1.6, zorder=5, label="predicted from the measured heat")
            ax.annotate(lab, (Vp, Hrel / 1e3), xytext=(8, -2), textcoords="offset points", fontsize=7.6, color=st.INK2, va="top", ha="left")
        if p.get("bracket") and len(pv) == 2:
            yb = min(pv[0][1], pv[1][1]) / 1e3 - 0.45
            ax.annotate("", xy=(pv[1][0], yb), xytext=(pv[0][0], yb), arrowprops=dict(arrowstyle="<->", color=st.INK2, lw=0.9))
            ax.text(0.5 * (pv[0][0] + pv[1][0]), yb - 0.1, p["bracket"], ha="center", va="top", fontsize=7.6, color=st.INK2, linespacing=1.3)
            ax.set_ylim(yb - 1.1, 0.35)
        ax.set_title(p["title"].replace("→", "to"), loc="left")
        ax.set_xlabel("molar volume  [cm³/mol]")
        ax.set_ylabel("enthalpy relative to the reference  [kJ/mol]")
        ax.set_xlim(lo, hi)
        if p.get("ylim"):
            ax.set_ylim(*p["ylim"])
    legend_once(fig, axes.flat, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.085), handlelength=2.2, columnspacing=1.6)
    fig.tight_layout()
    st.save(fig, OUT, "fig1_master_curve")


def fig2(st):
    """T1: density error of the predicted crystal, one row per substance."""
    rows = [r for r in read_csv("t1_density.csv") if r["closest_to_Tt"]]
    rows.sort(key=lambda r: abs(r["density_error"]), reverse=True)
    fig, ax = plt.subplots(figsize=(6.3, 0.29 * len(rows) + 1.3))
    y = np.arange(len(rows))
    ax.axvspan(-1.5, 1.5, color=st.BAND, lw=0, zorder=0, label="pre-registered pass mark, ±1.5 %")
    ax.axvline(0, color=st.INK2, lw=0.9, zorder=1)
    for i, r in enumerate(rows):
        ax.plot([0, 100 * r["density_error"]], [i, i], color=st.LINK, lw=1.5, zorder=2)
    a = [(i, r) for i, r in enumerate(rows) if r["in_eos_range"]]
    b = [(i, r) for i, r in enumerate(rows) if not r["in_eos_range"]]
    ax.plot([100 * r["density_error"] for _, r in a], [i for i, _ in a], "o", ms=6.8, color=st.C1, mec=st.SURF, mew=1.3, ls="none",
            label="reference liquid state inside the range of the equation of state", zorder=3)
    ax.plot([100 * r["density_error"] for _, r in b], [i for i, _ in b], "s", ms=6.2, color=st.C2, mec=st.SURF, mew=1.3, ls="none",
            label="equation of state extrapolated", zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels([f"{disp(r['substance'])}  ({r['T_meas']:.0f} K, {r['T_over_Tt']:.2f} $T_t$)" for r in rows], fontsize=7.8)
    ax.set_xlabel("error of the predicted crystal density  [%]")
    ax.grid(axis="y", visible=False)
    ax.set_ylim(-0.7, len(rows) - 0.3)
    m = 1.12 * max(abs(100 * r["density_error"]) for r in rows)
    ax.set_xlim(-m, m)
    ax.legend(loc="lower center", bbox_to_anchor=(0.42, 1.0), ncol=1, fontsize=7.6)
    st.save(fig, OUT, "fig2_density")


def fig3(st):
    """Solid and liquid volumes along the melting curve under pressure (direct measurements)."""
    mv = json.load(open(f"{RES}/melting_volumes.json"))
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.3))
    for ax, name in zip(axes, ("Nitrogen", "Methane")):
        r = mv[name]
        P = np.array([q["P"] for q in r]) / 1e6
        ax.plot(P, [q["Vf_pred"] for q in r], color=st.C3, lw=1.6, label="liquid at melting, predicted")
        ax.plot(P, [q["Vs_pred"] for q in r], color=st.C1, lw=2, label="crystal at melting, predicted")
        ax.plot(P, [q["Vf_meas"] for q in r], "s", ms=5.6, mfc="none", mec=st.INK, mew=1.3, ls="none", label="liquid, measured")
        ax.plot(P, [q["Vs_meas"] for q in r], "D", ms=5.8, mfc="none", mec=st.INK, mew=1.4, ls="none", label="crystal, measured")
        ax.set_title(name, loc="left")
        ax.set_xlabel("melting pressure  [MPa]")
        ax.set_ylabel("molar volume  [cm³/mol]")
    legend_once(fig, axes, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.09), columnspacing=1.4, handletextpad=0.5)
    fig.tight_layout()
    st.save(fig, OUT, "fig3_melting_volumes")


def fig4(st):
    """T2: solid-solid transitions."""
    rows = [r for r in read_csv("t2_transitions.csv") if "Roder" not in r["transition"]]
    rows.sort(key=lambda r: (not np.isfinite(r["error"]), abs(r["error"]) if np.isfinite(r["error"]) else 0))
    fig, ax = plt.subplots(figsize=(6.6, 0.5 * len(rows) + 1.4))
    y = np.arange(len(rows))[::-1]
    for yi, r in zip(y, rows):
        a, b = r["dV_pred"], r["dV_ref"]
        prim = r["in_eos_range"]
        if np.isfinite(b):
            ax.plot([a, b], [yi, yi], color=st.LINK, lw=1.7, zorder=1)
        ax.plot([a], [yi], "o" if prim else "s", ms=7 if prim else 6.4, color=st.C1 if prim else st.C2, mec=st.SURF, mew=1.3, zorder=3,
                label="predicted from the heat of transition" if prim else "predicted, equation of state extrapolated")
        if np.isfinite(b):
            ax.plot([b], [yi], "D", ms=6.6, mfc="none", mec=st.INK, mew=1.5, zorder=5, label="measured")
        ax.text(1.02, yi, pct(r["error"]) if np.isfinite(b) else "no data", transform=ax.get_yaxis_transform(), fontsize=7.8, color=st.INK2, va="center", ha="left")
    ax.set_yticks(y)
    ax.set_yticklabels([f"{disp(r['substance'])}, {r['transition'].replace('→', 'to')}\n{r['T_trs']:.1f} K, heat {r['dH']/1e3:.2f} kJ/mol" for r in rows], fontsize=7.6, linespacing=1.3)
    ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.set_xlim(0, None)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("volume change at the transition  [cm³/mol]")
    legend_once(fig, [ax], loc="upper center", ncol=3, bbox_to_anchor=(0.45, 1.02), fontsize=7.6, columnspacing=1.2, handletextpad=0.4)
    fig.tight_layout(rect=(0, 0, 0.97, 0.93))
    st.save(fig, OUT, "fig4_transitions")


def fig5(st):
    """T3: stiffness and expansion of the solid."""
    rows = read_csv("t3_response.csv")
    fro = json.load(open("results_crossphase/predictions_frozen.json"))["solids"]
    fig, axes = plt.subplots(1, 3, figsize=(10.6, 3.7), gridspec_kw=dict(width_ratios=[1, 1, 1.25]))
    ln = line("Argon"); s = fro["Argon"]; c1 = s["c1_over_R"] * ln.R
    Ts = np.linspace(38, ln.Tt, 40); KT, AL, guess = [], [], 1e6 / s["V_s"]
    for T in Ts[::-1]:
        q = harmonic_state(ln, c1, 3, T, 0.0, guess=guess); guess = q["rho"]
        KT.append(q["KT"] / 1e9); AL.append(q["alphaV"] * 1e3)
    KT, AL = KT[::-1], AL[::-1]
    ax = axes[0]
    ax.plot(Ts, KT, color=st.C1, lw=2, label="predicted from the liquid")
    m = [r for r in rows if r["substance"] == "Argon" and r["quantity"] == "KT"]
    ax.plot([r["T"] for r in m], [r["measured"] / 1e9 for r in m], "D", ms=6.5, mfc="none", mec=st.INK, mew=1.5, ls="none", label="measured (compression isotherms)")
    ax.set_title("Solid argon: bulk modulus", loc="left"); ax.set_xlabel("temperature  [K]"); ax.set_ylabel("isothermal bulk modulus  $K_T$  [GPa]")
    ax.set_ylim(0, None); ax.legend(loc="lower left", fontsize=7.6)
    ax = axes[1]
    ax.plot(Ts, AL, color=st.C1, lw=2, label="predicted from the liquid")
    Tm = np.linspace(55, 83.8, 30)
    ax.plot(Tm, 1e3 * 3 * 0.0334 / (129.2 - Tm), color=st.INK, lw=1.4, label="measured (x-ray lattice parameter)")
    ax.set_title("Solid argon: thermal expansion", loc="left"); ax.set_xlabel("temperature  [K]"); ax.set_ylabel("expansion coefficient  $\\alpha_V$  [$10^{-3}$ K$^{-1}$]")
    ax.set_ylim(0, None); ax.legend(loc="lower right", fontsize=7.6)
    ax = axes[2]
    ks = [r for r in rows if r["quantity"] == "KS" and np.isfinite(r["predicted"])]
    ks.sort(key=lambda r: (r["measured"], r["T"]))
    y = np.arange(len(ks))
    for yi, r in zip(y, ks):
        x, xp = r["measured"] / 1e9, r["predicted"] / 1e9
        ax.plot([x, xp], [yi, yi], color=st.LINK, lw=1.6, zorder=1)
        c = r["counted"]
        ax.plot([xp], [yi], "o" if c else "s", ms=6.6 if c else 6.0, color=st.C1 if c else st.C2, mec=st.SURF, mew=1.3, zorder=4,
                label="predicted from the liquid" if c else "predicted, not counted")
        ax.plot([x], [yi], "D", ms=6.4, mfc="none", mec=st.INK, mew=1.5, zorder=5, label="measured")
        ax.text(1.02, yi, pct(r["error"]), transform=ax.get_yaxis_transform(), fontsize=7.4, color=st.INK2, va="center", ha="left")
    METH = {"Marx82": " (ultrasonic)", "AKC78": " (Brillouin)"}
    ax.set_yticks(y)
    ax.set_yticklabels([disp(r["substance"]) + METH.get(r["source"], "") for r in ks], fontsize=7.6)
    ax.set_ylim(-0.7, len(ks) - 0.3); ax.set_xlim(0, None); ax.grid(axis="y", visible=False)
    ax.set_title("Adiabatic bulk modulus near the triple point", loc="left")
    ax.set_xlabel("adiabatic bulk modulus  $K_S$  [GPa]")
    h, l = [], []
    for hh, ll in zip(*ax.get_legend_handles_labels()):
        if ll not in l:
            h.append(hh); l.append(ll)
    ax.legend(h, l, loc="lower right", fontsize=7.4, handletextpad=0.4)
    fig.tight_layout()
    st.save(fig, OUT, "fig5_response")


def fig6(st):
    """Why the melting point is not in the liquid: isomers."""
    iso = json.load(open("results_crossphase/isomers.json"))
    order = [n for g in ("C8H10 xylenes", "C5H12 pentanes", "C4H8 butenes", "C4H10 butanes") for n in iso if iso[n]["group"] == g]
    fig, ax = plt.subplots(figsize=(6.4, 0.3 * len(order) + 1.5))
    y, ylab, pos, prev = [], [], 0.0, None
    for n in order:
        if prev is not None and iso[n]["group"] != prev:
            pos -= 0.7
        y.append(pos); ylab.append(disp(n)); prev = iso[n]["group"]; pos -= 1.0
    for yi, n in zip(y, order):
        ax.plot([iso[n]["Tm"], iso[n]["Tb"]], [yi, yi], color=st.LINK, lw=1.4, zorder=1)
    ax.plot([iso[n]["Tm"] for n in order], y, "D", ms=6.5, color=st.C2, mec=st.SURF, mew=1.3, ls="none", label="melting point (set by the crystal as well)", zorder=3)
    ax.plot([iso[n]["Tb"] for n in order], y, "o", ms=6.6, color=st.C1, mec=st.SURF, mew=1.3, ls="none", label="normal boiling point (a property of the liquid)", zorder=3)
    ax.set_yticks(y); ax.set_yticklabels(ylab, fontsize=7.8)
    ax.set_xlabel("temperature  [K]")
    ax.grid(axis="y", visible=False)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=1, fontsize=7.8)
    st.save(fig, OUT, "fig6_isomers")


if __name__ == "__main__":
    which = sys.argv[1:] or ["1", "2", "3", "4", "5", "6"]
    for theme in ("light", "dark"):
        st = Style(theme)
        for k, fn in (("1", fig1), ("2", fig2), ("3", fig3), ("4", fig4), ("5", fig5), ("6", fig6)):
            if k in which:
                fn(st)
