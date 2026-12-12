"""MindSkyra MHT-CET 2027 expected questions — Chemistry (100 = 2 full sets of 50).
Written on the topics MHT-CET asked most in 2020–2026 shifts, on the official 2027 syllabus (named Std XI chapters + full Std XII).
Q(chapter, class, topic, question, correct, [3 wrong], [solution steps]); math in $...$; <sub>/<sup> allowed.
Run: python3 chemistry.py  → ../bank/chemistry.json (options shuffled with a fixed seed)."""
from _bank import Q, write

# ---------------- Std XI ----------------
C = 'Some Basic Concepts of Chemistry'
Q(C, 11, 'Mole concept', 'How many moles of oxygen atoms are present in 0.5 mol of CaCO<sub>3</sub>?', '1.5 mol', ['0.5 mol', '1.0 mol', '3.0 mol'],
  ['One CaCO<sub>3</sub> contains 3 O atoms.', 'Moles of O $= 3\\times0.5 = 1.5$ mol.'])
Q(C, 11, 'Molar mass', 'What is the mass of 0.2 mol of H<sub>2</sub>SO<sub>4</sub>? (H = 1, S = 32, O = 16)', '19.6 g', ['9.8 g', '49 g', '39.2 g'],
  ['Molar mass $= 2+32+64 = 98\\ \\text{g mol}^{-1}$.', 'Mass $= 0.2\\times98 = 19.6$ g.'])
C = 'Structure of Atom'
Q(C, 11, 'Quantum numbers', 'The maximum number of electrons that can have $n = 3$ and $l = 2$ is', '10', ['6', '18', '5'],
  ['$l = 2$ is a d subshell: 5 orbitals.', 'Each orbital holds 2 electrons, so $5\\times2 = 10$.'])
Q(C, 11, 'Bohr model', 'The energy of the electron in the first Bohr orbit of hydrogen is $-13.6$ eV. Its energy in the second orbit is', '$-3.4$ eV', ['$-6.8$ eV', '$-1.51$ eV', '$-27.2$ eV'],
  ['$E_n = -13.6/n^2$ eV.', '$E_2 = -13.6/4 = -3.4$ eV.'])
C = 'Chemical Bonding'
Q(C, 11, 'Molecular orbital theory', 'The bond order of O<sub>2</sub><sup>+</sup> is', '2.5', ['2', '1.5', '3'],
  ['O<sub>2</sub><sup>+</sup> has 15 electrons: $N_b = 10$, $N_a = 5$.', 'Bond order $= (10-5)/2 = 2.5$.'])
Q(C, 11, 'Hybridisation', 'The hybridisation of sulfur in SF<sub>6</sub> is', 'sp<sup>3</sup>d<sup>2</sup>', ['sp<sup>3</sup>d', 'sp<sup>3</sup>', 'dsp<sup>2</sup>'],
  ['S forms 6 bond pairs and has no lone pair: 6 hybrid orbitals.', 'Six hybrid orbitals → sp<sup>3</sup>d<sup>2</sup> (octahedral).'])
C = 'Redox Reactions'
Q(C, 11, 'Oxidation number', 'The oxidation state of chromium in K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> is', '+6', ['+3', '+7', '+4'],
  ['$2(+1) + 2x + 7(-2) = 0$.', '$2x = 12$, so $x = +6$.'])
Q(C, 11, 'Oxidising and reducing agents', 'In the reaction 2H<sub>2</sub>S + SO<sub>2</sub> → 3S + 2H<sub>2</sub>O, SO<sub>2</sub> acts as', 'an oxidising agent', ['a reducing agent', 'both oxidising and reducing agent', 'neither oxidising nor reducing agent'],
  ['S in SO<sub>2</sub> goes from +4 to 0: it is reduced.', 'A substance that is reduced is the oxidising agent.'])
C = 'Elements of Group 1 and 2'
Q(C, 11, 'Flame colour', 'Which alkali metal gives a crimson-red colour to the flame?', 'Lithium', ['Sodium', 'Potassium', 'Caesium'],
  ['Li – crimson red, Na – golden yellow, K – lilac (violet), Cs – blue.'])
Q(C, 11, 'Compounds of calcium', 'The chemical formula of plaster of Paris is', 'CaSO<sub>4</sub>·½H<sub>2</sub>O', ['CaSO<sub>4</sub>·2H<sub>2</sub>O', 'CaSO<sub>4</sub>', 'CaSO<sub>4</sub>·H<sub>2</sub>O'],
  ['Gypsum is CaSO<sub>4</sub>·2H<sub>2</sub>O; heating it to about 393 K gives the hemihydrate CaSO<sub>4</sub>·½H<sub>2</sub>O (plaster of Paris).'])
C = 'States of Matter'
Q(C, 11, "Boyle's law", 'At constant temperature a gas occupies 6 L at 2 atm. Its volume at 3 atm is', '4 L', ['9 L', '3 L', '2 L'],
  ['$P_1V_1 = P_2V_2$.', '$V_2 = 2\\times6/3 = 4$ L.'])
Q(C, 11, 'Real gases', "The unit of the van der Waals constant 'a' is", 'atm L<sup>2</sup> mol<sup>−2</sup>', ['L mol<sup>−1</sup>', 'atm L mol<sup>−1</sup>', 'L<sup>2</sup> mol<sup>−2</sup>'],
  ['The pressure correction is $an^2/V^2$, which has units of pressure.', 'So $a$ = atm × L<sup>2</sup> / mol<sup>2</sup> = atm L<sup>2</sup> mol<sup>−2</sup>. ($b$ has units L mol<sup>−1</sup>.)'])
