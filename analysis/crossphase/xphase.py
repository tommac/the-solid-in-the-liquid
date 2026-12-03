"""One line for every condensed phase.

Postulate (hidden scale invariance shared by all condensed phases of a substance): the residual Helmholtz
energy of every condensed phase `a` has the form

        a_a(rho, T) = g(rho) + h(rho) * Phi_a(T / h(rho))                                  (P)

with the SAME density functions g and h for the liquid, for every crystal and for a glass.  Only the
one-variable function Phi_a differs from phase to phase.

Exact consequences of (P), all implemented here without adjustable parameters:

  line      W = W_ad(rho) + gamma(rho) * (U - U_ad(rho))                 any phase, any temperature
  Lambda    U = Lam(rho; T, P) = U_ad + (P/rho - R*T - W_ad) / gamma     any phase held at (T, P)
  beta_V    (dP/dT)_rho = rho * (R + gamma * cv_res)
  K_T       P + rho * [ W_ad' + (gamma'/gamma + gamma) * (W - W_ad) - gamma**2 * T * cv_res ]
  alpha_V   beta_V / K_T ;   along P = const also  alpha_V = (dU_res/dT|_P + R/gamma) / M ,  M = -dLam/dln(rho)

(U = residual internal energy, W = P/rho - R*T = molar virial, primes = d/dln(rho) along the reference
adiabat, cv_res = residual isochoric heat capacity of the phase in question.)

g, h and gamma are read off a configurational adiabat of the LIQUID, computed from a reference equation of
state:  h = T_ad(rho),  g = U_ad(rho),  gamma = dln(T_ad)/dln(rho).   Units: SI, molar.
"""
from __future__ import annotations

import math
import warnings
from dataclasses import dataclass

import numpy as np
from scipy.optimize import brentq

from hsi import AdiabatTable, Liquid

warnings.filterwarnings("ignore")


def trace_adiabat(liq: Liquid, rho_start: float, T_start: float, rho_end: float, n: int = 320) -> AdiabatTable:
    """Configurational adiabat (constant residual entropy) through any liquid state, towards higher density."""
    q0 = liq.props(rho_start, T_start)
    s0 = q0["s"]
    rhos, Ts, us, Ws, gs, ps = [rho_start], [T_start], [q0["u"]], [q0["W"]], [q0["gam"]], [q0["p"]]
    Tprev = T_start
    for rho in np.linspace(rho_start, rho_end, n)[1:]:
        try:
            T = liq.T_adiabat(rho, s0, Tprev * 0.999, Tprev * 1.6)
            q = liq.props(rho, T)
        except Exception:
            break
        if not all(np.isfinite([q["u"], q["W"], q["gam"]])) or q["gam"] <= 0 or q["cv"] <= 0:
            break
        rhos.append(rho); Ts.append(T); us.append(q["u"]); Ws.append(q["W"]); gs.append(q["gam"]); ps.append(q["p"])
        Tprev = T
    return AdiabatTable(*map(np.array, (rhos, Ts, us, Ws, gs, ps)))


