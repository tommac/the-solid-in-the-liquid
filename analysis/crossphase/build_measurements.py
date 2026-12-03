"""Assemble data/solid_measurements.json from the values collected in data/literature/*.md and from published
abstracts (retrieved through the open Crossref / OpenAlex indexes with find_abstract.py).  Every number carries
the key of its source; conversions are done here, in the open, and nowhere else.

Run:  .venv/bin/python analysis/crossphase/build_measurements.py
"""
import json
import numpy as np

N_A = 6.02214076e23
REF = {
 "And72": "M. S. Anderson, Experimental equations of state for solid neon, argon, krypton, and xenon, thesis, Iowa State University; Ames Laboratory report IS-T-537 (1972), https://www.osti.gov/biblio/4658659. Journal version: M. S. Anderson and C. A. Swenson, J. Phys. Chem. Solids 36, 145 (1975).",
 "Sch73": "L. A. Schwalbe, Equilibrium vacancy concentration measurements in solid argon, thesis, University of Illinois; report COO-1198-996 (1973), https://www.osti.gov/biblio/4365972.",
 "GS74": "S. Gewurtz and B. P. Stoicheff, Elastic constants of argon single crystals determined by Brillouin scattering, Phys. Rev. B 10, 3487 (1974).",
 "LJMS76": "D. Landheer, H. E. Jackson, R. A. McLaren and B. P. Stoicheff, Elastic constants of krypton single crystals determined by Brillouin scattering, Phys. Rev. B 13, 888 (1976).",
 "GS71": "W. S. Gornall and B. P. Stoicheff, Determination of the elastic constants of xenon single crystals by Brillouin scattering, Phys. Rev. B 4, 4518 (1971).",
 "MKLS75": "R. A. McLaren, H. Kiefte, D. Landheer and B. P. Stoicheff, Elastic constants of neon single crystals determined by Brillouin scattering, Phys. Rev. B 11, 1705 (1975).",
 "KC76": "H. Kiefte and M. J. Clouter, Brillouin scattering in single crystals of beta-nitrogen: determination of the elastic constants in the triple point, J. Chem. Phys. 64, 1816 (1976).",
 "KC75": "H. Kiefte and M. J. Clouter, Brillouin scattering in single crystals of gamma-oxygen: determination of the elastic constants at the triple point, J. Chem. Phys. 62, 4780 (1975).",
 "GKC79": "P. H. Gammon, H. Kiefte and M. J. Clouter, Brillouin scattering in single crystals of beta-carbon monoxide: determination of the elastic constants at the triple point, J. Chem. Phys. 70, 810 (1979).",
 "AKC89": "V. Askarpour, H. Kiefte and M. J. Clouter, Elastic constants of alpha-CO by Brillouin spectroscopy, J. Chem. Phys. 90, 7014 (1989).",
 "RS82": "S. C. Rand and B. P. Stoicheff, Elastic and photo-elastic constants of CH4 and CD4 obtained by Brillouin scattering, Can. J. Phys. 60, 287 (1982).",
 "KBPC85": "H. Kiefte, S. W. Breckon, R. Penney and M. J. Clouter, Elastic constants of ammonia by Brillouin spectroscopy, J. Chem. Phys. 83, 4738 (1985).",
 "AKC78": "S. F. Ahmad, H. Kiefte and M. J. Clouter, Brillouin scattering in single crystals of plastic cyclohexane, J. Chem. Phys. 69, 5468 (1978).",
 "Marx82": "S. V. Marx, Elastic constants of plastic crystals by Schaefer-Bergmann scattering: crystalline cyclohexane and deuteromethane, Ph.D. thesis, University of Illinois at Urbana-Champaign (1982), https://hdl.handle.net/2142/77349 (abstract).",
 "HEW64": "J. C. W. Heseltine, D. W. Elliott and O. B. Wilson, Elastic constants of single-crystal benzene, J. Chem. Phys. 40, 2584 (1964).",
}