C = 'Adsorption and Colloids'
Q(C, 11, 'Freundlich isotherm', 'For the Freundlich isotherm $x/m = kP^{1/n}$, a graph of $\\log(x/m)$ against $\\log P$ is a straight line whose slope is', '$1/n$', ['$n$', '$\\log k$', '$k$'],
  ['$\\log(x/m) = \\log k + \\frac{1}{n}\\log P$.', 'Slope $= 1/n$, intercept $= \\log k$.'])
Q(C, 11, 'Types of colloids', 'Smoke is a colloidal system of', 'solid dispersed in gas', ['liquid dispersed in gas', 'gas dispersed in liquid', 'solid dispersed in liquid'],
  ['Smoke = solid carbon particles (dispersed phase) in air (dispersion medium) – an aerosol. Fog is liquid in gas.'])
C = 'Hydrocarbons'
Q(C, 11, 'Ozonolysis', 'Ozonolysis of but-2-ene followed by reductive work-up (Zn/H<sub>2</sub>O) gives', 'two molecules of ethanal', ['two molecules of propanone', 'methanal and propanal', 'methanal only'],
  ['CH<sub>3</sub>–CH=CH–CH<sub>3</sub>: the C=C is cleaved.', 'Each half becomes CH<sub>3</sub>CHO, so 2 ethanal.'])
Q(C, 11, 'Aromaticity', 'Which of the following species is aromatic?', 'Cyclopentadienyl anion', ['Cyclopentadienyl cation', 'Cyclooctatetraene', 'Cycloheptatriene'],
  ['Aromatic: cyclic, planar, fully conjugated, $(4n+2)\\,\\pi$ electrons.', 'C<sub>5</sub>H<sub>5</sub><sup>−</sup> has 6 π electrons ($n = 1$). The cation has 4, COT has 8, cycloheptatriene has an sp<sup>3</sup> carbon.'])
C = 'Basic Principles of Organic Chemistry'
Q(C, 11, 'IUPAC nomenclature', 'The IUPAC name of (CH<sub>3</sub>)<sub>2</sub>CH–CH<sub>2</sub>OH is', '2-Methylpropan-1-ol', ['Butan-2-ol', '2-Methylpropan-2-ol', '1-Methylpropan-1-ol'],
  ['Longest chain containing C–OH: 3 carbons (propanol), OH on C-1.', 'Methyl on C-2 → 2-methylpropan-1-ol.'])
Q(C, 11, 'Reaction intermediates', 'The most stable carbocation among the following is', '(CH<sub>3</sub>)<sub>3</sub>C<sup>+</sup>', ['CH<sub>3</sub><sup>+</sup>', 'CH<sub>3</sub>CH<sub>2</sub><sup>+</sup>', '(CH<sub>3</sub>)<sub>2</sub>CH<sup>+</sup>'],
  ['Stability: 3° > 2° > 1° > methyl, because of +I effect and hyperconjugation of alkyl groups.'])
C = 'Chemistry in Everyday Life'
Q(C, 11, 'Drugs', 'Aspirin is chemically', 'acetylsalicylic acid', ['salicylic acid', 'methyl salicylate', 'N-acetyl-p-aminophenol'],
  ['Aspirin = 2-acetoxybenzoic acid (acetylsalicylic acid), an analgesic and antipyretic. N-acetyl-p-aminophenol is paracetamol.'])
Q(C, 11, 'Food additives', 'Which artificial sweetener is about 550 times sweeter than cane sugar?', 'Saccharin', ['Aspartame', 'Alitame', 'Glucose'],
  ['Saccharin ≈ 550 times, aspartame ≈ 100 times, alitame ≈ 2000 times sweeter than sucrose.'])

# ---------------- Std XII ----------------
C = 'Solid State'
Q(C, 12, 'Packing efficiency', 'The packing efficiency of a body-centred cubic (bcc) unit cell is', '68%', ['74%', '52.4%', '60%'],
  ['bcc: 2 atoms, $4r = \\sqrt3 a$.', 'Efficiency $= \\frac{2\\cdot\\frac43\\pi r^3}{a^3}\\times100 = 68\\%$ (fcc 74%, simple cubic 52.4%).'])
Q(C, 12, 'Unit cells', 'The number of atoms per unit cell of a face-centred cubic (fcc) lattice is', '4', ['2', '1', '6'],
  ['Corners: $8\\times\\frac18 = 1$; face centres: $6\\times\\frac12 = 3$.', 'Total $= 4$.'])
Q(C, 12, 'Radius and edge length', 'For an fcc unit cell of edge length $a$, the atomic radius $r$ is', '$\\dfrac{a}{2\\sqrt2}$', ['$\\dfrac{\\sqrt3\\,a}{4}$', '$\\dfrac{a}{2}$', '$\\dfrac{a}{\\sqrt2}$'],
  ['In fcc, atoms touch along the face diagonal: $4r = \\sqrt2\\,a$.', '$r = \\sqrt2 a/4 = a/(2\\sqrt2)$. ($\\sqrt3a/4$ is for bcc.)'])
Q(C, 12, 'Density of unit cell', 'An element (molar mass 50 g mol<sup>−1</sup>) forms a bcc lattice with edge length 300 pm. Its density is about ($N_A = 6.022\\times10^{23}$)', '6.15 g cm<sup>−3</sup>', ['3.08 g cm<sup>−3</sup>', '12.3 g cm<sup>−3</sup>', '9.22 g cm<sup>−3</sup>'],
  ['$\\rho = \\dfrac{zM}{a^3N_A}$ with $z = 2$, $a = 3\\times10^{-8}$ cm, $a^3 = 2.7\\times10^{-23}$ cm<sup>3</sup>.', '$\\rho = \\dfrac{2\\times50}{2.7\\times10^{-23}\\times6.022\\times10^{23}} = \\dfrac{100}{16.26} \\approx 6.15$ g cm<sup>−3</sup>.'])
