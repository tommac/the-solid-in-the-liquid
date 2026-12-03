"""Directly measured fluid and solid molar volumes along the melting curves of nitrogen and methane
(Cheng, Daniels & Crawford 1975, weighing p-V-T method, 0.09-1.05 GPa) against the first paper's melting model
(crystal free energy built on the liquid's functions; constants fixed at the triple point by the heat of fusion).
Nothing is fitted to these data."""
import json
import numpy as np
from hsi import Liquid, build_adiabat, close_triple_point, Crystal, melting_curve
from measurements_extra import MELTING_VOLUMES
from chemicals.phase_change import Hfus
import csv

raw = {r["name"]: r for r in csv.DictReader(open("data/triple_point_table_raw.csv"))}
out = {}
for name, pts in MELTING_VOLUMES.items():
    liq = Liquid(name); H = Hfus(raw[name]["cas"], method="CRC")
    ad = build_adiabat(liq, rho_max_ratio=1.8, n=220)
    tc = close_triple_point(liq, ad, H)
    cr = Crystal(liq, ad, tc, 3)
    mc = melting_curve(liq, cr, tc, max(p[0] for p in pts) * 1.25, n=160)
    T, P, rl, rs = mc[:, 0], mc[:, 1], mc[:, 2], mc[:, 3]
    rows = []
    print(f"{name}: (EOS pressure limit {liq.pmax/1e6:.0f} MPa)   columns: measured | predicted at the same PRESSURE")
    for (Tm, Pbar, Vf, Vs, dV) in pts:
        Pm = Pbar * 1e5
        if Pm > P[-1]:
            continue
        Tp = float(np.interp(Pm, P, T)); Vlp = 1e6 / float(np.interp(Pm, P, rl)); Vsp = 1e6 / float(np.interp(Pm, P, rs))
        # liquid volume from the equation of state at the measured (T, P): checks the fluid side independently
        from scipy.optimize import brentq
        r0 = 1e6 / Vlp
        try:
            Vf_eos = 1e6 / brentq(lambda r: liq.props(r, Tm)["p"] - Pm, r0 * 0.9, r0 * 1.1, xtol=1e-8)
        except Exception:
            Vf_eos = float("nan")
        rows.append(dict(T=Tm, P=Pm, Vf_meas=Vf, Vs_meas=Vs, dV_meas=dV, T_pred=Tp, Vf_pred=Vlp, Vs_pred=Vsp, dV_pred=Vlp - Vsp, Vf_eos_at_measured_TP=Vf_eos,
                         in_range=bool(Pm <= liq.pmax)))
        print(f"   P={Pm/1e6:7.1f} MPa  T {Tm:7.2f} | {Tp:7.2f} K   V_solid {Vs:6.2f} | {Vsp:6.2f} ({100*(Vs/Vsp-1):+5.2f}% density)   dV {dV:5.2f} | {Vlp-Vsp:5.2f} ({100*((Vlp-Vsp)/dV-1):+4.0f}%)   V_fluid {Vf:6.2f} | model {Vlp:6.2f} | EOS at measured T,P {Vf_eos:6.2f}")
    out[name] = rows
    e = np.array([r["Vs_meas"] / r["Vs_pred"] - 1 for r in rows]); d = np.array([r["dV_pred"] / r["dV_meas"] - 1 for r in rows])
    print(f"   solid density error: median |.| {100*np.median(np.abs(e)):.2f}%, max {100*np.max(np.abs(e)):.2f}%;   volume change error: median |.| {100*np.median(np.abs(d)):.0f}%, max {100*np.max(np.abs(d)):.0f}%")
json.dump(out, open("results_crossphase/melting_volumes.json", "w"), indent=1)
