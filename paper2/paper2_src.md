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

All quantities are molar. For a state $(\rho,T)$ of any phase, $a$ is the residual Helmholtz energy (the excess over the ideal gas at the same density and temperature), $U=a-T\,\partial a/\partial T$ the residual internal energy, $S^{\rm res}=-\partial a/\partial T$ the residual entropy, and

$$W\equiv\rho\,\frac{\partial a}{\partial\rho}=\frac{P}{\rho}-RT\tag{1}$$

the molar virial. A prime denotes $d/d\ln\rho$.

### 2.1 The postulate

**Postulate (P).** Every condensed phase $\alpha$ of the substance (the liquid, each crystal, a glass) has

$$a_\alpha(\rho,T)=g(\rho)+h(\rho)\,\Phi_\alpha\!\big(T/h(\rho)\big)\tag{2}$$

with the *same* two functions of density, $g$ and $h$. Only the one-variable function $\Phi_\alpha$ distinguishes one phase from another.

Equation (2) is what hidden scale invariance of the potential-energy function, $\mathcal U(\mathbf R)=h(\rho)\tilde\Phi(\tilde{\mathbf R})+Ng(\rho)$, implies for the free energy of any phase [BPG08, GSP09, Dyr14, SD14]; in that setting $\Phi_\alpha$ is the reduced free energy of phase $\alpha$ in the scaled coordinates $\tilde{\mathbf R}$. The first paper used (2) for the liquid and for the one crystal that coexists with it, as Ref. [Ped17] had done before. The postulate tested here is that it holds for *all* condensed phases, and that it holds well enough to carry second derivatives.

### 2.2 One line

**Theorem 1.** Let $\tau=T/h$, $\gamma=h'/h$ and $E_\alpha=\Phi_\alpha-\tau\Phi_\alpha'$. Under (P), for every phase,

$$U_\alpha=g+h\,E_\alpha(\tau),\qquad S^{\rm res}_\alpha=-\Phi_\alpha'(\tau),\qquad W_\alpha=g'+\gamma\,(U_\alpha-g).\tag{3}$$

*Proof.* $\partial a_\alpha/\partial T=\Phi_\alpha'$ gives the entropy and $U_\alpha=g+h\Phi_\alpha-T\Phi_\alpha'$. For the virial, $\partial\tau/\partial\ln\rho=-\gamma\tau$, so $W_\alpha=g'+\gamma h\Phi_\alpha-\gamma\tau h\Phi_\alpha'=g'+\gamma hE_\alpha$. $\square$

Three things follow at once. Lines of constant residual entropy are lines of constant $\tau$, the same family $T\propto h(\rho)$ in every phase. The density-scaling exponent $(\partial W/\partial U)_\rho=\gamma(\rho)$ is common to all phases. And at a given density every state of every phase lies on one straight line in the $(U,W)$ plane.

The functions are read off the liquid. On a liquid adiabat $\tau=\tau_0$, so $T_{\rm ad}(\rho)\propto h$. The representation (2) is unchanged by $h\to\lambda h$, $g\to g+c\,h$ with a matching redefinition of the $\Phi_\alpha$, and we fix this freedom by $h\equiv T_{\rm ad}$ and $g\equiv U_{\rm ad}$, the temperature and energy on the adiabat through the triple-point liquid. Then $g'=W_{\rm ad}$ and the line is

$$W=W_{\rm ad}(\rho)+\gamma(\rho)\,\big[U-U_{\rm ad}(\rho)\big],\qquad\gamma=\frac{d\ln T_{\rm ad}}{d\ln\rho}.\tag{4}$$

### 2.3 The master curve

**Theorem 2.** A condensed phase held at temperature $T$ and pressure $P$ with density $\rho$ has residual internal energy

$$U=\Lambda(\rho;T,P)\equiv U_{\rm ad}(\rho)+\frac{P/\rho-RT-W_{\rm ad}(\rho)}{\gamma(\rho)}.\tag{5}$$

*Proof.* Insert $W=P/\rho-RT$ in Eq. (4). $\square$

At given $(T,P)$ the energy of every condensed phase is therefore one function of its density, computable from the liquid alone. A calorimeter measures energies; Eq. (5) converts them to densities. We call

$$M(\rho;T,P)\equiv-\frac{\partial\Lambda}{\partial\ln\rho}\tag{6}$$

the *line modulus*: a one per cent increase in density lowers the energy by $M/100$. Figure 1 shows the master curve for four substances, with the outcome of the test of Section 4 already marked on it.

