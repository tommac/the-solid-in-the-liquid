"""Compute every prediction BEFORE the literature values are read, and freeze them to disk with a timestamp.

Inputs: reference equations of state (CoolProp), enthalpies of fusion (CRC Handbook via `chemicals`, method 'CRC'
only -- measured values), and transition temperatures / enthalpies that are fixed here from the NIST WebBook
summary seen earlier in this project (ethane) or left as functions of the measured input (other transitions).
No measured solid density, compressibility or expansion coefficient is used anywhere in this file."""
import csv, json, math, time
import numpy as np
from chemicals.phase_change import Hfus, Hfus_methods
from xphase import Line, liquid_identity_check

raw = {r["name"]: r for r in csv.DictReader(open("data/triple_point_table_raw.csv"))}
# class -> number of rigid-body degrees of freedom that are vibrational in the crystal that coexists with the liquid
ATOM, PLASTIC, LINEAR, NONLIN = 3, 3, 5, 6
SOLIDS = {  # name: (f, label of the solid phase at the triple point)
    "Neon": (ATOM, "fcc"), "Argon": (ATOM, "fcc"), "Krypton": (ATOM, "fcc"), "Xenon": (ATOM, "fcc"),
    "Nitrogen": (PLASTIC, "beta (hcp, rotator)"), "CarbonMonoxide": (PLASTIC, "beta (hcp, rotator)"),
    "Oxygen": (PLASTIC, "gamma (cubic, rotator)"), "Fluorine": (PLASTIC, "beta (cubic, rotator)"),
    "Methane": (PLASTIC, "I (fcc, rotator)"), "CycloHexane": (PLASTIC, "I (fcc, rotator)"),
    "Neopentane": (PLASTIC, "I (fcc, rotator)"), "SulfurHexafluoride": (PLASTIC, "I (bcc, rotator)"),
    "HydrogenSulfide": (PLASTIC, "I (fcc, rotator)"),
    "CarbonDioxide": (LINEAR, "Pa-3"), "NitrousOxide": (LINEAR, "P2_13"), "Chlorine": (LINEAR, "Cmca"),
    "CarbonylSulfide": (LINEAR, "R3m"),
    "Ethylene": (NONLIN, "P2_1/n"), "Benzene": (NONLIN, "Pbca"), "Ammonia": (NONLIN, "P2_13"),
    "n-Propane": (NONLIN, "P2_1/n"), "n-Butane": (NONLIN, "ordered"), "n-Pentane": (NONLIN, "Pbcn"),
    "n-Hexane": (NONLIN, "P-1"), "Toluene": (NONLIN, "P2_1/c"), "p-Xylene": (NONLIN, "P2_1/n"),
    "o-Xylene": (NONLIN, "P2_1/a"), "SulfurDioxide": (NONLIN, "Aba2"), "Methanol": (NONLIN, "beta"),
    "Ethanol": (NONLIN, "Pc"), "Acetone": (NONLIN, "Pbca"),
}
out = {"created_unix": time.time(), "created": time.strftime("%Y-%m-%d %H:%M:%S %Z"), "solids": {}, "notes": []}
print(f'{"solid":18s} {"f":>2s} {"Hfus":>7s} {"V_l":>7s} {"V_s":>7s} {"dV/Vl%":>6s} {"K_T GPa":>8s} {"aV 1e-3":>8s} {"bV MPa/K":>9s} {"gamma":>6s} {"M kJ":>6s} {"T_ref":>6s} {"p_ref":>7s} inEOS  liquid-identity')
for name, (f, phase) in SOLIDS.items():
    cas = raw[name]["cas"]
    if "CRC" not in Hfus_methods(cas):
        out["notes"].append(f"{name}: no measured (CRC) enthalpy of fusion; skipped"); continue
    H = Hfus(cas, method="CRC")
    try:
        ln = Line(name, rho_max_ratio=1.6, n=320)
    except Exception as e:
        out["notes"].append(f"{name}: line failed ({e})"); continue
    rs = ln.solid_from_liquid(H)
    if not np.isfinite(rs):
        out["notes"].append(f"{name}: no closure root"); print(f"{name:18s} no root"); continue
    R, Tt = ln.R, ln.Tt
    resp = ln.response(rs, Tt, 0.5 * f * R, P=ln.pt)
    c1 = ln.harmonic_c1(rs, Tt, f, P=ln.pt)
    # zero-pressure isobar of the harmonic crystal below the triple point
    Ts = np.linspace(0.45 * Tt, Tt, 23)
    iso, guess = [], rs
    for T in Ts[::-1]:
        r = ln.harmonic_rho(c1, f, T, 0.0, guess=guess)
        iso.append((float(T), float(1e6 / r) if np.isfinite(r) else float("nan")))
        if np.isfinite(r): guess = r
    ident = liquid_identity_check(ln)
    rec = dict(f=f, phase=phase, Hfus=H, Tt=Tt, V_l=1e6 / ln.rho0, V_s=1e6 / rs, x=1 - ln.rho0 / rs, c1_over_R=c1 / R,
               KT=resp["KT"], alphaV=resp["alphaV"], betaV=resp["betaV"], gamma_s=resp["gamma"], M=resp["M"],
               T_ref=resp["T_ad"], p_ref=resp["p_ad"], in_eos_range=resp["in_range"], eos_pmax=ln.pmax_eos, eos_Tmax=ln.Tmax_eos,
               gruneisen_lattice=(1 + 0.5 * f * resp["gamma"]) / f, isobar_T_V=iso[::-1], liquid_identity_dev=ident)
    out["solids"][name] = rec
    print(f"{name:18s} {f:2d} {H:7.0f} {rec['V_l']:7.2f} {rec['V_s']:7.2f} {rec['x']*100:6.2f} {rec['KT']/1e9:8.2f} {rec['alphaV']*1e3:8.2f} {rec['betaV']/1e6:9.2f} "
          f"{rec['gamma_s']:6.2f} {rec['M']/1e3:6.1f} {rec['T_ref']:6.0f} {rec['p_ref']/1e6:7.0f} {str(rec['in_eos_range']):5s}  {ident:+.1e}")

# ---- three condensed phases at one temperature: ethane and carbon monoxide ----------------------------------
out["multi"] = {}
for name, cases in {"Ethane": {"I (583 J/mol, Atake & Chihara)": 583.0, "I (279 J/mol, Roder)": 279.0, "ordered (total 2720 J/mol, CRC)": 2720.0},
                    "CarbonMonoxide": {"beta (833 J/mol, CRC)": 833.0}}.items():
    ln = Line(name, 1.6, 320); out["multi"][name] = {"V_l": 1e6 / ln.rho0, "Tt": ln.Tt}
    for lab, H in cases.items():
        rs = ln.solid_from_liquid(H)
        out["multi"][name][lab] = dict(dH=H, V=1e6 / rs, in_eos_range=ln.in_eos_range(rs), T_ref=ln.T_ad(rs), p_ref=ln.p_ad(rs))
        print(f"{name}: {lab}: V = {1e6/rs:.2f} cm3/mol  (liquid {1e6/ln.rho0:.2f}); reference state {ln.T_ad(rs):.0f} K, {ln.p_ad(rs)/1e6:.0f} MPa, in EOS range: {ln.in_eos_range(rs)}")
json.dump(out, open("results_crossphase/predictions_frozen.json", "w"), indent=1)
print("frozen at", out["created"], "->", len(out["solids"]), "solids;", out["notes"])
