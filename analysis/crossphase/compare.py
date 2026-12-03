"""Compare the frozen predictions with measured solid properties.

Reads   results_crossphase/predictions_frozen.json   (written before any measured value was seen)
        data/solid_measurements.json                 (measured values, each with its source; curated by hand
                                                      from data/literature/*.md after checking the sources)
Writes  results_crossphase/t1_density.csv, t2_transitions.csv, t3_response.csv, summary.json

Nothing is fitted.  The only numbers that move from the measurement file to the prediction side are the ones
the pre-registration allows: transition temperatures and enthalpies, solid heat capacities, and, for a
solid-solid transition, the measured volume of ONE of the two phases.
"""
import csv
import json
import math
import os

import numpy as np

from xphase import Line, caloric_response, latent_heat_integral

OUT = os.environ.get("XPH_OUT", "results_crossphase")
fro = json.load(open("results_crossphase/predictions_frozen.json"))
meas = json.load(open(os.environ.get("XPH_MEAS", "data/solid_measurements.json")))
SOL = fro["solids"]
_lines = {}


def line(name, ratio=1.6):
    if name not in _lines:
        _lines[name] = Line(name, rho_max_ratio=ratio, n=320)
    return _lines[name]


def write(rows, name):
    if not rows:
        return
    keys = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(f"{OUT}/{name}", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def med_abs(v):
    v = np.array([x for x in v if np.isfinite(x)])
    return float(np.median(np.abs(v))) if len(v) else float("nan")


summary = {}

# ---------------------------------------------------------------------------------------------------------
# T1  crystal density, direct measurements
# ---------------------------------------------------------------------------------------------------------
t1 = []
for m in meas.get("density", []):
    name = m["substance"]
    if name not in SOL or m.get("phase_role", "melting") != "melting":
        continue
    s = SOL[name]
    T = m["T"]
    at_tp = T >= 0.985 * s["Tt"]
    # frozen zero-pressure isobar of the harmonic crystal; it ends at the closure volume V_s(T_t)
    Ti = np.array([p[0] for p in s["isobar_T_V"]]); Vi = np.array([p[1] for p in s["isobar_T_V"]])
    ok = np.isfinite(Vi)
    if T < Ti[ok].min():
        continue
    Vp = float(np.interp(min(T, s["Tt"]), Ti[ok], Vi[ok]))
    route = "closure at T_t" if at_tp else "harmonic isobar"
    t1.append(dict(substance=name, phase=s["phase"], T_meas=T, T_over_Tt=T / s["Tt"], V_meas=m["V"], V_pred=Vp, route=route,
                   density_error=m["V"] / Vp - 1, in_eos_range=s["in_eos_range"], x_pred=1 - Vp / s["V_l"] if at_tp else float("nan"),
                   x_meas=1 - m["V"] / s["V_l"] if at_tp else float("nan"), kind=m.get("kind", "direct"),
                   method=m.get("method", ""), source=m.get("source", ""), url=m.get("url", ""), note=m.get("note", "")))
direct = [r for r in t1 if r["kind"] == "direct"]
best = {}
for r in direct:                                   # one row per substance: the measurement closest to the triple point
    if r["substance"] not in best or r["T_over_Tt"] > best[r["substance"]]["T_over_Tt"]:
        best[r["substance"]] = r
for r in t1:
    r["closest_to_Tt"] = bool(r["kind"] == "direct" and best.get(r["substance"]) is r)
write(t1, "t1_density.csv")
B = list(best.values())
strict = [r for r in B if r["T_over_Tt"] >= 0.985]
near = [r for r in B if r["T_over_Tt"] >= 0.90]
e = lambda rows: [r["density_error"] for r in rows]
summary["T1"] = dict(
    n_direct_substances=len(B),
    strict_in_range={r["substance"]: r["density_error"] for r in strict if r["in_eos_range"]},
    strict_all={r["substance"]: r["density_error"] for r in strict},
    median_abs_strict_in_range=med_abs(e([r for r in strict if r["in_eos_range"]])),
    near_in_range={r["substance"]: r["density_error"] for r in near if r["in_eos_range"]},
    near_all={r["substance"]: r["density_error"] for r in near},
    median_abs_near_in_range=med_abs(e([r for r in near if r["in_eos_range"]])),
    median_abs_near_all=med_abs(e(near)), max_abs_near_all=max(abs(x) for x in e(near)),
    median_abs_all_substances=med_abs(e(B)), median_abs_all_in_range=med_abs(e([r for r in B if r["in_eos_range"]])),
    n_all_in_range=len([r for r in B if r["in_eos_range"]]), pass_mark=0.015)

# ---------------------------------------------------------------------------------------------------------
# T2  solid-solid transitions
# ---------------------------------------------------------------------------------------------------------
t2 = []
for m in meas.get("transitions", []):
    name = m["substance"]
    ln = line(name, m.get("rho_max_ratio", 1.6))
    T, dH = m["T_trs"], m["dH"]
    row = dict(substance=name, transition=m["label"], T_trs=T, T_over_Tt=T / ln.Tt, dH=dH,
               V_high_meas=m.get("V_high", float("nan")), V_low_meas=m.get("V_low", float("nan")),
               dV_meas=m.get("dV_meas", float("nan")), dTdP_meas=m.get("dTdP_meas", float("nan")))
    # (a) forward: measured volume of the high-temperature phase -> low-temperature phase
    if np.isfinite(row["V_high_meas"]):
        r_hi = 1e6 / row["V_high_meas"]
        r_lo = ln.solid_from_solid(r_hi, dH, T, 0.0)
        row.update(V_low_pred=1e6 / r_lo, dV_pred_fwd=row["V_high_meas"] - 1e6 / r_lo,
                   in_eos_range=bool(ln.in_eos_range(r_lo)), T_ref=ln.T_ad(r_lo), p_ref=ln.p_ad(r_lo),
                   heat_check=latent_heat_integral(ln, r_lo, r_hi, T, 0.0) if np.isfinite(r_lo) else float("nan"))
        row["dTdP_pred_fwd"] = T * row["dV_pred_fwd"] * 1e-6 / dH
    # (b) reverse: measured volume of the low-temperature phase -> high-temperature phase
    if np.isfinite(row["V_low_meas"]):
        r_lo = 1e6 / row["V_low_meas"]
        r_hi = ln.solid_from_solid(r_lo, -dH, T, 0.0)
        row.update(V_high_pred=1e6 / r_hi, dV_pred_rev=1e6 / r_hi - row["V_low_meas"])
        row["dTdP_pred_rev"] = T * row["dV_pred_rev"] * 1e-6 / dH
        row.setdefault("in_eos_range", bool(ln.in_eos_range(r_lo)))
    # (c) no measured volume at all: both phases from the liquid, by the summed heats (transitions near T_t)
    if "dH_fus_high" in m and T >= ln.Tt - 10.0:
        r_hi = ln.solid_from_liquid(m["dH_fus_high"]); r_lo = ln.solid_from_liquid(m["dH_fus_high"] + dH)
        row.update(V_high_from_liquid=1e6 / r_hi, V_low_from_liquid=1e6 / r_lo, dV_pred_liq=1e6 / r_hi - 1e6 / r_lo)
        row["dTdP_pred_liq"] = T * row["dV_pred_liq"] * 1e-6 / dH
        row.setdefault("in_eos_range", bool(ln.in_eos_range(r_lo)))
        row.update(T_ref=ln.T_ad(r_lo), p_ref=ln.p_ad(r_lo))
    # (d) no measured volume and far below T_t: the high-temperature phase from the frozen harmonic isobar
    if not np.isfinite(row["V_high_meas"]) and "dV_pred_liq" not in row and name in SOL:
        s = SOL[name]
        Ti = np.array([p[0] for p in s["isobar_T_V"]]); Vi = np.array([p[1] for p in s["isobar_T_V"]]); ok = np.isfinite(Vi)
        Vh = float(np.interp(T, Ti[ok], Vi[ok]))
        r_lo = ln.solid_from_solid(1e6 / Vh, dH, T, 0.0)
        row.update(V_high_model=Vh, V_low_pred=1e6 / r_lo, dV_pred_fwd=Vh - 1e6 / r_lo, in_eos_range=bool(ln.in_eos_range(r_lo)),
                   T_ref=ln.T_ad(r_lo), p_ref=ln.p_ad(r_lo))
        row["dTdP_pred_fwd"] = T * row["dV_pred_fwd"] * 1e-6 / dH
    # one headline prediction per transition: measured-volume route if available, else from-liquid, else model isobar
    row["dV_pred"] = row.get("dV_pred_fwd", row.get("dV_pred_liq", float("nan")))
    row["route"] = "measured volume of the high-T phase" if np.isfinite(row["V_high_meas"]) else ("both phases from the liquid (summed heats)" if "dV_pred_liq" in row else "high-T phase from the frozen model")
    row["dTdP_pred"] = T * row["dV_pred"] * 1e-6 / dH
    row["dV_meas_cc"] = row["dTdP_meas"] * dH / T * 1e6 if np.isfinite(row["dTdP_meas"]) else float("nan")
    row["dV_ref"] = row["dV_meas"] if np.isfinite(row["dV_meas"]) else row["dV_meas_cc"]
    row["error"] = row["dV_pred"] / row["dV_ref"] - 1 if np.isfinite(row["dV_ref"]) else float("nan")
    row["dV_from_meas_volumes"] = row["V_high_meas"] - row["V_low_meas"] if np.isfinite(row["V_high_meas"]) and np.isfinite(row["V_low_meas"]) else float("nan")
    row["dTdP_from_meas_dV"] = T * row["dV_meas"] * 1e-6 / dH if np.isfinite(row["dV_meas"]) else float("nan")
    for k in ("src_calorimetry", "src_volumes", "src_dV", "src_dTdP", "note"):
        row[k] = m.get(k, "")
    t2.append(row)
write(t2, "t2_transitions.csv")


tested = [r for r in t2 if np.isfinite(r["error"])]
summary["T2"] = dict(
    n=len(t2), n_tested=len(tested), errors={r["substance"] + ", " + r["transition"]: r["error"] for r in tested},
    in_range={r["substance"] + ", " + r["transition"]: bool(r.get("in_eos_range")) for r in tested},
    median_abs_all=med_abs([r["error"] for r in tested]),
    median_abs_primary=med_abs([r["error"] for r in tested if r.get("in_eos_range")]),
    n_primary=len([r for r in tested if r.get("in_eos_range")]), pass_mark=0.25)

# ---------------------------------------------------------------------------------------------------------
# T3  thermal expansion and stiffness of the solid
#     measurement records: {substance, T, quantity in (KT, KS, alphaV, betaV), value (SI), source, ...}
#     prediction: the frozen harmonic crystal (c1 fixed at the triple point by the heat of fusion; f by class),
#     evaluated at the temperature of the measurement on the zero-pressure isobar.
# ---------------------------------------------------------------------------------------------------------
from xphase import harmonic_state

t3 = []
EXCL2 = {"Krypton", "Xenon"}       # second derivatives not counted (pre-registration, addendum 1)
for m in meas.get("response", []):
    name = m["substance"]
    if name not in SOL:
        continue
    s = SOL[name]
    ln = line(name)
    T = m.get("T", s["Tt"])
    st = harmonic_state(ln, s["c1_over_R"] * ln.R, s["f"], min(T, s["Tt"]), 0.0, guess=1e6 / s["V_s"])
    q = m["quantity"]
    pred = st.get({"KT": "KT", "KS": "KS", "alphaV": "alphaV", "betaV": "betaV"}[q], float("nan"))
    row = dict(substance=name, phase=s["phase"], T=T, T_over_Tt=T / s["Tt"], quantity=q, measured=m["value"], predicted=pred,
               error=pred / m["value"] - 1 if np.isfinite(pred) else float("nan"), f=s["f"], gamma=st.get("gamma", float("nan")),
               in_eos_range=bool(st.get("in_range", False)), V_pred=st.get("V", float("nan")),
               counted=bool(st.get("in_range", False)) and name not in EXCL2 and name != "Neon",
               method=m.get("method", ""), source=m.get("source", ""), note=m.get("note", ""))
    # caloric route where a calorimetric heat capacity of the solid at this temperature is supplied
    if "cp" in m and np.isfinite(st.get("rho", float("nan"))):
        cal = caloric_response(ln, st["rho"], min(T, s["Tt"]), m["cp"], P=0.0)
        cv = cal["cp_ig"] - ln.R + cal["cv_res"]
        cal["KS"] = cal["KT"] + T * (1 / st["rho"]) * cal["betaV"] ** 2 / cv
        row.update(cp=m["cp"], predicted_caloric=cal[{"KT": "KT", "KS": "KS", "alphaV": "alphaV", "betaV": "betaV"}[q]], cv_res_over_R=cal["cv_res"] / ln.R)
        row["error_caloric"] = row["predicted_caloric"] / m["value"] - 1
    t3.append(row)
write(t3, "t3_response.csv")
cnt = [r for r in t3 if r["counted"]]
by = lambda q, rows: [r["error"] for r in rows if r["quantity"] == q]
summary["T3"] = dict(
    n=len(t3), n_counted=len(cnt), counted_substances=sorted({r["substance"] for r in cnt}),
    median_abs_alpha_counted=med_abs(by("alphaV", cnt)), n_alpha_counted=len(by("alphaV", cnt)),
    median_abs_KT_counted=med_abs(by("KT", cnt)), n_KT_counted=len(by("KT", cnt)),
    median_abs_KS_counted=med_abs(by("KS", cnt)), n_KS_counted=len(by("KS", cnt)),
    median_abs_stiffness_counted=med_abs(by("KT", cnt) + by("KS", cnt)),
    median_abs_betaV_counted=med_abs(by("betaV", cnt)),
    median_abs_all=med_abs([r["error"] for r in t3]), pass_alpha=0.25, pass_KT=0.30)
json.dump(summary, open(f"{OUT}/summary.json", "w"), indent=1)

# ---------------------------------------------------------------------------------------------------------
if __name__ == "__main__":
    print("T1  crystal density")
    for r in t1:
        print(f"  {r['substance']:16s} T={r['T_meas']:7.2f} ({r['T_over_Tt']:.3f} Tt)  V_meas={r['V_meas']:7.2f}  V_pred={r['V_pred']:7.2f}  density error={100*r['density_error']:+5.2f}%  {r['route']:16s} inEOS={r['in_eos_range']}  [{r['kind']}]")
    for k, v in summary["T1"].items():
        print("     ", k, "=", ({a: round(b, 4) for a, b in v.items()} if isinstance(v, dict) else (round(v, 4) if isinstance(v, float) else v)))
    print("T2  solid-solid transitions")
    for r in t2:
        g = lambda k: r.get(k, float("nan"))
        print(f"  {r['substance']:14s} {r['transition']:34s} T={r['T_trs']:7.2f} dH={r['dH']:6.0f}  dV pred={g('dV_pred'):5.2f}  meas={g('dV_ref'):5.2f}  error={100*g('error'):+5.0f}%   V_low pred/meas={g('V_low_pred'):6.2f}/{g('V_low_meas'):6.2f}"
              f"  dT/dP pred={g('dTdP_pred')*1e6:.3f} K/MPa  inEOS={g('in_eos_range')}  ref {g('T_ref'):.0f} K {g('p_ref')/1e6:.0f} MPa  [{r['route']}]")
    print("  ", {k: v for k, v in summary["T2"].items() if not isinstance(v, dict)})
    print("  ", summary["T2"]["errors"])
    print("T3  response of the solid (frozen harmonic crystal at the temperature of the measurement)")
    for r in t3:
        sc = {"KT": 1e-9, "KS": 1e-9, "alphaV": 1e3, "betaV": 1e-6}[r["quantity"]]
        extra = f"  caloric: {r['predicted_caloric']*sc:6.3f} ({100*r['error_caloric']:+.0f}%)" if "predicted_caloric" in r else ""
        print(f"  {r['substance']:14s} {r['quantity']:6s} T={r['T']:7.2f} ({r['T_over_Tt']:.3f} Tt)  pred={r['predicted']*sc:6.3f}  meas={r['measured']*sc:6.3f}  error={100*r['error']:+5.0f}%  counted={r['counted']}{extra}   [{r['source']}]")
    print("  ", summary["T3"])