![**Figure 1.** The master curve at work. Each panel shows, at one temperature, the enthalpy that any condensed phase must have as a function of its molar volume, computed from the liquid's equation of state alone (Eq. 5 plus $P/\rho$), measured from a reference phase. Open circles: where a phase must sit, given its calorimetric heat. Orange diamonds: where it is measured to sit. Argon and ethane are successes; oxygen is fair, with an extrapolated equation of state; nitrogen is a failure, the predicted contraction being about twice the measured one. In the argon panel the curve is drawn at the triple point and the x-ray point was taken 0.8 K below it; Table 1 makes the comparison at equal temperature.](figures/fig1_master_curve.png)

### 2.4 Heat capacity, thermal expansion and stiffness

Write $c_v^{\rm res}=(\partial U/\partial T)_\rho$ for the residual isochoric heat capacity of the phase in question and $c_P^{\rm res}\equiv c_p-c_p^{\rm ig}+R$ for its isobaric counterpart, a purely calorimetric quantity. Let $K_T$ be the isothermal bulk modulus, $\alpha_V$ the volumetric expansion coefficient, and $K_\sigma\equiv(\partial P/\partial\ln\rho)_{S^{\rm res}}$ the bulk modulus at constant residual entropy.

**Theorem 3.** Under (P), for every phase,

$$K_\sigma=\gamma\,(\rho M+P),\tag{7}$$

$$\alpha_VK_T=\rho\,(R+\gamma\,c_v^{\rm res}),\qquad\alpha_VK_\sigma=\rho\,(R+\gamma\,c_P^{\rm res}).\tag{8}$$

*Proof.* The first relation in (8) is $(\partial P/\partial T)_\rho=\rho[R+(\partial W/\partial T)_\rho]$ with $(\partial W/\partial T)_\rho=\gamma c_v^{\rm res}$ from (4). For (7), differentiate $P=\rho(RT+W)$ at constant $\tau$, where $dT/d\ln\rho=\gamma T$ and $d(U-U_{\rm ad})/d\ln\rho=\gamma(U-U_{\rm ad})$; this gives $K_\sigma=P+\rho[\gamma RT+W_{\rm ad}'+(\gamma'/\gamma+\gamma)(W-W_{\rm ad})]$, and differentiating (5) shows that the bracket equals $\gamma(M+W+RT)-P/\rho$; since $\rho(W+RT)=P$, Eq. (7) follows. For the second relation in (8), note that $\Lambda_H\equiv\Lambda+P/\rho$ is the residual enthalpy plus $RT$, with $(\partial\Lambda_H/\partial T)_\rho=-R/\gamma$ and, by (6) and (7), $\partial\Lambda_H/\partial\ln\rho=-K_\sigma/(\rho\gamma)$. Differentiating along an isobar, $c_P^{\rm res}=-R/\gamma+K_\sigma\alpha_V/(\rho\gamma)$. $\square$

Equations (8) are a pair of Grüneisen relations. They have the textbook form, thermal expansion times stiffness equals heat capacity times a Grüneisen factor, but the factor $\gamma(\rho)$ and the modulus $K_\sigma$ belong to the *liquid's* line. Dividing them, $K_\sigma/K_T=(R+\gamma c_P^{\rm res})/(R+\gamma c_v^{\rm res})$, the analogue of $K_S/K_T=c_p/c_v$.

Given the density of a solid and its measured heat capacity, (7) and (8) return its expansion coefficient and its bulk modulus:

$$\alpha_V=\frac{\rho\,(R+\gamma c_P^{\rm res})}{K_\sigma},\qquad c_v^{\rm res}=\frac{c_P^{\rm res}-RT\alpha_V}{1+\gamma T\alpha_V},\qquad K_T=K_\sigma-\gamma T\rho\,(R+\gamma c_v^{\rm res}).\tag{9}$$

The middle relation is the identity $(\partial U/\partial\ln\rho)_T=W-\gamma Tc_v^{\rm res}$. Nothing in (9) is fitted and nothing in it comes from a measurement of volume.

### 2.5 The heat and the volume of any transition

**Theorem 4 (mean-isomorph theorem).** Let phases 1 and 2 coexist at $(T,P)$. Under (P),

$$\Delta H_{1\to2}=\int_{V_1}^{V_2}\frac{K_\sigma}{\gamma}\,dV,\qquad\text{hence}\qquad\frac{dP}{dT}\bigg|_{\rm coex}=\frac{1}{\Delta V}\int_{V_1}^{V_2}\Big(\frac{\partial P}{\partial T}\Big)_{\!S^{\rm res}}dV,\tag{10}$$

