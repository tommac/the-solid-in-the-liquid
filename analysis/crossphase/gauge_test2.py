"""Gauge test for second-derivative quantities (liquid only, no solid data).
At the frozen predicted crystal density and the triple-point temperature, evaluate gamma, the line modulus M and
K_sigma = gamma*(rho*M + P) with reference adiabats started from saturated liquid at 1.0, 1.1, 1.2, 1.3 T_t.
Under exact hidden scale invariance all four agree; the spread is the theory's own error estimate."""
import json
import numpy as np
import CoolProp.CoolProp as CP
from xphase import Line

fro = json.load(open("results_crossphase/predictions_frozen.json"))["solids"]
out = {}
print(f'{"substance":16s} | gamma at rho_s (4 gauges)        | M kJ/mol (4 gauges)             | K_sigma GPa (4 gauges)          | spread gamma, M, K_sigma (%)')
for name in ("Argon", "Neon", "Nitrogen", "Methane", "CycloHexane", "Ethane", "n-Propane", "Methanol", "Acetone", "Xenon", "Krypton", "CarbonDioxide", "Benzene", "Ammonia", "Ethylene"):
    if name == "Ethane":
        base = Line(name, 1.6, 240); rs = base.solid_from_liquid(2720.0)
    else:
        base = Line(name, 1.6, 240); rs = 1e6 / fro[name]["V_s"]
    G, M, K = [], [], []
    for k in (1.0, 1.1, 1.2, 1.3):
        try:
            if k == 1.0:
                ln = base
            else:
                T0 = base.Tt * k; base.liq.AS.update(CP.QT_INPUTS, 0, T0); ln = Line(name, 1.6, 240, start=(base.liq.AS.rhomolar(), T0))
            g = ln.gamma(rs); m = ln.M(rs, base.Tt, base.pt)
            G.append(g); M.append(m / 1e3); K.append(g * (rs * m + base.pt) / 1e9)
        except Exception:
            G.append(float("nan")); M.append(float("nan")); K.append(float("nan"))
    sp = lambda v: 100 * (np.nanmax(v) - np.nanmin(v)) / np.nanmean(v)
    out[name] = dict(gamma=G, M=M, K_sigma=K, spread=dict(gamma=sp(G), M=sp(M), K_sigma=sp(K)))
    f4 = lambda v, w: " ".join(f"{x:{w}.2f}" for x in v)
    print(f"{name:16s} | {f4(G, 7)} | {f4(M, 7)} | {f4(K, 7)} | {sp(G):5.1f} {sp(M):5.1f} {sp(K):5.1f}")
json.dump(out, open("results_crossphase/gauge_test2.json", "w"), indent=1)
