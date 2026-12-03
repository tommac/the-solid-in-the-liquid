"""Numerical self-tests of the cross-phase module (they test the code, not the physics)."""
import numpy as np
from xphase import Line, caloric_response, liquid_identity_check

for name in ("Argon", "Ethane", "CycloHexane"):
    ln = Line(name, 1.5, 320); R = ln.R
    print(f"{name}: liquid K_T identity deviation {liquid_identity_check(ln):+.2e}")
    # (1) the liquid must lie on its own master curve at the triple point
    print(f"   Lam(rho_l) - U_l = {ln.Lam(ln.rho0*1.0000001, ln.Tt, ln.pt) - ln.l0['u']:+.3e} J/mol")
    # (2) K_sigma = rho*gamma*(M + W) identity at a solid-like density
    rs = ln.rho0 * 1.10; T = ln.Tt; W = -R * T
    g, gp = ln.gamma(rs), ln.dgamma(rs)
    Ksig_a = rs * (ln.dW_ad(rs) + (gp / g + g) * (W - ln.W_ad(rs)))
    Ksig_b = rs * g * (ln.M(rs, T) + W)
    print(f"   K_sigma two ways: {Ksig_a/1e9:.5f} vs {Ksig_b/1e9:.5f} GPa")
    # (3) caloric route is self-consistent: alpha from the isobar formula equals beta_V/K_T
    c = caloric_response(ln, rs, T, cp_solid=5.0 * R + 30.0)
    print(f"   alpha (caloric) {c['alphaV_caloric']*1e3:.5f}e-3 vs beta_V/K_T {c['alphaV']*1e3:.5f}e-3 /K")
    # (4) numerical derivative of Lam agrees with the analytic line modulus
    h = 1e-5; Mnum = -(ln.Lam(rs * (1 + h), T) - ln.Lam(rs * (1 - h), T)) / (2 * h)
    print(f"   M analytic {ln.M(rs, T):.2f} vs numeric {Mnum:.2f} J/mol")
    # (5) solid_from_liquid then solid_from_solid(reverse) returns to the liquid density
    r1 = ln.solid_from_liquid(1500.0, P=0.0); r2 = ln.solid_from_liquid(500.0, P=0.0)
    back = ln.solid_from_solid(r1, -1000.0, ln.Tt, 0.0)
    print(f"   round trip: {back/r2:.8f} (1 expected)")
    # (6) mean-isomorph theorem: the heat equals the integral of K_sigma/gamma over the volume gap
    from xphase import latent_heat_integral
    print(f"   heat from the integral of K_sigma/gamma dV: {latent_heat_integral(ln, r1, r2, ln.Tt, 0.0):.3f} J/mol (1000 expected)")
