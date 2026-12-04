---
title: "The Solid in the Liquid"
subtitle: "A pre-registered test of how much of a crystal can be computed from its liquid. Density and stiffness: yes. Quadrupolar ordering: no."
author: "Tom Maciejewski"
affiliation: "Independent Researcher"
date: "Version 1.0.1, 4 December 2026 · not peer reviewed · produced with an AI system (see the statement at the end)"
kicker: "Working draft · not peer reviewed · pre-registered test, mixed outcome"
keys: "11|crystals whose adiabatic bulk modulus was computed from the liquid's equation of state and one heat of fusion: ten within 17&nbsp;% of experiment, five within 7&nbsp;%;;1.1&nbsp;%|median error of the predicted crystal density over 16 substances with direct measurements;;×2|over-prediction of the volume change at the ordering transitions of nitrogen and carbon monoxide: the claim does not hold for every phase"
lang: en
---

## Abstract

An earlier paper of this project tested, with fair success, the assumption that the crystal a liquid freezes into lies on the liquid's straight line in the virial–energy plane. Here we test a much bolder claim: that *every* condensed phase of a molecular substance shares the liquid's two scaling functions of density, so that a calorimeter and the liquid's equation of state suffice to compute a solid's density, its stiffness, its thermal expansion and the volume change of its solid–solid transitions. We derive what the claim implies, including an exact statement that the slope of any coexistence line equals the mean slope of the configurational adiabats threading the volume gap between the two phases, and a pair of Grüneisen relations that tie a crystal's response to the liquid's line. Predictions for 29 solids were computed and frozen before the measurements were collected, with pass marks fixed in advance (the procedure was not blind; Section 6). The outcome is mixed, and we report it as such. The predicted crystal density has a median error of 1.1 % over 16 substances with direct measurements, and under 1 % for the solid along the melting curves of nitrogen and methane up to 1 GPa. The adiabatic bulk modulus is within 17 % of experiment for ten of eleven crystals and within 7 % for five; for solid argon the isothermal bulk modulus (40–77 K) and the expansion coefficient (60 K to the triple point) are reproduced within 6 %. For ethane the volume step between the ordered and the plastic crystal, computed from two heats, is within 5 % of the x-ray value. But the same calculation over-predicts the volume change at the orientational ordering transitions of nitrogen and carbon monoxide by a factor of about two, thermal expansion is right for argon and wrong by half for nitrogen, and the strictest reading of the density criterion is missed by a tenth of a percentage point. The marks fixed in advance are thus met for stiffness, missed for transitions and borderline for density. We reject the claim in its general form, because nitrogen is a clear counter-example with a trustworthy equation of state. What survives is narrower and still useful: the liquid encodes the density and the stiffness of its crystals wherever the energy that separates the phases has the same density scaling as the liquid's, and it does not where that energy is quadrupolar. Nothing in the liquid fixes the melting temperature, which we demonstrate with isomers.

## In plain language

Take a liquid such as liquid argon or liquid ethane. Measure how its pressure and energy respond to squeezing and heating; that is its equation of state, and for many substances it is known very accurately. The question asked here is how much of the *solid* can be worked out from that liquid data alone, plus the heat released on freezing. The earlier paper found that the solid's density can. This paper pushed further and asked for the solid's stiffness (how hard it is to compress), how much it expands on warming, and what happens when one solid form turns into another.

The predictions were written down before the measurements were looked up, so the comparison could not be tuned. Some of it worked surprisingly well: the stiffness of solid argon comes out within a few per cent at every temperature that has been measured, and for ethane the theory gives the size of the jump in volume when the soft, rotating solid turns into the hard, ordered one. Some of it failed clearly: for solid nitrogen and solid carbon monoxide the predicted jump is twice what is measured. The reason appears to be that in those two solids the molecules line up because of their electrical quadrupoles, a kind of force the liquid's simple scaling does not capture. So the bold version of the idea is wrong, a restricted version is right, and the paper says where the boundary lies. It also shows, using molecules that are nearly identical as liquids but melt up to 170 degrees apart, that no theory of this kind can predict a melting point.

## 1. The claim, and why it is a gamble

The first paper of this project [P1] placed the crystal a liquid freezes into on the liquid's own straight line in the virial–energy plane, and found that this turns a heat of fusion into a volume of fusion and a melting curve with useful accuracy. It involved two phases and one heat, and it tested first derivatives.

The claim tested here is much stronger. It says that the two functions of density that organise the liquid's thermodynamics, $g(\rho)$ and $h(\rho)$, organise *every* condensed phase of the substance: the rotator ("plastic") crystal [Tim61], the ordered crystal below it, and in principle a glass. If that is true, then knowing the liquid's equation of state fixes, for each solid phase, the map between what a calorimeter measures (energies and heat capacities) and what a diffractometer or a piston measures (volumes, expansion, compressibility). A solid would be characterised mechanically without ever being handled mechanically.

There are three reasons to expect failure, which is what makes the test worth running.

1. *Orientational order.* A plastic crystal and the ordered crystal below it differ in how molecules are oriented. The energy released when they order is anisotropic in origin, and nothing guarantees that it scales with density the way the repulsive cores do.
2. *Second derivatives.* Expansion and compressibility are curvatures of the free energy. An approximation that is good to ten per cent in a first derivative can be useless in a second.
3. *Distance.* A crystal well below its melting point is far, in density and energy, from any state the liquid's equation of state was fitted to.

**What is new here and what is not.** Hidden scale invariance, and the statement that crystals obey it as well as liquids, are established results of isomorph theory, demonstrated in simulations of model systems [BPG08, GSP09, Dyr14, SD14, AOP14]. The assumption that a crystal shares the two scaling functions of its liquid is not ours: Pedersen *et al.* made it explicitly, for two molecular glass formers, to estimate the driving force for crystallisation from experimental data [Ped17]. In the general theory the exponent may depend on the phase as well as on the density [SD14]; at the Lennard-Jones coexistence point the exponents of liquid and crystal differ by about one per cent [PCB16]. A Grüneisen-type relation between the latent heat and the volume change of melting, $L/\Delta V\approx K/2\gamma_G$ in terms of the solid's bulk modulus and Grüneisen parameter, goes back to Stacey and Irvine [SI77]. The density-scaling exponent of a crystal is known to be tied to its Grüneisen parameter [HKD15]; for a classical harmonic crystal whose reduced vibration frequencies are invariant along an isomorph the relation is $\gamma=2\gamma_G-2/3$. Pedersen *et al.* built a theory of melting on these ideas using simulations of both phases [PCB16]. What we add is: the master curve (Theorem 2), which lets a liquid's *measured* equation of state stand in for a simulation of the solid; the paired Grüneisen relations (Theorem 3) and the route from a solid's heat capacity to its expansion and stiffness; the mean-isomorph theorem (Theorem 4), which replaces "the melting line is parallel to an isomorph" by an exact statement under the postulate, contains the Stacey–Irvine relation as its leading term with both factors taken from the liquid, and extends to transitions between solids; the extension of the shared-function assumption from the one crystal that coexists with the liquid to every condensed phase; and a pre-registered test of all of this on real substances. A literature search found no prior test of the liquid's exponent against the response of a molecular crystal, and no application of these ideas to plastic-crystal transitions, but the search was not exhaustive and a specialist should be consulted before any claim of priority.

## 2. Theory

All quantities are molar. For a state $(\rho,T)$ of any phase, $a$ is the residual Helmholtz energy (the excess over the ideal gas at the same density and temperature), $U=a-T\,\partial a/\partial T$ the residual internal energy, $S^{\mathrm{res}}=-\partial a/\partial T$ the residual entropy, and

$$W\equiv\rho\,\frac{\partial a}{\partial\rho}=\frac{P}{\rho}-RT\tag{1}$$

the molar virial. A prime denotes $d/d\ln\rho$.

### 2.1 The postulate

**Postulate (P).** Every condensed phase $\alpha$ of the substance (the liquid, each crystal, a glass) has

$$a_\alpha(\rho,T)=g(\rho)+h(\rho)\,\Phi_\alpha\!\big(T/h(\rho)\big)\tag{2}$$

with the *same* two functions of density, $g$ and $h$. Only the one-variable function $\Phi_\alpha$ distinguishes one phase from another.

Equation (2) is what hidden scale invariance of the potential-energy function, $\mathcal U(\mathbf R)=h(\rho)\tilde\Phi(\tilde{\mathbf R})+Ng(\rho)$, implies for the free energy of any phase [BPG08, GSP09, Dyr14, SD14]; in that setting $\Phi_\alpha$ is the reduced free energy of phase $\alpha$ in the scaled coordinates $\tilde{\mathbf R}$. The first paper used (2) for the liquid and for the one crystal that coexists with it, as Ref. [Ped17] had done before. The postulate tested here is that it holds for *all* condensed phases, and that it holds well enough to carry second derivatives.

### 2.2 One line

**Theorem 1.** Let $\tau=T/h$, $\gamma=h'/h$ and $E_\alpha=\Phi_\alpha-\tau\Phi_\alpha'$. Under (P), for every phase,

$$U_\alpha=g+h\,E_\alpha(\tau),\qquad S^{\mathrm{res}}_\alpha=-\Phi_\alpha'(\tau),\qquad W_\alpha=g'+\gamma\,(U_\alpha-g).\tag{3}$$

*Proof.* $\partial a_\alpha/\partial T=\Phi_\alpha'$ gives the entropy and $U_\alpha=g+h\Phi_\alpha-T\Phi_\alpha'$. For the virial, $\partial\tau/\partial\ln\rho=-\gamma\tau$, so $W_\alpha=g'+\gamma h\Phi_\alpha-\gamma\tau h\Phi_\alpha'=g'+\gamma hE_\alpha$. $\square$

Three things follow at once. Lines of constant residual entropy are lines of constant $\tau$, the same family $T\propto h(\rho)$ in every phase. The density-scaling exponent $(\partial W/\partial U)_\rho=\gamma(\rho)$ is common to all phases. And at a given density every state of every phase lies on one straight line in the $(U,W)$ plane.

