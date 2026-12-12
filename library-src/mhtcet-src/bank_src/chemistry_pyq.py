"""Real MHT-CET Chemistry PYQs (2020–2026), each tagged with its exam date and shift.
Question text and options from questions.examside.com (cross-checked with questions.collegedunia.com where a formula was lost);
every answer re-solved by us, solutions written by MindSkyra.
Q(chapter, class, topic, question, correct, [3 wrong], [solution steps], src='MHT-CET <year> · <date> (<M/E>)')
Imported by chemistry.py before write('chemistry')."""
from _bank import Q

# ---------------- Std XII · Solid State ----------------
C = 'Solid State'
Q(C, 12, 'Crystal defects', 'Which of the following statement is correct in the context of defects in a crystal?',
  'AgCl has cation Frenkel defect and CaF<sub>2</sub> has anion Frenkel defect.',
  ['AgCl as well as CaF<sub>2</sub> has a Schottky defect.', 'AgCl as well as CaF<sub>2</sub> have anion Frenkel defect.', 'AgCl has cation Frenkel defect and CaF<sub>2</sub> has Schottky defect.'],
  ['In AgCl the small Ag<sup>+</sup> ion leaves its site and sits in an interstitial void: cation Frenkel defect.',
   'In CaF<sub>2</sub> the F<sup>−</sup> ion moves into an interstitial site (Ca<sup>2+</sup> is large and highly charged): anion Frenkel defect.'],
  src='MHT-CET 2026 · 20 May (M)')
Q(C, 12, 'Cubic unit cells', 'Which of the following metals has simple cubic structure?', 'Polonium', ['Potassium', 'Calcium', 'Magnesium'],
  ['Polonium (α-Po) is the only element that crystallises in a simple cubic lattice.', 'K is bcc, Ca is fcc and Mg is hcp.'],
  src='MHT-CET 2026 · 19 May (M)')
Q(C, 12, 'Coordination number', 'What is the coordination number of a particle in simple cubic close packed structure?', '6', ['12', '4', '8'],
  ['In a simple cubic arrangement each particle touches 4 neighbours in its own layer, 1 above and 1 below.', 'Coordination number $= 4+1+1 = 6$.'],
  src='MHT-CET 2025 · 26 Apr (M)')
Q(C, 12, 'Crystal defects', 'Identify the defect developed when an ion of an ionic compound is missing from its regular site and occupies interstitial position between lattice points.',
  'Frenkel defect', ['Schottky defect', 'Substitutional impurity defect', 'Interstitial impurity defect'],
  ['An ion leaving its lattice site and occupying an interstitial site creates a vacancy plus an interstitial ion.', 'This is the Frenkel (dislocation) defect; density does not change.'],
  src='MHT-CET 2025 · 21 Apr (E)')
Q(C, 12, 'Types of solids', 'Which from following solids is isotropic?', 'Glass', ['Ceramics', 'Graphite', 'Ice'],
  ['Amorphous solids have no long-range order, so their properties are the same in all directions (isotropic).', 'Glass is amorphous; graphite and ice are crystalline (anisotropic).'],
  src='MHT-CET 2025 · 19 Apr (M)')
Q(C, 12, 'Crystal systems', 'What is total number of crystal systems associated with 14 Bravais lattices?', '7', ['14', '1', '3'],
  ['The 14 Bravais lattices belong to 7 crystal systems: cubic, tetragonal, orthorhombic, monoclinic, triclinic, hexagonal and rhombohedral.'],
  src='MHT-CET 2023 · 14 May (M)')
Q(C, 12, 'Crystal defects', 'Which of the following statements is NOT true about Schottky defect?',
  'The electrical neutrality of the compound is not preserved.',
  ['It occurs in ionic compound with sizes of cation and anion almost equal.', 'The ions of ionic compound must have high co-ordination number.', 'The density of substance decrease.'],
  ['In a Schottky defect equal numbers of cations and anions are missing, so the crystal stays electrically neutral.', 'It is seen in ionic solids with similar-sized ions and high coordination number (e.g. NaCl), and it lowers the density.'],
  src='MHT-CET 2022 · 11 Aug (M)')
Q(C, 12, 'Crystal structure determination', 'Which from following instruments is used to determine the crystal structure?', 'X-ray diffractometer',
  ['Scanning electron microscope', 'FTIR spectrophotometer', 'Transmission electron microscope'],
  ['Crystal structure is found from the diffraction pattern of X-rays by the planes of the crystal (Bragg’s law).', 'So the instrument is an X-ray diffractometer.'],
  src='MHT-CET 2021 · 20 Sep (E)')
Q(C, 12, 'Types of solids', 'What type of solid is the silica?', 'Covalent', ['Ionic', 'Molecular', 'Metallic'],
  ['Silica (SiO<sub>2</sub>, quartz) is a giant 3-D network in which every Si is bonded to 4 O atoms by covalent bonds.', 'So it is a covalent network solid — hard and high-melting.'],
  src='MHT-CET 2024 · 16 May (M)')
Q(C, 12, 'Types of solids', 'Which among the following is NOT an amorphous solid?', 'Camphor', ['Rubber', 'Butter', 'Tar'],
  ['Rubber, butter and tar have no long-range order: amorphous.', 'Camphor is a crystalline molecular solid.'],
  src='MHT-CET 2020 · 20 Oct (M)')

# ---------------- Std XII · Solutions ----------------
C = 'Solutions'
Q(C, 12, 'Colligative properties', 'Which of following is the colligative property of a solution?', 'Osmotic pressure', ['Vapour pressure', 'Boiling point', 'Freezing point'],
  ['A colligative property depends only on the number of solute particles, not on their nature.', 'Osmotic pressure is colligative; vapour pressure, boiling point and freezing point themselves are not (their lowering/elevation/depression are).'],
  src='MHT-CET 2026 · 15 May (M)')
Q(C, 12, 'Types of solutions', 'What type of solution is gasoline?', 'Liquid in liquid', ['Gas in liquid', 'Gas in solid', 'Solid in Gas'],
  ['Gasoline is a mixture of liquid hydrocarbons dissolved in one another.', 'So it is a liquid-in-liquid solution.'],
  src='MHT-CET 2026 · 14 May (E)')
Q(C, 12, 'Types of solutions', 'What type of solution is a brass?', 'Solid in solid', ['Liquid in solid', 'Gas in solid', 'Liquid in gas'],
  ['Brass is an alloy of copper and zinc — both solids.', 'An alloy is a solid-in-solid solution.'],
  src='MHT-CET 2026 · 16 Apr (E)')
Q(C, 12, "Raoult's law and deviations", 'Which of the following binary solution exhibits higher vapor pressure than the vapour pressure of its pure components at same temperature?',
  'Ethanol + acetone', ['Benzene + toluene', 'Phenol + aniline', 'Chloroform + acetone'],
  ['A vapour pressure higher than expected means a large positive deviation from Raoult’s law (A–B attractions weaker than A–A and B–B).', 'Acetone breaks the hydrogen bonds of ethanol, so ethanol + acetone shows large positive deviation. Benzene + toluene is ideal; phenol + aniline and chloroform + acetone show negative deviation.'],
  src='MHT-CET 2026 · 12 May (M)')
Q(C, 12, 'Osmotic pressure', 'Which of the following colligative properties is useful to determine the molar masses of proteins, polymers or colloids, with the greatest precision?',
  'Osmotic pressure', ['Elevation in boiling point', 'Depression in freezing point', 'Relative lowering of vapour pressure'],
  ['Macromolecules give very dilute solutions, so ΔT<sub>b</sub>, ΔT<sub>f</sub> and vapour-pressure lowering are too small to measure accurately.', 'Osmotic pressure is large even for such solutions and is measured at room temperature (no denaturing), so it is used for proteins and polymers.'],
  src='MHT-CET 2026 · 15 Apr (E)')
Q(C, 12, "Raoult's law and deviations", 'Which from the following liquid mixtures behaves nearly an ideal solution?', 'Benzene + toluene', ['Chloroform + acetone', 'Phenol + aniline', 'Ethanol + acetone'],
  ['An ideal solution forms when A–B interactions equal A–A and B–B interactions ($\\Delta H_{mix} = 0$, $\\Delta V_{mix} = 0$).', 'Benzene and toluene are similar non-polar molecules, so their mixture is nearly ideal.'],
  src='MHT-CET 2025 · 27 Apr (E)')
Q(C, 12, "Raoult's law and deviations", "Which from following mixtures exhibits positive deviation from Raoult's law?", 'Ethanol and acetone', ['Benzene and toluene', 'Chloroform and acetone', 'Phenol and aniline'],
  ['Positive deviation: the A–B attractions are weaker than in the pure liquids, so molecules escape more easily.', 'Acetone breaks the H-bonds between ethanol molecules → positive deviation. Chloroform + acetone and phenol + aniline form H-bonds with each other → negative deviation.'],
  src='MHT-CET 2025 · 22 Apr (M)')
Q(C, 12, 'Types of solutions', 'What type of solution is the ethyl alcohol in water?', 'Liquid in liquid', ['Liquid in solid', 'Solid in liquid', 'Gas in liquid'],
  ['Both ethanol (solute) and water (solvent) are liquids.', 'So it is a liquid-in-liquid solution.'],
  src='MHT-CET 2023 · 10 May (M)')
Q(C, 12, 'Types of solutions', 'What type of solution is sea water?', 'Solid in liquid', ['Liquid in solid', 'Solid in solid', 'Liquid in liquid'],
  ['Sea water is mainly salts (NaCl etc., solids) dissolved in water (liquid).', 'So it is a solid-in-liquid solution.'],
  src='MHT-CET 2022 · 10 Aug (M)')
Q(C, 12, 'Relative lowering of vapour pressure', 'The vapour pressure of a solvent decreases by 2.5 mm Hg by adding a solute. What is the mole fraction of solute? (Vapour pressure of pure solvent is 250 mm Hg)',
  '0.01', ['0.88', '0.1', '0.99'],
  ['Raoult’s law: $\\dfrac{\\Delta P}{P^0} = x_2$ (mole fraction of solute).', '$x_2 = \\dfrac{2.5}{250} = 0.01$.'],
  src='MHT-CET 2021 · 22 Sep (M)')
Q(C, 12, 'Types of solutions', 'An amalgum of mercury with sodium is an example', 'liquid in solid solution', ['solid in liquid solution', 'solid in solid solution', 'liquid in liquid solution'],
  ['In sodium amalgam, liquid mercury is dissolved in solid sodium.', 'So it is a liquid-in-solid solution.'],
  src='MHT-CET 2020 · 15 Oct (M)')

# ---------------- Std XII · Ionic Equilibria ----------------
C = 'Ionic Equilibria'
Q(C, 12, 'Buffer solutions', 'Which from following buffers is used as highly effective stabilizer in the preparation of penicillin?', 'Citric acid and sodium citrate',
  ['Ammonium hydroxide and ammonium chloride', 'Acetic acid and sodium acetate', 'Formic acid and sodium acetate'],
  ['Penicillin is stabilised in its preparation by a citrate buffer (citric acid + sodium citrate), which holds the pH steady.'],
  src='MHT-CET 2026 · 20 May (M)')