Q(C, 12, 'Defects in solids', 'Schottky defect in an ionic crystal', 'lowers the density of the crystal', ['raises the density of the crystal', 'does not change the density', 'moves a cation into an interstitial site'],
  ['In a Schottky defect equal numbers of cations and anions are missing from their sites.', 'Mass per volume falls, so density decreases. (A cation in an interstitial site is a Frenkel defect, density unchanged.)'])
Q(C, 12, 'Voids', 'In a cubic close packing of N atoms, the number of tetrahedral voids is', '2N', ['N', 'N/2', '4N'],
  ['Every close-packed sphere has 2 tetrahedral voids and 1 octahedral void associated with it.', 'So N atoms → 2N tetrahedral voids, N octahedral voids.'])

C = 'Solutions'
Q(C, 12, 'Elevation of boiling point', '0.25 mol of urea is dissolved in 500 g of water ($K_b = 0.52$ K kg mol<sup>−1</sup>). The elevation in boiling point is', '0.26 K', ['0.52 K', '0.13 K', '1.04 K'],
  ['Molality $m = 0.25/0.5 = 0.5$ mol kg<sup>−1</sup>.', '$\\Delta T_b = K_b m = 0.52\\times0.5 = 0.26$ K.'])
Q(C, 12, "van't Hoff factor", "The van't Hoff factor of K<sub>4</sub>[Fe(CN)<sub>6</sub>], assuming complete dissociation, is", '5', ['4', '10', '2'],
  ['K<sub>4</sub>[Fe(CN)<sub>6</sub>] → 4K<sup>+</sup> + [Fe(CN)<sub>6</sub>]<sup>4−</sup>.', 'Total ions $= 5$, so $i = 5$.'])
Q(C, 12, 'Osmotic pressure', 'The osmotic pressure of a 0.1 M glucose solution at 300 K is ($R = 0.0821$ L atm K<sup>−1</sup> mol<sup>−1</sup>)', '2.46 atm', ['24.6 atm', '0.246 atm', '4.93 atm'],
  ['$\\pi = CRT$.', '$\\pi = 0.1\\times0.0821\\times300 = 2.46$ atm.'])
Q(C, 12, "Raoult's law", 'The relative lowering of vapour pressure of a dilute solution of a non-volatile solute is equal to', 'the mole fraction of the solute', ['the mole fraction of the solvent', 'the molality of the solution', 'the molarity of the solution'],
  ['$\\dfrac{P^0 - P}{P^0} = x_2$ (Raoult’s law for a non-volatile solute).'])
Q(C, 12, 'Colligative properties', 'Which 0.1 m aqueous solution shows the highest depression in freezing point?', 'Al<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub>', ['NaCl', 'Glucose', 'K<sub>2</sub>SO<sub>4</sub>'],
  ['$\\Delta T_f = iK_f m$; same $m$, so largest $i$ wins.', '$i$: Al<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub> = 5, K<sub>2</sub>SO<sub>4</sub> = 3, NaCl = 2, glucose = 1.'])
Q(C, 12, 'Ideal and non-ideal solutions', 'Which pair of liquids shows a negative deviation from Raoult’s law?', 'Acetone + chloroform', ['Ethanol + cyclohexane', 'Acetone + carbon disulfide', 'Benzene + toluene'],
  ['Acetone and chloroform form a hydrogen bond (C=O···H–CCl<sub>3</sub>), so A–B attraction is stronger: negative deviation.', 'Ethanol + cyclohexane and acetone + CS<sub>2</sub> show positive deviation; benzene + toluene is nearly ideal.'])

C = 'Ionic Equilibria'
Q(C, 12, 'pH of strong acid', 'The pH of a 0.001 M HCl solution is', '3', ['11', '2', '1'],
  ['HCl is fully ionised: $[\\text{H}^+] = 10^{-3}$ M.', 'pH $= -\\log10^{-3} = 3$.'])
Q(C, 12, 'pH of strong base', 'The pH of a 0.01 M NaOH solution at 298 K is', '12', ['2', '10', '13'],
  ['$[\\text{OH}^-] = 10^{-2}$ M, so pOH $= 2$.', 'pH $= 14 - 2 = 12$.'])
Q(C, 12, 'Solubility product', 'If $s$ is the molar solubility of Ag<sub>2</sub>CrO<sub>4</sub>, its solubility product is', '$4s^3$', ['$s^2$', '$27s^4$', '$2s^3$'],
  ['Ag<sub>2</sub>CrO<sub>4</sub> ⇌ 2Ag<sup>+</sup> + CrO<sub>4</sub><sup>2−</sup>: $[\\text{Ag}^+] = 2s$, $[\\text{CrO}_4^{2-}] = s$.', '$K_{sp} = (2s)^2(s) = 4s^3$.'])
Q(C, 12, 'Buffer solutions', 'A buffer contains 0.01 M acetic acid and 0.1 M sodium acetate (p$K_a$ = 4.74). Its pH is', '5.74', ['3.74', '4.74', '6.74'],
  ['Henderson equation: pH $=$ p$K_a + \\log\\dfrac{[\\text{salt}]}{[\\text{acid}]}$.', 'pH $= 4.74 + \\log10 = 5.74$.'])

C = 'Chemical Thermodynamics'
Q(C, 12, 'Work in expansion', '1 mol of an ideal gas expands isothermally and reversibly from 10 L to 100 L at 300 K. The work done is ($R = 8.314$ J K<sup>−1</sup> mol<sup>−1</sup>)', '−5.74 kJ', ['+5.74 kJ', '−2.49 kJ', '−11.49 kJ'],
  ['$W = -2.303\\,nRT\\log\\dfrac{V_2}{V_1}$.', '$W = -2.303\\times1\\times8.314\\times300\\times\\log10 = -5744$ J $\\approx -5.74$ kJ (work done by the gas).'])