class Line:
    """The liquid's line functions for one substance."""

    def __init__(self, name: str, rho_max_ratio: float = 1.6, n: int = 320, start: tuple | None = None):
        self.name = name
        self.liq = Liquid(name)
        self.R = self.liq.R
        self.Tt, self.rho0, self.pt = self.liq.Tt, self.liq.rho0, self.liq.pt
        r0, T0 = start if start is not None else (self.rho0, self.Tt)
        self.start = (r0, T0)
        self.ad = trace_adiabat(self.liq, r0, T0, self.rho0 * rho_max_ratio, n)
        self.rho_max = float(self.ad.rho[-1])
        try:
            self.Tmax_eos = self.liq.AS.Tmax()
        except Exception:
            self.Tmax_eos = float("nan")
        self.pmax_eos = self.liq.pmax
        self.l0 = self.liq.props(self.rho0, self.Tt)        # triple-point liquid

    # -- reference-adiabat functions and their logarithmic density derivatives -----------------------
    def U_ad(self, rho): return float(self.ad.g(rho))
    def T_ad(self, rho): return float(self.ad.h(rho))
    def W_ad(self, rho): return float(self.ad.W_ad(rho))
    def gamma(self, rho): return float(self.ad.gamma(rho))
    def p_ad(self, rho): return float(self.ad.p_ad(rho))
    def dW_ad(self, rho): return float(self.ad._W.derivative()(math.log(rho)))
    def dgamma(self, rho): return float(self.ad._gam.derivative()(math.log(rho)))

    def in_eos_range(self, rho) -> bool:
        """Is the reference liquid state at this density inside the stated validity range of the EOS?"""
        return bool(self.p_ad(rho) <= self.pmax_eos and self.T_ad(rho) <= self.Tmax_eos)

    # -- the master curve -------------------------------------------------------------------------
    def Lam(self, rho, T, P=0.0):
        """Residual internal energy that ANY condensed phase must have if it has density rho at (T, P)."""
        return self.U_ad(rho) + (P / rho - self.R * T - self.W_ad(rho)) / self.gamma(rho)

    def M(self, rho, T, P=0.0):
        """Line modulus  M = -dLam/dln(rho)  (J/mol per unit of ln density)."""
        g, gp = self.gamma(rho), self.dgamma(rho)
        dLam = self.W_ad(rho) + (-P / rho - self.dW_ad(rho)) / g - (P / rho - self.R * T - self.W_ad(rho)) * gp / g ** 2
        return -dLam

    def rho_from_U(self, U, T, P=0.0, lo=None, hi=None):
        """Density of a condensed phase from its residual internal energy at (T, P)."""
        lo = self.ad.rho[0] * 1.0005 if lo is None else lo
        hi = self.rho_max * 0.9995 if hi is None else hi
        f = lambda r: self.Lam(r, T, P) - U
        grid = np.linspace(lo, hi, 800)
        v = np.array([f(r) for r in grid])
        idx = np.where(np.sign(v[:-1]) * np.sign(v[1:]) < 0)[0]
        if len(idx) == 0:
            return float("nan")
        return brentq(f, grid[idx[0]], grid[idx[0] + 1], xtol=1e-10)

    # -- a phase reached from the triple-point liquid by releasing heat ------------------------------
    def U_liquid(self):
        return self.l0["u"]

    def solid_from_liquid(self, dH, T=None, P=None):
        """Density of the solid that lies dH (J/mol, enthalpy) below the triple-point liquid at (T_t, p_t).
        Solves  U_l - dH + P*(1/rho_l - 1/rho_s) = Lam(rho_s)."""
        T = self.Tt if T is None else T
        P = self.pt if P is None else P
        f = lambda r: self.Lam(r, T, P) - (self.l0["u"] - dH + P * (1 / self.rho0 - 1 / r))
        grid = np.linspace(self.rho0 * 1.0005, self.rho_max * 0.9995, 800)
        v = np.array([f(r) for r in grid])
        idx = np.where(np.sign(v[:-1]) * np.sign(v[1:]) < 0)[0]
        if len(idx) == 0:
            return float("nan")
        return brentq(f, grid[idx[0]], grid[idx[0] + 1], xtol=1e-10)

    def solid_from_solid(self, rho_parent, dH, T, P=0.0):
        """Density of the phase that lies dH (J/mol) below a parent phase of known density at the same (T, P)."""
        Up = self.Lam(rho_parent, T, P)
        f = lambda r: self.Lam(r, T, P) - (Up - dH + P * (1 / rho_parent - 1 / r))
        lo, hi = (rho_parent * 1.0002, self.rho_max * 0.9995) if dH > 0 else (self.ad.rho[0] * 1.0005, rho_parent * 0.9998)
        grid = np.linspace(lo, hi, 800)
        v = np.array([f(r) for r in grid])
        idx = np.where(np.sign(v[:-1]) * np.sign(v[1:]) < 0)[0]
        if len(idx) == 0:
            return float("nan")
        return brentq(f, grid[idx[0]], grid[idx[0] + 1], xtol=1e-10)

    # -- response functions of a phase sitting at (rho, T, P) -----------------------------------------
    def response(self, rho, T, cv_res, P=0.0):
        """Thermal-pressure coefficient, isothermal bulk modulus and expansion coefficient of any phase."""
        R = self.R
        g, gp = self.gamma(rho), self.dgamma(rho)
        W = P / rho - R * T
        betaV = rho * (R + g * cv_res)
        KT = P + rho * (self.dW_ad(rho) + (gp / g + g) * (W - self.W_ad(rho)) - g * g * T * cv_res)
        return dict(betaV=betaV, KT=KT, alphaV=betaV / KT if KT > 0 else float("nan"), gamma=g,
                    M=self.M(rho, T, P), T_ad=self.T_ad(rho), p_ad=self.p_ad(rho), in_range=self.in_eos_range(rho))

    # -- harmonic crystal on the liquid's functions: zero-pressure isobar ------------------------------
    def harmonic_c1(self, rho, T, f, P=0.0):
        """Reduced static-lattice energy c1 (J/mol/K, multiplies T_ad) of a harmonic crystal at (rho, T, P)."""
        return ((P / rho - self.R * T - self.W_ad(rho)) / self.gamma(rho) - 0.5 * f * self.R * T) / self.T_ad(rho)

    def harmonic_rho(self, c1, f, T, P=0.0, guess=None):
        """Density of the harmonic crystal (constants c1, f) at temperature T and pressure P."""
        R = self.R
        fn = lambda r: r * (R * T + self.W_ad(r) + self.gamma(r) * (c1 * self.T_ad(r) + 0.5 * f * R * T)) - P
        grid = np.linspace(self.ad.rho[0] * 1.0005, self.rho_max * 0.9995, 800)
        v = np.array([fn(r) for r in grid])
        idx = np.where(np.sign(v[:-1]) * np.sign(v[1:]) < 0)[0]
        if len(idx) == 0:
            return float("nan")
        roots = [brentq(fn, grid[i], grid[i + 1], xtol=1e-10) for i in idx]
        if guess is None:
            return roots[-1]                     # the dense (mechanically stable) branch
        return min(roots, key=lambda r: abs(r - guess))


