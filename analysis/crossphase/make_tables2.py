"""Markdown tables for the second paper, generated from results_crossphase/*.csv and data/solid_measurements.json."""
import csv
import json
import math
import os

import re as _re

import numpy as np

RES = os.environ.get("XPH_OUT", "results_crossphase")
DISP = {"CarbonMonoxide": "Carbon monoxide", "CycloHexane": "Cyclohexane", "CarbonDioxide": "Carbon dioxide", "n-Propane": "Propane",
        "NitrousOxide": "Nitrous oxide", "SulfurHexafluoride": "Sulfur hexafluoride", "HydrogenSulfide": "Hydrogen sulfide",
        "EthylBenzene": "Ethylbenzene", "IsoButene": "Isobutene", "IsoButane": "Isobutane", "CarbonylSulfide": "Carbonyl sulfide"}
d = lambda n: DISP.get(n, n)


def f(v):
    try:
        return float(v)
    except Exception:
        return float("nan")


def rd(name):
    p = f"{RES}/{name}"
    return list(csv.DictReader(open(p))) if os.path.exists(p) else []


num = lambda v, k=2: "—" if not np.isfinite(v) else f"{v:.{k}f}"
def pct(v, k=1):
    """Signed percentage with a true minus sign; a value that rounds to zero is printed without a sign."""
    if not np.isfinite(v):
        return "—"
    t = f"{100*v:+.{k}f}"
    if float(t) == 0.0:
        t = t.lstrip("+-")
    return t.replace("-", "−")


SPACE_GROUP = {"Pa-3": "$Pa\\bar{3}$", "P2_13": "$P2_13$", "P2_1/c": "$P2_1/c$", "P2_1/n": "$P2_1/n$", "Pbca": "$Pbca$", "Cmca": "$Cmca$",
               "Pc": "$Pc$", "beta": "β", "gamma (cubic, rotator)": "γ (cubic, rotator)", "beta (hcp, rotator)": "β (hcp, rotator)"}


def pretty(t):
    """Typography of the free-text method strings stored with the measurements."""
    t = _re.sub(r"(\d(?:\(\d+\))?) A\b", r"\1 Å", t)
    t = t.replace("-102 C", "−102 °C").replace("beta = 94.39 deg", "β = 94.39°")
    t = t.replace("(fit 1/beta = (129.2 - T)/(3 x 0.0334))", "(authors' fit, $\\alpha_V=0.1002/(129.2-T)$ with $T$ in K)")
    t = t.replace("P = 0", "$P=0$")
    return t
yn = lambda s: "no" if str(s) == "True" else "yes"          # column is "equation of state extrapolated?"
meas = json.load(open(os.environ.get("XPH_MEAS", "data/solid_measurements.json")))
refs = meas.get("references", {})


def cite(keys):
    """'a,b' -> '[a], [b]' using the short keys of the reference list."""
    if not keys:
        return ""
    return ", ".join(f"[{k.strip()}]" for k in str(keys).split(",") if k.strip())


out = []

# ---- Table 1: T1 -------------------------------------------------------------------------------------
t1 = rd("t1_density.csv")
best = sorted([r for r in t1 if r.get("closest_to_Tt") == "True"], key=lambda r: -f(r["T_over_Tt"]))
out.append("**Table 1.** Test T1: molar volume of the crystal (cm³/mol). One row per substance: the direct measurement (diffraction or dilatometry) closest to the triple point. Predicted: frozen before the measurements were collected, from the liquid's equation of state and the calorimetric enthalpy of fusion; below the triple point the frozen harmonic isobar is used. Errors are in density. Rows with *yes* in the last column have a reference liquid state outside the validity range of the equation of state.\n")
out.append("| Substance | crystal phase | $T$ (K) | $T/T_t$ | $V_s$ predicted | $V_s$ measured | density error (%) | measurement | source | EOS extrapolated |")
out.append("|---|---|---|---|---|---|---|---|---|---|")
for r in best:
    out.append(f"| {d(r['substance'])} | {SPACE_GROUP.get(r['phase'], r['phase'])} | {num(f(r['T_meas']), 1)} | {num(f(r['T_over_Tt']), 2)} | {num(f(r['V_pred']))} | {num(f(r['V_meas']))} | {pct(f(r['density_error']), 2)} | {pretty(r['method'].split(';')[0])} | {cite(r.get('source'))} | {yn(r['in_eos_range'])} |")