Q(C, 12, 'Spontaneity', 'A reaction is spontaneous at all temperatures when', '$\\Delta H < 0$ and $\\Delta S > 0$', ['$\\Delta H > 0$ and $\\Delta S < 0$', '$\\Delta H > 0$ and $\\Delta S > 0$', '$\\Delta H < 0$ and $\\Delta S < 0$'],
  ['$\\Delta G = \\Delta H - T\\Delta S$.', 'With $\\Delta H < 0$ and $\\Delta S > 0$ both terms are negative, so $\\Delta G < 0$ at every $T$.'])
Q(C, 12, 'Enthalpy and internal energy', 'For N<sub>2</sub>(g) + 3H<sub>2</sub>(g) → 2NH<sub>3</sub>(g) at 298 K, $\\Delta H - \\Delta U$ is ($R = 8.314$ J K<sup>−1</sup> mol<sup>−1</sup>)', '−4.96 kJ', ['+4.96 kJ', '−2.48 kJ', 'zero'],
  ['$\\Delta H - \\Delta U = \\Delta n_g RT$, $\\Delta n_g = 2 - 4 = -2$.', '$= -2\\times8.314\\times298 = -4955$ J $\\approx -4.96$ kJ.'])
Q(C, 12, 'Properties of systems', 'Which of the following is an extensive property?', 'Enthalpy', ['Temperature', 'Density', 'Pressure'],
  ['Extensive properties depend on the amount of matter (enthalpy, volume, mass).', 'Temperature, density and pressure are intensive.'])
Q(C, 12, 'Gibbs energy and equilibrium', 'If $\\Delta G^\\circ$ for a reaction is zero, its equilibrium constant $K$ is', '1', ['0', 'infinity', '10'],
  ['$\\Delta G^\\circ = -RT\\ln K$.', '$\\ln K = 0$, so $K = 1$.'])
Q(C, 12, 'Entropy change', 'The enthalpy of vaporisation of water at 373 K is 40.8 kJ mol<sup>−1</sup>. The entropy of vaporisation is', '109.4 J K<sup>−1</sup> mol<sup>−1</sup>', ['40.8 J K<sup>−1</sup> mol<sup>−1</sup>', '0.109 J K<sup>−1</sup> mol<sup>−1</sup>', '218.8 J K<sup>−1</sup> mol<sup>−1</sup>'],
  ['$\\Delta S_{vap} = \\Delta H_{vap}/T_b$.', '$= 40800/373 \\approx 109.4$ J K<sup>−1</sup> mol<sup>−1</sup>.'])

C = 'Electrochemistry'
Q(C, 12, "Faraday's laws", 'The charge needed to deposit 1 mol of aluminium from Al<sup>3+</sup> ions is', '3 F', ['1 F', '2 F', '6 F'],
  ['Al<sup>3+</sup> + 3e<sup>−</sup> → Al.', '3 mol electrons $= 3$ F $= 3\\times96500 = 289500$ C.'])
Q(C, 12, 'Cell potential', 'For the Daniell cell Zn | Zn<sup>2+</sup> || Cu<sup>2+</sup> | Cu, $E^\\circ_{\\text{Zn}^{2+}/\\text{Zn}} = -0.76$ V and $E^\\circ_{\\text{Cu}^{2+}/\\text{Cu}} = +0.34$ V. $E^\\circ_{cell}$ is', '1.10 V', ['0.42 V', '−1.10 V', '−0.42 V'],
  ['$E^\\circ_{cell} = E^\\circ_{cathode} - E^\\circ_{anode}$.', '$= 0.34 - (-0.76) = 1.10$ V.'])
Q(C, 12, "Kohlrausch's law", 'Λ°<sub>m</sub> of CH<sub>3</sub>COONa, HCl and NaCl are 91, 426 and 126 S cm<sup>2</sup> mol<sup>−1</sup>. Λ°<sub>m</sub> of CH<sub>3</sub>COOH is', '391 S cm<sup>2</sup> mol<sup>−1</sup>', ['643 S cm<sup>2</sup> mol<sup>−1</sup>', '461 S cm<sup>2</sup> mol<sup>−1</sup>', '209 S cm<sup>2</sup> mol<sup>−1</sup>'],
  ['Λ°(CH<sub>3</sub>COOH) = Λ°(CH<sub>3</sub>COONa) + Λ°(HCl) − Λ°(NaCl).', '$= 91 + 426 - 126 = 391$.'])
Q(C, 12, 'Conductance', 'The unit commonly used for molar conductivity is', 'S cm<sup>2</sup> mol<sup>−1</sup>', ['S cm<sup>−1</sup>', 'S cm mol<sup>−1</sup>', 'Ω cm'],
  ['$\\Lambda_m = \\kappa/C$: (S cm<sup>−1</sup>)/(mol cm<sup>−3</sup>) = S cm<sup>2</sup> mol<sup>−1</sup>. S cm<sup>−1</sup> is the unit of conductivity κ.'])
Q(C, 12, 'Nernst equation', 'The potential of a Zn<sup>2+</sup>(0.01 M) | Zn electrode at 298 K is ($E^\\circ = -0.76$ V)', '−0.819 V', ['−0.701 V', '−0.760 V', '−0.878 V'],
  ['$E = E^\\circ - \\dfrac{0.0592}{2}\\log\\dfrac{1}{[\\text{Zn}^{2+}]}$.', '$E = -0.76 - 0.0296\\times2 = -0.819$ V.'])