where the integrand is evaluated along the master curve at the fixed $(T,P)$.

*Proof.* Ideal-gas terms cancel between two phases at the same temperature, so $\Delta H=\Delta U+P\Delta V=\Lambda_H(\rho_2)-\Lambda_H(\rho_1)$. As in the proof of Theorem 3, $d\Lambda_H/d\ln\rho=-K_\sigma/(\rho\gamma)$, and $d\ln\rho=-\rho\,dV$. This is the first statement. The second is the Clausius–Clapeyron equation, $dP/dT=\Delta H/(T\Delta V)$, together with $K_\sigma/(\gamma T)=(\partial P/\partial\ln\rho)_{S^{\rm res}}/(\partial T/\partial\ln\rho)_{S^{\rm res}}$. $\square$

In words: *the slope of any coexistence line between condensed phases is the average, over the volume gap between the two phases, of the slope of the configurational adiabats that thread the gap.* Isomorph theory's statement that the melting line is parallel to a liquid adiabat [GSP09, PCB16] is the limit of a vanishing gap. The finite gap matters because $K_\sigma/\gamma$ rises steeply as the volume falls, which is why melting lines are steeper than liquid adiabats; the second-order term of the first paper (its Eq. 10) is the leading term of the expansion of our Eq. (10) in the gap. To lowest order the first statement reads $\Delta H/\Delta V\approx K_\sigma/\gamma$, which has the form of the Stacey–Irvine relation [SI77] with the liquid's line supplying the modulus and the exponent. Equation (10) applies unchanged to a transition between two crystals. One consequence is used in Section 5.3: to first order the pressure coefficient of a transition temperature is $dT/dP\approx\gamma T/K_\sigma$, a property of the line that does not involve the heat of the transition at all.

### 2.6 What the postulate does not give

The postulate leaves each $\Phi_\alpha$ free. The relations above need only the energy of a phase, which calorimetry supplies. They are silent on the constant in its entropy, and therefore on the temperature at which two phases have equal free energy: transition temperatures and melting points are inputs. Section 5.4 shows with isomers that this is not a gap that a cleverer use of the liquid could close.

## 3. How the test was run

**Order of events.** The predictions were computed and written to disk (`results_crossphase/predictions_frozen.json`, 2 December 2026, 17:27 EST) and the pass marks and inclusion rules were written down (`results_crossphase/preregistration.md`) before any of the literature searches for measured solid properties had returned. Deviations from that plan are listed in Section 6.

