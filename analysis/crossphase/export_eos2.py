"""Snapshot of the published equation-of-state coefficients used by the second paper, written to
data/eos_coefficients_crossphase.json.  The dependency-free replay (paper2/anc/verify.py) evaluates this snapshot
with the Python standard library only.

Coefficients are copied unchanged from the fluid files of CoolProp (MIT licence), which reproduce the original
publications.  For each fluid the snapshot also records the ideal-gas isobaric heat capacity at the triple point,
which the adiabatic bulk modulus of the model crystal needs.  Run:  .venv/bin/python analysis/crossphase/export_eos2.py
"""
import json
import sys

import CoolProp
import CoolProp.CoolProp as CP
from CoolProp.CoolProp import get_fluid_param_string

sys.path.insert(0, "paper2/anc")
SUPPORTED = {"ResidualHelmholtzPower", "ResidualHelmholtzExponential", "ResidualHelmholtzDoubleExponential",
             "ResidualHelmholtzGaussian", "ResidualHelmholtzNonAnalytic"}
fro = json.load(open("results_crossphase/predictions_frozen.json"))
names = sorted(set(fro["solids"]) | {"Ethane"})
out = {"_source": f"CoolProp {CoolProp.__version__} fluid files (JSON); the original publications are cited in the paper",
       "fluids": {}, "not_exported": {}}
for name in names:
    j = json.loads(get_fluid_param_string(name, "JSON"))[0]
    eos = j["EOS"][0]
    kinds = sorted({t["type"] for t in eos["alphar"]})
    if not set(kinds) <= SUPPORTED:
        out["not_exported"][name] = "term types not implemented by the dependency-free evaluator: " + ", ".join(k for k in kinds if k not in SUPPORTED)
        continue
    AS = CP.AbstractState("HEOS", name)
    Tt = AS.Ttriple()
    AS.update(CP.QT_INPUTS, 0, Tt)
    rec = dict(eos_ref=eos.get("BibTeX_EOS", ""), R=eos["gas_constant"], T_reducing=eos["STATES"]["reducing"]["T"],
               rho_reducing=eos["STATES"]["reducing"]["rhomolar"], alphar=eos["alphar"], Tt=Tt, pt=AS.p(), rho_l_triple=AS.rhomolar(),
               p_max=AS.pmax(), T_max=AS.Tmax(), melting_line=None)
    rec["cp0_at_Tt"] = AS.cp0molar()
    out["fluids"][name] = rec
json.dump(out, open("data/eos_coefficients_crossphase.json", "w"), indent=1)
print("wrote data/eos_coefficients_crossphase.json:", len(out["fluids"]), "fluids;", "not exported:", out["not_exported"])