Q(C, 12, 'Acid–base theories', 'Which among the following is NOT Lewis acid?', 'H<sub>2</sub>O', ['AlCl<sub>3</sub>', 'BF<sub>3</sub>', 'Ag<sup>+</sup>'],
  ['A Lewis acid accepts an electron pair: AlCl<sub>3</sub> and BF<sub>3</sub> have incomplete octets and Ag<sup>+</sup> has vacant orbitals.', 'H<sub>2</sub>O has two lone pairs on O — it donates electron pairs, so it is a Lewis base.'],
  src='MHT-CET 2022 · 11 Aug (M)')
Q(C, 12, 'Hydrolysis of salts', 'Identify the salt that undergoes hydrolysis and forms acidic solution from following.', 'NH<sub>4</sub>NO<sub>3</sub>',
  ['Na<sub>2</sub>CO<sub>3</sub>', 'NH<sub>4</sub>CN', 'KCN'],
  ['NH<sub>4</sub>NO<sub>3</sub> is a salt of a strong acid (HNO<sub>3</sub>) and a weak base (NH<sub>4</sub>OH): NH<sub>4</sub><sup>+</sup> hydrolyses to give H<sub>3</sub>O<sup>+</sup> → acidic.',
   'Na<sub>2</sub>CO<sub>3</sub> and KCN (weak acid + strong base) are basic; NH<sub>4</sub>CN is basic because $K_a(\\text{HCN}) < K_b(\\text{NH}_3)$.'],
  src='MHT-CET 2023 · 11 May (E)')
Q(C, 12, 'Hydrolysis of salts', 'Which of the following salt solutions turns red litmus blue?', 'NH<sub>4</sub>CN', ['NH<sub>4</sub>Cl', 'NH<sub>4</sub>NO<sub>3</sub>', 'NaNO<sub>3</sub>'],
  ['Red litmus turns blue only in a basic solution.', 'NH<sub>4</sub>Cl and NH<sub>4</sub>NO<sub>3</sub> are acidic; NaNO<sub>3</sub> is neutral.',
   'NH<sub>4</sub>CN: $K_a(\\text{HCN}) \\approx 4.9\\times10^{-10} < K_b(\\text{NH}_3) \\approx 1.8\\times10^{-5}$, so CN<sup>−</sup> hydrolyses more and the solution is basic.'],
  src='MHT-CET 2024 · 02 May (M)')
Q(C, 12, 'Buffer solutions', 'A buffer solution contains equal concentrations of weak acid and its salt with strong base. Calculate pH of buffer solution if dissociation constant of weak acid is $1.8 \\times 10^{-5}$.',
  '4.7447', ['5.142', '5.8496', '4.0128'],
  ['Henderson equation: $\\text{pH} = \\text{p}K_a + \\log\\dfrac{[\\text{salt}]}{[\\text{acid}]}$; with [salt] = [acid] the log term is 0.', '$\\text{pH} = -\\log(1.8\\times10^{-5}) = 5 - 0.2553 = 4.7447$.'],
  src='MHT-CET 2024 · 10 May (E)')
Q(C, 12, 'Ostwald dilution law', 'Calculate dissociation constant of a weak monobasic acid if it is $0.05\\ \\%$ dissociated in 0.02 M solution.',
  '$5.0 \\times 10^{-9}$', ['$2.0 \\times 10^{-9}$', '$3.0 \\times 10^{-9}$', '$4.0 \\times 10^{-9}$'],
  ['$\\alpha = 0.05/100 = 5\\times10^{-4}$.', '$K_a = \\alpha^2 C = (5\\times10^{-4})^2 \\times 0.02 = 2.5\\times10^{-7}\\times0.02 = 5.0\\times10^{-9}$.'],
  src='MHT-CET 2024 · 10 May (E)')

# ---------------- Std XII · Chemical Thermodynamics ----------------
C = 'Chemical Thermodynamics'
Q(C, 12, 'State and path functions', 'Which of the following is NOT the state function?', 'Heat', ['Gibbs energy', 'Temperature', 'Heat transfer at constant volume ($q_v$)'],
  ['A state function depends only on the initial and final states: G and T are state functions.', '$q_v = \\Delta U$, so heat at constant volume behaves as a state function.', 'Heat in general depends on the path — it is a path function.'],
  src='MHT-CET 2026 · 19 May (M)')
Q(C, 12, 'Thermodynamic processes', 'Which of the following processes uses the total heat absorbed by system to perform work on the surrounding?', 'Isothermal', ['Adiabatic', 'Isochoric', 'Isobaric'],
  ['First law: $\\Delta U = q + W$.', 'For an ideal gas in an isothermal process $\\Delta U = 0$, so $q = -W$: all the heat absorbed is used to do work on the surroundings.'],
  src='MHT-CET 2026 · 15 May (M)')
Q(C, 12, 'Extensive and intensive properties', 'Which of the following is an extensive property?', 'Mass', ['Melting point', 'Density', 'Viscosity'],
  ['An extensive property depends on the amount of matter.', 'Mass is extensive; melting point, density and viscosity do not change with amount (intensive).'],
  src='MHT-CET 2026 · 13 May (M)')
Q(C, 12, "Hess's law", 'Identify the law for the statement "Overall the enthalpy change for a reaction is equal to sum of enthalpy changes of individual steps in the reaction"',
  "Hess's law", ['First law of thermodynamics', "Avogadro's law", 'Second law of thermodynamics'],
  ['Hess’s law of constant heat summation: ΔH of a reaction is the same whether it occurs in one step or several, so it equals the sum of ΔH of the steps.'],
  src='MHT-CET 2026 · 20 Apr (M)')
Q(C, 12, 'Extensive and intensive properties', 'Which from following is an example of an intensive property of the system?', 'Molar volume', ['Volume', 'Enthalpy', 'Entropy'],
  ['Volume, enthalpy and entropy depend on the amount of substance (extensive).', 'Molar volume is volume per mole — a ratio of two extensive properties, so it is intensive.'],
  src='MHT-CET 2025 · 05 May (E)')
Q(C, 12, 'Work in thermodynamic processes', 'Which from following process involves zero work done?', 'Free expansion of gas.', ['Isobaric expansion of gas.', 'Adiabatic compression of gas.', 'Isothermal expansion of gas.'],
  ['$W = -P_{ext}\\,\\Delta V$.', 'In free expansion the gas expands into vacuum, so $P_{ext} = 0$ and $W = 0$.'],
  src='MHT-CET 2025 · 20 Apr (M)')
Q(C, 12, 'Internal energy', 'Which from following statements is true about internal energy?', 'It increases with increase in temperature.',
  ['It decreases with increase in temperature.', 'Remain constant on changing temperature.', 'It is not a state function.'],
  ['Internal energy includes the kinetic energy of the molecules, which rises with temperature.', 'So U increases with temperature; U is a state function.'],
  src='MHT-CET 2024 · 10 May (M)')
Q(C, 12, 'State and path functions', 'Which from following thermodynamic properties is a path function?', 'Work', ['Internal energy', 'Entropy', 'Enthalpy'],
  ['U, S and H depend only on the state of the system.', 'Work (like heat) depends on how the change is carried out — a path function.'],
  src='MHT-CET 2023 · 14 May (E)')
Q(C, 12, 'State and path functions', 'Which among the following properties is NOT a state function?', 'Work', ['Enthalpy', 'Volume', 'Pressure'],
  ['H, V and P are fixed by the state of the system.', 'Work depends on the path followed, so it is not a state function.'],
  src='MHT-CET 2022 · 06 Aug (E)')
Q(C, 12, 'Extensive and intensive properties', 'Which among the following is NOT an extensive property?', 'Pressure', ['Mass', 'Volume', 'Internal energy'],
  ['Mass, volume and internal energy double when the amount doubles (extensive).', 'Pressure does not depend on the amount of matter — it is intensive.'],
  src='MHT-CET 2021 · 21 Sep (M)')
Q(C, 12, 'Extensive and intensive properties', 'Which is true for heat and temperature?', 'Extensive and intensive properties respectively',
  ['Intensive and extensive properties respectively', 'Both are extensive properties', 'Both are intensive properties'],
  ['Heat content depends on the amount of substance → extensive.', 'Temperature is the same for any portion of the system → intensive.'],
  src='MHT-CET 2020 · 14 Oct (M)')

# ---------------- Std XII · Electrochemistry ----------------
C = 'Electrochemistry'
Q(C, 12, 'Salt bridge', 'The main function of a salt bridge in an electrochemical cell is to:', 'Maintain electrical neutrality in half-cells',
  ['Increase cell potential', 'Decreases the reaction rate', 'Increase the reaction rate'],
  ['As the cell works, positive charge builds up in the anode compartment and negative charge in the cathode compartment.', 'Ions of the salt bridge migrate to neutralise these charges, keeping both half-cells electrically neutral and completing the circuit.'],
  src='MHT-CET 2026 · 15 May (E)')
Q(C, 12, 'Corrosion', 'If a galvanized iron sheet is scratched and the iron surface is exposed to the atmosphere, the iron does not undergo corrosion. This is because:',
  'Iron has a higher reduction potential than zinc, making iron the cathode.',
  ['Zinc forms a protective oxide layer that covers the scratch.', 'Zinc has a lower oxidation potential than iron, acting as a sacrificial anode.', 'Electrons flow from the iron to the zinc to prevent oxidation.'],
  ['$E^\\circ(\\text{Zn}^{2+}/\\text{Zn}) = -0.76$ V is lower than $E^\\circ(\\text{Fe}^{2+}/\\text{Fe}) = -0.44$ V.', 'So zinc is oxidised (sacrificial anode, it has the higher oxidation potential) and iron acts as the cathode, where only O<sub>2</sub> is reduced — iron is protected.'],
  src='MHT-CET 2026 · 15 May (E)')
Q(C, 12, 'Commercial cells', 'Which of the following is an electrolyte in dry cell?', 'Ammonium chloride and zinc chloride', ['Potassium hydroxide', 'Sulphuric acid', 'Manganese dioxide'],
  ['In the Leclanché dry cell the anode is the zinc container, the cathode is graphite surrounded by MnO<sub>2</sub>.', 'The electrolyte is a moist paste of NH<sub>4</sub>Cl and ZnCl<sub>2</sub>. (KOH is used in the mercury/alkaline cell, H<sub>2</sub>SO<sub>4</sub> in the lead accumulator.)'],
  src='MHT-CET 2026 · 15 Apr (E)')
Q(C, 12, 'Electrolysis', 'During the electrolysis of aqueous NaCl the product formed at cathode is?', 'H<sub>2</sub>', ['Cl<sub>2</sub>', 'O<sub>2</sub>', 'Na'],
  ['At the cathode both Na<sup>+</sup> and H<sub>2</sub>O can be reduced; water has the much higher reduction potential.', '$2\\text{H}_2\\text{O} + 2e^- \\to \\text{H}_2 + 2\\text{OH}^-$, so H<sub>2</sub> gas is liberated (Cl<sub>2</sub> forms at the anode).'],
  src='MHT-CET 2026 · 19 Apr (M)')
