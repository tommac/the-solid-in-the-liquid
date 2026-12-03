"""Replay of the second paper ("The Solid in the Liquid") with the Python standard library only
(no numpy, no scipy, no CoolProp, no network).

What it does
  A. Recomputes the results with an independent implementation (anc/purefluid.py, anc/purephase.py) that evaluates
     the liquid equations of state from the published coefficients (data/eos_coefficients_crossphase.json):
       1. the frozen predictions (crystal volume, crystal constant, bulk modulus, expansion, thermal-pressure
          coefficient at the triple point and the zero-pressure isobar) for every solid whose equation of state
          the evaluator implements, against results_crossphase/predictions_frozen.json;
       2. test T1 (crystal volumes), against results_crossphase/t1_density.csv;
       3. test T2 (solid-solid transitions), against results_crossphase/t2_transitions.csv;
       4. test T3 (stiffness and expansion), against results_crossphase/t3_response.csv;
       5. the volumes along the melting curves of nitrogen and methane, against results_crossphase/melting_volumes.json.
     The committed files were produced by different code (CoolProp, numpy, scipy, spline tables).
  B. Recomputes the summary statistics (results_crossphase/summary.json) from the recomputed rows.
  C. Checks that the headline numbers printed in the manuscript follow from those statistics.

Not replayed, and said so in the output: ammonia (its equation of state uses a term type the evaluator does not
implement), the isomer table (needs vapour-liquid equilibria), the two liquid-only diagnostics and the figures.

Exit status 0 if everything agrees, 1 otherwise.     python anc/verify.py
"""
from __future__ import annotations

import csv
import json
import math
import os
import sys
import time

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = HERE
while not os.path.isdir(os.path.join(ROOT, "results_crossphase")):
    parent = os.path.dirname(ROOT)
    if parent == ROOT:
        sys.exit("results_crossphase/ not found above " + HERE)
    ROOT = parent
os.chdir(ROOT)
sys.path.insert(0, HERE)

import purefluid  # noqa: E402
from purephase import Line, interp, linspace, median, NAN  # noqa: E402

TOL_V = 2e-5          # relative, volumes: two implementations of the same equation (spline tables against Newton)
TOL_C1 = 2e-5         # relative, crystal constant
TOL_RESP = 2e-3       # relative, quantities that contain a density derivative (spline derivative against finite difference)
TOL_STATE = 2e-4      # relative, temperature and pressure of the reference state
TOL_ERR = 5e-5        # absolute, relative errors quoted in the tables (a fraction)
TOL_MELT_V = 5e-4     # relative, volumes on the melting curve (the main analysis interpolates a tabulated curve)
TOL_MELT_T = 5e-4     # relative, melting temperature at a given pressure
TOL_STAT = 2e-4       # absolute, summary statistics that are relative errors

failures, notes = [], []
t_start = time.time()
isfin = math.isfinite