The functions are read off the liquid. On a liquid adiabat $\tau=\tau_0$, so $T_{\mathrm{ad}}(\rho)\propto h$. The representation (2) is unchanged by $h\to\lambda h$, $g\to g+c\,h$ with a matching redefinition of the $\Phi_\alpha$, and we fix this freedom by $h\equiv T_{\mathrm{ad}}$ and $g\equiv U_{\mathrm{ad}}$, the temperature and energy on the adiabat through the triple-point liquid. Then $g'=W_{\mathrm{ad}}$ and the line is

$$W=W_{\mathrm{ad}}(\rho)+\gamma(\rho)\,\big[U-U_{\mathrm{ad}}(\rho)\big],\qquad\gamma=\frac{d\ln T_{\mathrm{ad}}}{d\ln\rho}.\tag{4}$$

### 2.3 The master curve

**Theorem 2.** A condensed phase held at temperature $T$ and pressure $P$ with density $\rho$ has residual internal energy

$$U=\Lambda(\rho;T,P)\equiv U_{\mathrm{ad}}(\rho)+\frac{P/\rho-RT-W_{\mathrm{ad}}(\rho)}{\gamma(\rho)}.\tag{5}$$

*Proof.* Insert $W=P/\rho-RT$ in Eq. (4). $\square$

At given $(T,P)$ the energy of every condensed phase is therefore one function of its density, computable from the liquid alone. A calorimeter measures energies; Eq. (5) converts them to densities. We call

$$M(\rho;T,P)\equiv-\frac{\partial\Lambda}{\partial\ln\rho}\tag{6}$$

the *line modulus*: a one per cent increase in density lowers the energy by $M/100$. Figure 1 shows the master curve for four substances, with the outcome of the test of Section 4 already marked on it.

![**Figure 1.** The master curve at work. Each panel shows, at one temperature, the enthalpy that any condensed phase must have as a function of its molar volume, computed from the liquid's equation of state alone (Eq. 5 plus $P/\rho$), measured from a reference phase. Open circles: where a phase must sit, given its calorimetric heat. Orange diamonds: where it is measured to sit. Argon and ethane are successes; oxygen is fair, with an extrapolated equation of state; nitrogen is a failure, the predicted contraction being about twice the measured one. In the argon panel the curve is drawn at the triple point and the x-ray point was taken 0.8 K below it; Table 1 makes the comparison at equal temperature.](figures/fig1_master_curve.png)

### 2.4 Heat capacity, thermal expansion and stiffness

Write $c_v^{\mathrm{res}}=(\partial U/\partial T)_\rho$ for the residual isochoric heat capacity of the phase in question and $c_P^{\mathrm{res}}\equiv c_p-c_p^{\mathrm{ig}}+R$ for its isobaric counterpart, a purely calorimetric quantity. Let $K_T$ be the isothermal bulk modulus, $\alpha_V$ the volumetric expansion coefficient, and $K_\sigma\equiv(\partial P/\partial\ln\rho)_{S^{\mathrm{res}}}$ the bulk modulus at constant residual entropy.

**Theorem 3.** Under (P), for every phase,

$$K_\sigma=\gamma\,(\rho M+P),\tag{7}$$

$$\alpha_VK_T=\rho\,(R+\gamma\,c_v^{\mathrm{res}}),\qquad\alpha_VK_\sigma=\rho\,(R+\gamma\,c_P^{\mathrm{res}}).\tag{8}$$

*Proof.* The first relation in (8) is $(\partial P/\partial T)_\rho=\rho[R+(\partial W/\partial T)_\rho]$ with $(\partial W/\partial T)_\rho=\gamma c_v^{\mathrm{res}}$ from (4). For (7), differentiate $P=\rho(RT+W)$ at constant $\tau$, where $dT/d\ln\rho=\gamma T$ and $d(U-U_{\mathrm{ad}})/d\ln\rho=\gamma(U-U_{\mathrm{ad}})$; this gives $K_\sigma=P+\rho[\gamma RT+W_{\mathrm{ad}}'+(\gamma'/\gamma+\gamma)(W-W_{\mathrm{ad}})]$, and differentiating (5) shows that the bracket equals $\gamma(M+W+RT)-P/\rho$; since $\rho(W+RT)=P$, Eq. (7) follows. For the second relation in (8), note that $\Lambda_H\equiv\Lambda+P/\rho$ is the residual enthalpy plus $RT$, with $(\partial\Lambda_H/\partial T)_\rho=-R/\gamma$ and, by (6) and (7), $\partial\Lambda_H/\partial\ln\rho=-K_\sigma/(\rho\gamma)$. Differentiating along an isobar, $c_P^{\mathrm{res}}=-R/\gamma+K_\sigma\alpha_V/(\rho\gamma)$. $\square$

Equations (8) are a pair of Grüneisen relations. They have the textbook form, thermal expansion times stiffness equals heat capacity times a Grüneisen factor, but the factor $\gamma(\rho)$ and the modulus $K_\sigma$ belong to the *liquid's* line. Dividing them, $K_\sigma/K_T=(R+\gamma c_P^{\mathrm{res}})/(R+\gamma c_v^{\mathrm{res}})$, the analogue of $K_S/K_T=c_p/c_v$.

Given the density of a solid and its measured heat capacity, (7) and (8) return its expansion coefficient and its bulk modulus:

$$\alpha_V=\frac{\rho\,(R+\gamma c_P^{\mathrm{res}})}{K_\sigma},\qquad c_v^{\mathrm{res}}=\frac{c_P^{\mathrm{res}}-RT\alpha_V}{1+\gamma T\alpha_V},\qquad K_T=K_\sigma-\gamma T\rho\,(R+\gamma c_v^{\mathrm{res}}).\tag{9}$$

The middle relation is the identity $(\partial U/\partial\ln\rho)_T=W-\gamma Tc_v^{\mathrm{res}}$. Nothing in (9) is fitted and nothing in it comes from a measurement of volume.

### 2.5 The heat and the volume of any transition

**Theorem 4 (mean-isomorph theorem).** Let phases 1 and 2 coexist at $(T,P)$. Under (P),

$$\Delta H_{1\to2}=\int_{V_1}^{V_2}\frac{K_\sigma}{\gamma}\,dV,\qquad\text{hence}\qquad\frac{dP}{dT}\bigg|_{\mathrm{coex}}=\frac{1}{\Delta V}\int_{V_1}^{V_2}\Big(\frac{\partial P}{\partial T}\Big)_{\!S^{\mathrm{res}}}dV,\tag{10}$$

where the integrand is evaluated along the master curve at the fixed $(T,P)$.

*Proof.* Ideal-gas terms cancel between two phases at the same temperature, so $\Delta H=\Delta U+P\Delta V=\Lambda_H(\rho_2)-\Lambda_H(\rho_1)$. As in the proof of Theorem 3, $d\Lambda_H/d\ln\rho=-K_\sigma/(\rho\gamma)$, and $d\ln\rho=-\rho\,dV$. This is the first statement. The second is the Clausius–Clapeyron equation, $dP/dT=\Delta H/(T\Delta V)$, together with $K_\sigma/(\gamma T)=(\partial P/\partial\ln\rho)_{S^{\mathrm{res}}}/(\partial T/\partial\ln\rho)_{S^{\mathrm{res}}}$. $\square$

In words: *the slope of any coexistence line between condensed phases is the average, over the volume gap between the two phases, of the slope of the configurational adiabats that thread the gap.* Isomorph theory's statement that the melting line is parallel to a liquid adiabat [GSP09, PCB16] is the limit of a vanishing gap. The finite gap matters because $K_\sigma/\gamma$ rises steeply as the volume falls, which is why melting lines are steeper than liquid adiabats; the second-order term of the first paper (its Eq. 10) is the leading term of the expansion of our Eq. (10) in the gap. To lowest order the first statement reads $\Delta H/\Delta V\approx K_\sigma/\gamma$, which has the form of the Stacey–Irvine relation [SI77] with the liquid's line supplying the modulus and the exponent. Equation (10) applies unchanged to a transition between two crystals. One consequence is used in Section 5.3: to first order the pressure coefficient of a transition temperature is $dT/dP\approx\gamma T/K_\sigma$, a property of the line that does not involve the heat of the transition at all.

### 2.6 What the postulate does not give

The postulate leaves each $\Phi_\alpha$ free. The relations above need only the energy of a phase, which calorimetry supplies. They are silent on the constant in its entropy, and therefore on the temperature at which two phases have equal free energy: transition temperatures and melting points are inputs. Section 5.4 shows with isomers that this is not a gap that a cleverer use of the liquid could close.

## 3. How the test was run

**Order of events.** The predictions were computed and written to disk (`results_crossphase/predictions_frozen.json`, 2 December 2026, 17:27 EST) and the pass marks and inclusion rules were written down (`results_crossphase/preregistration.md`) before any of the literature searches for measured solid properties had returned. Deviations from that plan are listed in Section 6.