Q(C, 12, 'Electrochemical cells', 'Which of the following statements is correct regarding the cathode of electrochemical cell?', 'Reduction occurs at cathode',
  ['Oxidation occurs at the cathode', 'Usually denoted by a negative sign', 'Is usually made up of non conducting material.'],
  ['In every electrochemical cell reduction takes place at the cathode.', 'In a galvanic cell the cathode is the positive electrode, and electrodes must conduct electricity.'],
  src='MHT-CET 2026 · 13 Apr (E)')
Q(C, 12, 'Electrochemical cells', 'Which from following is NOT true about voltaic cell?', 'It converts electrical energy into chemical energy',
  ['The anode acts as negative electrode.', 'The cathode acts as a positive electrode.', 'Dry cell is an example of voltaic cell.'],
  ['A voltaic (galvanic) cell converts chemical energy into electrical energy — the reverse happens in an electrolytic cell.', 'Its anode is negative, cathode positive, and a dry cell is a voltaic cell.'],
  src='MHT-CET 2023 · 14 May (M)')
Q(C, 12, 'Salt bridge', 'Which of the following is NOT a function of salt bridge?', 'Convert electrical energy to chemical energy',
  ['Provide electrical contact', 'Maintain electrical neutrality', 'Prevent mixing of solutions'],
  ['A salt bridge completes the circuit (electrical contact), keeps the half-cells neutral and stops the two solutions from mixing.', 'It does not convert energy — that happens in an electrolytic cell.'],
  src='MHT-CET 2022 · 11 Aug (M)')
Q(C, 12, 'Electrochemical cells', 'Which among the following statements is true for Galvanic cell?', 'The anode is negative and cathode is positive.',
  ['Electrical energy is converted into chemical energy.', 'The anode is positive and cathode is negative.', 'Oxidation takes place at positive electrode and reduction takes place at negative electrode.'],
  ['In a galvanic cell oxidation at the anode releases electrons, so the anode is negative; electrons are consumed at the cathode, so it is positive.', 'It converts chemical energy into electrical energy.'],
  src='MHT-CET 2021 · 21 Sep (E)')
Q(C, 12, 'Electrolysis', 'Which of the following statements is true for electrolytic cell?', 'Oxidation occurs at positive electrode',
  ['Oxidation occurs at negative electrode', 'Anode is negative and cathode is positive electrode', 'Reduction occurs at positive electrode'],
  ['In an electrolytic cell the anode is connected to the positive terminal of the battery and oxidation occurs there.', 'Reduction occurs at the negative electrode (cathode).'],
  src='MHT-CET 2020 · 12 Oct (E)')

# ---------------- Std XII · Chemical Kinetics ----------------
C = 'Chemical Kinetics'
Q(C, 12, 'Rate of reaction', 'Which of the following statements is correct regarding the rate of reaction?', 'It decreases as the reaction proceeds.',
  ['It increases as the reaction proceeds.', 'It depends on the concentration of products.', 'It remains constant as the reaction proceeds.'],
  ['Rate depends on the concentration of reactants (rate law).', 'As reactants are used up their concentration falls, so the rate decreases with time (except for zero-order reactions).'],
  src='MHT-CET 2026 · 13 May (M)')
Q(C, 12, 'Catalysis', 'What is the role of catalyst in reaction?', 'To decrease activation energy of a reaction',
  ['To increase activation energy of a reaction', 'To decrease the equilibrium constant of the reaction', 'To supply energy to the reactants'],
  ['A catalyst provides an alternative pathway of lower activation energy, so more molecules can react.', 'It does not change ΔH, K or the energy of reactants.'],
  src='MHT-CET 2026 · 20 Apr (E)')
Q(C, 12, 'Activation energy', 'What is the term used for the minimum kinetic energy required for the reactant molecules to undergo reaction?', 'Activation energy',
  ['Potential energy', 'Bond energy', 'Thermal energy'],
  ['Colliding molecules react only if their energy is at least a minimum value.', 'This minimum energy (above the average) is the activation energy $E_a$.'],
  src='MHT-CET 2026 · 17 Apr (M)')
Q(C, 12, 'Order of reaction', 'Which of the following statements is NOT correct regarding order of reaction?', 'It is always whole number.',
  ['It is determined experimentally.', 'It is not influenced by stoichiometric coefficient of reactants.', 'It is sum of power to the concentration terms of reactants in rate law equation.'],
  ['Order is found experimentally from the rate law and need not match the stoichiometric coefficients.', 'Order can be zero, an integer or a fraction (e.g. CH<sub>3</sub>CHO decomposition is 3/2 order), so “always a whole number” is wrong.'],
  src='MHT-CET 2025 · 05 May (E)')
Q(C, 12, 'Rate constant', 'Which among the following statements is NOT true about rate constant?', 'It is directly proportional to the product of concentrations of reacting species.',
  ['It is independent of concentration.', 'It varies with temperature.', 'For unit concentration it is equal to rate of reaction.'],
  ['In rate $= k[A]^x[B]^y$, the rate (not k) is proportional to the concentration terms.', 'k is independent of concentration, depends on temperature, and equals the rate when all concentrations are 1 M.'],
  src='MHT-CET 2024 · 15 May (M)')
Q(C, 12, 'Reaction mechanism', 'Which from following decides the rate of multistep reaction?', 'rate of slowest step.',
  ['rate of fastest step.', 'average rate of various steps.', 'instantaneous rate of fast step.'],
  ['In a multistep reaction the overall rate cannot be faster than its slowest step.', 'The slowest step is the rate-determining step.'],
  src='MHT-CET 2024 · 10 May (E)')
Q(C, 12, 'Order of reaction', 'Which type of reaction order is followed by radioactive processes?', '1', ['0', '2', '1.5'],
  ['Radioactive decay rate $= \\lambda N$ — proportional to the number of nuclei present.', 'So all radioactive processes are first order (constant half-life).'],
  src='MHT-CET 2021 · 20 Sep (E)')
Q(C, 12, 'Order of reaction', 'What is the order of reaction for decomposition of gaseous acetaldehyde?', '$\\dfrac{3}{2}$', ['1', '2', '0'],
  ['For CH<sub>3</sub>CHO(g) → CH<sub>4</sub>(g) + CO(g), experiment gives rate $= k[\\text{CH}_3\\text{CHO}]^{3/2}$.', 'So the order is 3/2 — an example of a fractional order reaction.'],
  src='MHT-CET 2020 · 15 Oct (E)')
Q(C, 12, 'Rate of reaction', 'Rate of a chemical reaction can be expressed in terms of', 'rate of consumption of reactant and formation of product.',
  ['rate of consumption of reactant only.', 'rate of formation of products only.', 'rate of consumption of catalyst.'],
  ['Rate = decrease in reactant concentration per unit time = increase in product concentration per unit time (each divided by its coefficient).', 'So either reactants or products can be used; a catalyst is not consumed.'],
  src='MHT-CET 2022 · 10 Aug (M)')

# ---------------- Std XII · Elements of Groups 16, 17 and 18 ----------------
C = 'Elements of Groups 16, 17 and 18'
Q(C, 12, 'Group 17: anomalous behaviour of fluorine', 'Which element from following exhibits anomalous behavior with remaining three members?', 'F', ['Cl', 'Br', 'I'],
  ['Fluorine differs from the other halogens because of its very small size, highest electronegativity, low F–F bond enthalpy and absence of d-orbitals.', 'e.g. it shows only −1 oxidation state and forms only one oxoacid.'],
  src='MHT-CET 2026 · 19 May (E)')
Q(C, 12, 'Group 18: uses of noble gases', 'Which of the following inert gases is used in supersonic wind tunnels?', 'Helium', ['Xenon', 'Argon', 'Neon'],
  ['Helium is very light and inert, and it does not liquefy easily.', 'It is used in supersonic wind tunnels, for filling balloons, and as a coolant for superconducting magnets.'],
  src='MHT-CET 2026 · 14 May (E)')
Q(C, 12, 'Group 17: oxoacids', 'Identify the halogen that forms only one type of oxoacid.', 'F', ['Cl', 'Br', 'I'],
  ['Fluorine is the most electronegative element and has no d-orbitals, so it cannot show positive oxidation states (except in HOF).', 'It forms only one oxoacid, HOF (hypofluorous acid); Cl, Br, I form HOX, HXO<sub>2</sub>, HXO<sub>3</sub>, HXO<sub>4</sub>.'],
  src='MHT-CET 2026 · 14 May (M)')
Q(C, 12, 'Group 18: chemical properties', 'Which of the following noble gases exhibits higher oxidation states?', 'Xe', ['Ne', 'Ar', 'Kr'],
  ['Xenon has the lowest ionisation enthalpy among these and a large size, so its electrons can be shared with F and O.', 'It shows +2, +4, +6 and +8 states (XeF<sub>2</sub>, XeF<sub>4</sub>, XeF<sub>6</sub>, XeO<sub>4</sub>).'],
  src='MHT-CET 2026 · 17 Apr (E)')
Q(C, 12, 'Group 18: uses of noble gases', 'Which of the following inert gases is used for magnetic resonance imaging?', 'He', ['Ne', 'Ar', 'Xe'],
  ['MRI scanners use superconducting magnets that must be kept at very low temperature.', 'Liquid helium (b.p. 4.2 K) is used as the coolant, so helium is the gas used in MRI.'],
  src='MHT-CET 2025 · 23 Apr (M)')
Q(C, 12, 'Group 16: general characteristics', 'Which group element from following achieves noble gas configuration after gaining two electrons?', 'Group-16', ['Group-14', 'Group-15', 'Group-13'],
  ['Group 16 elements have the valence configuration ns<sup>2</sup>np<sup>4</sup>.', 'Gaining 2 electrons gives ns<sup>2</sup>np<sup>6</sup> — the noble gas configuration (e.g. O<sup>2−</sup>, S<sup>2−</sup>).'],
  src='MHT-CET 2024 · 15 May (E)')
Q(C, 12, 'Group 16: general characteristics', 'Which element from following does NOT belong to chalcogen family?', 'At', ['Po', 'Se', 'Te'],
  ['Chalcogens (group 16): O, S, Se, Te, Po.', 'Astatine (At) is a halogen (group 17).'],
  src='MHT-CET 2023 · 13 May (E)')
Q(C, 12, 'Group 18: chemical properties', 'Which among the following noble gases reacts with fluorine to give crystalline fluorides?', 'Xe', ['Ne', 'He', 'Ar'],
  ['Only xenon (and to a small extent krypton) forms compounds, because its ionisation enthalpy is low enough.', 'Xe + F<sub>2</sub> gives crystalline XeF<sub>2</sub>, XeF<sub>4</sub> and XeF<sub>6</sub>.'],
  src='MHT-CET 2021 · 21 Sep (E)')