rest = [r for r in t1 if r.get("closest_to_Tt") != "True"]
out.append("\n**Table A1.** Further crystal volumes: measurements further below the triple point (compared with the frozen harmonic isobar, which tests the predicted thermal contraction as well), and two triple-point values that the original authors derived from the Clausius–Clapeyron equation (marked *derived*; not direct measurements).\n")
out.append("| Substance | $T$ (K) | $T/T_t$ | $V_s$ predicted | $V_s$ measured | density error (%) | kind | source | EOS extrapolated |")
out.append("|---|---|---|---|---|---|---|---|---|")
for r in sorted(rest, key=lambda r: (r["substance"], -f(r["T_meas"]))):
    out.append(f"| {d(r['substance'])} | {num(f(r['T_meas']), 1)} | {num(f(r['T_over_Tt']), 2)} | {num(f(r['V_pred']))} | {num(f(r['V_meas']))} | {pct(f(r['density_error']), 2)} | {'derived' if r['kind'] == 'cc' else 'direct'} | {cite(r.get('source'))} | {yn(r['in_eos_range'])} |")

# ---- Table 2: T2 -------------------------------------------------------------------------------------
t2 = rd("t2_transitions.csv")
out.append("\n**Table 2.** Test T2: solid–solid transitions. Predicted volume change from the calorimetric enthalpy of transition and the liquid's line; $dT/dP=T\\Delta V/\\Delta H$. *Route* says where the volume of the high-temperature phase came from. Measured volume changes are direct (x-ray, piston) for ethane and oxygen; for nitrogen and carbon monoxide they were derived by the original authors from the measured transition line, and for neopentane they are derived here from the measured transition line and the calorimetric heat.\n")
out.append("| Substance, transition | $T_{\\mathrm{trs}}$ (K) | $\\Delta H_{\\mathrm{trs}}$ (kJ/mol) | route | $\\Delta V$ predicted (cm³/mol) | $\\Delta V$ measured | error (%) | $dT/dP$ predicted (K/MPa) | sources | EOS extrapolated |")
out.append("|---|---|---|---|---|---|---|---|---|---|")
for r in t2:
    src = cite(",".join(x for x in (r.get("src_calorimetry", ""), r.get("src_volumes", ""), r.get("src_dV", ""), r.get("src_dTdP", "")) if x and x != "unverified"))
    if r.get("src_calorimetry") == "unverified":
        src += " (heat not verified)"
    out.append(f"| {d(r['substance'])}, {r['transition']} | {num(f(r['T_trs']), 2)} | {num(f(r['dH'])/1e3, 3)} | {r['route']} | {num(f(r['dV_pred']))} | {num(f(r['dV_ref']))} | {pct(f(r['error']), 0)} | {num(1e6*f(r['dTdP_pred']), 3)} | {src} | {yn(r.get('in_eos_range', ''))} |")

# ---- Table A2: T3 -------------------------------------------------------------------------------------
t3 = rd("t3_response.csv")
QN = {"KT": ("isothermal bulk modulus $K_T$", 1e-9, "GPa", 2), "KS": ("adiabatic bulk modulus $K_S$", 1e-9, "GPa", 2),
      "alphaV": ("expansion coefficient $\\alpha_V$", 1e3, "$10^{-3}$ K$^{-1}$", 2), "betaV": ("thermal-pressure coefficient $\\beta_V$", 1e-6, "MPa/K", 2)}
out.append("\n**Table A2.** Test T3: stiffness and thermal expansion of the solid. Predicted: the frozen harmonic crystal built on the liquid's functions (constants fixed at the triple point by the enthalpy of fusion; $f$ = 3 for atoms and rotator phases, 5 for linear and 6 for non-linear molecules), evaluated at the temperature of the measurement on the zero-pressure isobar. *Counted* = the reference liquid state lies inside the validity range of the equation of state and the substance was not flagged in advance (krypton, xenon: equations of state fail the corresponding-states check; neon: quantum).\n")
out.append("| Substance | quantity | $T$ (K) | $T/T_t$ | predicted | measured | unit | error (%) | method of measurement | source | counted |")
out.append("|---|---|---|---|---|---|---|---|---|---|---|")
order = {"KS": 0, "KT": 1, "alphaV": 2, "betaV": 3}
for r in sorted(t3, key=lambda r: (order[r["quantity"]], r["counted"] != "True", r["substance"], -f(r["T"]))):
    nm, sc, unit, k = QN[r["quantity"]]
    meth = r.get("method", "").split(";")[0]
    out.append(f"| {d(r['substance'])} | {nm} | {num(f(r['T']), 1)} | {num(f(r['T_over_Tt']), 2)} | {num(sc*f(r['predicted']), k)} | {num(sc*f(r['measured']), k)} | {unit} | {pct(f(r['error']), 0)} | {pretty(meth)} | {cite(r.get('source'))} | {'yes' if r['counted'] == 'True' else 'no'} |")

