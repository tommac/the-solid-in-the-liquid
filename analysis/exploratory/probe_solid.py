"""Feasibility probe for the cross-phase claim: are the solid's own properties (not just the melting line)
recoverable from the liquid's line?  Rough literature numbers in comments are from memory and NOT yet sourced."""
import math, numpy as np
from scipy.optimize import brentq
from hsi import Liquid, build_adiabat, close_triple_point

def dspl(spl, rho):            # derivative with respect to ln(rho)
    return spl.derivative()(np.log(rho))

def Lam(ad, rho, T, P, R):     # energy every condensed phase must have at (rho, T, P)
    return ad.g(rho) + (P/rho - R*T - ad.W_ad(rho))/ad.gamma(rho)

def rho_from_U(ad, U, T, P, R, lo, hi):
    f = lambda r: Lam(ad, r, T, P, R) - U
    grid = np.linspace(lo, hi, 600); v = np.array([f(r) for r in grid])
    idx = np.where(np.sign(v[:-1])*np.sign(v[1:]) < 0)[0]
    return brentq(f, grid[idx[0]], grid[idx[0]+1], xtol=1e-9) if len(idx) else float("nan")

def solid_props(liq, ad, rho, T, f):
    """harmonic solid on the liquid's functions, zero pressure at (rho, T) fixes c1"""
    R = liq.R; g = float(ad.gamma(rho)); h = float(ad.h(rho))
    c1h = (-R*T - float(ad.W_ad(rho)))/g - 0.5*f*R*T          # = U_static - U_ad
    Wp = float(dspl(ad._W, rho)); gp = float(dspl(ad._gam, rho))
    KT = rho*(Wp + gp*(c1h + 0.5*f*R*T) + g*g*c1h)
    bV = rho*R*(1 + 0.5*f*g)
    M = -(float(ad.W_ad(rho)) - Wp/g + (R*T + float(ad.W_ad(rho)))*gp/g**2)   # line modulus -dLam/dln(rho) at P=0
    return dict(gamma=g, T_ad=h, KT=KT, betaV=bV, alphaV=bV/KT, M=M, gruneisen=(1 + 0.5*f*g)/f)

print("=== ARGON: solid at the triple point, from the liquid + heat of fusion ===")
liq = Liquid("Argon"); ad = build_adiabat(liq, 1.8, 260); R = liq.R
tc = close_triple_point(liq, ad, 1180.0)
p = solid_props(liq, ad, tc.rho_s, liq.Tt, 3)
print(f" V_s = {1e6/tc.rho_s:.2f} cm3/mol (lit. ~24.6)   K_T = {p['KT']/1e9:.2f} GPa (lit. ~1.1?)   alpha_V = {p['alphaV']*1e3:.2f}e-3 /K (lit. ~2?)"
      f"   beta_V = {p['betaV']/1e6:.2f} MPa/K   Gruneisen = {p['gruneisen']:.2f} (lit. ~2.7)   line modulus M = {p['M']/1e3:.1f} kJ/mol   gamma={p['gamma']:.2f}")

print("=== ETHANE: liquid, plastic solid I, ordered solid II  (all at ~90 K) ===")
liq = Liquid("Ethane"); ad = build_adiabat(liq, 1.6, 260); R = liq.R; Vl = 1e6/liq.rho0
for label, H, lit in (("I  (heat 583 J/mol)", 583.0, "44.9"), ("II (heat 583+2437)", 3020.0, "41.8-42.0")):
    tc = close_triple_point(liq, ad, H)
    print(f" solid {label}: V = {1e6/tc.rho_s:.2f} cm3/mol  (lit. X-ray ~{lit});  liquid V = {Vl:.2f};  ref state T={tc.T_ad:.0f} K p={tc.p_ad/1e6:.0f} MPa (EOS limit {liq.pmax/1e6:.0f})")

print("=== CARBON MONOXIDE: liquid, beta (plastic), alpha (ordered) ===")
liq = Liquid("CarbonMonoxide"); ad = build_adiabat(liq, 1.6, 260); Vl = 1e6/liq.rho0
for label, H in (("beta  (833 J/mol)", 833.0), ("alpha (833+633)", 1466.0)):
    tc = close_triple_point(liq, ad, H)
    print(f" solid {label}: V = {1e6/tc.rho_s:.2f} cm3/mol;  liquid V = {Vl:.2f};  ref T={tc.T_ad:.0f} K p={tc.p_ad/1e6:.0f} MPa (EOS limit {liq.pmax/1e6:.0f})")

print("=== CYCLOHEXANE: plastic I at 279.5 K, then ordered II at 186.1 K ===")
liq = Liquid("CycloHexane"); R = liq.R
ad = build_adiabat(liq, 1.6, 300); print(f" adiabat table reaches rho/rho0 = {ad.rho[-1]/liq.rho0:.3f}, T = {ad.T[-1]:.0f} K, p = {ad.p[-1]/1e6:.0f} MPa (EOS limits 700 K, {liq.pmax/1e6:.0f} MPa)")
tc = close_triple_point(liq, ad, 2680.0); print(f" solid I at T_t: V = {1e6/tc.rho_s:.2f} cm3/mol (lit. X-ray ~101?)")
T2 = 186.09; VI_exp = 96.1          # phase I near the transition (X-ray, from memory)
UI = Lam(ad, 1e6/VI_exp, T2, 0.0, R); UII = UI - 6740.0
rII = rho_from_U(ad, UII, T2, 0.0, R, 1e6/VI_exp*1.001, ad.rho[-1]*0.999)
print(f" at {T2} K: given V_I = {VI_exp} -> predicted V_II = {1e6/rII:.2f} cm3/mol (lit. ~87?), dV = {VI_exp-1e6/rII:.2f} cm3/mol, dT/dP = {T2*(VI_exp-1e6/rII)*1e-6/6740*1e6:.3f} K/MPa")