def fnum(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return NAN


def check(label, ok, detail=""):
    if not ok:
        failures.append(label + (": " + detail if detail else ""))
    return ok


def close(a, b, rel=0.0, abs_=0.0):
    if not isfin(a) and not isfin(b):
        return True
    if not isfin(a) or not isfin(b):
        return False
    return abs(a - b) <= max(abs_, rel * max(abs(a), abs(b)))


def reldev(a, b):
    if not isfin(a) and not isfin(b):
        return 0.0
    if not isfin(a) or not isfin(b):
        return float("inf")
    return abs(a - b) / max(abs(a), abs(b), 1e-300)


snap = json.load(open("data/eos_coefficients_crossphase.json"))
EOS, NOT_EXPORTED = snap["fluids"], snap.get("not_exported", {})
fro = json.load(open("results_crossphase/predictions_frozen.json"))
SOL = fro["solids"]
meas = json.load(open("data/solid_measurements.json"))
_lines = {}


def line(name, ratio=1.6):
    if (name, ratio) not in _lines:
        _lines[(name, ratio)] = Line(purefluid.Fluid(name, EOS[name]), rho_max_ratio=ratio)
    return _lines[(name, ratio)]


# ======================================================================================================
# A1. frozen predictions
# ======================================================================================================
print("A1. Frozen predictions, recomputed (pure Python) against results_crossphase/predictions_frozen.json")
print("    %-20s %9s %9s %8s   %9s %8s   %8s %8s %8s   isobar" % ("solid", "V_s", "frozen", "rel.dev", "c1/R", "rel.dev", "K_T", "alpha_V", "beta_V"))
REC = {}                      # recomputed predictions per solid
mx = dict(V=0.0, c1=0.0, resp=0.0, state=0.0, iso=0.0)
n_solids = 0
for name, s in SOL.items():
    if name not in EOS:
        notes.append(f"{name}: not replayed ({NOT_EXPORTED.get(name, 'equation of state not in the snapshot')}); its frozen values are taken as committed")
        continue
    ln = line(name)
    f, R, Tt = s["f"], ln.R, ln.Tt
    rs = ln.solid_from_liquid(s["Hfus"])
    ok = check(f"A1 {name}: closure root", isfin(rs))
    if not ok:
        continue
    resp = ln.response(rs, Tt, 0.5 * f * R, P=ln.pt)
    c1 = ln.harmonic_c1(rs, Tt, f, P=ln.pt)
    Ts = linspace(0.45 * Tt, Tt, 23)
    iso, guess = [], rs
    for T in Ts[::-1]:
        r = ln.harmonic_rho(c1, f, T, 0.0, guess=guess)
        iso.append((T, 1e6 / r if isfin(r) else NAN))
        if isfin(r):
            guess = r
    iso = iso[::-1]
    REC[name] = dict(rho_s=rs, V_s=1e6 / rs, c1=c1, iso=iso, in_eos_range=resp["in_range"], resp=resp)
    dV, dc = reldev(1e6 / rs, s["V_s"]), reldev(c1 / R, s["c1_over_R"])
    dresp = max(reldev(resp[k], s[k]) for k in ("KT", "alphaV", "betaV")) if all(isfin(s[k]) for k in ("KT", "alphaV", "betaV")) else 0.0
    dstate = max(reldev(resp["T_ad"], s["T_ref"]), reldev(resp["p_ad"], s["p_ref"]), reldev(resp["gamma"], s["gamma_s"]), reldev(resp["M"], s["M"]))
    diso = max(reldev(a[1], b[1]) for a, b in zip(iso, s["isobar_T_V"]))
    for k, v in (("V", dV), ("c1", dc), ("resp", dresp), ("state", dstate), ("iso", diso)):
        mx[k] = max(mx[k], v)
    check(f"A1 {name}: V_s", dV <= TOL_V, f"{1e6/rs:.6f} against {s['V_s']:.6f}")
    check(f"A1 {name}: c1", dc <= TOL_C1, f"{c1/R:.7f} against {s['c1_over_R']:.7f}")
    check(f"A1 {name}: K_T, alpha_V, beta_V", dresp <= TOL_RESP, f"largest relative deviation {dresp:.1e}")
    check(f"A1 {name}: reference state, gamma, M", dstate <= TOL_RESP, f"largest relative deviation {dstate:.1e}")
    check(f"A1 {name}: isobar", diso <= TOL_V, f"largest relative deviation {diso:.1e}")
    check(f"A1 {name}: in-range flag", bool(resp["in_range"]) == bool(s["in_eos_range"]))
    n_solids += 1
    print("    %-20s %9.4f %9.4f %8.1e   %9.5f %8.1e   %8.1e %8s %8s   %.1e" % (
        name, 1e6 / rs, s["V_s"], dV, c1 / R, dc, reldev(resp["KT"], s["KT"]), "%.1e" % reldev(resp["alphaV"], s["alphaV"]),
        "%.1e" % reldev(resp["betaV"], s["betaV"]), diso))


def isobar_of(name):
    """Zero-pressure isobar of the model crystal: recomputed where possible, committed otherwise (ammonia)."""
    src = REC[name]["iso"] if name in REC else SOL[name]["isobar_T_V"]
    pts = [(T, V) for T, V in src if isfin(V)]
    return [p[0] for p in pts], [p[1] for p in pts]


# ======================================================================================================
# A2. test T1
# ======================================================================================================
print("\nA2. Test T1 (crystal volumes) against results_crossphase/t1_density.csv")
t1_csv = list(csv.DictReader(open("results_crossphase/t1_density.csv")))
t1 = []
for m in meas.get("density", []):
    name = m["substance"]
    if name not in SOL or m.get("phase_role", "melting") != "melting":
        continue
    s = SOL[name]
    T = m["T"]
    Ti, Vi = isobar_of(name)
    if T < min(Ti):
        continue
    Vp = interp(min(T, s["Tt"]), Ti, Vi)
    t1.append(dict(substance=name, T_meas=T, T_over_Tt=T / s["Tt"], V_meas=m["V"], V_pred=Vp, density_error=m["V"] / Vp - 1,
                   in_eos_range=(REC[name]["in_eos_range"] if name in REC else s["in_eos_range"]), kind=m.get("kind", "direct"),
                   replayed=name in REC))
check("A2: number of rows", len(t1) == len(t1_csv), f"{len(t1)} recomputed, {len(t1_csv)} committed")
mx_t1 = 0.0
for a, b in zip(t1, t1_csv):
    lab = f"A2 {a['substance']} at {a['T_meas']} K"
    check(lab + ": row identity", a["substance"] == b["substance"] and close(a["T_meas"], fnum(b["T_meas"]), rel=1e-12))
    d = reldev(a["V_pred"], fnum(b["V_pred"]))
    mx_t1 = max(mx_t1, d)
    check(lab + ": V_pred", d <= TOL_V, f"{a['V_pred']:.6f} against {fnum(b['V_pred']):.6f}")
    check(lab + ": density error", close(a["density_error"], fnum(b["density_error"]), abs_=TOL_ERR))
best = {}
for r in [r for r in t1 if r["kind"] == "direct"]:
    if r["substance"] not in best or r["T_over_Tt"] > best[r["substance"]]["T_over_Tt"]:
        best[r["substance"]] = r
for a, b in zip(t1, t1_csv):
    check(f"A2 {a['substance']} at {a['T_meas']} K: closest-to-triple-point flag",
          (a["kind"] == "direct" and best.get(a["substance"]) is a) == (b["closest_to_Tt"] == "True"))
print(f"    {len(t1)} rows ({sum(1 for r in t1 if r['replayed'])} from the recomputed isobars), largest relative deviation of V_pred {mx_t1:.1e}")

# ======================================================================================================
# A3. test T2
# ======================================================================================================
print("\nA3. Test T2 (solid-solid transitions) against results_crossphase/t2_transitions.csv")
t2_csv = list(csv.DictReader(open("results_crossphase/t2_transitions.csv")))
t2 = []
mx_t2 = 0.0
for m, b in zip(meas.get("transitions", []), t2_csv):
    name = m["substance"]
    ln = line(name, m.get("rho_max_ratio", 1.6))
    T, dH = m["T_trs"], m["dH"]
    row = dict(substance=name, transition=m["label"], V_high_meas=m.get("V_high", NAN), dV_meas=m.get("dV_meas", NAN), dTdP_meas=m.get("dTdP_meas", NAN))
    if isfin(row["V_high_meas"]):
        r_lo = ln.solid_from_solid(1e6 / row["V_high_meas"], dH, T, 0.0)
        row.update(dV_pred_fwd=row["V_high_meas"] - 1e6 / r_lo, in_eos_range=ln.in_eos_range(r_lo))
    if "dH_fus_high" in m and T >= ln.Tt - 10.0:
        r_hi, r_lo = ln.solid_from_liquid(m["dH_fus_high"]), ln.solid_from_liquid(m["dH_fus_high"] + dH)
        row["dV_pred_liq"] = 1e6 / r_hi - 1e6 / r_lo
        row.setdefault("in_eos_range", ln.in_eos_range(r_lo))
    if not isfin(row["V_high_meas"]) and "dV_pred_liq" not in row and name in SOL:
        Ti, Vi = isobar_of(name)
        Vh = interp(T, Ti, Vi)
        r_lo = ln.solid_from_solid(1e6 / Vh, dH, T, 0.0)
        row.update(dV_pred_fwd=Vh - 1e6 / r_lo, in_eos_range=ln.in_eos_range(r_lo))
    row["dV_pred"] = row.get("dV_pred_fwd", row.get("dV_pred_liq", NAN))
    row["dTdP_pred"] = T * row["dV_pred"] * 1e-6 / dH
    dV_cc = row["dTdP_meas"] * dH / T * 1e6 if isfin(row["dTdP_meas"]) else NAN
    row["dV_ref"] = row["dV_meas"] if isfin(row["dV_meas"]) else dV_cc
    row["error"] = row["dV_pred"] / row["dV_ref"] - 1 if isfin(row["dV_ref"]) else NAN
    t2.append(row)
    lab = f"A3 {name}, {m['label']}"
    check(lab + ": row identity", b["substance"] == name and b["transition"] == m["label"])
    d = reldev(row["dV_pred"], fnum(b["dV_pred"]))
    mx_t2 = max(mx_t2, d)
    check(lab + ": volume change", d <= 20 * TOL_V, f"{row['dV_pred']:.5f} against {fnum(b['dV_pred']):.5f} cm3/mol")
    check(lab + ": error", close(row["error"], fnum(b["error"]), abs_=20 * TOL_ERR))
    check(lab + ": in-range flag", bool(row.get("in_eos_range")) == (b["in_eos_range"] == "True"))
    print("    %-16s %-36s dV %.4f (committed %.4f) cm3/mol, dT/dP %.4f K/MPa, error %s" % (
        name, m["label"], row["dV_pred"], fnum(b["dV_pred"]), row["dTdP_pred"] * 1e6, "%+.1f %%" % (100 * row["error"]) if isfin(row["error"]) else "n/a"))

# ======================================================================================================
# A4. test T3
# ======================================================================================================
print("\nA4. Test T3 (stiffness and expansion of the solid) against results_crossphase/t3_response.csv")
t3_csv = list(csv.DictReader(open("results_crossphase/t3_response.csv")))
t3, mx_t3, n_t3 = [], 0.0, 0
recs = [m for m in meas.get("response", []) if m["substance"] in SOL]
check("A4: number of rows", len(recs) == len(t3_csv), f"{len(recs)} records, {len(t3_csv)} committed")
for m, b in zip(recs, t3_csv):
    name, q = m["substance"], m["quantity"]
    s = SOL[name]
    T = m.get("T", s["Tt"])
    lab = f"A4 {name} {q} at {T} K"
    check(lab + ": row identity", b["substance"] == name and b["quantity"] == q and close(T, fnum(b["T"]), rel=1e-12))
    if name not in REC:                                    # ammonia: committed value carried, not replayed
        t3.append(dict(substance=name, quantity=q, error=fnum(b["error"]), counted=b["counted"] == "True", replayed=False))
        continue
    ln = line(name)
    st = ln.harmonic_state(REC[name]["c1"], s["f"], min(T, s["Tt"]), EOS[name]["cp0_at_Tt"] - ln.R, 0.0, guess=REC[name]["rho_s"])
    pred = st.get(q, NAN)
    err = pred / m["value"] - 1 if isfin(pred) else NAN
    counted = bool(st.get("in_range", False)) and name not in ("Krypton", "Xenon", "Neon")
    t3.append(dict(substance=name, quantity=q, error=err, counted=counted, replayed=True))
    d = reldev(pred, fnum(b["predicted"]))
    if isfin(d):
        mx_t3 = max(mx_t3, d)
    n_t3 += 1
    check(lab + ": predicted value", d <= TOL_RESP, f"{pred:.6g} against {fnum(b['predicted']):.6g}")
    check(lab + ": counted flag", counted == (b["counted"] == "True"))
print(f"    {n_t3} rows recomputed, largest relative deviation of the predicted value {mx_t3:.1e}; {len(t3) - n_t3} rows carried as committed")

# ======================================================================================================
# A5. volumes along the melting curves of nitrogen and methane (model of the first paper)
# ======================================================================================================
print("\nA5. Volumes on the melting curve (weighing-method data) against results_crossphase/melting_volumes.json")
mv = json.load(open("results_crossphase/melting_volumes.json"))


def melt_point(fl, cr, clo, P, T_hint, nstep=40):
    """Melting temperature and the two densities at pressure P: march along the predicted coexistence line, then bisect."""
    guess = (fl.rho0, clo["rho_s"])
    T_prev, g_prev = fl.Tt, guess
    dT = (T_hint - fl.Tt) / nstep
    T = fl.Tt
    for _ in range(4 * nstep):
        T += dT
        rl, rs, p = purefluid.coexist(fl, cr, T, guess)
        guess = (rl, rs)
        if p >= P:
            lo, hi, glo = T_prev, T, g_prev
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                rl, rs, pm = purefluid.coexist(fl, cr, mid, glo)
                if pm < P:
                    lo, glo = mid, (rl, rs)
                else:
                    hi = mid
                if hi - lo < 1e-11 * mid:
                    break
            Tm = 0.5 * (lo + hi)
            rl, rs, _ = purefluid.coexist(fl, cr, Tm, glo)
            return Tm, rl, rs
        T_prev, g_prev = T, guess
    raise ArithmeticError("pressure not reached on the predicted melting line")


mx_mv = mx_mt = 0.0
n_mv = 0
for name, rows in mv.items():
    fl = purefluid.Fluid(name, EOS[name])
    clo = purefluid.closure(fl, SOL[name]["Hfus"], rho_max_ratio=1.8)
    if not check(f"A5 {name}: closure", clo.get("status") == "ok", str(clo.get("status"))):
        continue
    cr = purefluid.Crystal(fl, clo, 3)
    for r in rows:
        Tm, rl, rs = melt_point(fl, cr, clo, r["P"], T_hint=max(q["T"] for q in rows) * 1.25)
        dT, dVs, dVf = reldev(Tm, r["T_pred"]), reldev(1e6 / rs, r["Vs_pred"]), reldev(1e6 / rl, r["Vf_pred"])
        mx_mt, mx_mv = max(mx_mt, dT), max(mx_mv, dVs, dVf)
        n_mv += 1
        lab = f"A5 {name} at {r['P']/1e6:.0f} MPa"
        check(lab + ": melting temperature", dT <= TOL_MELT_T, f"{Tm:.4f} against {r['T_pred']:.4f} K")
        check(lab + ": volumes", max(dVs, dVf) <= TOL_MELT_V, f"solid {1e6/rs:.5f} against {r['Vs_pred']:.5f}; liquid {1e6/rl:.5f} against {r['Vf_pred']:.5f}")
print(f"    {n_mv} points, largest relative deviation: melting temperature {mx_mt:.1e}, volumes {mx_mv:.1e}")

# ======================================================================================================
# B. summary statistics
# ======================================================================================================
print("\nB. Summary statistics against results_crossphase/summary.json")
S = json.load(open("results_crossphase/summary.json"))
med_abs = lambda v: median([abs(x) for x in v if isfin(x)])
B_ = list(best.values())
strict = [r for r in B_ if r["T_over_Tt"] >= 0.985]
near = [r for r in B_ if r["T_over_Tt"] >= 0.90]
e = lambda rows: [r["density_error"] for r in rows]
mine = {
    "T1.n_direct_substances": len(B_),
    "T1.median_abs_strict_in_range": med_abs(e([r for r in strict if r["in_eos_range"]])),
    "T1.median_abs_near_in_range": med_abs(e([r for r in near if r["in_eos_range"]])),
    "T1.median_abs_near_all": med_abs(e(near)),
    "T1.max_abs_near_all": max(abs(x) for x in e(near)),
    "T1.median_abs_all_substances": med_abs(e(B_)),
    "T1.median_abs_all_in_range": med_abs(e([r for r in B_ if r["in_eos_range"]])),
    "T1.n_all_in_range": len([r for r in B_ if r["in_eos_range"]]),
}
tested = [r for r in t2 if isfin(r["error"])]
mine.update({
    "T2.n": len(t2), "T2.n_tested": len(tested),
    "T2.median_abs_all": med_abs([r["error"] for r in tested]),
    "T2.median_abs_primary": med_abs([r["error"] for r in tested if r.get("in_eos_range")]),
    "T2.n_primary": len([r for r in tested if r.get("in_eos_range")]),
})
cnt = [r for r in t3 if r["counted"]]
by = lambda q, rows: [r["error"] for r in rows if r["quantity"] == q]
mine.update({
    "T3.n": len(t3), "T3.n_counted": len(cnt),
    "T3.median_abs_alpha_counted": med_abs(by("alphaV", cnt)), "T3.n_alpha_counted": len(by("alphaV", cnt)),
    "T3.median_abs_KT_counted": med_abs(by("KT", cnt)), "T3.n_KT_counted": len(by("KT", cnt)),
    "T3.median_abs_KS_counted": med_abs(by("KS", cnt)), "T3.n_KS_counted": len(by("KS", cnt)),
    "T3.median_abs_stiffness_counted": med_abs(by("KT", cnt) + by("KS", cnt)),
    "T3.median_abs_betaV_counted": med_abs(by("betaV", cnt)),
    "T3.median_abs_all": med_abs([r["error"] for r in t3]),
})
mx_stat = 0.0
for key, val in mine.items():
    sec, k = key.split(".")
    ref = S[sec][k]
    if isinstance(val, int):
        check(f"B {key}", val == ref, f"{val} against {ref}")
    else:
        mx_stat = max(mx_stat, abs(val - ref))
        check(f"B {key}", abs(val - ref) <= TOL_STAT, f"{val:.6f} against {ref:.6f}")
check("B T3.counted_substances", sorted({r["substance"] for r in cnt}) == S["T3"]["counted_substances"])
for r in tested:
    k = r["substance"] + ", " + r["transition"]
    check(f"B T2.errors[{k}]", abs(r["error"] - S["T2"]["errors"][k]) <= 20 * TOL_ERR)
print(f"    {len(mine)} statistics recomputed, largest absolute deviation {mx_stat:.1e}")

# ======================================================================================================
# C. headline numbers of the manuscript
# ======================================================================================================
print("\nC. Headline numbers printed in the manuscript (paper2/paper2.md)")
text = open("paper2/paper2.md", encoding="utf-8").read()
pc = lambda x, k=1: f"{100 * abs(x):.{k}f}"
t2e = {r["substance"] + ", " + r["transition"]: r for r in t2}
ks = {(r["substance"]): r["error"] for r in t3 if r["quantity"] == "KS"}
headline = [
    ("median density error, 16 substances", f"median error of {pc(mine['T1.median_abs_all_substances'])} % over 16 substances"),
    ("strict reading of T1", f"Their median, {pc(mine['T1.median_abs_strict_in_range'])} %"),
    ("wider reading of T1", f"their median error is {pc(mine['T1.median_abs_near_in_range'])} %"),
    ("number of substances in T1", f"{mine['T1.n_direct_substances']} substances with direct measurements"),
    ("ethane volume step", f"{t2e['Ethane, ordered → plastic I']['dV_pred']:.2f} cm³/mol between the two crystals"),
    ("ethane with the other heats", f"the prediction is {t2e[chr(69) + 'thane, ordered → plastic I (Roder' + chr(39) + 's heats)']['dV_pred']:.2f}"),
    ("neopentane volume change", f"against a predicted {t2e['Neopentane, II → plastic I']['dV_pred']:.2f}"),
    ("oxygen volume change", f"and the prediction {t2e['Oxygen, β → γ (plastic)']['dV_pred']:.2f}"),
    ("nitrogen volume change", f"the prediction is {t2e['Nitrogen, α → β (plastic)']['dV_pred']:.2f} cm³/mol"),
    ("carbon monoxide volume change", f"the prediction is {t2e['CarbonMonoxide, α → β (plastic)']['dV_pred']:.2f} against"),
    ("cyclohexane prediction", f"{t2e['CycloHexane, II → plastic I']['dV_pred']:.1f} cm³/mol and {t2e['CycloHexane, II → plastic I']['dTdP_pred'] * 1e6:.2f} K/MPa"),
    ("T2 primary-set errors", f"{pc(t2e['Ethane, ordered → plastic I']['error'], 0)} % for ethane and {pc(t2e['Nitrogen, α → β (plastic)']['error'], 0)} % for nitrogen"),
    ("argon adiabatic modulus", f"+{pc(ks['Argon'], 0)} % (argon)"),
    ("methane adiabatic modulus", f"+{pc(ks['Methane'], 0)} % (methane)"),
    ("nitrogen adiabatic modulus", f"−{pc(ks['Nitrogen'], 0)} % (nitrogen)"),
]
n_head = 0
for label, needle in headline:
    n_head += 1
    check(f"C {label}", needle in text, f"not found in the manuscript: '{needle}'")
print(f"    {n_head} statements checked")

# ======================================================================================================
print("\nNot replayed")
for n in notes:
    print("   ", n)
print("    the isomer table (needs vapour-liquid equilibria), the two liquid-only diagnostics, the rare-gas comparison in reduced units and the figures")
print("\nSummary")
print(f"    frozen predictions recomputed for {n_solids} solids: largest relative deviation, volume {mx['V']:.1e}, crystal constant {mx['c1']:.1e}, "
      f"K_T/alpha_V/beta_V {mx['resp']:.1e}, isobar {mx['iso']:.1e}")
print(f"    T1 {len(t1)} rows; T2 {len(t2)} rows; T3 {n_t3} rows recomputed; melting-curve volumes {n_mv} points")
print(f"    headline: density, median error over {mine['T1.n_direct_substances']} substances {100*mine['T1.median_abs_all_substances']:.1f} %; "
      f"transitions, primary set median {100*mine['T2.median_abs_primary']:.0f} % (as committed), all {100*mine['T2.median_abs_all']:.0f} %; "
      f"adiabatic modulus, counted rows median {100*mine['T3.median_abs_KS_counted']:.0f} %")
print(f"    run time {time.time() - t_start:.1f} s")
if failures:
    print(f"\n[FAILED] {len(failures)} check(s) did not pass:")
    for f_ in failures[:60]:
        print("   -", f_)
    sys.exit(1)
print(f"\n[OK] the-solid-in-the-liquid: independent pure-Python replay reproduces the frozen predictions ({n_solids} solids), "
      f"test T1 ({len(t1)} rows), test T2 ({len(t2)} transitions), test T3 ({n_t3} rows), the melting-curve volumes ({n_mv} points), "
      f"the summary statistics ({len(mine)}) and {n_head} headline statements of the manuscript.")