def K_cubic(c11, c12):
    return (c11 + 2 * c12) / 3.0


def K_reuss(C):
    """Bulk modulus under hydrostatic stress (Reuss) from the 3x3 block of the stiffness matrix."""
    S = np.linalg.inv(np.array(C, float))
    return 1.0 / S.sum()


def hexa(c11, c12, c13, c33):
    return K_reuss([[c11, c12, c13], [c12, c11, c13], [c13, c13, c33]])


GPa = 1e9
resp = []
add = lambda **k: resp.append(k)
# ---- isothermal bulk modulus at P = 0, piston-displacement isotherms (Anderson 1972, Appendix B; kbar -> GPa x0.1)
for sub, pts in {"Argon": {77.0: 14.07, 60.0: 18.59, 40.0: 23.54}, "Krypton": {110.0: 15.98, 100.0: 18.29, 80.0: 21.33, 77.0: 21.78, 70.0: 24.44},
                 "Xenon": {158.8: 14.76, 140.0: 19.23, 120.0: 22.50, 100.0: 24.55}, "Neon": {19.9: 8.27, 13.5: 10.27}}.items():
    for T, B in pts.items():
        add(substance=sub, T=T, quantity="KT", value=B * 0.1 * GPa, source="And72", method="piston displacement, extrapolated to P = 0")
# ---- thermal-pressure coefficient (dP/dT)_V
add(substance="Argon", T=77.0, quantity="betaV", value=2.3e6, source="And72", method="from isotherms (Table 8)")
add(substance="Argon", T=77.0, quantity="betaV", value=2.6e6, source="Sch73", method="isochoric measurement by Benson, as quoted", note="26 +/- 1 bar/K")
add(substance="Krypton", T=110.0, quantity="betaV", value=2.2e6, source="And72", method="from isotherms (Table 8)")
add(substance="Xenon", T=158.8, quantity="betaV", value=1.8e6, source="And72", method="from isotherms (Table 8)")
# ---- volumetric expansion of argon: Schwalbe's fit to the x-ray data of Peterson, Batchelder and Simmons, 55-83.8 K
for T in (83.8, 77.0, 60.0):
    add(substance="Argon", T=T, quantity="alphaV", value=3 * 0.0334 / (129.2 - T), source="Sch73", method="x-ray lattice parameter (fit 1/beta = (129.2 - T)/(3 x 0.0334))")