Q(C, 12, 'Group 17: chemical properties', 'Which of the following halogens combine with dihydrogen at lowest temperature?', 'Fluorine', ['Iodine', 'Bromine', 'Chlorine'],
  ['Reactivity of halogens with H<sub>2</sub> decreases down the group: F<sub>2</sub> > Cl<sub>2</sub> > Br<sub>2</sub> > I<sub>2</sub>.', 'F<sub>2</sub> reacts with H<sub>2</sub> explosively even in the dark at very low temperature; I<sub>2</sub> needs a catalyst and heat.'],
  src='MHT-CET 2020 · 14 Oct (M)')

# ---------------- Std XII · Transition and Inner Transition Elements ----------------
C = 'Transition and Inner Transition Elements'
Q(C, 12, 'Lanthanoid and actinoid contraction', 'Why is actinoid contraction more as compared to lanthanoide contraction?', 'Poor shielding is offered by 5f electrons compared to 4f electrons in actinoids.',
  ['The shielding effect of electrons present in 4f and 5f orbitals is equal', 'The azimuthal quantum numbers of 4f and 5f are same', '4f orbitals are more diffused as compared to 5f orbitals'],
  ['5f orbitals are more diffuse than 4f orbitals, so 5f electrons shield the outer electrons even more poorly.', 'The effective nuclear charge therefore rises more sharply across the actinoids, giving a larger contraction.'],
  src='MHT-CET 2026 · 19 May (E)')
Q(C, 12, 'Lanthanoids', 'Which of the following elements does not belong to Lanthanoids?', 'Pa', ['Nd', 'Lu', 'Pr'],
  ['Lanthanoids are the 14 elements Ce (58) to Lu (71); Nd, Pr and Lu are lanthanoids.', 'Pa (protactinium, Z = 91) is an actinoid.'],
  src='MHT-CET 2026 · 15 May (M)')
Q(C, 12, 'Lanthanoids and actinoids', 'Which of the following properties do the lanthanoides and actinoides resemble?', 'Electronic configuration',
  ['Ionisation enthalpy', 'Formation of complexes', 'Oxidation state'],
  ['Both series fill f-orbitals: lanthanoids [Xe]4f<sup>1–14</sup>5d<sup>0–1</sup>6s<sup>2</sup>, actinoids [Rn]5f<sup>1–14</sup>6d<sup>0–1</sup>7s<sup>2</sup> — similar configurations.', 'Actinoids show a wider range of oxidation states, lower ionisation enthalpies and a greater tendency to form complexes.'],
  src='MHT-CET 2026 · 13 May (M)')
Q(C, 12, 'Physical properties of 3d elements', 'Which element from following has highest melting point?', 'V', ['Cr', 'Mn', 'Fe'],
  ['Melting point depends on the strength of metallic bonding (number of unpaired d-electrons).', 'm.p. (K): V 2183, Cr 2180, Fe 1811, Mn 1519 — so V is the highest among these. (Mn is low because of its stable half-filled 3d<sup>5</sup>4s<sup>2</sup> configuration.)'],
  src='MHT-CET 2026 · 20 Apr (M)')
Q(C, 12, 'Alloys', 'Identify metals present in brass.', 'Cu and Zn', ['Ni and Cu', 'Fe and Zn', 'Cr and Sn'],
  ['Brass is an alloy of copper (about 60–70 %) and zinc.', '(Bronze is Cu + Sn; stainless steel is Fe + Cr + Ni.)'],
  src='MHT-CET 2026 · 19 Apr (M)')
Q(C, 12, 'Inner transition elements', 'Which from following elements belongs to inner transition elements?', 'Cm', ['W', 'Mo', 'Ru'],
  ['Inner transition elements are the lanthanoids and actinoids (f-block).', 'Cm (curium, Z = 96) is an actinoid; W, Mo and Ru are d-block transition metals.'],
  src='MHT-CET 2025 · 05 May (E)')
Q(C, 12, 'Lanthanoids', 'Which from following is NOT a lanthonoid element?', 'Hf', ['Pm', 'Er', 'Yb'],
  ['Pm (61), Er (68) and Yb (70) lie between Ce (58) and Lu (71) — lanthanoids.', 'Hf (Z = 72) is a 5d transition metal that comes after the lanthanoids.'],
  src='MHT-CET 2024 · 02 May (E)')
Q(C, 12, 'Magnetic properties', 'Which among the following elements does NOT exhibit ferromagnetic properties?', 'Cr', ['Fe', 'Co', 'Ni'],
  ['Fe, Co and Ni are the ferromagnetic 3d metals.', 'Cr is antiferromagnetic (paramagnetic above about 311 K), not ferromagnetic.'],
  src='MHT-CET 2023 · 14 May (E)')
Q(C, 12, 'Position in periodic table', 'Which block elements from following are known as transition elements?', 'd-block', ['f-block', 's-block', 'p-block'],
  ['Elements whose atoms or common ions have partly filled d-orbitals are called transition elements.', 'They form the d-block (groups 3–12); the f-block elements are the inner transition elements.'],
  src='MHT-CET 2021 · 22 Sep (M)')

# ---------------- Std XII · Coordination Compounds ----------------
C = 'Coordination Compounds'
Q(C, 12, 'Types of ligands', 'Which of the following is a hexadentate ligand?', 'EDTA', ['Ethylenediamine', 'Tetracyanonickelate ion', 'Tetraamminecopper(II) ion'],
  ['EDTA<sup>4−</sup> has six donor atoms (2 N and 4 O) that bind the metal at the same time — hexadentate.', 'Ethylenediamine is bidentate; the other two are complex ions, not ligands.'],
  src='MHT-CET 2026 · 13 May (M)')
Q(C, 12, 'Isomerism in complexes', 'Which complex exhibits geometrical isomerism?', '[PtCl<sub>2</sub>(NH<sub>3</sub>)<sub>2</sub>]',
  ['[Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup>', '[CuCl<sub>4</sub>]<sup>2−</sup>', '[Ni(CN)<sub>4</sub>]<sup>2−</sup>'],
  ['Square planar complexes of the type MA<sub>2</sub>B<sub>2</sub> exist as cis and trans isomers.', '[PtCl<sub>2</sub>(NH<sub>3</sub>)<sub>2</sub>] is square planar MA<sub>2</sub>B<sub>2</sub>; the others are homoleptic (MA<sub>6</sub>, MA<sub>4</sub>) and cannot show geometrical isomerism.'],
  src='MHT-CET 2026 · 13 May (E)')
Q(C, 12, 'Spectrochemical series', 'Which from following is a weak field ligand?', 'F<sup>−</sup>', ['EDTA', 'CO', 'NH<sub>3</sub>'],
  ['Spectrochemical series: I<sup>−</sup> < Br<sup>−</sup> < Cl<sup>−</sup> < F<sup>−</sup> < OH<sup>−</sup> < H<sub>2</sub>O < EDTA < NH<sub>3</sub> < en < CN<sup>−</sup> < CO.', 'F<sup>−</sup> lies at the weak-field end; NH<sub>3</sub>, EDTA and especially CO are stronger.'],
  src='MHT-CET 2025 · 26 Apr (M)')
Q(C, 12, 'Spectrochemical series', 'Which among the following ligands has highest field strength?', 'CO', ['H<sub>2</sub>O', 'OH<sup>−</sup>', 'C<sub>2</sub>O<sub>4</sub><sup>2−</sup>'],
  ['Order of field strength: OH<sup>−</sup> < C<sub>2</sub>O<sub>4</sub><sup>2−</sup> < H<sub>2</sub>O < … < CO.', 'CO is a π-acceptor ligand and causes the largest d-orbital splitting.'],
  src='MHT-CET 2025 · 23 Apr (M)')
Q(C, 12, 'Spectrochemical series', 'Identify a lowest field strength ligand from following.', 'I<sup>−</sup>', ['S<sup>2−</sup>', 'en', 'CO'],
  ['Spectrochemical series begins I<sup>−</sup> < Br<sup>−</sup> < S<sup>2−</sup> < … and ends … en < CN<sup>−</sup> < CO.', 'I<sup>−</sup> causes the smallest splitting — the weakest field ligand.'],
  src='MHT-CET 2025 · 23 Apr (E)')
Q(C, 12, 'Types of complexes', 'Which from following complexes contains anionic ligand?', 'Tetracyanonickelate (II) ion',
  ['Tetraamminecopper (II) ion', 'Pentaammineaquacobalt (III) iodide', 'Pentacarbonyliron(0)'],
  ['NH<sub>3</sub> (ammine), H<sub>2</sub>O (aqua) and CO (carbonyl) are neutral ligands.', 'CN<sup>−</sup> (cyano) is an anionic ligand, present in [Ni(CN)<sub>4</sub>]<sup>2−</sup>.'],
  src='MHT-CET 2025 · 05 May (E)')
Q(C, 12, 'Types of complexes', 'Identify neutral sphere complex from following.', 'Diamminedichloroplatinum(II)',
  ['Pentaamminecobalt(III) sulphate', 'Potassium trioxalatoaluminate(III)', 'Potassium hexacyanoferrate(III)'],
  ['In [Pt(NH<sub>3</sub>)<sub>2</sub>Cl<sub>2</sub>]: Pt(+2) + 2(0) + 2(−1) = 0, so the coordination sphere is neutral.', '[Co(NH<sub>3</sub>)<sub>5</sub>…]<sup>n+</sup> is cationic; [Al(C<sub>2</sub>O<sub>4</sub>)<sub>3</sub>]<sup>3−</sup> and [Fe(CN)<sub>6</sub>]<sup>3−</sup> are anionic.'],
  src='MHT-CET 2024 · 04 May (M)')
Q(C, 12, 'Types of ligands', 'Identify a ligand having two donor atoms but uses a pair of electrons of either donor atom to form coordinate bond.', 'Nitrito',
  ['Aqua', 'Ethylenediamine', 'Sulphato'],
  ['Such a ligand is ambidentate.', 'NO<sub>2</sub><sup>−</sup> can bind through N (nitro) or through O (nitrito) — but only one at a time. Ethylenediamine uses both N atoms together (bidentate).'],
  src='MHT-CET 2024 · 04 May (M)')
Q(C, 12, 'Types of ligands', 'Identify a ligand with single donor atom from following.', 'OH<sup>−</sup>', ['NO<sub>2</sub><sup>−</sup>', 'SCN<sup>−</sup>', '(C<sub>2</sub>O<sub>4</sub>)<sup>2−</sup>'],
  ['In OH<sup>−</sup> only the O atom can donate an electron pair.', 'NO<sub>2</sub><sup>−</sup> (N or O) and SCN<sup>−</sup> (S or N) have two possible donor atoms; oxalate has two O donors (bidentate).'],
  src='MHT-CET 2022 · 07 Aug (M)')

# ---------------- Std XII · Halogen Derivatives ----------------
C = 'Halogen Derivatives'
Q(C, 12, 'Uses of halogen compounds', 'Which of the following is the chemical name of Gammexane?', 'Benzene hexachloride', ['Hexachlorobenzene', 'Benzyl chloride', 'Chlorobenzene'],
  ['Gammexane (lindane) is the γ-isomer of 1,2,3,4,5,6-hexachlorocyclohexane, C<sub>6</sub>H<sub>6</sub>Cl<sub>6</sub>.', 'It is commonly called benzene hexachloride (BHC) and is used as an insecticide. (Hexachlorobenzene is C<sub>6</sub>Cl<sub>6</sub> — a different compound.)'],
  src='MHT-CET 2026 · 13 May (E)')