Q(C, 12, 'Galvanic cells', 'In a working Daniell cell, electrons flow', 'from the zinc electrode to the copper electrode through the external wire', ['from the copper electrode to the zinc electrode through the external wire', 'through the salt bridge from zinc to copper', 'in both directions alternately'],
  ['Zn is the anode (oxidation, releases electrons).', 'Electrons travel through the outer circuit to the Cu cathode; ions (not electrons) move through the salt bridge.'])

C = 'Chemical Kinetics'
Q(C, 12, 'Half-life', 'The rate constant of a first-order reaction is 0.0693 min<sup>−1</sup>. Its half-life is', '10 min', ['1 min', '100 min', '0.1 min'],
  ['$t_{1/2} = 0.693/k$.', '$= 0.693/0.0693 = 10$ min.'])
Q(C, 12, 'Order and rate constant', 'The unit of the rate constant of a zero-order reaction is', 'mol L<sup>−1</sup> s<sup>−1</sup>', ['s<sup>−1</sup>', 'L mol<sup>−1</sup> s<sup>−1</sup>', 'L<sup>2</sup> mol<sup>−2</sup> s<sup>−1</sup>'],
  ['For order $n$, unit of $k$ = (mol L<sup>−1</sup>)<sup>1−n</sup> s<sup>−1</sup>.', '$n = 0$ → mol L<sup>−1</sup> s<sup>−1</sup>.'])
Q(C, 12, 'Integrated rate law', 'For a first-order reaction, the ratio of the time for 99% completion to the time for 90% completion is', '2', ['1.1', '10', '3'],
  ['$t = \\dfrac{2.303}{k}\\log\\dfrac{100}{100-x}$.', '$t_{99}/t_{90} = \\log100/\\log10 = 2$.'])
Q(C, 12, 'Effect of temperature', 'The rate of a reaction doubles for every 10 °C rise. If the temperature is raised by 40 °C, the rate becomes', '16 times', ['8 times', '4 times', '32 times'],
  ['Four 10 °C steps.', 'Factor $= 2^4 = 16$.'])

C = 'Elements of Groups 16, 17 and 18'
Q(C, 12, 'Oxoacids of sulfur', 'The oxidation state of sulfur in peroxodisulfuric acid (H<sub>2</sub>S<sub>2</sub>O<sub>8</sub>) is', '+6', ['+7', '+8', '+5'],
  ['H<sub>2</sub>S<sub>2</sub>O<sub>8</sub> has one peroxide O–O link (each O = −1).', '$2(+1) + 2x + 6(-2) + 2(-1) = 0$ → $x = +6$.'])
Q(C, 12, 'Xenon compounds', 'The shape of XeF<sub>4</sub> is', 'square planar', ['tetrahedral', 'see-saw', 'octahedral'],
  ['Xe has 4 bond pairs + 2 lone pairs = 6 electron pairs (sp<sup>3</sup>d<sup>2</sup>).', 'The two lone pairs are trans, so the shape is square planar.'])
Q(C, 12, 'Hydrogen halides', 'The strongest acid among the hydrogen halides is', 'HI', ['HF', 'HCl', 'HBr'],
  ['Acid strength rises as H–X bond enthalpy falls: HF < HCl < HBr < HI.'])
Q(C, 12, 'Interhalogen compounds', 'The shape of ClF<sub>3</sub> is', 'T-shaped', ['trigonal planar', 'trigonal pyramidal', 'see-saw'],
  ['Cl has 3 bond pairs + 2 lone pairs (sp<sup>3</sup>d).', 'Lone pairs take equatorial positions, giving a T shape.'])
Q(C, 12, 'Noble gases', 'The first noble gas compound, prepared by Neil Bartlett, was', 'Xe<sup>+</sup>[PtF<sub>6</sub>]<sup>−</sup>', ['XeF<sub>2</sub>', 'XeO<sub>3</sub>', 'KrF<sub>2</sub>'],
  ['Bartlett noticed O<sub>2</sub> and Xe have similar ionisation energies; since O<sub>2</sub>[PtF<sub>6</sub>] existed, he made Xe<sup>+</sup>[PtF<sub>6</sub>]<sup>−</sup> (1962).'])
Q(C, 12, 'Chlorine', 'The bleaching action of moist chlorine is due to', 'oxidation', ['reduction', 'hydrolysis of the dye', 'acidic nature of chlorine'],
  ['Cl<sub>2</sub> + H<sub>2</sub>O → HCl + HOCl → nascent [O].', 'Nascent oxygen oxidises the coloured matter (bleaching by oxidation, which is permanent).'])

C = 'Transition and Inner Transition Elements'
Q(C, 12, 'Magnetic moment', 'The spin-only magnetic moment of Fe<sup>3+</sup> is', '5.92 BM', ['4.90 BM', '3.87 BM', '1.73 BM'],
  ['Fe<sup>3+</sup> is 3d<sup>5</sup>: 5 unpaired electrons.', '$\\mu = \\sqrt{n(n+2)} = \\sqrt{35} \\approx 5.92$ BM.'])
Q(C, 12, 'Lanthanoid contraction', 'A consequence of lanthanoid contraction is that', 'Zr and Hf have almost the same atomic radii', ['lanthanoids show +2 oxidation state only', 'basicity of Ln(OH)<sub>3</sub> increases from La to Lu', 'Sc and Y have very different radii'],
  ['The steady fall in size across the lanthanoids cancels the expected increase from the 4d to the 5d series.', 'So Zr (160 pm) and Hf (159 pm) are nearly equal in size; basicity of Ln(OH)<sub>3</sub> actually decreases La → Lu.'])