# ---- Table A3: melting-curve volumes -----------------------------------------------------------------
if os.path.exists(f"{RES}/melting_volumes.json"):
    mv = json.load(open(f"{RES}/melting_volumes.json"))
    out.append("\n**Table A3.** Directly measured molar volumes of the solid along the melting curve under pressure (weighing method, Cheng, Daniels and Crawford [CDC75]) against the melting model of the first paper, compared at the measured pressure. Volumes in cm³/mol.\n")
    out.append("| Substance | $P$ (MPa) | $T_m$ measured (K) | $T_m$ predicted (K) | $V_s$ measured | $V_s$ predicted | density error (%) | $\\Delta V$ measured | $\\Delta V$ predicted | error in $\\Delta V$ (%) |")
    out.append("|---|---|---|---|---|---|---|---|---|---|")
    for name, rows in mv.items():
        for r in rows:
            out.append(f"| {d(name)} | {r['P']/1e6:.0f} | {r['T']:.2f} | {r['T_pred']:.2f} | {r['Vs_meas']:.2f} | {r['Vs_pred']:.2f} | {pct(r['Vs_meas']/r['Vs_pred']-1, 2)} | {r['dV_meas']:.2f} | {r['dV_pred']:.2f} | {pct(r['dV_pred']/r['dV_meas']-1, 0)} |")

# ---- Table 3: isomers --------------------------------------------------------------------------------
iso = json.load(open("results_crossphase/isomers.json"))
out.append("\n**Table 3.** Isomers: nearly the same liquid, very different melting points. Liquid properties from the reference equations of state; melting points and enthalpies of fusion from the CRC Handbook.\n")
out.append("| Family | Isomer | $T_b$ (K) | $T_c$ (K) | liquid volume at $T_b$ (cm³/mol) | $\\Delta H_{\\mathrm{vap}}(T_b)$ (kJ/mol) | $T_m$ (K) | $\\Delta H_{\\mathrm{fus}}$ (kJ/mol) | $T_m/T_c$ |")
out.append("|---|---|---|---|---|---|---|---|---|")
for g in ("C8H10 xylenes", "C5H12 pentanes", "C4H8 butenes", "C4H10 butanes"):
    for n, v in iso.items():
        if v["group"] == g:
            out.append(f"| {g.split(' ', 1)[1]} | {d(n)} | {v['Tb']:.1f} | {v['Tc']:.1f} | {v['Vb']:.1f} | {v['Hvap']/1e3:.2f} | {v['Tm']:.1f} | {num(v['Hfus']/1e3)} | {v['Tm_over_Tc']:.3f} |")

used = set()
for line_ in out:
    used.update(_re.findall(r"\[([A-Za-z]+[0-9]{2})\]", line_))
_dois = json.load(open("data/reference_dois.json")) if os.path.exists("data/reference_dois.json") else {}
_no_doi = {"BS73", "FGS77"}          # the registered titles of these two are garbled; they are cited without a DOI
doi_of = lambda k: f" https://doi.org/{_dois[k]['doi']}" if k in _dois and k not in _no_doi else ""
ref_lines = [f"- **[{k}]** {v}{doi_of(k)}" for k, v in sorted(refs.items(), key=lambda kv: kv[0].lower())]
open(f"{RES}/refs.md", "w").write("\n".join(ref_lines) + "\n")
missing = sorted(k for k in used if k not in refs)
print("reference keys used in tables but not defined:", missing)
text = "\n".join(out) + "\n"
open(f"{RES}/tables.md", "w").write(text)
print(text[:3000])