Q(C, 12, 'Reactions of haloarenes', 'The reaction of aryl halide with sodium metal in dry ether to give biphenyl is known as', 'Fittig reaction',
  ['Swartz reaction', 'Wurtz reaction', 'Wurtz-Fittig reaction'],
  ['$2\\,\\text{C}_6\\text{H}_5\\text{X} + 2\\text{Na} \\xrightarrow{\\text{dry ether}} \\text{C}_6\\text{H}_5\\text{–C}_6\\text{H}_5 + 2\\text{NaX}$', 'Coupling of two aryl halides with Na is the Fittig reaction (two alkyl halides: Wurtz; alkyl + aryl halide: Wurtz–Fittig).'],
  src='MHT-CET 2026 · 18 Apr (M)')
Q(C, 12, 'Grignard reagent', 'Which of the following is used as solvent for Grignard reagent?', 'Ether', ['Alcohol', 'Phenol', 'Ketone'],
  ['RMgX is prepared and used in dry ether, whose O atoms coordinate to Mg and stabilise the reagent.', 'Alcohols and phenols (acidic H) destroy RMgX, and ketones react with it.'],
  src='MHT-CET 2026 · 15 Apr (E)')
Q(C, 12, 'Reactions of haloarenes', 'The reaction of aryl halide with alkyl halide and sodium metal in dry ether to form substituted aromatic compounds is known as:', 'Wurtz Fittig reaction',
  ['Wurtz reaction', 'Fittig reaction', "Friedel Craft's reaction"],
  ['$\\text{C}_6\\text{H}_5\\text{X} + \\text{RX} + 2\\text{Na} \\xrightarrow{\\text{dry ether}} \\text{C}_6\\text{H}_5\\text{R} + 2\\text{NaX}$', 'Aryl halide + alkyl halide + Na → alkylbenzene: the Wurtz–Fittig reaction.'],
  src='MHT-CET 2023 · 11 May (E)')
Q(C, 12, 'Grignard reagent', 'Which among the following metals is involved in preparation of Grignard reagent?', 'Magnesium', ['Sodium', 'Silver', 'Zinc'],
  ['$\\text{R–X} + \\text{Mg} \\xrightarrow{\\text{dry ether}} \\text{R–MgX}$ (alkylmagnesium halide).', 'So the metal used is magnesium.'],
  src='MHT-CET 2022 · 10 Aug (E)')
Q(C, 12, 'Halogen exchange (Swarts reaction)', 'When tert-butyl bromide is heated with silver fluoride, the major product obtained is', '2-Fluoro-2-methylpropane',
  ['1-Fluorobutane', '2-Fluoro-2-methylpropene', '2-Fluorobutane'],
  ['Heating an alkyl bromide/chloride with a metal fluoride (AgF, Hg<sub>2</sub>F<sub>2</sub>) replaces Br by F — the Swarts reaction; the carbon skeleton is unchanged.', '(CH<sub>3</sub>)<sub>3</sub>C–Br + AgF → (CH<sub>3</sub>)<sub>3</sub>C–F + AgBr, i.e. 2-fluoro-2-methylpropane.'],
  src='MHT-CET 2021 · 22 Sep (M)')
Q(C, 12, 'Preparation of haloarenes', 'What is the name of reaction involving replacement of diazonium group by chloride using cuprous (I) salt ?', "Sandmeyer's reaction",
  ['Wolff-Kishner reduction', 'Balz Schiemann reaction', "Friedel Craft's reaction"],
  ['$\\text{C}_6\\text{H}_5\\text{N}_2^+\\text{Cl}^- \\xrightarrow{\\text{CuCl/HCl}} \\text{C}_6\\text{H}_5\\text{Cl} + \\text{N}_2$', 'Replacement of –N<sub>2</sub><sup>+</sup> by Cl/Br using Cu(I) salts is the Sandmeyer reaction (Balz–Schiemann gives fluorobenzene).'],
  src='MHT-CET 2020 · 19 Oct (E)')

# ---------------- Std XII · Alcohols, Phenols and Ethers ----------------
C = 'Alcohols, Phenols and Ethers'
Q(C, 12, 'Nomenclature of phenols', 'What is IUPAC name of catechol?', 'Benzene-1,2-diol', ['Benzene-1,3-diol', '4-Methylphenol', '4-Hydroxybenzaldehyde'],
  ['Catechol is the dihydric phenol with two –OH groups on adjacent (ortho) carbons.', 'IUPAC name: benzene-1,2-diol. (Benzene-1,3-diol is resorcinol; 4-methylphenol is p-cresol.)'],
  src='MHT-CET 2026 · 19 May (M)')
Q(C, 12, 'Reactions of phenol', 'Which of the following compounds is obtained when phenol is heated with Zn dust?', 'Benzene', ['Cyclohexanol', 'Zinc phenoxide', 'Benzoic acid'],
  ['Zinc dust removes the oxygen of phenol: $\\text{C}_6\\text{H}_5\\text{OH} + \\text{Zn} \\xrightarrow{\\Delta} \\text{C}_6\\text{H}_6 + \\text{ZnO}$.', 'So benzene is formed.'],
  src='MHT-CET 2026 · 15 May (M)')
Q(C, 12, 'Carbinol system of naming', 'What is a name of tert. Butyl alcohol according to carbinol systeme?', 'Trimethyl carbinol', ['Dimethyl ethyl carbinol', 'Methyl carbinol', 'Ethyl carbinol'],
  ['In the carbinol system, CH<sub>3</sub>OH is “carbinol” and other alcohols are named by the groups attached to the carbinol carbon.', 'tert-Butyl alcohol (CH<sub>3</sub>)<sub>3</sub>C–OH has three methyl groups on that carbon → trimethyl carbinol.'],
  src='MHT-CET 2026 · 13 May (E)')
Q(C, 12, 'Nomenclature of phenols', 'The common name of Benzene-1,2-diol is', 'Catechol', ['Resorcinol', 'Quinol', 'Pyrogallol'],
  ['1,2-diol (ortho) = catechol; 1,3-diol (meta) = resorcinol; 1,4-diol (para) = quinol (hydroquinone).', 'Pyrogallol is benzene-1,2,3-triol.'],
  src='MHT-CET 2025 · 26 Apr (E)')
Q(C, 12, 'Carbinol system of naming', 'According to carbinol system, name of isopropyl alcohol is', 'Dimethyl carbinol', ['Methyl carbinol', 'Ethyl carbinol', 'Isopropyl carbinol'],
  ['Isopropyl alcohol is (CH<sub>3</sub>)<sub>2</sub>CH–OH.', 'The carbinol carbon (CH–OH) carries two methyl groups → dimethyl carbinol. (Ethanol is methyl carbinol.)'],
  src='MHT-CET 2023 · 14 May (M)')
Q(C, 12, 'Reactions of phenol', 'Identify the solvent used in bromination of phenol to obtain 2,4,6-tribromophenol.', 'Water', ['Chloroform', 'Carbon tetrachloride', 'Carbon disulphide'],
  ['In water (polar solvent) phenol ionises to phenoxide, which is very strongly activated, so all three o/p positions are brominated → white ppt of 2,4,6-tribromophenol.', 'In non-polar solvents (CS<sub>2</sub>, CHCl<sub>3</sub>, CCl<sub>4</sub>) at low temperature, mono-bromophenols form.'],
  src='MHT-CET 2023 · 10 May (E)')

# ---------------- Std XII · Aldehydes, Ketones and Carboxylic Acids ----------------
C = 'Aldehydes, Ketones and Carboxylic Acids'
Q(C, 12, 'Reduction of carbonyl compounds', 'Which reaction is used to synthesize straight-chain alkylbenzenes?', 'Wolf kishner reduction',
  ['Etard', 'Rosenmund reduction', "Stephen's reaction"],
  ['Friedel–Crafts alkylation gives rearranged (branched) products, so straight-chain alkylbenzenes are made by acylation followed by reduction of C=O to CH<sub>2</sub>.', 'Wolff–Kishner (NH<sub>2</sub>NH<sub>2</sub>, KOH, ethylene glycol) reduces the aryl ketone to the alkylbenzene; Etard, Rosenmund and Stephen reactions give aldehydes.'],
  src='MHT-CET 2026 · 19 May (M)')
Q(C, 12, 'Classification of carbonyl compounds', 'What type of compound the benzophenone is?', 'aromatic ketone', ['aliphatic aldehyde', 'aliphatic ketone', 'aromatic aldehyde'],
  ['Benzophenone is C<sub>6</sub>H<sub>5</sub>–CO–C<sub>6</sub>H<sub>5</sub> (diphenyl ketone).', 'The C=O carbon is bonded to two aryl groups, so it is an aromatic ketone.'],
  src='MHT-CET 2026 · 15 May (M)')
Q(C, 12, 'Tests for carbonyl compounds', 'Which of the following tests is used to identify ketones ?', 'Sodium nitroprusside test', ["Tollen's test", 'Schiff test', 'Felhing test'],
  ['Tollens’, Schiff’s and Fehling’s tests are given by aldehydes, not ketones.', 'Ketones (with α-H) give a red/violet colour with sodium nitroprusside in alkaline solution.'],
  src='MHT-CET 2026 · 12 May (E)')
Q(C, 12, 'Cannizzaro reaction', 'What type of following phenomena does the Cannizzaro reaction exhibit?', 'Disproportionation', ['Nucleophilic addition', 'Elimination', 'Decomposition'],
  ['Aldehydes without α-H (e.g. HCHO, C<sub>6</sub>H<sub>5</sub>CHO) with conc. NaOH: one molecule is oxidised to the acid salt and another reduced to the alcohol.', 'Simultaneous oxidation and reduction of the same species = disproportionation.'],
  src='MHT-CET 2023 · 12 May (M)')
Q(C, 12, 'Aldol reaction', 'What type of reaction is the formation of aldol from aldehyde?', 'Condensation reaction', ['Addition reaction', 'Substitution reaction', 'Elimination reaction'],
  ['Two molecules of an aldehyde with α-H join in presence of dilute alkali to give a β-hydroxy aldehyde (aldol).', 'Joining of two molecules into a larger one is called aldol condensation.'],
  src='MHT-CET 2023 · 09 May (M)')
Q(C, 12, 'Nucleophilic addition', 'When aldehyde is treated with excess of monohydric alcohol in presence of dry HCl, it forms', 'Acetal', ['Hemiacetal', 'Oxime', 'Imine'],
  ['One mole of alcohol adds to C=O to give a hemiacetal; with excess alcohol and dry HCl a second –OR replaces –OH.', 'RCH(OR′)<sub>2</sub> — an acetal. (Oximes come from NH<sub>2</sub>OH, imines from amines.)'],
  src='MHT-CET 2022 · 10 Aug (M)')
