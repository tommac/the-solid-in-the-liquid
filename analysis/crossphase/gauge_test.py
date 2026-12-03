"""Gauge test.  Under exact hidden scale invariance the predictions do not depend on WHICH liquid adiabat is
used as the reference.  Here the reference adiabat is started from saturated-liquid states at higher
temperatures than the triple point; the spread of the predicted crystal volume measures how well the
liquid alone satisfies the premise (no solid data involved)."""
import csv, json
import numpy as np
import CoolProp.CoolProp as CP
from chemicals.phase_change import Hfus
from xphase import Line

raw = {r["name"]: r for r in csv.DictReader(open("data/triple_point_table_raw.csv"))}
out = {}
print(f'{"substance":16s} ' + " ".join(f"{'T0/Tt='+str(k):>12s}" for k in (1.0, 1.1, 1.2, 1.3)) + "   spread of V_s (%)   (ref-state T, p for the hottest start)")
for name in ("Argon", "Nitrogen", "Methane", "Ethane", "n-Propane", "CycloHexane", "CarbonDioxide", "Benzene", "Ethylene", "Ammonia", "Xenon", "Krypton"):
    H = Hfus(raw[name]["cas"], method="CRC")
    base = Line(name, 1.6, 240)
    vals, last = [], None
    for k in (1.0, 1.1, 1.2, 1.3):
        T0 = base.Tt * k
        try:
            base.liq.AS.update(CP.QT_INPUTS, 0, T0); r0 = base.liq.AS.rhomolar()
            ln = Line(name, 1.6, 240, start=(r0, T0)) if k > 1.0 else base
            rs = ln.solid_from_liquid(H)       # the triple-point liquid's energy and the calorimetric heat are unchanged
            vals.append(1e6 / rs); last = (ln.T_ad(rs), ln.p_ad(rs) / 1e6)
        except Exception as e:
            vals.append(float("nan"))
    v = np.array(vals); ok = v[np.isfinite(v)]
    out[name] = vals
    print(f"{name:16s} " + " ".join(f"{x:12.3f}" for x in vals) + f"   {100*(ok.max()-ok.min())/ok.mean():6.2f}            ({last[0]:.0f} K, {last[1]:.0f} MPa)")
json.dump(out, open("results_crossphase/gauge_test.json", "w"), indent=1)