Q(C, 12, 'Potassium permanganate', 'The oxidation state of manganese in KMnO<sub>4</sub> is', '+7', ['+6', '+4', '+2'],
  ['$+1 + x + 4(-2) = 0$ → $x = +7$.'])
Q(C, 12, 'Colour of ions', 'The colour of most transition-metal ions in solution is due to', 'd–d transitions of electrons', ['complete d subshells', 'the presence of s electrons', 'nuclear spin'],
  ['Ligands split the d orbitals; an electron absorbs visible light to jump between them.', 'The complementary colour is seen.'])
Q(C, 12, 'Electronic configuration', 'Which of the following ions is colourless in aqueous solution?', 'Sc<sup>3+</sup>', ['Ti<sup>3+</sup>', 'Cr<sup>3+</sup>', 'Cu<sup>2+</sup>'],
  ['Sc<sup>3+</sup> is 3d<sup>0</sup>: no d electron can undergo a d–d transition.', 'Ti<sup>3+</sup> (d<sup>1</sup>), Cr<sup>3+</sup> (d<sup>3</sup>) and Cu<sup>2+</sup> (d<sup>9</sup>) are coloured.'])
Q(C, 12, 'Lanthanoids', 'The most common oxidation state of the lanthanoids is', '+3', ['+2', '+4', '+1'],
  ['All lanthanoids show +3; a few also show +2 (Eu, Yb) or +4 (Ce).'])

C = 'Coordination Compounds'
Q(C, 12, 'IUPAC nomenclature', 'The IUPAC name of K<sub>3</sub>[Fe(CN)<sub>6</sub>] is', 'potassium hexacyanidoferrate(III)', ['potassium hexacyanidoferrate(II)', 'potassium hexacyanidoiron(III)', 'tripotassium hexacyanoiron(II)'],
  ['Anionic complex → metal name ends in “-ate” (ferrate).', 'Charge: $3(+1) + x + 6(-1) = 0$ → Fe is +3.'])
Q(C, 12, 'Effective atomic number', 'The effective atomic number (EAN) of iron in [Fe(CN)<sub>6</sub>]<sup>4−</sup> is (Z of Fe = 26)', '36', ['35', '34', '37'],
  ['Fe is +2 here: $26 - 2 = 24$ electrons.', 'Six CN<sup>−</sup> donate 12: EAN $= 24 + 12 = 36$.'])
Q(C, 12, 'Coordination number', 'The coordination number of cobalt in [Co(en)<sub>3</sub>]<sup>3+</sup> is', '6', ['3', '4', '9'],
  ['en (ethane-1,2-diamine) is bidentate.', '$3\\times2 = 6$ donor atoms.'])
Q(C, 12, 'Isomerism', 'The number of geometrical isomers of square planar [Pt(NH<sub>3</sub>)<sub>2</sub>Cl<sub>2</sub>] is', '2', ['3', '1', '4'],
  ['MA<sub>2</sub>B<sub>2</sub> square planar: cis and trans.', 'So 2 geometrical isomers.'])
Q(C, 12, 'Valence bond theory', '[Ni(CN)<sub>4</sub>]<sup>2−</sup> is', 'square planar and diamagnetic', ['tetrahedral and paramagnetic', 'tetrahedral and diamagnetic', 'square planar and paramagnetic'],
  ['Ni<sup>2+</sup> is 3d<sup>8</sup>; strong-field CN<sup>−</sup> pairs the electrons.', 'One 3d orbital is free → dsp<sup>2</sup>, square planar, no unpaired electron.'])
Q(C, 12, 'Types of ligands', 'Which of the following is an ambidentate ligand?', 'NO<sub>2</sub><sup>−</sup>', ['NH<sub>3</sub>', 'H<sub>2</sub>O', 'en'],
  ['An ambidentate ligand can bind through two different atoms, but only one at a time.', 'NO<sub>2</sub><sup>−</sup> binds through N (nitro) or O (nitrito). en is bidentate, not ambidentate.'])

C = 'Halogen Derivatives'
Q(C, 12, 'SN2 mechanism', 'An S<sub>N</sub>2 reaction at a chiral carbon takes place with', 'inversion of configuration', ['racemisation', 'retention of configuration', 'formation of a carbocation'],
  ['The nucleophile attacks from the side opposite the leaving group in one step.', 'The molecule turns “inside out” (Walden inversion). Racemisation and carbocations belong to S<sub>N</sub>1.'])
Q(C, 12, 'Name reactions', 'Two molecules of an alkyl halide react with sodium in dry ether to give a higher alkane. This is the', 'Wurtz reaction', ['Fittig reaction', 'Sandmeyer reaction', 'Swarts reaction'],
  ['2R–X + 2Na → R–R + 2NaX (dry ether) is the Wurtz reaction. Fittig uses two aryl halides.'])
Q(C, 12, 'SN1 reactivity', 'Which alkyl bromide reacts fastest by the S<sub>N</sub>1 mechanism?', '(CH<sub>3</sub>)<sub>3</sub>C–Br', ['CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>–Br', 'CH<sub>3</sub>–Br', 'CH<sub>3</sub>CH<sub>2</sub>–Br'],
  ['S<sub>N</sub>1 rate depends on carbocation stability.', 'tert-Butyl bromide gives the most stable 3° carbocation.'])
Q(C, 12, 'Preparation of haloalkanes', 'The Swarts reaction is used to prepare', 'alkyl fluorides', ['alkyl iodides', 'aryl chlorides', 'alkanes'],
  ['R–Cl/R–Br + AgF (or Hg<sub>2</sub>F<sub>2</sub>, CoF<sub>2</sub>, SbF<sub>3</sub>) → R–F. Alkyl iodides come from the Finkelstein reaction.'])