Q(C, 12, 'Preparation of carboxylic acids', "Which of the following compounds reacts with Grignard's reagent and hydrolyzes further to form carboxylic acid?", 'carbon dioxide',
  ['ethanal', 'methanal', 'methyl cyanide'],
  ['$\\text{RMgX} + \\text{CO}_2 \\to \\text{RCOOMgX} \\xrightarrow{\\text{H}_3\\text{O}^+} \\text{RCOOH}$', 'Methanal gives a 1° alcohol, ethanal a 2° alcohol and methyl cyanide a ketone.'],
  src='MHT-CET 2026 · 19 May (E)')
Q(C, 12, 'Carboxylic acids: nomenclature', 'Which among the following is dicarboxylic acid?', 'Glutaric acid', ['Valeric acid', 'Caproic acid', 'Butyric acid'],
  ['Glutaric acid is HOOC–(CH<sub>2</sub>)<sub>3</sub>–COOH (pentanedioic acid) — two –COOH groups.', 'Valeric (pentanoic), caproic (hexanoic) and butyric (butanoic) acids are monocarboxylic.'],
  src='MHT-CET 2025 · 05 May (E)')
Q(C, 12, 'Carboxylic acids: nomenclature', 'Which of the following is a tricarboxylic acid?', 'Citric acid', ['Propionic acid', 'Oxalic acid', 'Malonic acid'],
  ['Citric acid (2-hydroxypropane-1,2,3-tricarboxylic acid) has three –COOH groups.', 'Propionic acid is mono-, oxalic and malonic acids are dicarboxylic.'],
  src='MHT-CET 2024 · 02 May (E)')
Q(C, 12, 'Carboxylic acids: occurrence', 'What is the source of L-Lactic acid from the following?', 'Curd', ['Tamarind', 'Vinegar', 'Lemon'],
  ['Lactic acid is formed by bacterial fermentation of lactose in milk — it gives curd its sour taste.', 'Tamarind contains tartaric acid, vinegar acetic acid and lemon citric acid.'],
  src='MHT-CET 2022 · 08 Aug (E)')

# ---------------- Std XII · Amines ----------------
C = 'Amines'
Q(C, 12, 'Physical properties of amines', 'Water solubility of alcohol, amines and alkanes of comparable molar mass are in order?', 'Alcohol > amines > alkanes',
  ['Alcohol > alkane > amine', 'Amine > Alcohol > alkane', 'Alkane > Alcohol > amine'],
  ['Solubility in water depends on hydrogen bonding with water.', 'O is more electronegative than N, so alcohols form stronger H-bonds than amines; alkanes cannot H-bond at all. Order: alcohol > amine > alkane.'],
  src='MHT-CET 2026 · 19 May (E)')
Q(C, 12, 'Hinsberg test', 'Identify the reagent used to distinguish primary and secondary amines by Hinsberg test.', 'C<sub>6</sub>H<sub>5</sub>SO<sub>2</sub>Cl',
  ['NaNO<sub>2</sub> and HCl', 'FeCl<sub>3</sub> (alc)', 'CHCl<sub>3</sub> and KOH (alc)'],
  ['Hinsberg’s reagent is benzenesulphonyl chloride, C<sub>6</sub>H<sub>5</sub>SO<sub>2</sub>Cl.', '1° amines give a sulphonamide soluble in alkali, 2° amines give one insoluble in alkali, and 3° amines do not react.'],
  src='MHT-CET 2026 · 20 Apr (E)')
Q(C, 12, 'Classification of amines', 'What type of amine is Iso propyl amine?', 'primary amine', ['secondary amine', 'tertiary amine', 'quaternary ammonium salt'],
  ['Isopropylamine is (CH<sub>3</sub>)<sub>2</sub>CH–NH<sub>2</sub>.', 'The N carries only one alkyl group (–NH<sub>2</sub>), so it is a primary amine — even though the carbon attached to N is secondary.'],
  src='MHT-CET 2026 · 13 Apr (E)')
Q(C, 12, 'Classification of amines', 'Identify secondary amine from following.', 'N-Methylethanamine', ['Phenylmethanamine', 'N,N-Dimethylethanamine', 'Prop-2-en-1-amine'],
  ['A secondary amine has two carbon groups on N (R<sub>2</sub>NH).', 'N-Methylethanamine is CH<sub>3</sub>CH<sub>2</sub>–NH–CH<sub>3</sub> (2°). Phenylmethanamine and prop-2-en-1-amine are 1°; N,N-dimethylethanamine is 3°.'],
  src='MHT-CET 2025 · 23 Apr (E)')
Q(C, 12, 'Classification of amines', 'Which among the following compounds is NOT a tertiary amine?', 'Butan-1-amine',
  ['N,N-Dimethyl aniline', 'N-Methyl-N-Phenyl aniline', 'N, N-Dimethyl-1-butanamine'],
  ['In a tertiary amine N has three carbon groups and no H.', 'Butan-1-amine, CH<sub>3</sub>(CH<sub>2</sub>)<sub>3</sub>NH<sub>2</sub>, is a primary amine; the other three have N bonded to three carbon groups.'],
  src='MHT-CET 2024 · 09 May (M)')
Q(C, 12, 'Carbylamine reaction', 'Which of the following amines on heating with chloroform generate foul smelling product?', 'Ethanamine',
  ['Ethylmethylamine', 'Ethyldimethylamine', 'Diethylmethylamine'],
  ['Carbylamine test: $\\text{RNH}_2 + \\text{CHCl}_3 + 3\\text{KOH} \\to \\text{RNC} + 3\\text{KCl} + 3\\text{H}_2\\text{O}$; the isocyanide has a foul smell.', 'Only primary amines respond — ethanamine is the only 1° amine here.'],
  src='MHT-CET 2023 · 14 May (E)')
Q(C, 12, 'Hinsberg test', 'Which among the following reagents is used to distinguish primary, secondary and tertiary amines according to solubility in alkaline medium?', 'Benzene sulphonyl chloride',
  ['Ethylene glycol', 'Iodoform', 'Acetyl chloride'],
  ['Hinsberg test uses benzenesulphonyl chloride.', '1°: sulphonamide dissolves in KOH (acidic N–H); 2°: sulphonamide insoluble in KOH; 3°: no reaction.'],
  src='MHT-CET 2022 · 06 Aug (E)')

# ---------------- Std XII · Biomolecules ----------------
C = 'Biomolecules'
Q(C, 12, 'Carbohydrates: classification', 'Which of the following is Polysachharide?', 'Cellulose', ['Sucrose', 'Galactose', 'Maltose'],
  ['Cellulose is a long chain of β-D-glucose units — a polysaccharide.', 'Sucrose and maltose are disaccharides; galactose is a monosaccharide.'],
  src='MHT-CET 2026 · 20 May (M)')
Q(C, 12, 'Lipids', 'Which of the following is an Omega-3 fatty acid?', 'octadecatrienoic acid', ['Octadecanoic acid', 'Hexadecanoic acid', 'Octanoic acid'],
  ['Omega-3 fatty acids are unsaturated, with a C=C at the third carbon from the methyl (ω) end.', 'α-Linolenic acid (octadeca-9,12,15-trienoic acid) is the omega-3 acid; the other three are saturated acids (stearic, palmitic, caprylic).'],
  src='MHT-CET 2026 · 19 May (E)')
Q(C, 12, 'Proteins: functions', 'Which of the following forms of proteins is used for transport of cholesterol in our body?', 'Lipoprotein', ['Glycoprotein', 'Chromoprotein', 'Enzymes'],
  ['Cholesterol and other lipids are insoluble in blood, so they travel bound to proteins as lipoproteins (LDL, HDL).'],
  src='MHT-CET 2026 · 15 May (E)')
Q(C, 12, 'Proteins: functions', 'Identify a protein present in nails', 'Keratin', ['Legumelin', 'Myosin', 'Insulin'],
  ['Keratin is a fibrous structural protein found in nails, hair, horns and skin.', 'Myosin is a muscle protein, legumelin is found in pulses, insulin is a hormone.'],
  src='MHT-CET 2026 · 18 Apr (E)')
Q(C, 12, 'Amino acids', 'Which from following amino acids does NOT contain chiral carbon?', 'Glycine', ['Valine', 'Alanine', 'Isoleucine'],
  ['Glycine is H<sub>2</sub>N–CH<sub>2</sub>–COOH: its α-carbon carries two H atoms, so it is not chiral.', 'All other α-amino acids (R ≠ H) have a chiral α-carbon.'],
  src='MHT-CET 2026 · 17 Apr (M)')
Q(C, 12, 'Amino acids', 'Which from following is an essential amino acid?', 'Histidine', ['Tyrosine', 'Serine', 'Glycine'],
  ['Essential amino acids cannot be made in the body and must come from food: valine, leucine, isoleucine, phenylalanine, threonine, methionine, lysine, tryptophan, arginine, histidine.', 'Tyrosine, serine and glycine are non-essential.'],
  src='MHT-CET 2025 · 20 Apr (M)')
Q(C, 12, 'Proteins: structure', 'Which from following is NOT a globular protein?', 'Myosin', ['Insulin', 'Egg albumin', 'Legumelin'],
  ['Globular proteins have folded, roughly spherical chains and are water-soluble (insulin, albumin, legumelin).', 'Myosin is a fibrous (thread-like) muscle protein.'],
  src='MHT-CET 2024 · 09 May (E)')
Q(C, 12, 'Reducing and non-reducing sugars', 'Identify non reducing sugar from following.', 'Sucrose', ['Maltose', 'Lactose', 'Glucose'],
  ['In sucrose the glycosidic bond joins C-1 of glucose and C-2 of fructose — both reducing (anomeric) groups are used up.', 'So sucrose cannot reduce Tollens’/Fehling’s reagent; maltose, lactose and glucose have a free hemiacetal group.'],
  src='MHT-CET 2023 · 14 May (M)')
Q(C, 12, 'Enzymes', 'Which of the following enzymes is found in saliva?', 'Amylase', ['Lipase', 'Glucose isomerase', 'Proteases'],
  ['Salivary amylase (ptyalin) begins the digestion of starch in the mouth.'],
  src='MHT-CET 2023 · 11 May (E)')
Q(C, 12, 'Enzymes', 'Which among the following enzymes converts glucose to fructose?', 'Glucose isomerase', ['Proteases', 'Lipase', 'Amylase'],
  ['Glucose and fructose are isomers (C<sub>6</sub>H<sub>12</sub>O<sub>6</sub>); the enzyme glucose isomerase interconverts them.', 'It is used industrially to make high-fructose syrup.'],
  src='MHT-CET 2022 · 08 Aug (E)')
Q(C, 12, 'Amino acids', 'Which from following amino acids contains sulfur?', 'Cysteine', ['Tryptophan', 'Histidine', 'Serine'],
  ['Cysteine has the side chain –CH<sub>2</sub>–SH (thiol group). (Methionine also contains S.)', 'Tryptophan and histidine contain N in rings; serine has –CH<sub>2</sub>OH.'],
  src='MHT-CET 2022 · 07 Aug (M)')

