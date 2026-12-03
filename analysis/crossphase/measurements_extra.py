"""Measured solid volumes and solid-solid transition data collected from the literature (data/literature/*.md),
with sources.  Kept apart from build_measurements.py so that the two literature passes stay distinguishable.

`kind`: 'direct' = diffraction or dilatometry;  'cc' = derived by the original authors from the Clausius-Clapeyron
equation (listed for completeness, never counted as a direct measurement)."""
N_A = 6.02214076e23
cell = lambda V_A3, Z: V_A3 * 1e-24 * N_A / Z            # unit-cell volume (A^3), Z molecules -> cm^3/mol

REF = {
 "Rod78": "H. M. Roder, The molar volume (density) of solid oxygen in equilibrium with vapor, J. Phys. Chem. Ref. Data 7, 949 (1978).",
 "CDC75": "V. M. Cheng, W. B. Daniels and R. K. Crawford, Melting parameters of methane and nitrogen from 0 to 10 kbar, Phys. Rev. B 11, 3972 (1975).",
 "Man17": "T. P. Mangan, C. G. Salzmann, J. M. C. Plane and B. J. Murray, CO2 ice structure and density under Martian atmospheric conditions, Icarus 294, 201 (2017).",
 "VNV79": "G. J. H. van Nes and A. Vos, Single-crystal structures and electron density distributions of ethane, ethylene and acetylene. III. Single-crystal X-ray structure determination of ethylene at 85 K, Acta Cryst. B 35, 2593 (1979).",
 "CCS58": "E. G. Cox, D. W. J. Cruickshank and J. A. S. Smith, The crystal structure of benzene at -3 C, Proc. R. Soc. A 247, 1 (1958).",
 "KFAR73": "R. Kahn, R. Fourme, D. Andre and M. Renaud, Crystal structure of cyclohexane I and II, Acta Cryst. B 29, 131 (1973).",
 "OT59": "I. Olovsson and D. H. Templeton, X-ray study of solid ammonia, Acta Cryst. 12, 832 (1959).",
 "SM70": "A. F. Schuch and R. L. Mills, Crystal structures of the three modifications of nitrogen 14 and nitrogen 15 at high pressure, J. Chem. Phys. 52, 6000 (1970); cell as recorded in the Crystallography Open Database, entry 9012476.",
 "PHT84": "B. M. Powell, K. M. Heal and B. H. Torrie, The temperature dependence of the crystal structures of the solid halogens, bromine and chlorine, Mol. Phys. 53, 929 (1984); cell as recorded in the Crystallography Open Database, entry 9013123.",
 "NSR10": "S. K. Nayak, R. Sathishkumar and T. N. Guru Row, Directing role of functional groups in selective generation of C-H...pi interactions: in situ cryo-crystallographic studies on benzyl derivatives, CrystEngComm 12, 3112 (2010); cells as recorded in the Crystallography Open Database, entries 7238223 and 7238224.",
 "KDB08": "M. T. Kirchner, D. Das and R. Boese, Cocrystallization with acetylene: molecular complex with methanol, Cryst. Growth Des. 8, 763 (2008); cell as recorded in the Crystallography Open Database, entry 4503067.",
 "Jon76": "P.-G. Jonsson, Hydrogen bond studies. CXIII. The crystal structure of ethanol at 87 K, Acta Cryst. B 32, 232 (1976); cell as recorded in the Crystallography Open Database, entry 5910115.",
 "MHB20": "H. E. Maynard-Casely, J. R. Hester and H. E. A. Brand, Re-examining the crystal structure behaviour of nitrogen and methane, IUCrJ 7, 844 (2020).",
 "BC23": "S. Bernes and S. Camargo, Cyclohexane plastic phase I: single-crystal diffraction images and new structural model, IUCrData 8, x230114 (2023).",
 "AC76": "T. Atake and H. Chihara, Calorimetric study of the phase changes in solid ethane, Chem. Lett. 5, 683 (1976).",
 "Rod76": "H. M. Roder, The heats of transition of solid ethane, J. Chem. Phys. 65, 1371 (1976).",
 "ST76": "G. C. Straty and R. Tsumura, Phase transition and melting pressures of solid ethane, J. Chem. Phys. 64, 859 (1976).",
 "ESM69": "H. Enokido, T. Shinoda and Y. Mashiko, Thermodynamic properties of neopentane from 4 K to the melting point and comparison with spectroscopic data, Bull. Chem. Soc. Jpn. 42, 84 (1969).",
 "WPL84": "M. Woznyj, F. X. Prielmeier and H.-D. Luedemann, Pressure dependence of the melting and self diffusion in 2,2-dimethylpropane, 2,2-dimethylpropionitrile, and 2-methylpropanol-2, Z. Naturforsch. 39a, 800 (1984).",
 "GJ29": "W. F. Giauque and H. L. Johnston, The heat capacity of oxygen from 12 K to its boiling point and its heat of vaporization, J. Am. Chem. Soc. 51, 2300 (1929); value as used by Roder [Rod78].",
 "BS73": "J. R. Brookeman and T. A. Scott, NQR study of the alpha-beta ordering transition in solid nitrogen as a function of pressure, J. Low Temp. Phys. 12, 491 (1973).",
 "Mar14": "P. Marquet, On the computation of moist-air specific thermal enthalpy, Q. J. R. Meteorol. Soc. 141, 67 (2015), arXiv:1401.3125, Appendix B, quoting V. G. Manzhelii and Yu. A. Freiman, Physics of Cryocrystals (AIP, 1997).",
 "FGS77": "E. Fukushima, A. A. V. Gibson and T. A. Scott, Pressure dependence of the melting and alpha-beta phase transition temperatures of carbon monoxide, J. Low Temp. Phys. 28, 157 (1977).",
 "RH43": "R. A. Ruehrwein and H. M. Huffman, Thermal data. XVII. The heat capacity, entropy and free energy of formation of cyclohexane, J. Am. Chem. Soc. 65, 1620 (1943); values as listed in the NIST Chemistry WebBook.",
 "KGP08": "N. A. Klimenko, N. N. Galtsov and A. I. Prokhvatilov, Structure, phase transitions, and thermal expansion of ethane C2H6, Low Temp. Phys. 34, 1038 (2008).",
}
rho_co2 = lambda T: 1.72391 - 2.53e-4 * T - 2.87e-6 * T * T          # g/cm3, Mangan et al. 2017, Eq. (1), valid 80-195 K
DENSITY = [
 dict(substance="Oxygen", T=54.361, V=23.69, kind="direct", method="x-ray volumes (Barrett et al.) extrapolated to the triple point; 23.69 +/- 0.05", source="Rod78"),
 dict(substance="Nitrogen", T=63.15, V=cell(86.5 + 0.170 * 63.15, 2), kind="direct", method="neutron powder diffraction; authors' fit V_cell = 86.5(3) + 0.170(6) T A^3, 36-64 K", source="MHB20",
      note="absolute scale of a neutron powder instrument; 1.5 % below the Clausius-Clapeyron value of [CDC75]"),
 dict(substance="Methane", T=80.0, V=cell(200.2 + 0.03 * 80.0 + 0.0015 * 80.0 ** 2, 4), kind="direct", method="neutron powder diffraction; authors' fit V_cell = 200.2(4) + 0.03(1) T + 0.0015(3) T^2 A^3, 22-80 K", source="MHB20"),
 dict(substance="CycloHexane", T=255.0, V=cell(661.1, 4), kind="direct", method="single-crystal x-ray, cubic a = 8.712(4) A", source="BC23"),
 dict(substance="Nitrogen", T=46.0, V=cell(93.81, 2), kind="direct", method="x-ray, hexagonal cell a = 4.05, c = 6.604 A", source="SM70"),
 dict(substance="CarbonDioxide", T=195.0, V=44.0095 / rho_co2(195.0), kind="direct", method="authors' fit to measured densities, upper end of its range", source="Man17"),
 dict(substance="CarbonDioxide", T=150.0, V=44.0095 / rho_co2(150.0), kind="direct", method="authors' fit to measured densities", source="Man17"),
 dict(substance="Ethylene", T=85.0, V=cell(4.626 * 6.620 * 4.067 * 0.997066, 2), kind="direct", method="single-crystal x-ray, a = 4.626, b = 6.620, c = 4.067 A, beta = 94.39 deg", source="VNV79"),
 dict(substance="Benzene", T=270.15, V=cell(7.460 * 9.666 * 7.034, 4), kind="direct", method="x-ray, a = 7.460, b = 9.666, c = 7.034 A", source="CCS58"),
 dict(substance="CycloHexane", T=195.0, V=cell(8.61 ** 3, 4), kind="direct", method="x-ray, cubic a = 8.61(2) A", source="KFAR73", note="cell edge uncertain by 0.02 A, i.e. 0.7 % in volume"),
 dict(substance="Ammonia", T=171.15, V=cell(5.138 ** 3, 4), kind="direct", method="powder x-ray, cubic a = 5.138 A at -102 C", source="OT59"),
 dict(substance="Chlorine", T=160.0, V=cell(232.978, 4), kind="direct", method="neutron powder diffraction", source="PHT84"),
 dict(substance="Toluene", T=150.0, V=cell(1144.5, 8), kind="direct", method="single-crystal x-ray", source="NSR10"),
 dict(substance="Methanol", T=160.0, V=cell(214.76, 4), kind="direct", method="single-crystal x-ray (high-temperature phase)", source="KDB08"),
 dict(substance="Ethanol", T=87.0, V=cell(298.6, 4), kind="direct", method="single-crystal x-ray", source="Jon76"),
 dict(substance="Nitrogen", T=63.148, V=29.72, kind="cc", method="liquid volume minus Clausius-Clapeyron volume change (2.50)", source="CDC75"),
 dict(substance="Methane", T=90.688, V=32.87, kind="cc", method="liquid volume minus Clausius-Clapeyron volume change (2.66)", source="CDC75"),
]
# directly measured fluid and solid molar volumes ALONG THE MELTING CURVE (weighing p-V-T method), Cheng, Daniels & Crawford 1975
MELTING_VOLUMES = {  # T (K), P (bar), V_fluid, V_solid, dV  (cm3/mol)
 "Nitrogen": [(87.03, 1239, 29.80, 28.26, 1.54), (102.15, 2203, 28.67, 27.46, 1.21), (115.66, 3130, 27.81, 26.77, 1.04), (131.14, 4320, 26.89, 25.99, 0.90),
              (145.08, 5496, 26.19, 25.39, 0.80), (160.70, 6915, 25.44, 24.74, 0.70), (175.82, 8404, 24.78, 24.16, 0.62), (192.83, 10195, 24.20, 23.63, 0.57)],
 "Methane": [(111.25, 867, 33.63, 31.75, 1.88), (131.80, 1858, 32.47, 30.92, 1.55), (156.97, 3228, 31.25, 29.97, 1.28), (180.36, 4649, 30.20, 29.09, 1.11),
             (212.02, 6773, 29.08, 28.16, 0.92), (237.58, 8655, 28.23, 27.47, 0.76), (260.85, 10487, 27.56, 26.88, 0.68)],
}
VbN2 = lambda T: cell(86.5 + 0.170 * T, 2)                       # beta-N2, neutron fit [MHB20]
VaN2 = lambda T: cell(179.484 + 8.51e-5 * T ** 3, 4)             # alpha-N2, neutron fit [MHB20]
V_I_C6H12_186 = cell(8.61 ** 3, 4) + (186.1 - 195.0) * (cell(661.1, 4) - cell(8.61 ** 3, 4)) / (255.0 - 195.0)   # phase I, linear in T between 195 K and 255 K
TRANSITIONS = [
 dict(substance="Ethane", label="ordered → plastic I", T_trs=89.813, dH=2282.0, dH_fus_high=583.0, dV_meas=3.05, rho_max_ratio=1.35,
      src_calorimetry="AC76", src_dV="KGP08", note="volume change by x-ray diffraction (direct); heats of Atake and Chihara"),
 dict(substance="Ethane", label="ordered → plastic I (Roder's heats)", T_trs=89.774, dH=2437.0, dH_fus_high=279.0, dV_meas=3.05, rho_max_ratio=1.35,
      src_calorimetry="Rod76", src_dV="KGP08", note="same transition with the other published split of the heats"),
 dict(substance="Neopentane", label="II → plastic I", T_trs=140.498, dH=2630.5, dTdP_meas=0.2992e-6, rho_max_ratio=1.5,
      src_calorimetry="ESM69", src_dTdP="WPL84", note="transition line measured to 200 MPa; volume of phase I at the transition taken from the frozen model (no measurement found)"),
 dict(substance="Oxygen", label="β → γ (plastic)", T_trs=43.801, dH=743.1, V_high=23.05, V_low=21.87, dV_meas=1.18, rho_max_ratio=1.35,
      src_calorimetry="GJ29", src_volumes="Rod78", src_dV="Rod78", note="volume change 1.18 +/- 0.02 adopted by Roder (x-ray 1.19; piston 1.18 +/- 0.06)"),
 dict(substance="Nitrogen", label="α → β (plastic)", T_trs=35.62, dH=229.7, V_high=VbN2(35.62), V_low=VaN2(35.62), dV_meas=0.311, rho_max_ratio=1.35,
      src_calorimetry="Mar14", src_volumes="MHB20", src_dV="BS73", note="volume change from the measured transition line by Clausius-Clapeyron (0.311 +/- 0.025); neutron volumes give 0.27"),
 dict(substance="CarbonMonoxide", label="α → β (plastic)", T_trs=61.55, dH=627.0, dH_fus_high=833.0, dV_meas=0.92, rho_max_ratio=1.35,
      src_calorimetry="unverified", src_dV="FGS77", note="volume change from the measured transition line by Clausius-Clapeyron (0.92 +/- 0.02); enthalpy of transition (22.4 kJ/kg) NOT verified against a primary source"),
 dict(substance="CycloHexane", label="II → plastic I", T_trs=186.1, dH=6739.6, V_high=V_I_C6H12_186, rho_max_ratio=1.45,
      src_calorimetry="RH43", src_volumes="KFAR73,BC23", note="no measured volume change or pressure coefficient found: prediction only"),
]
# thermal expansion from measured volumes at neighbouring temperatures (arithmetic shown; not tabulated by the authors)
RESPONSE = [
 dict(substance="Nitrogen", T=60.0, quantity="alphaV", value=0.170 / (86.5 + 0.170 * 60.0), source="MHB20",
      method="derivative of the authors' fit to neutron cell volumes"),
 dict(substance="Methane", T=80.0, quantity="alphaV", value=(0.03 + 2 * 0.0015 * 80.0) / (200.2 + 0.03 * 80.0 + 0.0015 * 80.0 ** 2), source="MHB20",
      method="derivative of the authors' fit to neutron cell volumes", note="fit coefficients uncertain: 1.0 to 1.55"),
 dict(substance="CarbonDioxide", T=195.0, quantity="alphaV", value=(2.53e-4 + 2 * 2.87e-6 * 195.0) / rho_co2(195.0), source="Man17",
      method="derivative of the authors' density fit at 195 K"),
 dict(substance="Oxygen", T=53.0, quantity="alphaV", value=(23.67 - 23.55) / 2.0 / 23.61, source="Rod78",
      method="from the tabulated x-ray-based volumes at 52 K and 54 K"),
 dict(substance="Krypton", T=105.0, quantity="alphaV", value=(29.686 - 29.283) / 10.0 / 29.4845, source="And72",
      method="from the P = 0 volumes at 100 K and 110 K"),
 dict(substance="Xenon", T=149.4, quantity="alphaV", value=(38.502 - 37.653) / 18.8 / 38.0775, source="And72",
      method="from the P = 0 volumes at 140 K and 158.8 K"),
]