# ---- adiabatic bulk modulus from elastic constants (Brillouin scattering unless stated)
add(substance="Argon", T=82.3, quantity="KS", value=K_cubic(2.38, 1.56) * GPa, source="GS74", method="Brillouin; C11 = 2.38, C12 = 1.56 (1e10 dyn/cm2)")
add(substance="Krypton", T=115.6, quantity="KS", value=2.036 * GPa, source="LJMS76", method="Brillouin; B_S = 20.36 kbar as stated")
add(substance="Xenon", T=156.0, quantity="KS", value=K_cubic(2.98, 1.90) * GPa, source="GS71", method="Brillouin; c11 = 2.98, c12 = 1.90 (1e10 dyn/cm2)")
add(substance="Neon", T=24.3, quantity="KS", value=0.877 * GPa, source="MKLS75", method="Brillouin; B_S = 8.77 kbar as stated")
add(substance="Nitrogen", T=63.15, quantity="KS", value=hexa(1.825, 1.131, 0.980, 1.976) * GPa, source="KC76", method="Brillouin; hexagonal constants, hydrostatic (Reuss) average")
add(substance="CarbonMonoxide", T=67.7, quantity="KS", value=hexa(1.901, 1.146, 0.951, 2.095) * GPa, source="GKC79", method="Brillouin; hexagonal constants, hydrostatic (Reuss) average")
add(substance="Oxygen", T=54.39, quantity="KS", value=K_cubic(2.598, 2.058) * GPa, source="KC75", method="Brillouin; c11 = 2.598, c12 = 2.058 (1e10 dyn/cm2)")
add(substance="Methane", T=90.4, quantity="KS", value=K_cubic(19.57, 14.46) * 0.1 * GPa, source="RS82", method="Brillouin; C11 = 19.57, C12 = 14.46 kbar")
add(substance="Ammonia", T=194.2, quantity="KS", value=K_cubic(81.1, 43.7) * 0.1 * GPa, source="KBPC85", method="Brillouin; C11 = 81.1, C12 = 43.7 kbar")
add(substance="CycloHexane", T=278.6, quantity="KS", value=K_cubic(2.5795, 2.251) * GPa, source="Marx82", method="ultrasonic 10 MHz; C11 = 2.5795, C12 = 2.251 GPa")
add(substance="CycloHexane", T=279.2, quantity="KS", value=K_cubic(2.857, 2.472) * GPa, source="AKC78", method="Brillouin (GHz); c11 = 2.857, c12 = 2.472 GPa", note="authors report considerable dispersion; the ultrasonic value is the thermodynamic one")
add(substance="Benzene", T=250.0, quantity="KS", value=K_reuss([[6.14, 3.52, 4.01], [3.52, 6.56, 3.90], [4.01, 3.90, 5.83]]) * GPa, source="HEW64", method="ultrasonic; nine orthorhombic constants, hydrostatic (Reuss) average")
# ---- calorimetric heat capacities of the solid available from open sources (inputs for the caloric route)
CP_SOLID = {}

density = [
 dict(substance="Argon", T=83.000, V=5.46612 ** 3 * 1e-24 * N_A / 4, kind="direct", method="x-ray lattice parameter a = 5.46612 A", source="Sch73"),
 dict(substance="Argon", T=77.0, V=24.284, kind="direct", method="P = 0 volume of the isotherm, normalised to x-ray data", source="And72"),
 dict(substance="Argon", T=60.0, V=23.627, kind="direct", method="same", source="And72"),
 dict(substance="Argon", T=40.0, V=23.035, kind="direct", method="same", source="And72"),
 dict(substance="Krypton", T=110.0, V=29.686, kind="direct", method="P = 0 volume of the isotherm, normalised to x-ray data", source="And72"),
 dict(substance="Krypton", T=100.0, V=29.283, kind="direct", method="same", source="And72"),
 dict(substance="Krypton", T=80.0, V=28.655, kind="direct", method="same", source="And72"),
 dict(substance="Xenon", T=158.8, V=38.502, kind="direct", method="P = 0 volume of the isotherm, normalised to dilatometric data", source="And72"),
 dict(substance="Xenon", T=140.0, V=37.653, kind="direct", method="same", source="And72"),
 dict(substance="Xenon", T=120.0, V=37.007, kind="direct", method="same", source="And72"),
 dict(substance="Neon", T=19.9, V=13.759, kind="direct", method="P = 0 volume of the isotherm", source="And72"),
 dict(substance="Neon", T=13.5, V=13.490, kind="direct", method="same", source="And72"),
]
transitions = []

if __name__ == "__main__":
    import os, importlib
    extra = {}
    if os.path.exists("analysis/crossphase/measurements_extra.py"):
        import measurements_extra as mx                    # densities and transitions added after the literature searches
        importlib.reload(mx)
        density = mx.DENSITY + density; transitions = mx.TRANSITIONS; REF.update(mx.REF); resp += getattr(mx, "RESPONSE", [])
    json.dump(dict(references=REF, density=density, transitions=transitions, response=resp), open("data/solid_measurements.json", "w"), indent=1)
    print(len(density), "density records;", len(transitions), "transitions;", len(resp), "response records")
    for r in resp:
        if r["quantity"] == "KS":
            print(f"   K_S {r['substance']:14s} {r['T']:7.2f} K  {r['value']/1e9:.3f} GPa  [{r['source']}]")