# ---------------- Std XII · Introduction to Polymer Chemistry ----------------
C = 'Introduction to Polymer Chemistry'
Q(C, 12, 'Classification of polymers', 'Which of the following polymers belongs elastomers?', 'Neoprene', ['Polystyrene', 'Polythene', 'Polyvinyls'],
  ['Elastomers are rubber-like polymers with weak intermolecular forces and a few cross-links, so they stretch and regain shape.', 'Neoprene (polychloroprene) is a synthetic rubber; the others are thermoplastics.'],
  src='MHT-CET 2026 · 19 May (E)')
Q(C, 12, 'Classification of polymers', 'What type of polymer is the polystyrene?', 'a thermoplastic polymer', ['a thermosetting polymer', 'an elastomer', 'a cross-linked polymer'],
  ['Polystyrene is a linear addition polymer with intermediate intermolecular forces.', 'It softens on heating and can be remoulded — a thermoplastic.'],
  src='MHT-CET 2026 · 15 May (M)')
Q(C, 12, 'Biodegradable polymers', 'Which of the following is a biodegradable polymer?', 'Viscose rayon', ['Nylon 6', 'Nylon 6,6', 'Both Nylon 6 and Nylon 6,6'],
  ['Viscose rayon is regenerated cellulose (a semi-synthetic polymer) and is broken down by micro-organisms.', 'Nylon 6 and nylon 6,6 are synthetic polyamides that are not biodegradable.'],
  src='MHT-CET 2026 · 13 May (E)')
Q(C, 12, 'Classification of polymers', 'Which from following is a thermosetting polymer?', 'Bakelite', ['Dacron', 'Buna-S', 'Polyvinyls'],
  ['Thermosetting polymers become permanently hard on heating because of extensive cross-linking.', 'Bakelite (phenol–formaldehyde resin) is thermosetting; Dacron and polyvinyls are thermoplastics; Buna-S is an elastomer.'],
  src='MHT-CET 2025 · 27 Apr (E)')
Q(C, 12, 'Condensation polymers', 'Identify polyamide polymer from following.', 'Nylon 6,6', ['SBR', 'Melamine formaldehyde polymer', 'Bakelite'],
  ['Nylon 6,6 is formed from hexamethylenediamine and adipic acid; its units are joined by amide (–CO–NH–) links.', 'SBR is a rubber; Bakelite and melamine–formaldehyde are formaldehyde resins.'],
  src='MHT-CET 2025 · 25 Apr (M)')
Q(C, 12, 'Uses of polymers', 'Identify the polymer used to obtain LCD screen from following.', 'Polycarbonate', ['Polyacrylamide', 'Buna-N', 'Perspex'],
  ['Polycarbonate is tough, transparent and heat-resistant.', 'It is used in LCD screens, CDs/DVDs, safety glasses and bullet-proof panels.'],
  src='MHT-CET 2024 · 09 May (E)')

# ---------------- Std XII · Green Chemistry and Nanochemistry ----------------
C = 'Green Chemistry and Nanochemistry'
Q(C, 12, 'Classification of nanomaterials', 'Identify the dimensional nature of nanoparticles by the following.', 'zero dimensional', ['one dimensional', 'two dimensional', 'four dimensional'],
  ['Nanomaterials are classified by how many dimensions lie outside the nanoscale (> 100 nm).', 'In nanoparticles all three dimensions are within 1–100 nm, so they are zero-dimensional (0-D).'],
  src='MHT-CET 2026 · 13 Apr (M)')
Q(C, 12, 'Classification of nanomaterials', 'Identify a nanomaterial having all three dimensions less than 100 nm?', 'Quantum dots', ['Fibers', 'Thin films', 'Nanotubes'],
  ['All three dimensions in the nanoscale → zero-dimensional nanostructure, e.g. quantum dots, nanoparticles.', 'Nanotubes/fibres are 1-D (two dimensions nanoscale); thin films are 2-D (only thickness nanoscale).'],
  src='MHT-CET 2026 · 17 Apr (M)')
Q(C, 12, 'Classification of nanomaterials', 'Which of the following types of nanostructures, the thin film is?', 'two dimensional nano structure',
  ['zero dimensional nano structure', 'one dimensional nano structure', 'three dimensional nano structure'],
  ['In a thin film only the thickness is in the nanoscale; length and breadth are large.', 'Two dimensions outside the nanoscale → a two-dimensional (2-D) nanostructure.'],
  src='MHT-CET 2026 · 12 May (M)')

# ================= Std XI chapters =================
C = 'Adsorption and Colloids'
Q(C, 11, 'Colloids: lyophilic and lyophobic', 'Identify the correct statement regarding lyophilic colloid from the following.', 'It is solvent loving colloid.',
  ['It is irreversible.', 'It is solvent hating colloid.', 'It is formed only by special methods.'],
  ['Lyophilic (“solvent-loving”) sols form simply by mixing the substance with the dispersion medium (e.g. starch, gum in water).', 'They are reversible and stable; lyophobic sols are solvent-hating, irreversible and need special methods.'],
  src='MHT-CET 2026 · 13 Apr (M)')
Q(C, 11, 'Adsorption', 'Which of following statements is correct for physisorption?', 'It is reversible.',
  ['It involves formation of covalent or ionic bonds.', 'It is favoured at high temperature.', 'It is very specific.'],
  ['Physisorption is due to weak van der Waals forces, so it is reversible and non-specific.', 'Being exothermic with low ΔH, it is favoured at low temperature. Bond formation and specificity are features of chemisorption.'],
  src='MHT-CET 2021 · 21 Sep (M)')
Q(C, 11, 'Colloids: lyophilic and lyophobic', 'Which from following statements is NOT true about lyophilic colloids?', 'Coagulation occurs even by adding very small amount of electrolytes.',
  ['The particles of dispersed phase have greater affinity for the dispersion medium.', 'These are reversible.', 'These are self stabilized.'],
  ['Lyophilic sols are stabilised by strong solvation of the particles, so small amounts of electrolyte do not coagulate them.', 'Easy coagulation by small amounts of electrolyte is a property of lyophobic sols.'],
  src='MHT-CET 2024 · 04 May (M)')

C = 'Some Basic Concepts of Chemistry'
Q(C, 11, 'SI units', 'What is the SI unit of luminous intensity?', 'Candela', ['Ampere', 'Coulomb', 'Ohm'],
  ['Luminous intensity is one of the seven SI base quantities; its unit is the candela (cd).', 'Ampere is the unit of current; coulomb (charge) and ohm (resistance) are derived units.'],
  src='MHT-CET 2026 · 20 Apr (M)')
Q(C, 11, 'Laws of chemical combination', '"A given compound always contains the same proportion of elements" is a statement of -', 'Law of definite proportions',
  ['Law of combining volumes of gases', 'Law of conservation of mass', 'Law of multiple proportions'],
  ['Proust’s law of definite (constant) proportions: a compound always contains the same elements combined in the same fixed proportion by mass, whatever its source.'],
  src='MHT-CET 2024 · 03 May (E)')
Q(C, 11, 'Concentration terms', 'Which of the following concentration terms depends on temperature?', 'Molarity', ['Molality', 'Mole fraction', 'Percent by mass'],
  ['Molarity = moles of solute per litre of solution; volume changes with temperature, so molarity changes.', 'Molality, mole fraction and mass percent are based only on masses/moles, so they are independent of temperature.'],
  src='MHT-CET 2023 · 09 May (M)')
Q(C, 11, 'Laws of chemical combination', '"Mass can neither be created nor destroyed" is the statement of', 'Law of conservation of mass',
  ['Gay Lussac Law of gaseous volume', 'Law of definite proportion', 'Law of multiple proportions'],
  ['Lavoisier’s law of conservation of mass: in a chemical reaction the total mass of reactants equals the total mass of products — mass is neither created nor destroyed.'],
  src='MHT-CET 2021 · 20 Sep (E)')

C = 'Structure of Atom'
Q(C, 11, 'Electromagnetic radiation', 'Which from following colours has highest energy if wave lengths of violet, blue, yellow and red light are 410 nm, 470 nm, 580 nm and 750 nm respectively ?', 'Violet',
  ['Blue', 'Yellow', 'Red'],
  ['Energy of a photon $E = \\dfrac{hc}{\\lambda}$ — inversely proportional to wavelength.', 'Violet has the shortest wavelength (410 nm), so its photons have the highest energy.'],
  src='MHT-CET 2026 · 18 Apr (E)')
Q(C, 11, 'Heisenberg uncertainty principle', 'Which of the following rules states that it is impossible to determine simultaneously the exact position and exact momentum of an electron?', 'Heisenberg uncertainty principle',
  ["Aufbau's principle", "de Broglie's hypothesis", "Pauli's exclusion principle"],
  ['Heisenberg: $\\Delta x\\cdot\\Delta p \\ge \\dfrac{h}{4\\pi}$ — position and momentum cannot both be known exactly at the same time.'],
  src='MHT-CET 2024 · 09 May (M)')
Q(C, 11, 'Quantum numbers', 'What does magnetic quantum number describe?', 'Orientation of an orbital in the given subshell',
  ['Spin of an electron', 'Shape of an orbital', 'Size of an orbital'],
  ['n gives size/energy, l gives shape, $m_l$ gives the orientation of the orbital in space, and $m_s$ gives the spin.'],
  src='MHT-CET 2022 · 07 Aug (M)')
Q(C, 11, 'Quantum numbers', 'Two electrons occupying the same orbital are distinguished by', 'Spin quantum number',
  ['Principal quantum number', 'Azimuthal quantum number', 'Magnetic quantum number'],
  ['Electrons in the same orbital have the same n, l and $m_l$.', 'By Pauli’s exclusion principle they must differ in spin: $m_s = +\\tfrac12$ and $-\\tfrac12$.'],
  src='MHT-CET 2021 · 23 Sep (M)')

C = 'Chemical Bonding'
Q(C, 11, 'VSEPR theory', 'What is the shape of a molecule if it has two lone pairs and three bonding pairs of electrons?', 'T-shape', ['trigonal planar', 'tetrahedral', 'bent'],
  ['5 electron pairs → trigonal bipyramidal arrangement.', 'The 2 lone pairs occupy equatorial positions, leaving the 3 bond pairs in a T-shape (e.g. ClF<sub>3</sub>).'],
  src='MHT-CET 2026 · 19 May (E)')
Q(C, 11, 'Hydrogen bonding', 'Which of the following terms is used for presence of H bonding in a molecule itself?', 'intramolecular H bonding',
  ['London dispersion forces.', 'Ion-dipole interactions', 'intermolecular H bonding'],
  ['A hydrogen bond formed within the same molecule (e.g. o-nitrophenol, salicylaldehyde) is intramolecular.', 'H-bonds between different molecules (e.g. water, HF) are intermolecular.'],
  src='MHT-CET 2026 · 15 May (E)')
