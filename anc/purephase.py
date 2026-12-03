"""The second paper's model with the Python standard library only: the liquid's line, the master curve, the harmonic
crystal built on it and its response functions.

It shares no code with analysis/crossphase/xphase.py (which uses CoolProp, numpy and scipy with spline tables).  Here
the configurational adiabat is solved by Newton iteration at every density that is needed (purefluid.Fluid), density
derivatives are central differences in ln(rho), and roots are found by a marching scan followed by bisection.

Molar SI units throughout (J/mol, mol/m^3, Pa, K).
"""
from __future__ import annotations

import math

NAN = float("nan")


class Line:
    """Functions of the configurational adiabat through the triple-point liquid of one substance."""

    def __init__(self, fl, rho_max_ratio: float = 1.6, sweep: float = 0.004):
        self.fl, self.R = fl, fl.R
        self.Tt, self.pt, self.rho0 = fl.Tt, fl.pt, fl.rho0
        self.l0 = fl.props(self.rho0, self.Tt)
        self.s0 = self.l0["s"]
        # coarse sweep: anchors for the Newton starting guess, and the density up to which the adiabat can be followed
        self.anchor = [(self.rho0, self.Tt, max(self.l0["gam"], 1.0))]
        rho, T, g = self.anchor[0]
        self.rho_max = self.rho0
        while rho * (1 + sweep) <= self.rho0 * rho_max_ratio * (1 + 1e-12):
            nxt = rho * (1 + sweep)
            try:
                q = fl.adiabat_state(nxt, self.s0, T * (nxt / rho) ** g)
            except ArithmeticError:
                break
            if not (q["gam"] > 0 and q["cv"] > 0 and all(math.isfinite(q[k]) for k in ("u", "W", "gam"))):
                break
            rho, T, g = nxt, q["T"], q["gam"]
            self.anchor.append((rho, T, g))
            self.rho_max = rho
        self._ln0 = math.log(self.rho0)
        self._dln = math.log(1 + sweep)

    # ---- reference adiabat ---------------------------------------------------------------------------
    def ad(self, rho: float) -> dict:
        i = int(round((math.log(rho) - self._ln0) / self._dln))
        r0, T0, g0 = self.anchor[max(0, min(len(self.anchor) - 1, i))]
        return self.fl.adiabat_state(rho, self.s0, T0 * (rho / r0) ** g0)

    def _dln_of(self, key: str, rho: float, eps: float = 2e-4) -> float:
        return (self.ad(rho * math.exp(eps))[key] - self.ad(rho * math.exp(-eps))[key]) / (2 * eps)

    def in_eos_range(self, rho: float) -> bool:
        q = self.ad(rho)
        return bool(q["p"] <= self.fl.p_max and q["T"] <= self.fl.T_max)

    # ---- master curve --------------------------------------------------------------------------------
    def Lam(self, rho: float, T: float, P: float = 0.0) -> float:
        q = self.ad(rho)
        return q["u"] + (P / rho - self.R * T - q["W"]) / q["gam"]

    def M(self, rho: float, T: float, P: float = 0.0) -> float:
        q = self.ad(rho)
        g, gp, dW = q["gam"], self._dln_of("gam", rho), self._dln_of("W", rho)
        dLam = q["W"] + (-P / rho - dW) / g - (P / rho - self.R * T - q["W"]) * gp / (g * g)
        return -dLam

    def _first_root(self, f, lo: float, hi: float, step: float = 0.002):
        """First sign change of f when marching from lo to hi in density, refined by bisection."""
        if not hi > lo:
            return NAN
        a, fa = lo, f(lo)
        while a < hi:
            b = min(a * (1 + step), hi)
            fb = f(b)
            if fa == 0.0:
                return a
            if fa * fb < 0:
                for _ in range(100):
                    m = 0.5 * (a + b)
                    fm = f(m)
                    if fa * fm <= 0:
                        b = m
                    else:
                        a, fa = m, fm
                    if b - a < 1e-13 * m:
                        break
                return 0.5 * (a + b)
            if b >= hi:
                break
            a, fa = b, fb
        return NAN

    def solid_from_liquid(self, dH: float, T: float | None = None, P: float | None = None) -> float:
        """Density of the phase lying dH below the triple-point liquid:  U_l - dH + P (V_l - V_s) = Lam(rho_s)."""
        T = self.Tt if T is None else T
        P = self.pt if P is None else P
        f = lambda r: self.Lam(r, T, P) - (self.l0["u"] - dH + P * (1 / self.rho0 - 1 / r))
        return self._first_root(f, self.rho0 * 1.0005, self.rho_max * 0.9995)

    def solid_from_solid(self, rho_parent: float, dH: float, T: float, P: float = 0.0) -> float:
        """Density of the phase lying dH below a parent phase of known density at the same (T, P)."""
        Up = self.Lam(rho_parent, T, P)
        f = lambda r: self.Lam(r, T, P) - (Up - dH + P * (1 / rho_parent - 1 / r))
        if dH > 0:
            return self._first_root(f, rho_parent * 1.0002, self.rho_max * 0.9995)
        return self._first_root(f, self.rho0 * 1.0005, rho_parent * 0.9998)

    # ---- response of a phase sitting at (rho, T, P) with residual heat capacity cv_res -------------------
    def response(self, rho: float, T: float, cv_res: float, P: float = 0.0) -> dict:
        R = self.R
        q = self.ad(rho)
        g, gp, dW = q["gam"], self._dln_of("gam", rho), self._dln_of("W", rho)
        W = P / rho - R * T
        betaV = rho * (R + g * cv_res)
        KT = P + rho * (dW + (gp / g + g) * (W - q["W"]) - g * g * T * cv_res)
        dLam = q["W"] + (-P / rho - dW) / g - (P / rho - R * T - q["W"]) * gp / (g * g)
        return dict(betaV=betaV, KT=KT, alphaV=betaV / KT if KT > 0 else NAN, gamma=g, M=-dLam, T_ad=q["T"], p_ad=q["p"],
                    in_range=bool(q["p"] <= self.fl.p_max and q["T"] <= self.fl.T_max))

    # ---- harmonic crystal on the liquid's functions ----------------------------------------------------
    def harmonic_c1(self, rho: float, T: float, f: float, P: float = 0.0) -> float:
        q = self.ad(rho)
        return ((P / rho - self.R * T - q["W"]) / q["gam"] - 0.5 * f * self.R * T) / q["T"]

    def harmonic_rho(self, c1: float, f: float, T: float, P: float = 0.0, guess: float | None = None, step: float = 0.002) -> float:
        """Density of the harmonic crystal (constants c1, f) at (T, P): the root nearest to the guess."""
        R = self.R

        def fn(r):
            q = self.ad(r)
            return r * (R * T + q["W"] + q["gam"] * (c1 * q["T"] + 0.5 * f * R * T)) - P

        lo, hi = self.rho0 * 1.0005, self.rho_max * 0.9995
        g0 = min(max(guess if guess is not None else hi, lo), hi)
        up_a, up_f = g0, fn(g0)
        dn_a, dn_f = g0, up_f
        for _ in range(2000):
            moved = False
            if up_a < hi:
                b = min(up_a * (1 + step), hi)
                fb = fn(b)
                if up_f * fb <= 0:
                    return self._bisect(fn, up_a, b, up_f)
                up_a, up_f, moved = b, fb, True
            if dn_a > lo:
                b = max(dn_a / (1 + step), lo)
                fb = fn(b)
                if dn_f * fb <= 0:
                    return self._bisect(fn, b, dn_a, fb)
                dn_a, dn_f, moved = b, fb, True
            if not moved:
                break
        return NAN

    @staticmethod
    def _bisect(fn, a, b, fa):
        for _ in range(100):
            m = 0.5 * (a + b)
            fm = fn(m)
            if fa * fm <= 0:
                b = m
            else:
                a, fa = m, fm
            if b - a < 1e-13 * m:
                break
        return 0.5 * (a + b)

    def harmonic_state(self, c1: float, f: float, T: float, cv_ig: float, P: float = 0.0, guess: float | None = None) -> dict:
        """Harmonic crystal at temperature T on the isobar P: density, response functions and the adiabatic bulk
        modulus K_S = K_T + T V beta_V^2 / c_v with c_v = c_v^ig + (f/2) R."""
        rho = self.harmonic_rho(c1, f, T, P, guess=guess)
        out = dict(T=T, rho=rho, V=1e6 / rho if math.isfinite(rho) else NAN)
        if not math.isfinite(rho):
            return out
        out.update(self.response(rho, T, 0.5 * f * self.R, P))
        cv = cv_ig + 0.5 * f * self.R
        out["KS"] = out["KT"] + T * (1 / rho) * out["betaV"] ** 2 / cv
        return out


def interp(x: float, xs, ys) -> float:
    """Piecewise-linear interpolation with end clamping (the behaviour of numpy.interp), xs ascending."""
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    lo, hi = 0, len(xs) - 1
    while hi - lo > 1:
        m = (lo + hi) // 2
        if xs[m] <= x:
            lo = m
        else:
            hi = m
    t = (x - xs[lo]) / (xs[hi] - xs[lo])
    return ys[lo] + t * (ys[hi] - ys[lo])


def median(v):
    v = sorted(v)
    n = len(v)
    if n == 0:
        return NAN
    return v[n // 2] if n % 2 else 0.5 * (v[n // 2 - 1] + v[n // 2])


def linspace(a: float, b: float, n: int):
    """Same floating-point values as numpy.linspace(a, b, n) for the cases used here."""
    step = (b - a) / (n - 1)
    out = [a + i * step for i in range(n)]
    out[-1] = b
    return out