def liquid_identity_check(line: Line) -> float:
    """Exact identity for the liquid itself at the starting state: K_T = P + rho*(W_ad' - gamma^2*T*cv_res).
    Returns the relative deviation (tests the numerics, not the physics)."""
    r0, T0 = line.start
    q = line.liq.props(r0, T0)
    KT_line = q["p"] + r0 * (line.dW_ad(r0 * 1.0000001) - q["gam"] ** 2 * T0 * q["cv"])
    return KT_line / q["KT"] - 1.0


def caloric_response(line: Line, rho: float, T: float, cp_solid: float, P: float = 0.0) -> dict:
    """Expansion coefficient, bulk modulus and thermal-pressure coefficient of a solid from its measured
    heat capacity c_p (J/mol/K) and its density, using only the liquid's line functions.

        c_Pr   = c_p - c_p^ig + R                     (dU_res/dT along the isobar)
        alpha  = (c_Pr + R/gamma) / (M + P/rho)
        cv_res = (c_Pr - R*T*alpha) / (1 + gamma*T*alpha)
        K_T    = P + rho*gamma*(M + W - gamma*T*cv_res) - ...   (identical to Line.response with this cv_res)
    """
    R = line.R
    AS = line.liq.AS
    import CoolProp.CoolProp as CP
    AS.update(CP.DmolarT_INPUTS, line.rho0, T)       # ideal-gas heat capacity depends on T only
    cp_ig = AS.cp0molar()
    g = line.gamma(rho)
    M = line.M(rho, T, P)
    cPr = cp_solid - cp_ig + R                       # isobaric residual heat capacity, d(H_res + R*T)/dT at constant P
    alpha = (cPr + R / g) / (M + P / rho)            # exact: alpha*K_sigma = rho*(R + gamma*cPr), K_sigma = gamma*(rho*M + P)
    cv_res = (cPr - R * T * alpha) / (1 + g * T * alpha)   # exact identity (dU/dln rho)_T = W - gamma*T*cv_res
    resp = line.response(rho, T, cv_res, P)
    resp.update(cp_ig=cp_ig, cPr=cPr, cv_res=cv_res, alphaV_caloric=alpha, K_sigma=g * (rho * M + P))
    return resp


def latent_heat_integral(line: Line, rho1: float, rho2: float, T: float, P: float = 0.0, n: int = 400) -> float:
    """Mean-isomorph theorem: enthalpy difference between two condensed phases at (T, P),
    Delta H (1 -> 2) = integral from V1 to V2 of (K_sigma/gamma) dV, with K_sigma/gamma = rho*M + P."""
    V = np.linspace(1 / rho1, 1 / rho2, n)
    y = np.array([(1 / v) * line.M(1 / v, T, P) + P for v in V])
    return float(np.trapezoid(y, V))


def harmonic_state(line: Line, c1: float, f: float, T: float, P: float = 0.0, guess: float | None = None) -> dict:
    """Frozen harmonic crystal (constants c1, f) at temperature T on the isobar P: density and all response
    functions, including the adiabatic bulk modulus K_S = K_T + T*V*beta_V**2/c_v with c_v = c_v^ig(T) + (f/2)R."""
    import CoolProp.CoolProp as CP
    R = line.R
    rho = line.harmonic_rho(c1, f, T, P, guess=guess)
    out = dict(T=T, rho=rho, V=1e6 / rho if np.isfinite(rho) else float("nan"))
    if not np.isfinite(rho):
        return out
    resp = line.response(rho, T, 0.5 * f * R, P)
    try:
        line.liq.AS.update(CP.DmolarT_INPUTS, line.rho0, max(T, line.Tt))     # ideal-gas c_p; below T_t use the value at T_t
        cv_ig = line.liq.AS.cp0molar() - R
    except Exception:
        cv_ig = float("nan")
    cv = cv_ig + 0.5 * f * R
    KS = resp["KT"] + T * (1 / rho) * resp["betaV"] ** 2 / cv
    out.update(resp)
    out.update(cv_total=cv, KS=KS)
    return out
