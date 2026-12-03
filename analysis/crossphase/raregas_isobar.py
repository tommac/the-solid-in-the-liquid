"""Rare-gas solids along the zero-pressure isobar: frozen harmonic crystal on the liquid's functions versus the
piston-displacement isotherms of Anderson (Ames Laboratory report IS-T-537, 1972; Anderson & Swenson 1975):
molar volume and isothermal bulk modulus extrapolated to P = 0, and the x-ray expansion of argon (Schwalbe 1973,
fit to Peterson et al.).  The crystal constants (c1, f = 3) are the frozen ones: fixed at the triple point by the
enthalpy of fusion.  Nothing here is fitted to the solid data."""
import json
import numpy as np
from xphase import Line

fro = json.load(open("results_crossphase/predictions_frozen.json"))["solids"]
MEAS = {  # T (K): (V0 cm3/mol, B0 kbar)   -- Anderson 1972, Appendix B
    "Argon": {40.0: (23.035, 23.54), 60.0: (23.627, 18.59), 77.0: (24.284, 14.07)},
    "Krypton": {70.0: (28.324, 24.44), 77.0: (28.561, 21.78), 80.0: (28.655, 21.33), 100.0: (29.283, 18.29), 110.0: (29.686, 15.98)},
    "Xenon": {100.0: (36.525, 24.55), 120.0: (37.007, 22.50), 140.0: (37.653, 19.23), 158.8: (38.502, 14.76)},
    "Neon": {13.5: (13.490, 10.27), 19.9: (13.759, 8.27)},
}
BETA_V = {"Argon": (2.3, 2.6), "Krypton": (2.2, None), "Xenon": (1.8, None)}     # MPa/K: Anderson Table 8; Benson (argon)
alpha_Ar = lambda T: 3 * 0.0334 / (129.2 - T)                                      # Schwalbe's fit to Peterson's x-ray data, 55-83.8 K
N_A = 6.02214076e23
a_Ar = {83.000: 5.46612, 81.992: 5.46212, 80.999: 5.45834}                         # Schwalbe 1973, Table A-I (Angstrom)
out = {}
for name, pts in MEAS.items():
    s = fro[name]; ln = Line(name, 1.6, 320); R = ln.R; f = s["f"]
    c1 = s["c1_over_R"] * R
    rows, guess = [], 1e6 / s["V_s"]
    Tl = sorted(list(pts) + [ln.Tt] + (list(a_Ar) if name == "Argon" else []), reverse=True)
    for T in Tl:
        r = ln.harmonic_rho(c1, f, T, 0.0, guess=guess); guess = r
        resp = ln.response(r, T, 0.5 * f * R, 0.0)
        rec = dict(T=T, T_over_Tt=T / ln.Tt, V_pred=1e6 / r, KT_pred=resp["KT"] / 1e9, alpha_pred=resp["alphaV"], betaV_pred=resp["betaV"] / 1e6,
                   gamma=resp["gamma"], in_range=resp["in_range"])
        if T in pts:
            rec.update(V_meas=pts[T][0], KT_meas=pts[T][1] * 0.1)
        if name == "Argon" and T in a_Ar:
            rec.update(V_meas=a_Ar[T] ** 3 * 1e-24 * N_A / 4)
        if name == "Argon" and 55 <= T <= 83.81:
            rec.update(alpha_meas=alpha_Ar(T))
        rows.append(rec)
    out[name] = rows
    print(name, f"(T_t = {ln.Tt:.2f} K; measured thermal-pressure coefficient {BETA_V.get(name)} MPa/K)")
    for q in rows:
        g = lambda k: q.get(k, float("nan"))
        print(f"   T={q['T']:7.2f} ({q['T_over_Tt']:.3f} Tt)  V pred/meas = {q['V_pred']:6.3f}/{g('V_meas'):6.3f} ({100*(g('V_meas')/q['V_pred']-1):+5.2f}% density)   "
              f"K_T pred/meas = {q['KT_pred']:5.2f}/{g('KT_meas'):5.2f} GPa ({100*(q['KT_pred']/g('KT_meas')-1):+5.0f}%)   alpha pred/meas = {q['alpha_pred']*1e3:5.2f}/{g('alpha_meas')*1e3:5.2f} e-3/K   "
              f"beta_V pred = {q['betaV_pred']:4.2f} MPa/K   gamma={q['gamma']:.2f}  inEOS={q['in_range']}")
# reduced-unit comparison of krypton and xenon with the ARGON prediction (corresponding states; pre-registration addendum 1)
print("Reduced units, argon prediction applied to krypton and xenon:  K_T*V/(R*T)  and  V/V_l(T_t)")
lnA = Line("Argon", 1.6, 320); sA = fro["Argon"]; c1A = sA["c1_over_R"] * lnA.R
red = {}
for name in ("Argon", "Krypton", "Xenon"):
    s = fro[name]; Tt = s["Tt"]; Vl = s["V_l"]; rows = []
    for T, (V0, B0) in sorted(MEAS[name].items()):
        TA = T / Tt * lnA.Tt                                   # same reduced temperature in argon
        r = lnA.harmonic_rho(c1A, 3, TA, 0.0, guess=1e6 / sA["V_s"])
        resp = lnA.response(r, TA, 1.5 * lnA.R, 0.0)
        pr = dict(T=T, t=T / Tt, v_meas=V0 / Vl, v_pred=(1e6 / r) / sA["V_l"], k_meas=B0 * 1e8 * V0 * 1e-6 / (8.314462618 * T),
                  k_pred=resp["KT"] * (1 / r) / (lnA.R * TA))
        rows.append(pr)
        print(f"   {name:8s} T/Tt={pr['t']:.3f}  V/V_l meas {pr['v_meas']:.4f} argon-pred {pr['v_pred']:.4f} ({100*(pr['v_meas']/pr['v_pred']-1):+5.2f}% density)   K_T V/RT meas {pr['k_meas']:5.1f} argon-pred {pr['k_pred']:5.1f} ({100*(pr['k_pred']/pr['k_meas']-1):+4.0f}%)")
    red[name] = rows
json.dump(dict(own=out, reduced=red), open("results_crossphase/raregas_isobar.json", "w"), indent=1)