**Prediction side.** Liquids: reference equations of state as implemented in CoolProp 8.1.0 [Bel14]. Enthalpies of fusion: *CRC Handbook* values distributed with the `chemicals` package [chem] (measured values only; the package's estimated values were excluded). Transition temperatures and enthalpies of transition: calorimetric literature, cited with each value. No measured volume, expansion coefficient or compressibility of a solid enters any prediction, with one stated exception: for a solid–solid transition far below the melting point, the measured volume of one of the two phases is used and the other is predicted.

**The frozen crystal.** Where a prediction is needed away from the triple point, or needs a heat capacity, the crystal is given the simplest $\Phi_\alpha$ compatible with (2), that of a classical harmonic solid, $a_s=g+c_1h+RT[(f/2)\ln(h/T)+c_0]$, so that $c_v^{\mathrm{res}}=(f/2)R$. The constant $c_1$ is fixed at the triple point by the enthalpy of fusion; $f=3$ for atoms and for rotator phases (rotation treated as free), 5 for linear and 6 for non-linear molecules. These numbers were frozen with the rest.

**Measurement side.** Molar volumes from diffraction or dilatometry, expansion coefficients, bulk moduli and elastic constants, transition volumes and pressure coefficients of transition temperatures were collected from the primary literature and reviews. Every value used is listed with its source in `data/solid_measurements.json`.

**Pass marks, fixed in advance.** T1, crystal density at the triple point against direct measurements: median absolute error at most 1.5 %. T2, solid–solid transitions: correct sign throughout and median absolute error at most 25 % in the volume change or the pressure coefficient. T3, expansion coefficient and bulk modulus of the solid: median absolute error at most 25 % and 30 %. In each test the primary set consists of the substances whose reference liquid state lies inside the stated validity range of the equation of state; the others are reported separately and do not count either way. Two decision rules were written down: if T1 fails, the hypothesis is dead even for melting; if T1 passes but T2 and T3 both fail, the generalisation to all condensed phases is rejected.

**Two diagnostics that use only the liquid.** Under the postulate the predictions cannot depend on which liquid adiabat serves as the reference. Starting the adiabat from saturated-liquid states at 1.0 to 1.3 times the triple-point temperature changes the predicted crystal volume by 0.3–2.9 % for eleven of twelve substances tried (6.4 % for carbon dioxide, whose liquid range is short), and the modulus $K_\sigma$ at the crystal's density by 2–8 % for argon, neon, methane, propane, benzene and cyclohexane, 12–20 % for nitrogen, carbon dioxide, acetone, krypton and xenon, and 27–34 % for ethane, ammonia, ethylene and methanol. This is the theory's own estimate of its uncertainty, obtained before any comparison with solids. Second, argon, krypton and xenon obey corresponding states, so their line functions should coincide in reduced units. They do not: the short technical equations for krypton and xenon give an exponent $\gamma$ that rises with density along the adiabat, where the reference-quality equations for argon, neon, nitrogen and methane all give one that falls. We therefore decided, before seeing solid data, not to count second-derivative predictions for krypton and xenon.

## 4. Results

### 4.1 Crystal density (T1)

**Table 1.** Test T1: molar volume of the crystal (cm³/mol). One row per substance: the direct measurement (diffraction or dilatometry) closest to the triple point. Predicted: frozen before the measurements were collected, from the liquid's equation of state and the calorimetric enthalpy of fusion; below the triple point the frozen harmonic isobar is used. Errors are in density. Rows with *yes* in the last column have a reference liquid state outside the validity range of the equation of state.

| Substance | crystal phase | $T$ (K) | $T/T_t$ | $V_s$ predicted | $V_s$ measured | density error (%) | measurement | source | EOS extrapolated |
|---|---|---|---|---|---|---|---|---|---|
| Oxygen | γ (cubic, rotator) | 54.4 | 1.00 | 23.51 | 23.69 | +0.76 | x-ray volumes (Barrett et al.) extrapolated to the triple point | [Rod78] | yes |
| Nitrogen | β (hcp, rotator) | 63.1 | 1.00 | 29.79 | 29.28 | −1.71 | neutron powder diffraction | [MHB20] | no |
| Argon | fcc | 83.0 | 0.99 | 24.96 | 24.59 | −1.50 | x-ray lattice parameter a = 5.46612 Å | [Sch73] | no |
| Xenon | fcc | 158.8 | 0.98 | 38.31 | 38.50 | +0.51 | $P=0$ volume of the isotherm, normalised to dilatometric data | [And72] | no |
| Benzene | $Pbca$ | 270.1 | 0.97 | 75.29 | 76.36 | +1.43 | x-ray, a = 7.460, b = 9.666, c = 7.034 Å | [CCS58] | yes |
| Krypton | fcc | 110.0 | 0.95 | 29.09 | 29.69 | +2.06 | $P=0$ volume of the isotherm, normalised to x-ray data | [And72] | yes |
| Chlorine | $Cmca$ | 160.0 | 0.93 | 32.81 | 35.08 | +6.90 | neutron powder diffraction | [PHT84] | yes |
| Cyclohexane | I (fcc, rotator) | 255.0 | 0.91 | 100.46 | 99.53 | −0.93 | single-crystal x-ray, cubic a = 8.712(4) Å | [BC23] | no |
| Methanol | β | 160.0 | 0.91 | 32.29 | 32.33 | +0.14 | single-crystal x-ray (high-temperature phase) | [KDB08] | no |
| Carbon dioxide | $Pa\bar{3}$ | 195.0 | 0.90 | 29.08 | 28.11 | −3.34 | authors' fit to measured densities, upper end of its range | [Man17] | yes |
| Methane | I (fcc, rotator) | 80.0 | 0.88 | 32.36 | 31.95 | −1.28 | neutron powder diffraction | [MHB20] | no |
| Ammonia | $P2_13$ | 171.2 | 0.88 | 19.12 | 20.42 | +6.80 | powder x-ray, cubic a = 5.138 Å at −102 °C | [OT59] | yes |
| Toluene | $P2_1/c$ | 150.0 | 0.84 | 86.71 | 86.15 | −0.64 | single-crystal x-ray | [NSR10] | yes |
| Ethylene | $P2_1/n$ | 85.0 | 0.82 | 37.45 | 37.39 | −0.15 | single-crystal x-ray, a = 4.626, b = 6.620, c = 4.067 Å, β = 94.39° | [VNV79] | yes |
| Neon | fcc | 19.9 | 0.81 | 13.66 | 13.76 | +0.73 | $P=0$ volume of the isotherm | [And72] | no |
| Ethanol | $Pc$ | 87.0 | 0.55 | 45.06 | 44.96 | −0.24 | single-crystal x-ray | [Jon76] | yes |

Direct measurements of a crystal's density exactly at its triple point turned out to be rare; most diffraction work is done some way below. Table 1 therefore lists, for each of 16 substances, the direct measurement closest to the triple point, and Fig. 2 shows the errors.

![**Figure 2.** Error of the predicted crystal density for 16 substances, one row each (temperature of the measurement in parentheses). Predictions were frozen before the measurements were collected. Blue circles: reference liquid state inside the validity range of the equation of state. Orange squares: equation of state extrapolated. The band is the pre-registered pass mark.](figures/fig2_density.png)

*The pre-registered criterion.* The plan did not say whether measurements made below the triple point count towards the mark, so both readings are given. On the strict reading, only two substances have a direct measurement at the triple point and an equation of state that covers the reference state: argon (x-ray, −1.5 %) and nitrogen (neutron diffraction, −1.7 %). Their median, 1.6 %, misses the 1.5 % mark by a tenth of a percentage point. On the wider reading, seven in-range substances have a direct measurement somewhere below the triple point (Table 1), and their median error is 0.9 %. The nitrogen value comes from a linear fit to neutron cell volumes [MHB20] that is itself 1.5 % below the volume obtained from the liquid density and the Clausius–Clapeyron equation [CDC75]; against the latter the prediction is off by 0.2 % (Table A1). We do not use that to rescue the strict reading.

*The wider picture.* Over all 16 substances the median error is 1.1 %. Ten lie inside 1.5 %, argon sits on the mark, and five lie outside: nitrogen (1.7 %), krypton (2.1 %), carbon dioxide (3.3 %), ammonia (6.8 %) and chlorine (6.9 %). The last four have reference states outside the range of their equations of state, for chlorine by two orders of magnitude in pressure. Ammonia is hydrogen-bonded; but methanol and ethanol, also hydrogen-bonded, come out within 0.3 %, so we draw no rule from that.

*Under pressure.* Cheng, Daniels and Crawford [CDC75] measured the molar volumes of solid and liquid nitrogen and methane directly along their melting curves to 1 GPa by a weighing method. Compared at the measured pressures (Fig. 3, Table A3), the melting model of the first paper [P1] gives the density of the solid within 0.3–0.8 % for nitrogen (median 0.5 %) and within 0.02–0.8 % for methane (median 0.4 %). The volume change on melting, a small difference of two large numbers, is within 3–13 % for methane and too large by 13–36 % for nitrogen. The model's melting temperature at a given pressure is within 0.7 % for methane; for nitrogen it runs high, by 10 % at 1 GPa.

![**Figure 3.** Molar volumes of the crystal and the liquid along the melting curve. Symbols: direct measurements by the weighing method [CDC75]. Lines: the melting model of the first paper, with nothing fitted to these data.](figures/fig3_melting_volumes.png)

One more check of the first paper came out of this search. Neopentane has no melting-line correlation in the data set used there; Woznyj *et al.* [WPL84] measured its melting line to 200 MPa and found an initial slope of 0.776 K/MPa. The frozen prediction is 0.762 K/MPa.

### 4.2 Solid–solid transitions (T2)

**Table 2.** Test T2: solid–solid transitions. Predicted volume change from the calorimetric enthalpy of transition and the liquid's line; $dT/dP=T\Delta V/\Delta H$. *Route* says where the volume of the high-temperature phase came from. Measured volume changes are direct (x-ray, piston) for ethane and oxygen; for nitrogen and carbon monoxide they were derived by the original authors from the measured transition line, and for neopentane they are derived here from the measured transition line and the calorimetric heat.

| Substance, transition | $T_{\mathrm{trs}}$ (K) | $\Delta H_{\mathrm{trs}}$ (kJ/mol) | route | $\Delta V$ predicted (cm³/mol) | $\Delta V$ measured | error (%) | $dT/dP$ predicted (K/MPa) | sources | EOS extrapolated |
|---|---|---|---|---|---|---|---|---|---|
| Ethane, ordered → plastic I | 89.81 | 2.282 | both phases from the liquid (summed heats) | 2.90 | 3.05 | −5 | 0.114 | [AC76], [KGP08] | no |
| Ethane, ordered → plastic I (Roder's heats) | 89.77 | 2.437 | both phases from the liquid (summed heats) | 3.26 | 3.05 | +7 | 0.120 | [Rod76], [KGP08] | no |
| Neopentane, II → plastic I | 140.50 | 2.631 | high-T phase from the frozen model | 6.48 | 5.60 | +16 | 0.346 | [ESM69], [WPL84] | yes |
| Oxygen, β → γ (plastic) | 43.80 | 0.743 | measured volume of the high-T phase | 1.40 | 1.18 | +18 | 0.082 | [GJ29], [Rod78], [Rod78] | yes |
| Nitrogen, α → β (plastic) | 35.62 | 0.230 | measured volume of the high-T phase | 0.56 | 0.31 | +80 | 0.087 | [Mar14], [MHB20], [BS73] | no |
| Carbon monoxide, α → β (plastic) | 61.55 | 0.627 | both phases from the liquid (summed heats) | 2.04 | 0.92 | +122 | 0.200 | [FGS77] (heat not verified) | yes |
| Cyclohexane, II → plastic I | 186.10 | 6.740 | measured volume of the high-T phase | 8.06 | — | — | 0.223 | [RH43], [KFAR73], [BC23] | yes |

Figure 1 showed what the claim means for a transition; Fig. 4 and Table 2 give the results.

![**Figure 4.** Volume change at solid–solid transitions: predicted from the calorimetric heat of transition against measured. Blue circles count towards the pre-registered mark; orange squares use an extrapolated equation of state and do not. Cyclohexane is a prediction for which no measurement was found.](figures/fig4_transitions.png)

*Ethane.* Three condensed phases of ethane meet within 0.6 K: the liquid, the plastic crystal I, and the ordered crystal below it (a further phase, stable over a tenth of a kelvin in between, is lumped with the transition). Two heats are known from calorimetry, 583 J/mol for melting and 2282 J/mol for the transition [AC76]. Applying the master curve twice, from the liquid, gives a volume step of 2.90 cm³/mol between the two crystals. X-ray diffraction gives 3.05 cm³/mol [KGP08]. With the other published split of the heats [Rod76] the prediction is 3.26. No measured volume of either crystal enters. The same calculation gives 0.99 cm³/mol for the volume change on melting, against 1.05 derived from the melting slope [AC76, ST76]. The measured step between the crystals is less certain than these figures suggest. An indirect estimate exists: the transition line is reported to run roughly parallel to the melting line, about 0.5 K below it [ST76], and if it were exactly parallel the Clausius–Clapeyron equation would require 4.1 cm³/mol. (The abstract of [AC76] quotes derived volume changes of 1.05 and 4.1 cm³/mol "for the transition and fusion"; the measured melting slope and the two heats reproduce these numbers as fusion and transition, in that order, and we read them so.) The prediction lies 5 % below the direct value and 29 % below the indirect one.

*Neopentane and oxygen.* For neopentane the transition line was measured to 200 MPa [WPL84]; with the calorimetric heat [ESM69] it corresponds to a volume change of 5.60 cm³/mol, against a predicted 6.48 (+16 %). For the β–γ transition of oxygen the measured volume change is 1.18 cm³/mol [Rod78] and the prediction 1.40 (+18 %). Both use equations of state far outside their range, so they do not count, but they are on the right side of the pass mark.

*Nitrogen and carbon monoxide.* Here the claim fails. For the α–β transition of nitrogen the prediction is 0.56 cm³/mol; the transition line gives 0.31 ± 0.03 [BS73] and neutron cell volumes give 0.27 [MHB20]. For carbon monoxide the prediction is 2.04 against 0.92 ± 0.02 [FGS77]. (For carbon monoxide the heat of transition could not be verified against a primary source, and its equation of state is extrapolated; nitrogen has neither excuse.) The sign is right and the size is wrong by a factor of two.

*Verdict.* The sign is right for all five transitions. In the primary set the errors are 5 % for ethane and 80 % for nitrogen, a median of 42 % against a mark of 25 %: the test is failed. Taken over all five transitions regardless of range the median is 18 %, but that set is not the one that was fixed in advance, and no median hides the fact that one in-range prediction is wrong by 80 %.

### 4.3 Stiffness and thermal expansion (T3)

The measurements that could be obtained are of three kinds: isothermal bulk moduli of the rare-gas solids from compression isotherms extrapolated to zero pressure [And72]; the thermal expansion of solid argon, nitrogen, methane, oxygen and carbon dioxide from diffraction [Sch73, MHB20, Rod78, Man17]; and adiabatic bulk moduli of eleven crystals close to their triple points, from elastic constants measured by Brillouin scattering or ultrasonics [GS74, LJMS76, GS71, MKLS75, KC76, KC75, GKC79, RS82, KBPC85, AKC78, Marx82, HEW64]. The prediction is the frozen harmonic crystal of Section 3, evaluated at the temperature of each measurement; the adiabatic modulus follows from $K_S=K_T+TV\beta_V^2/c_v$ with $\beta_V=\alpha_VK_T$. All 39 comparisons are in Table A2.

![**Figure 5.** Left and centre: solid argon along its zero-pressure isobar. Blue lines: predicted from liquid argon's equation of state and the enthalpy of fusion. Diamonds and thin line: measured [And72, Sch73]. Right: adiabatic bulk modulus of eleven crystals near their triple points; open diamonds measured, filled symbols predicted (blue circles count towards the pre-registered mark, orange squares do not), with the error of the prediction at the right.](figures/fig5_response.png)

*Argon.* The predicted isothermal bulk modulus is within 1 % of the measured value at 77 K, 4 % at 60 K and 6 % at 40 K. The predicted expansion coefficient is within 2 % at the triple point and at 77 K, and 5 % at 60 K. Neither curve in Fig. 5 contains anything taken from the solid except the enthalpy of fusion. The predicted thermal-pressure coefficient, 2.73 MPa/K, lies above the two published values, 2.3 MPa/K [And72] and 2.6 ± 0.1 MPa/K (Benson, quoted in [Sch73]).

*Eleven crystals.* For the four substances that count under the pre-registered rules the adiabatic modulus is off by +2 % (argon), +5 % (methane), −12 % (nitrogen) and +10 % (cyclohexane, against the ultrasonic value; 0 % against the Brillouin value, whose authors report dispersion). For neon, oxygen and benzene, which do not count, the errors are +4 %, +6 % and −7 %. Krypton, xenon and carbon monoxide come out 14–17 % low; all three have short technical equations of state. Ammonia is 27 % low.

*Krypton and xenon through argon.* With their own equations of state the isothermal moduli of krypton and xenon are wrong by more than a factor of two, as the liquid-only conformality check had predicted before any solid datum was read. If the argon prediction is applied in reduced units instead, the measured moduli of krypton and xenon between 0.6 and 0.98 $T_t$ are reproduced within about 6 % and their volumes within 2 %. That is a statement about corresponding states as much as about this theory, but it places the failure in the equations of state.

*Thermal expansion beyond argon.* For methane the predicted coefficient at 80 K is 13 % above the neutron value. For nitrogen at 60 K it is 53 % too high. For carbon dioxide at 195 K it is 54 % too low and for γ-oxygen 36 % too low, both with extrapolated equations of state. Thermal expansion is therefore confirmed for one substance and refuted for at least one.

*Two cautions about the successes.* First, the heat-capacity route of Eq. (9), which the pre-registration named as the primary method, could not be run, because heat capacities of these solids near their triple points are not available from open sources. The harmonic route assumes $c_v^{\mathrm{res}}=(f/2)R$. For argon the measured isochoric heat capacity is $2.6R$ [And72], that is $c_v^{\mathrm{res}}=1.1R$ (part of the shortfall is quantum, part anharmonic). Inserting the measured value in Eqs. (7)–(8) gives, at 77 K, a bulk modulus 16 % too high and an expansion coefficient 33 % too low. Read the other way, the measured thermal-pressure coefficients require an exponent of 5.2–6.3 for the crystal, against 4.7 on the liquid's line at the same density: 10–30 % larger. In the Lennard-Jones model the two exponents differ by about one per cent at coexistence [PCB16], so a difference of this size, if real, belongs to the real substance; it may equally reflect quantum effects in the heat capacity or the spread of the measured thermal-pressure coefficients. The close agreement of the harmonic route in $K_T$ and $\alpha_V$ therefore owes something to two errors of opposite sign, and the honest uncertainty on those two quantities taken separately is 15–30 %. The adiabatic modulus does not share this weakness: it is dominated by $K_\sigma$, which comes from the line alone, and it changes by 3 % when the measured heat capacity replaces the harmonic one. Second, for a rotator crystal the result depends on treating rotation as free ($f=3$): with $f=6$ the cyclohexane modulus would come out 36 % low. That choice was fixed before the data were read, but it is a choice.

### 4.4 Scorecard

| Test | Mark fixed in advance | Outcome in the primary set | Verdict |
|---|---|---|---|
| T1, crystal density at the triple point | median error ≤ 1.5 % | measured at the triple point (2 substances): 1.6 %. Measured at or below it (7 substances): 0.9 % | borderline: missed by 0.1 point on the strict reading, met on the wider one |
| T2, solid–solid transitions | right sign for all; median error ≤ 25 % | sign right for all five. Ethane 5 %, nitrogen 80 % | **failed** |
| T3, stiffness | median error ≤ 30 % | argon $K_T$ 1–6 %; adiabatic modulus of four crystals 2–12 %, median 5 % | met, by the harmonic route instead of the planned one |
| T3, thermal expansion | median error ≤ 25 % | argon 2 %, methane 13 %, nitrogen 53 % | met on the median; one of three is wrong by half |

The decision rules written beforehand did not anticipate this pattern, and read literally they settle nothing. The rule for rejecting the generalisation required T2 and T3 both to fail, and T3 did not. The rule "T1 fails, so the hypothesis is dead even for melting" would be triggered only by the strictest reading of T1, by a tenth of a percentage point on two substances, against direct volumes for 16 substances and two melting curves that agree at the one per cent level. We do not shelter behind either reading. A claim about *every* condensed phase is refuted by one clear counter-example with a trustworthy equation of state, and nitrogen is one: the volume change at its ordering transition is over-predicted by 80 % and its thermal expansion by 53 %. We therefore reject the claim in its general form. That rejection is our judgement, and it is stricter than the rule we wrote.

## 5. Discussion

### 5.1 What survives

The density of a crystal, at its triple point and along its melting curve to 1 GPa, follows from the liquid and one heat to about one per cent wherever the equation of state can be trusted. This supports the first paper with direct volumetric data: diffraction volumes for 16 substances and the weighing-method volumes of [CDC75]. Beyond it, two things are new. The stiffness of the crystal follows too: for five of eleven crystals the adiabatic bulk modulus is within 7 %, and the five are a rare gas, a quantum solid, a diatomic, a tetrahedral molecule and an aromatic; cyclohexane, whose two measurements differ by 10 %, would make six. And for ethane, the one substance where three condensed phases can be compared at a single temperature with an equation of state in range, the master curve places both crystals within the spread of the measurements.

### 5.2 Why nitrogen and carbon monoxide fail

This subsection is interpretation after the fact. The α phases of nitrogen and carbon monoxide are ordered by the electric quadrupole–quadrupole interaction. That energy falls off as the fifth power of distance, so under compression it grows as $\rho^{5/3}$: its own virial–energy slope is 5/3, where the liquid's line has a slope $\gamma$ near 5. Suppose a fraction $x$ of the heat of a transition is of this kind. Repeating the step from Eq. (4) to Eq. (5) with a virial $\tfrac53u_Q$ in place of $\gamma u_Q$ for that part shows that only the fraction $1-x+5x/(3\gamma)$ of the heat moves the phase along the master curve. The line then over-predicts the volume change by the inverse of that factor: by $3\gamma/5$ if the heat were purely quadrupolar, which is 2.9 for nitrogen and 3.4 for carbon monoxide at the densities concerned. The observed factors, 1.8–2.1 for nitrogen (depending on which measurement is taken) and 2.2 for carbon monoxide, correspond to $x\approx0.7$–$0.8$ for both. In ethane, neopentane and oxygen the ordering is steric, a matter of how shapes pack, and the energy involved has the same origin as the liquid's own. The postulate of Section 2.1 is therefore too strong as stated. A defensible version is: *condensed phases share the liquid's line to the extent that the energy separating them scales with density as the liquid's does.* That is close to a tautology unless one can say in advance which transitions qualify; the working rule suggested by these five cases is that orientational ordering of small molecules with large quadrupoles does not. This was the first of the three ways we expected the claim to fail (Section 1). The rule can be tested on any other transition driven by multipolar ordering, and it predicts the size of the discrepancy, not only its existence.

### 5.3 What it is good for

For a new compound with a liquid equation of state and a calorimetric trace, the relations of Section 2 give, without handling the solid mechanically: the density of each solid phase that is reached by a steric transition; the adiabatic bulk modulus of the crystal near melting, to perhaps 10–15 %; and the pressure coefficient of a plastic-crystal transition, which to first order is $\gamma T/K_\sigma$ and hardly depends on the heat at all. The last is the quantity that sets how far pressure can drive the transition in barocaloric cooling with plastic crystals [Llo19]. The prediction for cyclohexane in Table 2, 8.1 cm³/mol and 0.22 K/MPa, has no measurement to face in the sources we could reach, and is offered as a test.

### 5.4 What even this cannot do: the melting point

**Table 3.** Isomers: nearly the same liquid, very different melting points. Liquid properties from the reference equations of state; melting points and enthalpies of fusion from the CRC Handbook.

| Family | Isomer | $T_b$ (K) | $T_c$ (K) | liquid volume at $T_b$ (cm³/mol) | $\Delta H_{\mathrm{vap}}(T_b)$ (kJ/mol) | $T_m$ (K) | $\Delta H_{\mathrm{fus}}$ (kJ/mol) | $T_m/T_c$ |
|---|---|---|---|---|---|---|---|---|
| xylenes | o-Xylene | 417.5 | 630.3 | 138.0 | 36.38 | 248.2 | 13.60 | 0.394 |
| xylenes | m-Xylene | 412.2 | 616.9 | 140.6 | 36.11 | 225.3 | 11.60 | 0.365 |
| xylenes | p-Xylene | 411.5 | 616.2 | 141.0 | 35.71 | 286.1 | 17.12 | 0.464 |
| xylenes | Ethylbenzene | 409.3 | 617.1 | 139.6 | 35.60 | 178.2 | 9.18 | 0.289 |
| pentanes | n-Pentane | 309.2 | 469.7 | 118.3 | 25.81 | 143.2 | 8.40 | 0.305 |
| pentanes | Isopentane | 301.0 | 460.3 | 117.9 | 24.77 | 113.2 | 5.15 | 0.246 |
| pentanes | Neopentane | 282.7 | 433.7 | 120.0 | 22.78 | 256.4 | 3.10 | 0.591 |
| butenes | 1-Butene | 266.8 | 419.3 | 89.7 | 22.01 | 87.8 | 3.96 | 0.210 |
| butenes | cis-2-Butene | 276.9 | 435.8 | 87.7 | 23.24 | 134.3 | 7.31 | 0.308 |
| butenes | trans-2-Butene | 274.0 | 428.6 | 89.6 | 22.73 | 167.6 | 9.76 | 0.391 |
| butenes | Isobutene | 266.1 | 418.1 | 89.6 | 21.97 | 132.9 | 5.92 | 0.318 |
| butanes | n-Butane | 272.7 | 425.1 | 96.7 | 22.42 | 135.1 | 4.66 | 0.318 |
| butanes | Isobutane | 261.4 | 407.8 | 97.9 | 21.22 | 124.2 | 4.54 | 0.305 |

Every relation in this paper takes transition temperatures as given. Table 3 and Fig. 6 show why that cannot be avoided by a cleverer use of the liquid. The three xylenes and ethylbenzene boil within 8 K of one another, have critical temperatures within 14 K, liquid volumes within 2 % and heats of vaporisation within 2 %. They melt at 178, 225, 248 and 286 K. The three pentanes melt at 113, 143 and 256 K. The liquids are, for thermodynamic purposes, nearly the same; the crystals are not. A melting point is the temperature at which two free energies cross, and one of them belongs to a crystal whose packing the liquid knows nothing about.

![**Figure 6.** Isomers. Within each family the boiling points, a property of the liquid, nearly coincide. The melting points do not.](figures/fig6_isomers.png)

### 5.5 Limitations

The data are thin where they matter most. Only two transitions sit in the primary set, and one of them decides the verdict; for the other, ethane, the two available estimates of the measured volume change differ by a third. Solid heat capacities could not be obtained, so the response was tested with a harmonic assumption that is visibly imperfect for argon. Most elastic constants were taken from the abstracts of the original papers, retrieved through open bibliographic indexes, and not checked against the full texts. The measured volume changes for nitrogen and carbon monoxide were derived by their authors from transition lines, and that for neopentane by us from the measured line and the calorimetric heat; none of the three was measured directly. Half the substances have reference states outside the validity range of their equations of state; the liquid-only gauge test (Section 3) shows that this costs 0.3–3 % in density for most, and far more in second derivatives. The pre-registration was honest but not blind (Section 6). And the search for prior work, though it found no earlier test of this kind, was not exhaustive.

## 6. Deviations from the pre-registration

1. *T3 method.* The plan named the heat-capacity route as primary. No heat capacities of the solids could be found in open sources, so the harmonic route, whose numbers were frozen in advance, was used instead.
2. *T3 quantities.* The plan named $K_T$ and $\alpha_V$ at the triple point. For most crystals only adiabatic elastic constants exist, slightly below the triple point; the frozen crystal was evaluated at the temperature of each measurement and $K_S$ compared.
3. *T1 selection.* The plan assumed direct densities at the triple point would exist. They mostly do not, and the plan was ambiguous about measurements below it. The rule "one row per substance, the direct measurement closest to the triple point" was set after seeing which measurements exist, though before computing errors for the new rows; both readings of the mark are reported.
4. *T2 counting.* Ethane appears twice in Table 2, once for each published split of its heats. It is counted once; counting it twice would have turned the primary-set median into 7 % and a nominal pass.
5. *T2 route for neopentane.* No measured volume of either phase was found, and the transition is far below the triple point. The volume of the plastic phase was taken from the frozen model, which the plan did not provide for.
6. *Inputs of lower quality than planned.* The heat of the nitrogen transition is from a secondary source [Mar14]; that of carbon monoxide could not be verified.
7. *Not blind.* A feasibility probe run before the freeze compared four predictions with values recalled from memory; the decision to proceed was taken on that basis. The interpretation in Section 5.2 was formed after the results were seen.

## 7. Conclusion

We asked whether a molecular substance's solids are written in its liquid, fixed the predictions, and looked. The density is, to about one per cent. The stiffness is, to about ten. The volume change of a solid–solid transition is when the ordering is steric and is not, by a factor of two, when it is quadrupolar; thermal expansion is right for argon and wrong for nitrogen. The general claim therefore does not stand, and what remains is a restricted one with a physical criterion for its validity. Along the way the theory produced two exact statements under its premise, the mean-isomorph theorem for coexistence lines and a pair of Grüneisen relations linking a crystal's response to the liquid's line, and one clean demonstration, with isomers, that melting temperatures lie outside the reach of any liquid-based theory.

## Data and code availability

The code, the data and this manuscript are public at https://github.com/tommac/the-solid-in-the-liquid; the state that corresponds to this version carries the tag `v1.0.1`, and `anc/verification-output.txt` is the record of the replay on that state. The script `anc/verify.py` replays the results with the Python standard library only: with an independent implementation it recomputes the frozen predictions for 28 of the 29 solids, the three tests, the volumes along the two melting curves and the summary statistics, and compares them with the committed files. It shares inputs with the main analysis, not code: the equation-of-state coefficients, the heats of fusion and crystal degrees of freedom recorded with the frozen predictions, and the measured values with their classification. The measured values were transcribed from the literature, and their provenance judged, by the AI system; the replay checks neither. Ammonia is not replayed, because its equation of state uses a term type that the replay does not implement. Predictions frozen before the comparison: `results_crossphase/predictions_frozen.json`; plan: `results_crossphase/preregistration.md`. Measured values with sources: `data/solid_measurements.json`. Model: `analysis/crossphase/xphase.py`, with the identities of Section 2 checked numerically in `selftest.py`. Comparison, tables and figures: `compare.py`, `melting_volumes.py`, `raregas_isobar.py`, `gauge_test.py`, `gauge_test2.py`, `make_tables2.py`, `make_figures2.py` in the same folder. The working notes of the literature search, which quote the sources at length, are not redistributed. The code is released under the MIT License and the text, figures and tables under CC BY 4.0.

## Funding and competing interests

This work received no external funding. The author is the founding editor of certXiv, the journal to which this paper is submitted; the submission is subject to the same automated reference check, code replay and AI review as any other.

## Use of AI tools and author responsibility

The derivations, the analysis code, the collection of measured values from the literature, the literature search and the text of this paper were produced with an AI system, Claude (Anthropic), run in Claude Code, working at the direction of the author. The author posed the question and directed the work, and read and approved the manuscript. The derivations, code, data collection and literature search were carried out by the AI system and were not independently re-derived or re-checked by the author, who takes responsibility for the submission. Measured values were taken from the sources cited with each value; for most elastic constants only the abstract of the original paper was read (Section 5.5). The bibliographic details of the theory references were checked against Crossref records, and the statements about prior work were checked by the same system against the text or the abstract of the cited papers, not by a specialist in the field.

## References

**Theory and software**

- **[P1]** T. Maciejewski, "Melting on the Liquid's Line: A parameter-free link between the heat, the volume and the pressure dependence of melting, tested on reference equations of state", certXiv: Journal of Certified and Reproducible Science 1 (12), certxiv:2612.00020 (2026), https://certxiv.org/abs/certxiv:2612.00020; code and data: https://github.com/tommac/melting-on-the-liquids-line. The melting model used here is the copy in `analysis/hsi.py` of this paper's repository.
- **[BPG08]** N. P. Bailey, U. R. Pedersen, N. Gnan, T. B. Schrøder and J. C. Dyre, Pressure-energy correlations in liquids. I. Results from computer simulations, J. Chem. Phys. 129, 184507 (2008). https://doi.org/10.1063/1.2982247
- **[GSP09]** N. Gnan, T. B. Schrøder, U. R. Pedersen, N. P. Bailey and J. C. Dyre, Pressure-energy correlations in liquids. IV. "Isomorphs" in liquid phase diagrams, J. Chem. Phys. 131, 234504 (2009). https://doi.org/10.1063/1.3265957
- **[Dyr14]** J. C. Dyre, Hidden scale invariance in condensed matter, J. Phys. Chem. B 118, 10007 (2014). https://doi.org/10.1021/jp501852b
- **[SD14]** T. B. Schrøder and J. C. Dyre, Simplicity of condensed matter at its core: generic definition of a Roskilde-simple system, J. Chem. Phys. 141, 204502 (2014). https://doi.org/10.1063/1.4901215
- **[AOP14]** D. E. Albrechtsen, A. E. Olsen, U. R. Pedersen, T. B. Schrøder and J. C. Dyre, Isomorph invariance of the structure and dynamics of classical crystals, Phys. Rev. B 90, 094106 (2014). https://doi.org/10.1103/physrevb.90.094106
- **[HKD15]** F. Hummel, G. Kresse, J. C. Dyre and U. R. Pedersen, Hidden scale invariance of metals, Phys. Rev. B 92, 174116 (2015). https://doi.org/10.1103/physrevb.92.174116
- **[PCB16]** U. R. Pedersen, L. Costigliola, N. P. Bailey, T. B. Schrøder and J. C. Dyre, Thermodynamics of freezing and melting, Nat. Commun. 7, 12386 (2016). https://doi.org/10.1038/ncomms12386
- **[Ped17]** U. R. Pedersen, K. Adrjanowicz, K. Niss and N. P. Bailey, Variation along liquid isomorphs of the driving force for crystallization, SciPost Phys. 2, 022 (2017). https://doi.org/10.21468/scipostphys.2.3.022
- **[SI77]** F. D. Stacey and R. D. Irvine, Theory of melting: thermodynamic basis of Lindemann's law, Aust. J. Phys. 30, 631 (1977). https://doi.org/10.1071/ph770631
- **[Bel14]** I. H. Bell, J. Wronski, S. Quoilin and V. Lemort, Pure and pseudo-pure fluid thermophysical property evaluation and the open-source thermophysical property library CoolProp, Ind. Eng. Chem. Res. 53, 2498 (2014). Version 8.1.0 used here. https://doi.org/10.1021/ie4033999
- **[chem]** C. Bell and contributors, chemicals: chemical properties component of the Chemical Engineering Design Library, version 1.5.2, https://github.com/CalebBell/chemicals; enthalpies of fusion from the CRC Handbook of Chemistry and Physics.
- **[Tim61]** J. Timmermans, Plastic crystals: a historical review, J. Phys. Chem. Solids 18, 1 (1961). https://doi.org/10.1016/0022-3697(61)90076-2
- **[Llo19]** P. Lloveras, A. Aznar, M. Barrio, Ph. Negrier *et al.*, Colossal barocaloric effects near room temperature in plastic crystals of neopentylglycol, Nat. Commun. 10, 1803 (2019). https://doi.org/10.1038/s41467-019-09730-9

**Sources of measured values**

- **[AC76]** T. Atake and H. Chihara, Calorimetric study of the phase changes in solid ethane, Chem. Lett. 5, 683 (1976). https://doi.org/10.1246/cl.1976.683
- **[AKC78]** S. F. Ahmad, H. Kiefte and M. J. Clouter, Brillouin scattering in single crystals of plastic cyclohexane, J. Chem. Phys. 69, 5468 (1978). https://doi.org/10.1063/1.436539
- **[AKC89]** V. Askarpour, H. Kiefte and M. J. Clouter, Elastic constants of alpha-CO by Brillouin spectroscopy, J. Chem. Phys. 90, 7014 (1989). https://doi.org/10.1063/1.456276
- **[And72]** M. S. Anderson, Experimental equations of state for solid neon, argon, krypton, and xenon, thesis, Iowa State University; Ames Laboratory report IS-T-537 (1972), https://www.osti.gov/biblio/4658659. Journal version: M. S. Anderson and C. A. Swenson, J. Phys. Chem. Solids 36, 145 (1975).
- **[BC23]** S. Bernes and S. Camargo, Cyclohexane plastic phase I: single-crystal diffraction images and new structural model, IUCrData 8, x230114 (2023). https://doi.org/10.1107/s2414314623001141
- **[BS73]** J. R. Brookeman and T. A. Scott, NQR study of the alpha-beta ordering transition in solid nitrogen as a function of pressure, J. Low Temp. Phys. 12, 491 (1973).
- **[CCS58]** E. G. Cox, D. W. J. Cruickshank and J. A. S. Smith, The crystal structure of benzene at -3 C, Proc. R. Soc. A 247, 1 (1958). https://doi.org/10.1098/rspa.1958.0167
- **[CDC75]** V. M. Cheng, W. B. Daniels and R. K. Crawford, Melting parameters of methane and nitrogen from 0 to 10 kbar, Phys. Rev. B 11, 3972 (1975). https://doi.org/10.1103/physrevb.11.3972
- **[ESM69]** H. Enokido, T. Shinoda and Y. Mashiko, Thermodynamic properties of neopentane from 4 K to the melting point and comparison with spectroscopic data, Bull. Chem. Soc. Jpn. 42, 84 (1969). https://doi.org/10.1246/bcsj.42.84
- **[FGS77]** E. Fukushima, A. A. V. Gibson and T. A. Scott, Pressure dependence of the melting and alpha-beta phase transition temperatures of carbon monoxide, J. Low Temp. Phys. 28, 157 (1977).
- **[GJ29]** W. F. Giauque and H. L. Johnston, The heat capacity of oxygen from 12 K to its boiling point and its heat of vaporization, J. Am. Chem. Soc. 51, 2300 (1929); value as used by Roder [Rod78]. https://doi.org/10.1021/ja01383a003
- **[GKC79]** P. H. Gammon, H. Kiefte and M. J. Clouter, Brillouin scattering in single crystals of beta-carbon monoxide: determination of the elastic constants at the triple point, J. Chem. Phys. 70, 810 (1979). https://doi.org/10.1063/1.437514
- **[GS71]** W. S. Gornall and B. P. Stoicheff, Determination of the elastic constants of xenon single crystals by Brillouin scattering, Phys. Rev. B 4, 4518 (1971). https://doi.org/10.1103/physrevb.4.4518
- **[GS74]** S. Gewurtz and B. P. Stoicheff, Elastic constants of argon single crystals determined by Brillouin scattering, Phys. Rev. B 10, 3487 (1974). https://doi.org/10.1103/physrevb.10.3487
- **[HEW64]** J. C. W. Heseltine, D. W. Elliott and O. B. Wilson, Elastic constants of single-crystal benzene, J. Chem. Phys. 40, 2584 (1964). https://doi.org/10.1063/1.1725566
- **[Jon76]** P.-G. Jonsson, Hydrogen bond studies. CXIII. The crystal structure of ethanol at 87 K, Acta Cryst. B 32, 232 (1976); cell as recorded in the Crystallography Open Database, entry 5910115. https://doi.org/10.1107/s0567740876002653
- **[KBPC85]** H. Kiefte, S. W. Breckon, R. Penney and M. J. Clouter, Elastic constants of ammonia by Brillouin spectroscopy, J. Chem. Phys. 83, 4738 (1985). https://doi.org/10.1063/1.448999
- **[KC75]** H. Kiefte and M. J. Clouter, Brillouin scattering in single crystals of gamma-oxygen: determination of the elastic constants at the triple point, J. Chem. Phys. 62, 4780 (1975). https://doi.org/10.1063/1.430427
- **[KC76]** H. Kiefte and M. J. Clouter, Brillouin scattering in single crystals of beta-nitrogen: determination of the elastic constants in the triple point, J. Chem. Phys. 64, 1816 (1976). https://doi.org/10.1063/1.432359
- **[KDB08]** M. T. Kirchner, D. Das and R. Boese, Cocrystallization with acetylene: molecular complex with methanol, Cryst. Growth Des. 8, 763 (2008); cell as recorded in the Crystallography Open Database, entry 4503067. https://doi.org/10.1021/cg0701877
- **[KFAR73]** R. Kahn, R. Fourme, D. Andre and M. Renaud, Crystal structure of cyclohexane I and II, Acta Cryst. B 29, 131 (1973). https://doi.org/10.1107/s0567740873002074
- **[KGP08]** N. A. Klimenko, N. N. Galtsov and A. I. Prokhvatilov, Structure, phase transitions, and thermal expansion of ethane C2H6, Low Temp. Phys. 34, 1038 (2008). https://doi.org/10.1063/1.3029759
- **[LJMS76]** D. Landheer, H. E. Jackson, R. A. McLaren and B. P. Stoicheff, Elastic constants of krypton single crystals determined by Brillouin scattering, Phys. Rev. B 13, 888 (1976). https://doi.org/10.1103/physrevb.13.888
- **[Man17]** T. P. Mangan, C. G. Salzmann, J. M. C. Plane and B. J. Murray, CO2 ice structure and density under Martian atmospheric conditions, Icarus 294, 201 (2017). https://doi.org/10.1016/j.icarus.2017.03.012
- **[Mar14]** P. Marquet, On the computation of moist-air specific thermal enthalpy, Q. J. R. Meteorol. Soc. 141, 67 (2015), arXiv:1401.3125, Appendix B, quoting V. G. Manzhelii and Yu. A. Freiman, Physics of Cryocrystals (AIP, 1997).
- **[Marx82]** S. V. Marx, Elastic constants of plastic crystals by Schaefer-Bergmann scattering: crystalline cyclohexane and deuteromethane, Ph.D. thesis, University of Illinois at Urbana-Champaign (1982), https://hdl.handle.net/2142/77349 (abstract).
- **[MHB20]** H. E. Maynard-Casely, J. R. Hester and H. E. A. Brand, Re-examining the crystal structure behaviour of nitrogen and methane, IUCrJ 7, 844 (2020). https://doi.org/10.1107/s2052252520007460
- **[MKLS75]** R. A. McLaren, H. Kiefte, D. Landheer and B. P. Stoicheff, Elastic constants of neon single crystals determined by Brillouin scattering, Phys. Rev. B 11, 1705 (1975). https://doi.org/10.1103/physrevb.11.1705
- **[NSR10]** S. K. Nayak, R. Sathishkumar and T. N. Guru Row, Directing role of functional groups in selective generation of C-H...pi interactions: in situ cryo-crystallographic studies on benzyl derivatives, CrystEngComm 12, 3112 (2010); cells as recorded in the Crystallography Open Database, entries 7238223 and 7238224. https://doi.org/10.1039/c001190h
- **[OT59]** I. Olovsson and D. H. Templeton, X-ray study of solid ammonia, Acta Cryst. 12, 832 (1959). https://doi.org/10.1107/s0365110x59002420
- **[PHT84]** B. M. Powell, K. M. Heal and B. H. Torrie, The temperature dependence of the crystal structures of the solid halogens, bromine and chlorine, Mol. Phys. 53, 929 (1984); cell as recorded in the Crystallography Open Database, entry 9013123. https://doi.org/10.1080/00268978400102741
- **[RH43]** R. A. Ruehrwein and H. M. Huffman, Thermal data. XVII. The heat capacity, entropy and free energy of formation of cyclohexane, J. Am. Chem. Soc. 65, 1620 (1943); values as listed in the NIST Chemistry WebBook. https://doi.org/10.1021/ja01248a047
- **[Rod76]** H. M. Roder, The heats of transition of solid ethane, J. Chem. Phys. 65, 1371 (1976). https://doi.org/10.1063/1.433242
- **[Rod78]** H. M. Roder, The molar volume (density) of solid oxygen in equilibrium with vapor, J. Phys. Chem. Ref. Data 7, 949 (1978). https://doi.org/10.1063/1.555582
- **[RS82]** S. C. Rand and B. P. Stoicheff, Elastic and photo-elastic constants of CH4 and CD4 obtained by Brillouin scattering, Can. J. Phys. 60, 287 (1982). https://doi.org/10.1139/p82-037
- **[Sch73]** L. A. Schwalbe, Equilibrium vacancy concentration measurements in solid argon, thesis, University of Illinois; report COO-1198-996 (1973), https://www.osti.gov/biblio/4365972.
- **[SM70]** A. F. Schuch and R. L. Mills, Crystal structures of the three modifications of nitrogen 14 and nitrogen 15 at high pressure, J. Chem. Phys. 52, 6000 (1970); cell as recorded in the Crystallography Open Database, entry 9012476. https://doi.org/10.1063/1.1672899
- **[ST76]** G. C. Straty and R. Tsumura, Phase transition and melting pressures of solid ethane, J. Chem. Phys. 64, 859 (1976). https://doi.org/10.1063/1.432236
- **[VNV79]** G. J. H. van Nes and A. Vos, Single-crystal structures and electron density distributions of ethane, ethylene and acetylene. III. Single-crystal X-ray structure determination of ethylene at 85 K, Acta Cryst. B 35, 2593 (1979). https://doi.org/10.1107/s0567740879009961
- **[WPL84]** M. Woznyj, F. X. Prielmeier and H.-D. Luedemann, Pressure dependence of the melting and self diffusion in 2,2-dimethylpropane, 2,2-dimethylpropionitrile, and 2-methylpropanol-2, Z. Naturforsch. 39a, 800 (1984). https://doi.org/10.1515/zna-1984-0814

## Appendix. Further tables

**Table A1.** Further crystal volumes: measurements further below the triple point (compared with the frozen harmonic isobar, which tests the predicted thermal contraction as well), and two triple-point values that the original authors derived from the Clausius–Clapeyron equation (marked *derived*; not direct measurements).

| Substance | $T$ (K) | $T/T_t$ | $V_s$ predicted | $V_s$ measured | density error (%) | kind | source | EOS extrapolated |
|---|---|---|---|---|---|---|---|---|
| Argon | 77.0 | 0.92 | 24.66 | 24.28 | −1.51 | direct | [And72] | no |
| Argon | 60.0 | 0.72 | 23.95 | 23.63 | −1.34 | direct | [And72] | no |
| Argon | 40.0 | 0.48 | 23.30 | 23.04 | −1.14 | direct | [And72] | no |
| Carbon dioxide | 150.0 | 0.69 | 28.60 | 27.14 | −5.09 | direct | [Man17] | yes |
| Cyclohexane | 195.0 | 0.70 | 98.46 | 96.09 | −2.40 | direct | [KFAR73] | no |
| Krypton | 100.0 | 0.86 | 27.78 | 29.28 | +5.42 | direct | [And72] | yes |
| Methane | 90.7 | 1.00 | 32.92 | 32.87 | −0.15 | derived | [CDC75] | no |
| Neon | 13.5 | 0.55 | 13.18 | 13.49 | +2.38 | direct | [And72] | no |
| Nitrogen | 63.1 | 1.00 | 29.79 | 29.72 | −0.22 | derived | [CDC75] | no |
| Nitrogen | 46.0 | 0.73 | 28.58 | 28.25 | −1.16 | direct | [SM70] | no |
| Xenon | 140.0 | 0.87 | 35.97 | 37.65 | +4.67 | direct | [And72] | no |

**Table A2.** Test T3: stiffness and thermal expansion of the solid. Predicted: the frozen harmonic crystal built on the liquid's functions (constants fixed at the triple point by the enthalpy of fusion; $f$ = 3 for atoms and rotator phases, 5 for linear and 6 for non-linear molecules), evaluated at the temperature of the measurement on the zero-pressure isobar. *Counted* = the reference liquid state lies inside the validity range of the equation of state and the substance was not flagged in advance (krypton, xenon: equations of state fail the corresponding-states check; neon: quantum).

| Substance | quantity | $T$ (K) | $T/T_t$ | predicted | measured | unit | error (%) | method of measurement | source | counted |
|---|---|---|---|---|---|---|---|---|---|---|
| Argon | adiabatic bulk modulus $K_S$ | 82.3 | 0.98 | 1.87 | 1.83 | GPa | +2 | Brillouin | [GS74] | yes |
| Cyclohexane | adiabatic bulk modulus $K_S$ | 279.2 | 1.00 | 2.60 | 2.60 | GPa | 0 | Brillouin (GHz) | [AKC78] | yes |
| Cyclohexane | adiabatic bulk modulus $K_S$ | 278.6 | 1.00 | 2.60 | 2.36 | GPa | +10 | ultrasonic 10 MHz | [Marx82] | yes |
| Methane | adiabatic bulk modulus $K_S$ | 90.4 | 1.00 | 1.70 | 1.62 | GPa | +5 | Brillouin | [RS82] | yes |
| Nitrogen | adiabatic bulk modulus $K_S$ | 63.1 | 1.00 | 1.15 | 1.31 | GPa | −12 | Brillouin | [KC76] | yes |
| Ammonia | adiabatic bulk modulus $K_S$ | 194.2 | 0.99 | 4.08 | 5.62 | GPa | −27 | Brillouin | [KBPC85] | no |
| Benzene | adiabatic bulk modulus $K_S$ | 250.0 | 0.90 | 4.28 | 4.60 | GPa | −7 | ultrasonic | [HEW64] | no |
| Carbon monoxide | adiabatic bulk modulus $K_S$ | 67.7 | 0.99 | 1.11 | 1.33 | GPa | −16 | Brillouin | [GKC79] | no |
| Krypton | adiabatic bulk modulus $K_S$ | 115.6 | 1.00 | 1.75 | 2.04 | GPa | −14 | Brillouin | [LJMS76] | no |
| Neon | adiabatic bulk modulus $K_S$ | 24.3 | 0.99 | 0.91 | 0.88 | GPa | +4 | Brillouin | [MKLS75] | no |
| Oxygen | adiabatic bulk modulus $K_S$ | 54.4 | 1.00 | 2.37 | 2.24 | GPa | +6 | Brillouin | [KC75] | no |
| Xenon | adiabatic bulk modulus $K_S$ | 156.0 | 0.97 | 1.88 | 2.26 | GPa | −17 | Brillouin | [GS71] | no |
| Argon | isothermal bulk modulus $K_T$ | 77.0 | 0.92 | 1.40 | 1.41 | GPa | −1 | piston displacement, extrapolated to $P=0$ | [And72] | yes |
| Argon | isothermal bulk modulus $K_T$ | 60.0 | 0.72 | 1.79 | 1.86 | GPa | −4 | piston displacement, extrapolated to $P=0$ | [And72] | yes |
| Argon | isothermal bulk modulus $K_T$ | 40.0 | 0.48 | 2.21 | 2.35 | GPa | −6 | piston displacement, extrapolated to $P=0$ | [And72] | yes |
| Krypton | isothermal bulk modulus $K_T$ | 110.0 | 0.95 | 0.66 | 1.60 | GPa | −59 | piston displacement, extrapolated to $P=0$ | [And72] | no |
| Krypton | isothermal bulk modulus $K_T$ | 100.0 | 0.86 | 0.67 | 1.83 | GPa | −63 | piston displacement, extrapolated to $P=0$ | [And72] | no |
| Krypton | isothermal bulk modulus $K_T$ | 80.0 | 0.69 | — | 2.13 | GPa | — | piston displacement, extrapolated to $P=0$ | [And72] | no |
| Krypton | isothermal bulk modulus $K_T$ | 77.0 | 0.67 | — | 2.18 | GPa | — | piston displacement, extrapolated to $P=0$ | [And72] | no |
| Krypton | isothermal bulk modulus $K_T$ | 70.0 | 0.60 | — | 2.44 | GPa | — | piston displacement, extrapolated to $P=0$ | [And72] | no |
| Neon | isothermal bulk modulus $K_T$ | 19.9 | 0.81 | 0.79 | 0.83 | GPa | −4 | piston displacement, extrapolated to $P=0$ | [And72] | no |
| Neon | isothermal bulk modulus $K_T$ | 13.5 | 0.55 | 1.10 | 1.03 | GPa | +7 | piston displacement, extrapolated to $P=0$ | [And72] | no |
| Xenon | isothermal bulk modulus $K_T$ | 158.8 | 0.98 | 0.67 | 1.48 | GPa | −55 | piston displacement, extrapolated to $P=0$ | [And72] | no |
| Xenon | isothermal bulk modulus $K_T$ | 140.0 | 0.87 | 0.69 | 1.92 | GPa | −64 | piston displacement, extrapolated to $P=0$ | [And72] | no |
| Xenon | isothermal bulk modulus $K_T$ | 120.0 | 0.74 | — | 2.25 | GPa | — | piston displacement, extrapolated to $P=0$ | [And72] | no |
| Xenon | isothermal bulk modulus $K_T$ | 100.0 | 0.62 | — | 2.46 | GPa | — | piston displacement, extrapolated to $P=0$ | [And72] | no |
| Argon | expansion coefficient $\alpha_V$ | 83.8 | 1.00 | 2.25 | 2.21 | $10^{-3}$ K$^{-1}$ | +2 | x-ray lattice parameter (authors' fit, $\alpha_V=0.1002/(129.2-T)$ with $T$ in K) | [Sch73] | yes |
| Argon | expansion coefficient $\alpha_V$ | 77.0 | 0.92 | 1.95 | 1.92 | $10^{-3}$ K$^{-1}$ | +2 | x-ray lattice parameter (authors' fit, $\alpha_V=0.1002/(129.2-T)$ with $T$ in K) | [Sch73] | yes |
| Argon | expansion coefficient $\alpha_V$ | 60.0 | 0.72 | 1.52 | 1.45 | $10^{-3}$ K$^{-1}$ | +5 | x-ray lattice parameter (authors' fit, $\alpha_V=0.1002/(129.2-T)$ with $T$ in K) | [Sch73] | yes |
| Methane | expansion coefficient $\alpha_V$ | 80.0 | 0.88 | 1.44 | 1.27 | $10^{-3}$ K$^{-1}$ | +13 | derivative of the authors' fit to neutron cell volumes | [MHB20] | yes |
| Nitrogen | expansion coefficient $\alpha_V$ | 60.0 | 0.95 | 2.68 | 1.76 | $10^{-3}$ K$^{-1}$ | +53 | derivative of the authors' fit to neutron cell volumes | [MHB20] | yes |
| Carbon dioxide | expansion coefficient $\alpha_V$ | 195.0 | 0.90 | 0.40 | 0.88 | $10^{-3}$ K$^{-1}$ | −54 | derivative of the authors' density fit at 195 K | [Man17] | no |
| Krypton | expansion coefficient $\alpha_V$ | 105.0 | 0.91 | 4.57 | 1.37 | $10^{-3}$ K$^{-1}$ | +234 | from the $P=0$ volumes at 100 K and 110 K | [And72] | no |
| Oxygen | expansion coefficient $\alpha_V$ | 53.0 | 0.97 | 1.64 | 2.54 | $10^{-3}$ K$^{-1}$ | −36 | from the tabulated x-ray-based volumes at 52 K and 54 K | [Rod78] | no |
| Xenon | expansion coefficient $\alpha_V$ | 149.4 | 0.93 | 3.28 | 1.19 | $10^{-3}$ K$^{-1}$ | +177 | from the $P=0$ volumes at 140 K and 158.8 K | [And72] | no |
| Argon | thermal-pressure coefficient $\beta_V$ | 77.0 | 0.92 | 2.73 | 2.30 | MPa/K | +19 | from isotherms (Table 8) | [And72] | yes |
| Argon | thermal-pressure coefficient $\beta_V$ | 77.0 | 0.92 | 2.73 | 2.60 | MPa/K | +5 | isochoric measurement by Benson, as quoted | [Sch73] | yes |
| Krypton | thermal-pressure coefficient $\beta_V$ | 110.0 | 0.95 | 3.00 | 2.20 | MPa/K | +36 | from isotherms (Table 8) | [And72] | no |
| Xenon | thermal-pressure coefficient $\beta_V$ | 158.8 | 0.98 | 2.21 | 1.80 | MPa/K | +23 | from isotherms (Table 8) | [And72] | no |

**Table A3.** Directly measured molar volumes of the solid along the melting curve under pressure (weighing method, Cheng, Daniels and Crawford [CDC75]) against the melting model of the first paper, compared at the measured pressure. Volumes in cm³/mol.

| Substance | $P$ (MPa) | $T_m$ measured (K) | $T_m$ predicted (K) | $V_s$ measured | $V_s$ predicted | density error (%) | $\Delta V$ measured | $\Delta V$ predicted | error in $\Delta V$ (%) |
|---|---|---|---|---|---|---|---|---|---|
| Nitrogen | 124 | 87.03 | 88.10 | 28.26 | 28.13 | +0.46 | 1.54 | 1.75 | +13 |
| Nitrogen | 220 | 102.15 | 105.05 | 27.46 | 27.23 | +0.83 | 1.21 | 1.49 | +23 |
| Nitrogen | 313 | 115.66 | 120.04 | 26.77 | 26.55 | +0.84 | 1.04 | 1.33 | +28 |
| Nitrogen | 432 | 131.14 | 137.87 | 25.99 | 25.83 | +0.62 | 0.90 | 1.17 | +30 |
| Nitrogen | 550 | 145.08 | 154.27 | 25.39 | 25.24 | +0.60 | 0.80 | 1.05 | +31 |
| Nitrogen | 692 | 160.70 | 172.75 | 24.74 | 24.64 | +0.41 | 0.70 | 0.94 | +34 |
| Nitrogen | 840 | 175.82 | 190.91 | 24.16 | 24.10 | +0.25 | 0.62 | 0.84 | +36 |
| Nitrogen | 1020 | 192.83 | 211.35 | 23.63 | 23.54 | +0.37 | 0.57 | 0.75 | +32 |
| Methane | 87 | 111.25 | 110.85 | 31.75 | 32.01 | −0.82 | 1.88 | 1.83 | −3 |
| Methane | 186 | 131.80 | 131.01 | 30.92 | 31.11 | −0.62 | 1.55 | 1.42 | −9 |
| Methane | 323 | 156.97 | 155.86 | 29.97 | 30.08 | −0.38 | 1.28 | 1.13 | −12 |
| Methane | 465 | 180.36 | 179.23 | 29.09 | 29.21 | −0.43 | 1.11 | 0.96 | −13 |
| Methane | 677 | 212.02 | 211.09 | 28.16 | 28.17 | −0.02 | 0.92 | 0.81 | −12 |
| Methane | 866 | 237.58 | 237.12 | 27.47 | 27.41 | +0.22 | 0.76 | 0.72 | −5 |
| Methane | 1049 | 260.85 | 260.97 | 26.88 | 26.78 | +0.37 | 0.68 | 0.66 | −3 |
