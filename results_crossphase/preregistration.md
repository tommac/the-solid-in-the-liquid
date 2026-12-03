# Pre-registration of the cross-phase test

Written 2026-12-02, after `predictions_frozen.json` was produced (17:27 EST) and **before any of the three
literature searches for measured solid properties had returned**. Nothing below may be changed after the
measured values are read; any later deviation must be listed in the paper as a deviation.

## Hypothesis

Every condensed phase of a van der Waals substance (liquid, plastic crystal, ordered crystal) shares the same two
density functions g(ρ), h(ρ) in its residual Helmholtz energy, a = g + h·Φ(T/h). Then at a given density all
phases lie on one straight line in the virial–energy plane, and at given (T, P) the residual internal energy of
any condensed phase is a universal function of its density, U = Λ(ρ; T, P), computable from the liquid's
equation of state alone.

## Fixed formulas (code: `analysis/crossphase/xphase.py`)

- Density of a phase lying ΔH below the triple-point liquid: solve U_l − ΔH + PΔV = Λ(ρ).
- Density of a phase lying ΔH below another solid of known density at the same (T, P): Λ(ρ₂) = Λ(ρ₁) − ΔH + PΔV.
- Line modulus M = −∂Λ/∂ln ρ.
- Caloric route for the response of a solid (inputs: its measured heat capacity c_p and its density):
  c_Pr = c_p − c_p^ig + R;  α_V = (c_Pr + R/γ)/M;  c_v,res = (c_Pr − RTα_V)/(1 + γTα_V);
  K_T = ργ(M + W − γT·c_v,res), with W = P/ρ − RT;  β_V = α_V·K_T.
- Harmonic route (already frozen as numbers): c_v,res = (f/2)R with f = 3 (atoms, rotator phases), 5 (linear), 6 (non-linear).

## Inputs that may be used on the prediction side

Reference equations of state (CoolProp 8.1.0); enthalpies of fusion from the CRC Handbook (`chemicals`, method
`CRC` only); transition temperatures, enthalpies of transition and solid heat capacities from calorimetry
(NIST WebBook or primary papers). For a solid–solid transition, the measured density of ONE of the two phases
at the transition temperature may be used as input; the other is the prediction.

## Tests and pass marks

- **T1 — crystal density at the triple point**, compared with directly measured values (diffraction, dilatometry;
  NOT values derived from the Clausius–Clapeyron equation). Pass: median absolute density error ≤ 1.5 %.
  If the measurement was made below the triple point, it is compared with the frozen harmonic isobar and
  reported in a separate column.
- **T2 — solid–solid transitions**: predicted volume change (and hence dT/dP = TΔV/ΔH) against measured volume
  change and measured dT/dP. Pass: correct sign for all, and median absolute error ≤ 25 %.
  For a transition within 10 K of the melting point the ordered phase is also predicted directly from the
  liquid with the summed heat.
- **T3 — thermal expansion and bulk modulus of the solid at the triple point** by the caloric route.
  Pass: median absolute error ≤ 25 % for α_V and ≤ 30 % for K_T.

## Inclusion rules

- Primary set for every test: the reference liquid state lies inside the stated validity range of the equation
  of state (`in_eos_range`). Substances outside that range are reported, separately, and do not count towards
  pass or fail.
- Excluded in advance: water (γ < 0), hydrogen and helium (quantum liquids), and fluorine (no solution, as in
  the first paper). Neon is reported but flagged as quantum.
- Every substance for which both a prediction and a measurement exist is reported. No substance is dropped
  after its result is seen.

## What would kill the hypothesis

- T1 fails → the hypothesis is dead even for melting.
- T1 passes but T2 and T3 both fail → the line holds only between the liquid and the crystal it melts into
  (the first paper), and the generalisation to all condensed phases is rejected.

## Addendum 1 (2026-12-02, 17:35 EST — still before any measured solid value has been read)

A check that uses only the liquids (`results_crossphase/rare_gas_conformality.json`) shows that the 12-term
technical equations of state for krypton and xenon give a density-scaling exponent γ that *rises* with density
along the triple-point adiabat (6.1 → 6.4), whereas the reference-quality equations for argon, neon, nitrogen and
methane all give a γ that *falls* (argon 5.75 → 4.48). Argon, krypton and xenon obey corresponding states, so the
krypton and xenon line functions cannot be trusted at solid densities. Consequence, fixed now: krypton and xenon
stay in every table with their own equations of state, and are additionally compared in reduced units with the
argon prediction (V_s/V_l, K_T·V_s/RT_t, α_V·T_t). Second derivatives (K_T, α_V) from the krypton and xenon
equations are not counted towards pass or fail of T3; first-derivative quantities (density) are.

A second liquid-only diagnostic, the gauge test (`results_crossphase/gauge_test.json`), gives the spread of the
predicted crystal volume when the reference adiabat is started from hotter saturated-liquid states (1.0–1.3 T_t):
0.3–2.9 % for eleven of twelve substances tested and 6.4 % for carbon dioxide, whose liquid range is short.
This is the theory's own estimate of its density uncertainty, obtained before comparison with solids.

## Addendum 2 (2026-12-02, 17:40 EST — still before any measured solid value has been read)

The gauge test was repeated for the second-derivative quantities at the frozen crystal densities
(`results_crossphase/gauge_test2.json`). The spread of K_σ over the four reference adiabats is 2–8 % for argon,
neon, methane, propane, benzene and cyclohexane, 12–20 % for nitrogen, carbon dioxide, acetone, krypton and
xenon, and 27–34 % for ethane, ammonia, ethylene and methanol. These spreads will be shown as the uncertainty
of each prediction. They are not used to include or exclude any substance; the inclusion rules above stand.

Honesty note on "pre-registration": the predictions were frozen before any *sourced* measurement was collected,
but not blind in the strict sense. A feasibility probe run earlier the same day compared a handful of
predictions (argon, ethane, carbon monoxide, cyclohexane) with rough values recalled from memory, and the
decision to run the full test was taken on the strength of that probe.