**Prediction side.** Liquids: reference equations of state as implemented in CoolProp 8.1.0 [Bel14]. Enthalpies of fusion: *CRC Handbook* values distributed with the `chemicals` package [chem] (measured values only; the package's estimated values were excluded). Transition temperatures and enthalpies of transition: calorimetric literature, cited with each value. No measured volume, expansion coefficient or compressibility of a solid enters any prediction, with one stated exception: for a solid–solid transition far below the melting point, the measured volume of one of the two phases is used and the other is predicted.

**The frozen crystal.** Where a prediction is needed away from the triple point, or needs a heat capacity, the crystal is given the simplest $\Phi_\alpha$ compatible with (2), that of a classical harmonic solid, $a_s=g+c_1h+RT[(f/2)\ln(h/T)+c_0]$, so that $c_v^{\rm res}=(f/2)R$. The constant $c_1$ is fixed at the triple point by the enthalpy of fusion; $f=3$ for atoms and for rotator phases (rotation treated as free), 5 for linear and 6 for non-linear molecules. These numbers were frozen with the rest.

**Measurement side.** Molar volumes from diffraction or dilatometry, expansion coefficients, bulk moduli and elastic constants, transition volumes and pressure coefficients of transition temperatures were collected from the primary literature and reviews. Every value used is listed with its source in `data/solid_measurements.json`.

**Pass marks, fixed in advance.** T1, crystal density at the triple point against direct measurements: median absolute error at most 1.5 %. T2, solid–solid transitions: correct sign throughout and median absolute error at most 25 % in the volume change or the pressure coefficient. T3, expansion coefficient and bulk modulus of the solid: median absolute error at most 25 % and 30 %. In each test the primary set consists of the substances whose reference liquid state lies inside the stated validity range of the equation of state; the others are reported separately and do not count either way. Two decision rules were written down: if T1 fails, the hypothesis is dead even for melting; if T1 passes but T2 and T3 both fail, the generalisation to all condensed phases is rejected.

**Two diagnostics that use only the liquid.** Under the postulate the predictions cannot depend on which liquid adiabat serves as the reference. Starting the adiabat from saturated-liquid states at 1.0 to 1.3 times the triple-point temperature changes the predicted crystal volume by 0.3–2.9 % for eleven of twelve substances tried (6.4 % for carbon dioxide, whose liquid range is short), and the modulus $K_\sigma$ at the crystal's density by 2–8 % for argon, neon, methane, propane, benzene and cyclohexane, 12–20 % for nitrogen, carbon dioxide, acetone, krypton and xenon, and 27–34 % for ethane, ammonia, ethylene and methanol. This is the theory's own estimate of its uncertainty, obtained before any comparison with solids. Second, argon, krypton and xenon obey corresponding states, so their line functions should coincide in reduced units. They do not: the short technical equations for krypton and xenon give an exponent $\gamma$ that rises with density along the adiabat, where the reference-quality equations for argon, neon, nitrogen and methane all give one that falls. We therefore decided, before seeing solid data, not to count second-derivative predictions for krypton and xenon.

## 4. Results

### 4.1 Crystal density (T1)

<!--TABLE1-->

Direct measurements of a crystal's density exactly at its triple point turned out to be rare; most diffraction work is done some way below. Table 1 therefore lists, for each of 16 substances, the direct measurement closest to the triple point, and Fig. 2 shows the errors.

![**Figure 2.** Error of the predicted crystal density for 16 substances, one row each (temperature of the measurement in parentheses). Predictions were frozen before the measurements were collected. Blue circles: reference liquid state inside the validity range of the equation of state. Orange squares: equation of state extrapolated. The band is the pre-registered pass mark.](figures/fig2_density.png)

*The pre-registered criterion.* The plan did not say whether measurements made below the triple point count towards the mark, so both readings are given. On the strict reading, only two substances have a direct measurement at the triple point and an equation of state that covers the reference state: argon (x-ray, −1.5 %) and nitrogen (neutron diffraction, −1.7 %). Their median, 1.6 %, misses the 1.5 % mark by a tenth of a percentage point. On the wider reading, seven in-range substances have a direct measurement somewhere below the triple point (Table 1), and their median error is 0.9 %. The nitrogen value comes from a linear fit to neutron cell volumes [MHB20] that is itself 1.5 % below the volume obtained from the liquid density and the Clausius–Clapeyron equation [CDC75]; against the latter the prediction is off by 0.2 % (Table A1). We do not use that to rescue the strict reading.

*The wider picture.* Over all 16 substances the median error is 1.1 %. Ten lie inside 1.5 %, argon sits on the mark, and five lie outside: nitrogen (1.7 %), krypton (2.1 %), carbon dioxide (3.3 %), ammonia (6.8 %) and chlorine (6.9 %). The last four have reference states outside the range of their equations of state, for chlorine by two orders of magnitude in pressure. Ammonia is hydrogen-bonded; but methanol and ethanol, also hydrogen-bonded, come out within 0.3 %, so we draw no rule from that.

*Under pressure.* Cheng, Daniels and Crawford [CDC75] measured the molar volumes of solid and liquid nitrogen and methane directly along their melting curves to 1 GPa by a weighing method. Compared at the measured pressures (Fig. 3, Table A3), the melting model of the first paper [P1] gives the density of the solid within 0.3–0.8 % for nitrogen (median 0.5 %) and within 0.02–0.8 % for methane (median 0.4 %). The volume change on melting, a small difference of two large numbers, is within 3–13 % for methane and too large by 13–36 % for nitrogen. The model's melting temperature at a given pressure is within 0.7 % for methane; for nitrogen it runs high, by 10 % at 1 GPa.

![**Figure 3.** Molar volumes of the crystal and the liquid along the melting curve. Symbols: direct measurements by the weighing method [CDC75]. Lines: the melting model of the first paper, with nothing fitted to these data.](figures/fig3_melting_volumes.png)

One more check of the first paper came out of this search. Neopentane has no melting-line correlation in the data set used there; Woznyj *et al.* [WPL84] measured its melting line to 200 MPa and found an initial slope of 0.776 K/MPa. The frozen prediction is 0.762 K/MPa.

### 4.2 Solid–solid transitions (T2)

<!--TABLE2-->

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

<!--TABLE3-->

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

<!--MEASREFS-->

## Appendix. Further tables

<!--TABLEA1-->

<!--TABLEA2-->

<!--TABLEA3-->