C = 'Alcohols, Phenols and Ethers'
Q(C, 12, 'Tests for alcohols', 'Lucas reagent is', 'conc. HCl + anhydrous ZnCl<sub>2</sub>', ['conc. H<sub>2</sub>SO<sub>4</sub> + K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>', 'ammoniacal AgNO<sub>3</sub>', 'NaOH + I<sub>2</sub>'],
  ['Lucas test: 3° alcohols give turbidity at once, 2° in about 5 min, 1° not at room temperature.'])
Q(C, 12, 'Reactions of phenol', 'Phenol + CHCl<sub>3</sub> + aqueous NaOH, then acidification, gives salicylaldehyde. This is the', 'Reimer–Tiemann reaction', ['Kolbe reaction', 'Williamson synthesis', 'Cannizzaro reaction'],
  ['Dichlorocarbene attacks the ortho position of the phenoxide ion; hydrolysis gives –CHO (salicylaldehyde). Kolbe gives salicylic acid with CO<sub>2</sub>.'])
Q(C, 12, 'Acidity of phenols', 'The most acidic compound among the following is', 'p-nitrophenol', ['phenol', 'p-cresol', 'ethanol'],
  ['–NO<sub>2</sub> (−R, −I) stabilises the phenoxide ion, increasing acidity.', '–CH<sub>3</sub> in p-cresol lowers acidity; ethanol is weaker than phenol.'])
Q(C, 12, 'Williamson synthesis', 'tert-Butyl methyl ether is best prepared from', '(CH<sub>3</sub>)<sub>3</sub>C–ONa + CH<sub>3</sub>–Br', ['(CH<sub>3</sub>)<sub>3</sub>C–Br + CH<sub>3</sub>–ONa', '(CH<sub>3</sub>)<sub>3</sub>C–OH + CH<sub>3</sub>–OH with conc. H<sub>2</sub>SO<sub>4</sub> at 413 K', '(CH<sub>3</sub>)<sub>3</sub>C–Br + CH<sub>3</sub>–OH'],
  ['Williamson synthesis works by S<sub>N</sub>2, so the halide must be primary (here methyl).', 'A 3° halide with a strong base (CH<sub>3</sub>O<sup>−</sup>) undergoes elimination and gives an alkene instead.'])

C = 'Aldehydes, Ketones and Carboxylic Acids'
Q(C, 12, 'Cannizzaro reaction', 'Which compound undergoes the Cannizzaro reaction?', 'HCHO', ['CH<sub>3</sub>CHO', 'CH<sub>3</sub>COCH<sub>3</sub>', 'CH<sub>3</sub>CH<sub>2</sub>CHO'],
  ['Cannizzaro needs an aldehyde with no α-hydrogen.', 'HCHO has none; the others have α-H and undergo aldol instead.'])
Q(C, 12, 'Aldol condensation', 'Ethanal on heating with dilute NaOH finally gives', 'but-2-enal', ['3-hydroxybutanoic acid', 'butanal', 'ethanol and ethanoic acid'],
  ['2CH<sub>3</sub>CHO → CH<sub>3</sub>CH(OH)CH<sub>2</sub>CHO (aldol).', 'On heating it loses water → CH<sub>3</sub>CH=CHCHO (but-2-enal, crotonaldehyde).'])
Q(C, 12, 'Tests for carbonyl compounds', 'Which of the following does NOT give a silver mirror with Tollens’ reagent?', 'Acetone', ['Formaldehyde', 'Acetaldehyde', 'Glucose'],
  ['Tollens’ reagent is reduced by aldehydes (and reducing sugars).', 'Ketones such as acetone are not oxidised by it.'])
Q(C, 12, 'Reduction of carbonyl group', 'Clemmensen reduction converts >C=O to >CH<sub>2</sub> using', 'Zn–Hg and conc. HCl', ['NH<sub>2</sub>NH<sub>2</sub> and KOH in ethylene glycol', 'LiAlH<sub>4</sub>', 'H<sub>2</sub> with Pd–BaSO<sub>4</sub>'],
  ['Clemmensen: zinc amalgam + conc. HCl. Hydrazine/KOH is the Wolff–Kishner reduction.'])
Q(C, 12, 'Acidity of carboxylic acids', 'The strongest acid among the following is', 'Cl<sub>3</sub>C–COOH', ['CH<sub>3</sub>COOH', 'ClCH<sub>2</sub>COOH', 'Cl<sub>2</sub>CH–COOH'],
  ['Each –Cl withdraws electrons (−I) and stabilises the carboxylate ion.', 'Three Cl atoms → trichloroacetic acid is strongest.'])
Q(C, 12, 'Hell–Volhard–Zelinsky reaction', 'Carboxylic acids with α-hydrogen react with Cl<sub>2</sub>/red P to give', 'α-chloro acids', ['acid chlorides', 'chloroalkanes', 'β-chloro acids'],
  ['HVZ reaction: R–CH<sub>2</sub>–COOH + Cl<sub>2</sub> (red P) → R–CHCl–COOH (α-halogenation).'])

C = 'Amines'
Q(C, 12, 'Basicity of amines', 'The most basic compound in aqueous solution is', '(CH<sub>3</sub>)<sub>2</sub>NH', ['NH<sub>3</sub>', 'CH<sub>3</sub>NH<sub>2</sub>', '(CH<sub>3</sub>)<sub>3</sub>N'],
  ['In water, basicity depends on +I effect, solvation (H-bonding) and steric effects.', 'For methylamines: 2° > 1° > 3° > NH<sub>3</sub>.'])
Q(C, 12, 'Carbylamine test', 'The carbylamine (isocyanide) test is given by', 'primary amines only', ['secondary amines only', 'tertiary amines only', 'all amines'],
  ['R–NH<sub>2</sub> + CHCl<sub>3</sub> + 3KOH → R–NC (foul smell).', 'Only 1° amines (aliphatic and aromatic) give it.'])