Q(C, 11, 'VSEPR theory', 'Identify correct order for repulsion between electron pair present in valence shell of central atom of molecule?', 'Lp-Lp, Lp-Bp, Bp-Bp',
  ['Bp-Bp, Lp-Bp, Lp-Lp', 'Lp-Bp, Bp-Bp, Lp-Lp', 'Lp-Lp, Bp-Bp, Lp-Bp'],
  ['A lone pair is held by only one nucleus, so it spreads out more and repels more strongly.', 'Repulsion decreases: lone pair–lone pair > lone pair–bond pair > bond pair–bond pair.'],
  src='MHT-CET 2026 · 19 Apr (M)')
Q(C, 11, 'Hydrogen bonding', 'Which of the following molecules has intramolecular hydrogen bonding?', 'Ethylene glycol', ['Ammonia', 'Hydrogen fluoride', 'Water'],
  ['In ethylene glycol (HO–CH<sub>2</sub>–CH<sub>2</sub>–OH) the two –OH groups of the same molecule are close enough to form an H-bond with each other.', 'NH<sub>3</sub>, HF and H<sub>2</sub>O have only one H-bonding site each, so they H-bond between molecules (intermolecular).'],
  src='MHT-CET 2022 · 10 Aug (M)')

C = 'Redox Reactions'
Q(C, 11, 'Oxidising and reducing agents', 'Which of the following properties is exhibited by reducing agent?', 'Undergoes oxidation',
  ['Brings about oxidation of other species', 'Is electron acceptor', 'Undergoes reduction'],
  ['A reducing agent gives electrons to another species (reducing it).', 'By losing electrons it is itself oxidised.'],
  src='MHT-CET 2026 · 12 May (E)')
Q(C, 11, 'Oxidation and reduction', 'Which of the following phenomena represents oxidation?', 'Addition of electronegative element',
  ['Removal of oxygen', 'Addition of electropositive element', 'Gain of electron'],
  ['Classical definition: oxidation is addition of oxygen/electronegative element or removal of hydrogen/electropositive element.', 'Removal of oxygen, addition of an electropositive element and gain of electrons are reduction.'],
  src='MHT-CET 2026 · 16 Apr (E)')
Q(C, 11, 'Oxidation and reduction', 'Which from following elements exhibits usual tendency to undergo reduction?', 'O', ['Mg', 'Ni', 'Cu'],
  ['Reduction = gain of electrons; non-metals with high electronegativity readily accept electrons.', 'Oxygen gains electrons (O → O<sup>2−</sup>); Mg, Ni and Cu are metals that tend to lose electrons (be oxidised).'],
  src='MHT-CET 2023 · 13 May (E)')

C = 'Elements of Group 1 and 2'
Q(C, 11, 'Reaction with oxygen', 'Identify the element forming peroxide on reaction with oxygen.', 'Na', ['C', 'Ar', 'He'],
  ['Sodium burns in excess oxygen to give sodium peroxide: $2\\text{Na} + \\text{O}_2 \\to \\text{Na}_2\\text{O}_2$.', 'Ar and He are inert; carbon gives CO/CO<sub>2</sub>.'],
  src='MHT-CET 2025 · 23 Apr (M)')
Q(C, 11, 'Reaction with water', 'Which of the following does not react with cold or hot water?', 'Be', ['Ba', 'Ca', 'Sr'],
  ['Beryllium is protected by a thin, tough oxide film and has high ionisation enthalpy, so it does not react with water even when heated.', 'Ca, Sr and Ba react with cold water, giving hydroxides and H<sub>2</sub>.'],
  src='MHT-CET 2024 · 03 May (E)')
Q(C, 11, 'Physical properties of alkali metals', 'Which element from following rapidly loses its luster in air and tarnishes?', 'Potassium', ['Barium', 'Beryllium', 'Magnesium'],
  ['Alkali metals are so reactive that a freshly cut surface quickly reacts with O<sub>2</sub> and moisture of air and tarnishes.', 'Potassium (an alkali metal) does this rapidly; Be and Mg are protected by oxide films.'],
  src='MHT-CET 2023 · 14 May (E)')
Q(C, 11, 'Alkali metals', 'Which of the following is an alkali metal?', 'Rubidium', ['Barium', 'Strontium', 'Gallium'],
  ['Group 1 (alkali metals): Li, Na, K, Rb, Cs, Fr.', 'Ba and Sr are alkaline earth metals (group 2); Ga is in group 13.'],
  src='MHT-CET 2021 · 23 Sep (E)')

C = 'States of Matter'
Q(C, 11, 'Liquefaction of gases', 'Which among the following gases is difficult to liquefy?', 'Nitrogen gas', ['Chlorine gas', 'Ammonia gas', 'Sulphur dioxide gas'],
  ['A gas is easy to liquefy if its critical temperature is high (strong intermolecular forces).', 'N<sub>2</sub> has very weak forces and a very low critical temperature (126 K), so it is difficult to liquefy; Cl<sub>2</sub>, NH<sub>3</sub> and SO<sub>2</sub> liquefy easily.'],
  src='MHT-CET 2026 · 12 May (E)')
Q(C, 11, 'Real gases', 'Which of the following gases exhibits positive deviation from ideal behavior at all pressures?', 'H<sub>2</sub>', ['O<sub>2</sub>', 'CH<sub>4</sub>', 'CO<sub>2</sub>'],
  ['For H<sub>2</sub> (and He) attractive forces are negligible, so the excluded-volume effect dominates and $Z = PV/nRT > 1$ at all pressures.', 'Gases like O<sub>2</sub>, CH<sub>4</sub> and CO<sub>2</sub> show Z < 1 (negative deviation) at low pressure.'],
  src='MHT-CET 2026 · 15 May (M)')
Q(C, 11, 'Viscosity', 'Which of the following is not an illustration of viscosity?', 'Cleansing action of soap',
  ['Gradation of lubricant oils', 'Indication of Cardiovascular disease', 'Thickening of glass panes of old buildings'],
  ['Grading of lubricants, blood viscosity in heart disease and slow flow (thickening at the bottom) of old window glass are all applications of viscosity.', 'The cleansing action of soap is due to surface tension lowering and micelle formation, not viscosity.'],
  src='MHT-CET 2026 · 19 Apr (M)')

C = 'Hydrocarbons'
Q(C, 11, 'Acidic character of alkynes', 'Which of the following hydrocarbons has most acidic H atom?', 'Ethyne', ['Methane', 'Ethene', 'Ethane'],
  ['The acidity of a C–H bond increases with s-character of the carbon: sp (50 %) > sp<sup>2</sup> (33 %) > sp<sup>3</sup> (25 %).', 'Ethyne’s H is on an sp carbon, so it is the most acidic (forms acetylides with Na).'],
  src='MHT-CET 2026 · 15 May (M)')
Q(C, 11, 'Preparation of arenes', 'Identify the name of reaction of aryl halide with alkyl halide and sodium metal in dry ether to give substituted aromatic compounds.', 'Wurtz-Fittig reaction',
  ['Wurtz reaction', 'Fittig reaction', 'Friedel Crafts reaction'],
  ['C<sub>6</sub>H<sub>5</sub>Br + CH<sub>3</sub>Br + 2Na → C<sub>6</sub>H<sub>5</sub>CH<sub>3</sub> + 2NaBr (dry ether).', 'Aryl + alkyl halide with Na = Wurtz–Fittig; two alkyl halides = Wurtz; two aryl halides = Fittig.'],
  src='MHT-CET 2025 · 21 Apr (E)')
Q(C, 11, 'Alkanes: occurrence and uses', "Which alkane is secreted by cockroaches to attract opposite gender of it's species?", 'Undecane', ['Octane', 'Nonane', 'Decane'],
  ['Cockroaches secrete undecane (C<sub>11</sub>H<sub>24</sub>), which acts as a sex pheromone (sex attractant).'],
  src='MHT-CET 2020 · 15 Oct (E)')

C = 'Basic Principles of Organic Chemistry'
Q(C, 11, 'Homologous series', 'Which from following statements is NOT true about homologous series?', 'Each member differs by ethylene group from next member.',
  ['Each member of a series has same functional group.', 'Each member has same type of carbon skeleton.', 'All members of series possess similar chemical properties.'],
  ['Successive members of a homologous series differ by one –CH<sub>2</sub>– (methylene) group, i.e. 14 u in molar mass.', 'They share the same functional group and skeleton type and have similar chemical properties.'],
  src='MHT-CET 2026 · 17 Apr (M)')
Q(C, 11, 'Aromatic compounds', 'Identify nonbenzenoid aromatic compound from following.', 'Tropone', ['Aniline', 'Naphthalene', 'Phenol'],
  ['Non-benzenoid aromatic compounds are aromatic (Hückel 4n+2 π electrons) but do not contain a benzene ring.', 'Tropone (cycloheptatrienone) is one; aniline, phenol and naphthalene contain benzene rings (benzenoid).'],
  src='MHT-CET 2023 · 11 May (E)')
Q(C, 11, 'Electronic effects and reaction intermediates', 'Which of the following statements in NOT correct?', 'Chlorine is said to exert + I effect in the carbon chain.',
  ['Homolytic cleavage of bond gives free radicals.', 'Resonance structures are represented by drawing arrow between them.', 'Carbocation, carbanions and free radicals are reaction intermediates.'],
  ['Chlorine is more electronegative than carbon and withdraws electrons through σ-bonds: it shows a −I effect, not +I.', 'The other three statements are correct.'],
  src='MHT-CET 2022 · 11 Aug (M)')

C = 'Chemistry in Everyday Life'
Q(C, 11, 'Drugs: antimicrobials', 'An antibiotic that contains arsenic is', 'salvarsan', ['prontosil', 'chloramphenicol', 'thymol'],
  ['Salvarsan (arsphenamine), discovered by Paul Ehrlich for syphilis, is an arsenic-containing drug.', 'Prontosil is a sulpha drug, chloramphenicol a broad-spectrum antibiotic, thymol an antiseptic.'],
  src='MHT-CET 2026 · 20 May (M)')
Q(C, 11, 'Drugs: analgesics', 'What is the chemical name of Aspirin?', 'acetyl salicylic acid', ['salicylic acid', 'chloroxylenol', 'thymol'],
  ['Aspirin is 2-acetoxybenzoic acid — acetylsalicylic acid — made by acetylating salicylic acid.', 'Chloroxylenol and thymol are antiseptics (Dettol components).'],
  src='MHT-CET 2026 · 20 Apr (E)')
Q(C, 11, 'Drugs: analgesics', 'What is the natural source of salicylic acid?', 'Willow plant', ['Cinnamon', 'Turmeric plant', 'Indian gooseberry'],
  ['Salicylic acid (and salicin) was first obtained from the bark of the willow tree (Salix).'],
  src='MHT-CET 2025 · 26 Apr (E)')
Q(C, 11, 'Drugs: tranquilizers', 'Which among the following drugs is not a tranquilizer?', 'Novestrol', ['Equanil', 'Valium', 'Veronal'],
  ['Equanil (meprobamate), Valium and Veronal (a barbiturate) act on the central nervous system as tranquilizers/sedatives.', 'Novestrol (ethynylestradiol) is a synthetic oestrogen used in antifertility drugs.'],
  src='MHT-CET 2020 · 20 Oct (E)')