Q(C, 12, 'Hofmann bromamide degradation', 'Acetamide on heating with Br<sub>2</sub> and NaOH gives', 'methanamine', ['ethanamine', 'acetonitrile', 'N-methylacetamide'],
  ['Hofmann bromamide: RCONH<sub>2</sub> → RNH<sub>2</sub> (one carbon less).', 'CH<sub>3</sub>CONH<sub>2</sub> → CH<sub>3</sub>NH<sub>2</sub>.'])
Q(C, 12, 'Distinguishing amines', 'Hinsberg’s reagent, used to distinguish 1°, 2° and 3° amines, is', 'benzenesulfonyl chloride', ['benzoyl chloride', 'nitrous acid', 'acetic anhydride'],
  ['C<sub>6</sub>H<sub>5</sub>SO<sub>2</sub>Cl: the 1° amine product dissolves in alkali, the 2° does not, and 3° amines do not react.'])

C = 'Biomolecules'
Q(C, 12, 'Structure of glucose', 'Prolonged heating of glucose with HI gives', 'n-hexane', ['n-pentane', 'cyclohexane', 'gluconic acid'],
  ['HI reduces glucose completely to n-hexane.', 'This shows its six carbons are in a straight chain.'])
Q(C, 12, 'Structure of glucose', 'The number of chiral (asymmetric) carbon atoms in the open-chain form of glucose is', '4', ['5', '3', '6'],
  ['Open chain: CHO–(CHOH)<sub>4</sub>–CH<sub>2</sub>OH.', 'C-2, C-3, C-4 and C-5 each carry four different groups; C-1 (CHO) and C-6 (CH<sub>2</sub>OH) do not. So 4 chiral carbons.'])
Q(C, 12, 'Disaccharides', 'Hydrolysis of sucrose gives', 'glucose and fructose', ['glucose only', 'glucose and galactose', 'fructose and galactose'],
  ['Sucrose → α-D-glucose + β-D-fructose (invert sugar). Lactose gives glucose + galactose.'])
Q(C, 12, 'Proteins', 'The peptide linkage in proteins is', '–CO–NH–', ['–CO–O–', '–NH–NH–', '–C–O–C–'],
  ['Amino acids join by an amide bond between –COOH of one and –NH<sub>2</sub> of the next: –CO–NH–.'])
Q(C, 12, 'Nucleic acids', 'Which base is present in DNA but absent in RNA?', 'Thymine', ['Uracil', 'Adenine', 'Cytosine'],
  ['DNA: A, G, C, T. RNA: A, G, C, U.', 'Thymine is replaced by uracil in RNA.'])
Q(C, 12, 'Amino acids', 'Which of the following is an essential amino acid?', 'Valine', ['Glycine', 'Alanine', 'Serine'],
  ['Essential amino acids cannot be made by the body: valine, leucine, isoleucine, lysine, etc. Glycine, alanine and serine are non-essential.'])

C = 'Introduction to Polymer Chemistry'
Q(C, 12, 'Condensation polymers', 'The monomers of nylon-6,6 are', 'hexamethylenediamine and adipic acid', ['caprolactam', 'ethylene glycol and terephthalic acid', 'phenol and formaldehyde'],
  ['n H<sub>2</sub>N(CH<sub>2</sub>)<sub>6</sub>NH<sub>2</sub> + n HOOC(CH<sub>2</sub>)<sub>4</sub>COOH → nylon-6,6. Caprolactam gives nylon-6.'])
Q(C, 12, 'Natural rubber', 'Natural rubber is a polymer of', 'isoprene (cis-1,4)', ['chloroprene', '1,3-butadiene and styrene', 'ethene'],
  ['Natural rubber is cis-1,4-polyisoprene (2-methylbuta-1,3-diene). Chloroprene gives neoprene.'])
Q(C, 12, 'Biodegradable polymers', 'Which of the following is a biodegradable polymer?', 'PHBV', ['PVC', 'Polystyrene', 'Bakelite'],
  ['PHBV (poly-β-hydroxybutyrate-co-β-hydroxyvalerate) is broken down by bacteria. PVC, polystyrene and Bakelite are not biodegradable.'])
Q(C, 12, 'Synthetic rubber', 'Buna-S is a copolymer of', '1,3-butadiene and styrene', ['1,3-butadiene and acrylonitrile', 'isoprene and styrene', 'chloroprene and styrene'],
  ['Bu = butadiene, Na = sodium (catalyst), S = styrene. Butadiene + acrylonitrile gives Buna-N.'])

C = 'Green Chemistry and Nanochemistry'
Q(C, 12, 'Nanomaterials', 'Nanoparticles generally have a size in the range', '1–100 nm', ['100–1000 nm', '0.01–0.1 nm', '1–100 μm'],
  ['Materials with at least one dimension between 1 and 100 nm are nanomaterials.'])
Q(C, 12, 'Principles of green chemistry', 'Atom economy of a reaction is', '(formula mass of desired product ÷ sum of formula masses of all reactants) × 100', ['(mass of product ÷ mass of limiting reagent) × 100', '(actual yield ÷ theoretical yield) × 100', '(mass of waste ÷ mass of product) × 100'],
  ['Atom economy measures how many reactant atoms end up in the desired product.', '% atom economy $= \\dfrac{\\text{formula mass of desired product}}{\\text{sum of formula masses of reactants}}\\times100$. Actual/theoretical yield is % yield.'])

# real MHT-CET PYQs (2020–2026, tagged with date and shift)
import chemistry_pyq  # noqa: E402,F401  (adds its Q(...) items)

write('chemistry')
