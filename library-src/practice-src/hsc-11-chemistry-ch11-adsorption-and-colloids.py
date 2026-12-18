#!/usr/bin/env python3
"""HSC Class 11 Chemistry Ch 11 – Adsorption and Colloids (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _chem import topic, write, q
T = []

topic(T, "adsorption", "Adsorption: Physisorption vs Chemisorption",
r"""<p><b>Adsorption</b> = molecules collect only on the <b>surface</b> of a solid (charcoal adsorbs gases). <b>Absorption</b> = uniform spreading through the bulk (water in a sponge). When both happen together it is <b>sorption</b> (chalk dipped in ink: dye stays on the surface, solvent soaks in).</p>
<p>Adsorption is <b>exothermic</b> (ΔH &lt; 0) and the gas loses freedom (ΔS &lt; 0); it is spontaneous only because ΔG = ΔH − TΔS &lt; 0.</p>
<table><tr><th>Physisorption</th><th>Chemisorption</th></tr>
<tr><td>van der Waals forces</td><td>chemical (covalent/ionic) bonds</td></tr>
<tr><td>low enthalpy, 20–40 kJ mol<sup>−1</sup></td><td>high enthalpy, 80–240 kJ mol<sup>−1</sup></td></tr>
<tr><td>reversible, not specific, multilayer</td><td>irreversible, highly specific, monolayer</td></tr>
<tr><td>decreases as temperature rises; favoured at low T</td><td>needs activation energy; first rises then falls with T</td></tr></table>
<p>Example of chemisorption: O<sub>2</sub> on tungsten forms a surface layer of WO<sub>3</sub>; H<sub>2</sub> on nickel.</p>""",
[["Spontaneous adsorption", r"\Delta G=\Delta H-T\Delta S<0,\ \ \Delta H<0,\ \Delta S<0"]],
[
 q("260513M 250419E 220806E", r"When adsorption and absorption take place together, the process is called",
   r"sorption", [r"desorption", r"occlusion", r"chemisorption"],
   [r"Example: chalk stick dipped in ink — colour is adsorbed on the surface while the solvent is absorbed inside."]),
 q("240510E", r"Which statement about ABSORPTION is NOT true?",
   r"It is a surface phenomenon", [r"The substance is uniformly distributed throughout the bulk", r"It occurs at a uniform rate", r"Water soaked by a sponge is an example"],
   [r"Absorption is a bulk phenomenon. Adsorption is the surface phenomenon."]),
 q("260413M", r"Which is correct for the spontaneous adsorption of a gas on a solid?",
   r"ΔH < 0, ΔS < 0 and ΔG < 0", [r"ΔH > 0, ΔS > 0 and ΔG < 0", r"ΔH < 0, ΔS > 0 and ΔG > 0", r"ΔH = 0, ΔS < 0 and ΔG < 0"],
   [r"Gas molecules become restricted on the surface → ΔS negative.", r"For ΔG to be negative, ΔH must be negative enough → adsorption is exothermic."]),
 q("260419E", r"Which force is responsible for physisorption?",
   r"van der Waals forces", [r"covalent bonds", r"ionic bonds", r"metallic bonds"],
   [r"Physical adsorption involves weak intermolecular (van der Waals) attractions."]),
 q("210921M 260515M 260411M", r"Which statement is correct for physisorption?",
   r"It is reversible and not specific", [r"It involves formation of covalent bonds", r"It is favoured by high temperature", r"Its enthalpy is 80–240 kJ mol<sup>−1</sup>"],
   [r"Weak van der Waals forces → easily reversed, any gas on any surface, low enthalpy (20–40 kJ mol⁻¹), favoured at LOW temperature."]),
 q("230511M", r"Which is an example of physisorption?",
   r"Adsorption of N<sub>2</sub> on charcoal at low temperature", [r"Adsorption of H<sub>2</sub> on nickel to form a hydride layer", r"O<sub>2</sub> on tungsten forming WO<sub>3</sub>", r"Adsorption of CO on hot iron"],
   [r"Gases on charcoal at low temperature are held by van der Waals forces — reversible physisorption.", r"The other three form chemical bonds (chemisorption)."]),
 q("250505E 220807M", r"Which is NOT a characteristic of chemisorption?",
   r"It forms multimolecular layers", [r"It is highly specific", r"It is irreversible", r"It has a high enthalpy of adsorption"],
   [r"Chemisorption forms only a monolayer (each surface site bonds one molecule). Multilayers occur in physisorption."]),
 q("210922M", r"Which statement is TRUE for chemisorption?",
   r"It requires activation energy", [r"It is due to van der Waals forces", r"It decreases continuously with rise in temperature", r"It is not specific"],
   [r"Bond formation needs activation energy, so chemisorption first increases with temperature, then decreases."]),
 q("201020E", r"When oxygen is chemisorbed on tungsten, the compound formed on the surface is",
   r"WO<sub>3</sub>", [r"WO", r"W<sub>2</sub>O<sub>5</sub>", r"WO<sub>4</sub>"],
   [r"Chemisorption of O₂ on W forms a surface layer of tungsten(VI) oxide, WO₃."]),
 q("260520M 230513M 210923E 220811E 220810E", r"Which statement about adsorption is FALSE?",
   r"Adsorption is an endothermic process", [r"Adsorption is a surface phenomenon", r"Adsorption decreases the surface energy of the adsorbent", r"Finely divided adsorbents adsorb more"],
   [r"Adsorption always releases heat (exothermic), because residual surface forces are satisfied and surface energy falls."]),
], tip=r"Physisorption: weak, reversible, multilayer, low T. Chemisorption: bonds, irreversible, monolayer, specific.")

topic(T, "factors", "Factors Affecting Adsorption & Freundlich Isotherm",
r"""<ul><li><b>Nature of gas</b>: gases with higher critical temperature (easily liquefied) are adsorbed more: SO<sub>2</sub> &gt; NH<sub>3</sub> &gt; CO<sub>2</sub> &gt; CH<sub>4</sub> &gt; N<sub>2</sub> &gt; H<sub>2</sub>.</li>
<li><b>Surface area</b>: finely divided, porous adsorbents (activated charcoal, silica gel) adsorb more.</li>
<li><b>Pressure</b>: adsorption increases with pressure and then reaches saturation.</li>
<li><b>Temperature</b>: physisorption falls as temperature rises (exothermic, Le Chatelier) — extent of adsorption is inversely related to temperature.</li></ul>
<p><b>Freundlich adsorption isotherm</b>: $\dfrac xm=kP^{1/n}$ (n &gt; 1). Taking logs: $\log\dfrac xm=\log k+\dfrac1n\log P$. Plot of log(x/m) vs log P is a straight line with <b>slope 1/n</b> and <b>intercept log k</b>.</p>""",
[["Freundlich isotherm (x = mass adsorbed, m = mass of adsorbent)", r"\dfrac{x}{m}=kP^{1/n}"],
 ["Log form", r"\log\dfrac xm=\log k+\dfrac1n\log P"]],
[
 q("250421E 201013M", r"Freundlich’s adsorption isotherm is represented as",
   r"$\dfrac{x}{m}=kP^{1/n}$", [r"$\dfrac{x}{m}=kP^{n}$ with n < 1", r"$\dfrac{x}{m}=\dfrac{k}{P}$", r"$x\,m=kP$"],
   [r"Extent of adsorption x/m rises with pressure as P^(1/n), where n > 1."]),
 q("240516M", r"In the Freundlich plot of log(x/m) against log P, the slope equals",
   r"1/n", [r"log k", r"n", r"k"],
   [r"$\log\dfrac xm=\log k+\dfrac1n\log P$ → y = c + mx form with slope 1/n."]),
 q("210923M", r"In the Freundlich plot of log(x/m) against log P, the intercept on the y-axis equals",
   r"log k", [r"1/n", r"k", r"n"],
   [r"At log P = 0, log(x/m) = log k."]),
 q("220808E", r"For adsorption of a gas at constant temperature, the extent of adsorption with increase in pressure",
   r"increases and then becomes constant (saturation)", [r"decreases continuously", r"remains constant", r"increases without limit"],
   [r"As P rises more sites fill; once the surface is covered, extent reaches a limit."]),
 q("230512M", r"For physical adsorption, which factor is inversely related to the extent of adsorption?",
   r"Temperature", [r"Pressure", r"Surface area of adsorbent", r"Critical temperature of the gas"],
   [r"Adsorption is exothermic, so raising temperature lowers adsorption (Le Chatelier)."]),
 q("250425M", r"On a graph of extent of adsorption against temperature at constant pressure (physisorption), the maximum adsorption occurs at",
   r"the lowest temperature", [r"the highest temperature", r"an intermediate temperature", r"the same at all temperatures"],
   [r"Physisorption decreases steadily with temperature, so it is largest at the lowest temperature shown."]),
 q("260411E 250420E 210921E 230514E", r"Under the same conditions, which gas is adsorbed most by the same mass of charcoal?",
   r"SO<sub>2</sub>", [r"CH<sub>4</sub>", r"H<sub>2</sub>", r"N<sub>2</sub>"],
   [r"More easily liquefiable gases (higher critical temperature, stronger van der Waals forces) are adsorbed more.", r"T_c: SO₂ 430 K ≫ CH₄ 190 K > N₂ 126 K > H₂ 33 K."]),
 q("250426M", r"Under the same temperature and pressure, which gas is least adsorbed on activated charcoal?",
   r"H<sub>2</sub>", [r"NH<sub>3</sub>", r"CO<sub>2</sub>", r"SO<sub>2</sub>"],
   [r"H₂ has the lowest critical temperature (≈ 33 K) and the weakest attractions → least adsorbed."]),
 q("260417E", r"In the titration of NaCl with AgNO<sub>3</sub> using fluorescein as an adsorption indicator, at the end point",
   r"the precipitate turns pink as the dye is adsorbed on it", [r"the solution turns blue", r"the precipitate becomes colourless", r"the solution turns yellow-green and the precipitate dissolves"],
   [r"After all Cl⁻ is used, excess Ag⁺ is adsorbed on AgCl, making it positive; the fluorescein anion is then adsorbed and the precipitate becomes pink/red."]),
], tip=r"Freundlich: slope = 1/n, intercept = log k. Easily liquefied gases (high T_c) are adsorbed most.")

topic(T, "catalysis", "Catalysis: Homogeneous, Heterogeneous, Promoters & Inhibitors",
r"""<p>A <b>catalyst</b> changes the rate of a reaction without being used up. It lowers activation energy, does not change ΔH or the equilibrium position (it only helps reach equilibrium faster), and is often specific. A small amount is enough.</p>
<ul><li><b>Homogeneous</b>: catalyst in the same phase (NO in the lead-chamber process).</li>
<li><b>Heterogeneous</b>: different phase, usually a solid surface — Haber process N<sub>2</sub> + 3H<sub>2</sub> → 2NH<sub>3</sub> on <b>Fe</b>; hydrogenation of oils on <b>Ni</b>; 2SO<sub>2</sub> + O<sub>2</sub> → 2SO<sub>3</sub> on V<sub>2</sub>O<sub>5</sub>/Pt; CO + Cl<sub>2</sub> → COCl<sub>2</sub> on charcoal.</li>
<li><b>Promoter</b>: increases the catalyst’s activity (Mo, or K<sub>2</sub>O and Al<sub>2</sub>O<sub>3</sub>, with Fe in the Haber process).</li>
<li><b>Negative catalyst / inhibitor</b>: slows a reaction — glycerol or acetanilide slows the decomposition of H<sub>2</sub>O<sub>2</sub>.</li>
<li>MnO<sub>2</sub> catalyses the decomposition of KClO<sub>3</sub>.</li></ul>
<p><b>Adsorption theory of heterogeneous catalysis</b>: (1) diffusion of reactants to the surface → (2) adsorption → (3) reaction on the surface → (4) desorption of products → (5) diffusion away.</p>""",
[["Catalyst effect", r"E_a\downarrow,\ \ \Delta H\ \text{and}\ K\ \text{unchanged}"]],
[
 q("201012M", r"Which statement about a catalyst is correct?",
   r"It does not change the position of equilibrium", [r"It is consumed during the reaction", r"It changes the enthalpy of the reaction", r"It is needed in large amounts"],
   [r"A catalyst speeds up both forward and backward reactions equally, so equilibrium is reached faster but not shifted."]),
 q("260514E", r"Which catalyst is used in Haber’s process for ammonia?",
   r"Iron (Fe)", [r"Nickel (Ni)", r"Platinum (Pt)", r"V<sub>2</sub>O<sub>5</sub>"],
   [r"N₂ + 3H₂ ⇌ 2NH₃ over finely divided iron, with molybdenum or K₂O/Al₂O₃ as promoters."]),
 q("260420E", r"In Haber’s process, Al<sub>2</sub>O<sub>3</sub> (with K<sub>2</sub>O) added to the iron catalyst acts as a",
   r"promoter", [r"poison", r"negative catalyst", r"adsorbent"],
   [r"Promoters increase the activity and life of the Fe catalyst."]),
 q("260513E 260512M", r"Which catalyst is used for the hydrogenation of vegetable oils?",
   r"Nickel", [r"Iron", r"Platinum black", r"Copper"],
   [r"Oil (liquid) + H₂ (gas) → vanaspati (solid fat) over finely divided Ni — heterogeneous catalysis."]),
 q("260416E 250426E", r"In the decomposition of H<sub>2</sub>O<sub>2</sub>, glycerol acts as",
   r"a negative catalyst (inhibitor)", [r"a positive catalyst", r"a promoter", r"an autocatalyst"],
   [r"Glycerol slows down the decomposition 2H₂O₂ → 2H₂O + O₂, so it is added to stored H₂O₂."]),
 q("230514M", r"Which catalyst is used in the decomposition of potassium chlorate to give oxygen?",
   r"MnO<sub>2</sub>", [r"Fe", r"Ni", r"V<sub>2</sub>O<sub>5</sub>"],
   [r"2KClO₃ → 2KCl + 3O₂ goes fast at a lower temperature with MnO₂."]),
 q("220808E", r"Which conversion is carried out using charcoal as a catalyst?",
   r"CO + Cl<sub>2</sub> → COCl<sub>2</sub>", [r"N<sub>2</sub> + 3H<sub>2</sub> → 2NH<sub>3</sub>", r"2SO<sub>2</sub> + O<sub>2</sub> → 2SO<sub>3</sub>", r"Oil + H<sub>2</sub> → fat"],
   [r"Phosgene (carbonyl chloride) is made by passing CO and Cl₂ over activated charcoal."]),
 q("240502M 230511M 250422M", r"Which is an example of heterogeneous catalysis?",
   r"N<sub>2</sub>(g) + 3H<sub>2</sub>(g) → 2NH<sub>3</sub>(g) over Fe(s)", [r"2SO<sub>2</sub>(g) + O<sub>2</sub>(g) → 2SO<sub>3</sub>(g) with NO(g)", r"Hydrolysis of ester with H<sup>+</sup>(aq)", r"Inversion of cane sugar with H<sup>+</sup>(aq)"],
   [r"Gaseous reactants with a solid catalyst → different phases → heterogeneous.", r"The others have catalyst and reactants in the same phase (homogeneous)."]),
 q("210924E", r"According to the adsorption theory, the first step in heterogeneous catalysis is",
   r"diffusion of reactant molecules to the catalyst surface", [r"desorption of products", r"reaction between adsorbed molecules", r"diffusion of products away from the surface"],
   [r"Order: diffusion of reactants to surface → adsorption → surface reaction → desorption → diffusion of products away."]),
], tip=r"Fe → Haber; Ni → hydrogenation; MnO₂ → KClO₃; charcoal → COCl₂; glycerol → slows H₂O₂ decomposition.")

topic(T, "colloid-types", "Colloids: Size, Types of Dispersions & Classification",
r"""<p>Colloidal particles are between true solution and suspension: about <b>1 nm to 1000 nm</b>. A colloid has a <b>dispersed phase</b> spread in a <b>dispersion medium</b>.</p>
<table><tr><th>Dispersed in medium</th><th>Name</th><th>Examples</th></tr>
<tr><td>liquid in gas</td><td>aerosol</td><td>fog, mist, <b>cloud</b></td></tr><tr><td>solid in gas</td><td>aerosol</td><td>smoke, dust</td></tr>
<tr><td>gas in liquid</td><td>foam</td><td><b>soap lather</b>, whipped cream</td></tr><tr><td>liquid in liquid</td><td>emulsion</td><td><b>milk</b>, hair cream</td></tr>
<tr><td>solid in liquid</td><td>sol</td><td>paints, gold sol, starch in water</td></tr><tr><td>liquid in solid</td><td>gel</td><td><b>cheese</b>, butter, jellies</td></tr>
<tr><td>gas in solid</td><td>solid foam</td><td>pumice, foam rubber</td></tr></table>
<ul><li><b>Lyophilic</b> (solvent-loving): starch, gum, gelatin, proteins — form by simple mixing, reversible, stable.</li>
<li><b>Lyophobic</b> (solvent-hating): metal sols, As<sub>2</sub>S<sub>3</sub>, Fe(OH)<sub>3</sub> — need special methods, irreversible, easily coagulated by electrolytes.</li>
<li><b>Multimolecular</b>: many small atoms/molecules aggregate (gold sol, sulphur sol S<sub>8</sub>). <b>Macromolecular</b>: single giant molecules (starch, cellulose, proteins, rubber, nylon). <b>Associated</b> (micelles): soap/detergent ions with a hydrophilic head and hydrophobic tail cluster above the CMC.</li></ul>""",
[["Colloidal size range", r"1\ \text{nm}<d<1000\ \text{nm}"]],
[
 q("220806M", r"The particle size range of the colloidal state is about",
   r"1 nm to 1000 nm", [r"less than 1 nm", r"more than 1000 nm", r"0.01 nm to 0.1 nm"],
   [r"True solution < 1 nm < colloid < 1000 nm < suspension."]),
 q("260514E 250423E", r"A cloud (or fog) is a colloid of",
   r"liquid dispersed in gas (aerosol)", [r"gas dispersed in liquid (foam)", r"solid dispersed in gas", r"liquid dispersed in liquid (emulsion)"],
   [r"Tiny water droplets (dispersed phase) in air (dispersion medium) → aerosol."]),
 q("240515M", r"In fog, the dispersed phase and dispersion medium are respectively",
   r"liquid and gas", [r"gas and liquid", r"solid and gas", r"liquid and liquid"],
   [r"Water droplets (liquid) dispersed in air (gas)."]),
 q("260512E 240509M", r"Milk is a colloid of the type",
   r"emulsion (liquid in liquid)", [r"sol (solid in liquid)", r"gel (liquid in solid)", r"foam (gas in liquid)"],
   [r"Liquid fat droplets dispersed in water → oil-in-water emulsion."]),
 q("240510M", r"Soap lather is a colloid of the type",
   r"foam (gas in liquid)", [r"aerosol", r"emulsion", r"gel"],
   [r"Air bubbles (gas) dispersed in soap solution (liquid)."]),
 q("240502E", r"In cheese, the dispersed phase and dispersion medium are",
   r"liquid in solid (gel)", [r"solid in liquid (sol)", r"gas in solid (solid foam)", r"liquid in liquid (emulsion)"],
   [r"Water/fat (liquid) trapped in a solid protein network → gel."]),
 q("230509E", r"Which of the following colloids is NOT a gel?",
   r"Milk", [r"Cheese", r"Butter", r"Jelly"],
   [r"Milk is an emulsion (liquid in liquid). Cheese, butter and jelly have liquid dispersed in a solid."]),
 q("260413M 230510M", r"Which statement is correct about a lyophilic colloid?",
   r"It is solvent-loving and reversible", [r"It is solvent-hating", r"It is irreversible", r"It can be made only by special methods"],
   [r"Lyophilic sols (starch, gum, gelatin) form directly on mixing with the solvent, can be re-formed after drying, and are stable."]),
 q("240504M", r"Which statement about lyophilic colloids is NOT true?",
   r"They are coagulated by very small amounts of electrolytes", [r"Particles have strong affinity for the dispersion medium", r"They are reversible", r"They are self-stabilised by solvation"],
   [r"Strong solvation protects lyophilic particles, so small amounts of electrolyte do not coagulate them. That is true of lyophobic sols."]),
 q("201014E", r"Which is an example of a hydrophobic (lyophobic) sol?",
   r"Arsenious sulphide (As<sub>2</sub>S<sub>3</sub>) sol", [r"Starch solution", r"Gum in water", r"Gelatin in water"],
   [r"Metal sulphides and metal sols are hydrophobic. Starch, gum and gelatin are hydrophilic."]),
 q("201014M", r"Which substance forms a colloidal sol directly when shaken with water?",
   r"Starch", [r"Sugar", r"Common salt", r"Sand"],
   [r"Starch molecules are big enough (macromolecules) to give a lyophilic sol. Sugar and salt give true solutions; sand settles."]),
 q("260418E 250425E", r"Which of the following is a macromolecular colloid?",
   r"Starch", [r"Gold sol", r"Sulphur sol", r"Soap solution"],
   [r"Each starch molecule is itself of colloidal size. Gold and sulphur sols are multimolecular; soap gives associated colloids."]),
 q("240503E 220811M", r"Which is NOT an example of a macromolecular colloid?",
   r"Sulphur sol", [r"Starch", r"Cellulose", r"Proteins"],
   [r"Sulphur sol is made of aggregates of many S₈ molecules → multimolecular."]),
 q("250423M 240503M 220805M 210920M 201016E", r"Which of the following is a multimolecular colloid?",
   r"Gold sol", [r"Starch", r"Protein", r"Soap solution"],
   [r"A gold sol contains clusters of many gold atoms held by van der Waals forces → multimolecular."]),
 q("220805E", r"A colloidal particle with a hydrophilic polar head and a long hydrophobic tail is formed by",
   r"soap (sodium stearate) — an associated colloid", [r"starch", r"gold", r"ferric hydroxide"],
   [r"Above the critical micelle concentration, soap anions cluster into micelles: tails inward, heads outward."]),
], tip=r"Cloud/fog = aerosol; milk = emulsion; lather = foam; cheese = gel. Starch = macromolecular; gold sol = multimolecular; soap = associated.")

topic(T, "colloid-props", "Properties of Colloids: Tyndall Effect, Brownian Motion, Charge & Electrophoresis",
r"""<ul><li><b>Tyndall effect</b>: colloidal particles <b>scatter light</b>, making the beam’s path visible. The colour of a sol depends on particle size (scattering).</li>
<li><b>Brownian motion</b>: zig-zag motion of particles caused by unequal bombardment by medium molecules — it helps keep the sol stable.</li>
<li><b>Electric charge</b>: all particles of a sol carry the same charge (by preferential adsorption of ions), so they repel each other.<br>
<b>Positive sols</b>: Fe(OH)<sub>3</sub>/Fe<sub>2</sub>O<sub>3</sub>, Al(OH)<sub>3</sub>, TiO<sub>2</sub>, haemoglobin, basic dyes (methylene blue).<br>
<b>Negative sols</b>: As<sub>2</sub>S<sub>3</sub>, metal sols (Au, Ag, Cu), starch, gum, clay, acid dyes (eosin).</li>
<li>AgI sol: AgNO<sub>3</sub> added to excess KI/NaI → AgI adsorbs I<sup>−</sup> → negative (AgI/I<sup>−</sup>); KI added to excess AgNO<sub>3</sub> → positive (AgI/Ag<sup>+</sup>).</li>
<li><b>Electrophoresis</b>: movement of colloidal particles towards an electrode under an electric field (used to find the sign of charge and to separate proteins). <b>Electro-osmosis</b>: the medium moves when particles are held by a membrane.</li>
<li><b>Dialysis</b>: purification of a sol through a semi-permeable membrane. <b>Peptization</b>: turning a fresh precipitate into a sol by adding a little electrolyte.</li></ul>""",
[["Sign of a sol formed by adsorption", r"\text{particle adsorbs the ion that is in excess}"]],
[
 q("201015M", r"The Tyndall effect is caused by",
   r"scattering of light by colloidal particles", [r"absorption of light by the medium", r"reflection of light from the container", r"electric charge on the particles"],
   [r"Particles of colloidal size scatter light, so the beam becomes visible from the side."]),
 q("260416M", r"The colour of a colloidal sol is mainly due to",
   r"scattering of light, which depends on particle size", [r"the charge on the particles", r"Brownian motion", r"the viscosity of the medium"],
   [r"The wavelength scattered depends on the size of the particles (e.g. gold sols change from red to blue as particles grow)."]),
 q("260415M", r"Match: Brownian motion, Tyndall effect, electrophoresis, dialysis. The correct pairs are",
   r"zig-zag motion; scattering of light; movement in electric field; purification through membrane", [r"scattering of light; zig-zag motion; purification; movement in electric field", r"movement in electric field; purification; zig-zag motion; scattering of light", r"purification; movement in electric field; scattering; zig-zag motion"],
   [r"Brownian = random zig-zag motion; Tyndall = light scattering; electrophoresis = particles move to an electrode; dialysis = removal of dissolved ions through a membrane."]),
 q("260519M 240516E 230511E", r"Which of the following sols is positively charged?",
   r"Fe(OH)<sub>3</sub> sol", [r"As<sub>2</sub>S<sub>3</sub> sol", r"Gold sol", r"Starch sol"],
   [r"Metal hydroxides/oxides (Fe(OH)₃, Al(OH)₃) adsorb their own cations (Fe³⁺) → positive.", r"As₂S₃, gold and starch sols are negative."]),
 q("250427E 220807E 210920E", r"Which of the following sols is negatively charged?",
   r"As<sub>2</sub>S<sub>3</sub> sol", [r"Fe(OH)<sub>3</sub> sol", r"Al(OH)<sub>3</sub> sol", r"Haemoglobin"],
   [r"Arsenious sulphide adsorbs S²⁻/HS⁻ ions → negative."]),
 q("250420M", r"Which sol is NOT negatively charged?",
   r"Methylene blue sol", [r"Gold sol", r"Starch sol", r"Clay"],
   [r"Methylene blue is a basic dye → positive sol. Gold, starch and clay sols are negative."]),
 q("201019M", r"When dilute AgNO<sub>3</sub> is added to excess NaI solution, the AgI colloid adsorbs",
   r"I<sup>−</sup> ions, giving a negative sol", [r"Ag<sup>+</sup> ions, giving a positive sol", r"Na<sup>+</sup> ions, giving a positive sol", r"NO<sub>3</sub><sup>−</sup> ions, giving a negative sol"],
   [r"The precipitate adsorbs the common ion present in excess — here I⁻ → AgI/I⁻ (negative)."]),
 q("260420M 260419M", r"The movement of colloidal particles towards an electrode under an applied electric potential (no membrane) is called",
   r"electrophoresis", [r"electro-osmosis", r"dialysis", r"Brownian motion"],
   [r"In electrophoresis the particles move; in electro-osmosis particles are held by a membrane and the medium moves.", r"Electrophoresis is also used to measure how fast sol particles migrate."]),
 q("250421M", r"Colloidal particles move towards an electrode in an electric field because of their",
   r"electric charge", [r"large size", r"Brownian motion", r"ability to scatter light"],
   [r"Particles of a sol carry like charges, so they migrate to the oppositely charged electrode."]),
 q("201013E", r"Electrophoresis is used to",
   r"find the charge on colloidal particles and separate proteins", [r"increase the viscosity of a sol", r"prepare lyophilic sols", r"measure the Tyndall effect"],
   [r"The direction of movement reveals the sign of charge; different proteins move at different rates and separate."]),
 q("250419M", r"Match the process with its use: dialysis, peptization, emulsification, electrophoresis",
   r"artificial kidney; making a sol from a precipitate; digestion of fats; separating proteins", [r"making a sol from a precipitate; artificial kidney; separating proteins; digestion of fats", r"separating proteins; digestion of fats; artificial kidney; making a sol", r"digestion of fats; separating proteins; making a sol; artificial kidney"],
   [r"Dialysis purifies blood in an artificial kidney; peptization converts a precipitate into a sol; bile salts emulsify fats; electrophoresis separates proteins."]),
], tip=r"Hydroxide/oxide sols and basic dyes are POSITIVE; sulphides, metals, starch and acid dyes are NEGATIVE.")

topic(T, "coagulation", "Coagulation & Hardy–Schulze Rule",
r"""<p><b>Coagulation</b> (flocculation) = settling of a sol after its charge is neutralised. Caused by: adding an electrolyte, electrophoresis, mixing two oppositely charged sols, boiling, prolonged dialysis.</p>
<p><b>Hardy–Schulze rule</b>: the ion with charge opposite to the sol does the coagulating; the <b>higher its charge, the greater its coagulating (flocculating) power</b>.</p>
<ul><li>Negative sol (As<sub>2</sub>S<sub>3</sub>): Al<sup>3+</sup> &gt; Ba<sup>2+</sup> &gt; Na<sup>+</sup>.</li>
<li>Positive sol (Fe(OH)<sub>3</sub>, Fe<sub>2</sub>O<sub>3</sub>): [Fe(CN)<sub>6</sub>]<sup>4−</sup> &gt; PO<sub>4</sub><sup>3−</sup> &gt; SO<sub>4</sub><sup>2−</sup> &gt; Cl<sup>−</sup>.</li></ul>
<p>Adding a lyophilic colloid (gelatin, gum) <b>protects</b> a lyophobic sol from coagulation.</p>""",
[["Hardy–Schulze rule", r"\text{coagulating power}\propto\text{charge of the oppositely charged ion}"]],
[
 q("260515E 230514M 201012E", r"Which cation has the maximum coagulating power for a negatively charged As<sub>2</sub>S<sub>3</sub> sol?",
   r"Al<sup>3+</sup>", [r"Ba<sup>2+</sup>", r"Na<sup>+</sup>", r"K<sup>+</sup>"],
   [r"Negative sol → coagulated by cations; highest charge wins: Al³⁺ > Ba²⁺ > Na⁺."]),
 q("260514M 210922E", r"The correct order of coagulating power of cations for As<sub>2</sub>S<sub>3</sub> sol is",
   r"Al<sup>3+</sup> > Ba<sup>2+</sup> > Na<sup>+</sup>", [r"Na<sup>+</sup> > Ba<sup>2+</sup> > Al<sup>3+</sup>", r"Ba<sup>2+</sup> > Al<sup>3+</sup> > Na<sup>+</sup>", r"Ba<sup>2+</sup> > Na<sup>+</sup> > Al<sup>3+</sup>"],
   [r"Hardy–Schulze: coagulating power increases with the charge on the cation."]),
 q("260418M 250422E 240509E", r"Which anion has the greatest coagulating power for a positively charged Fe(OH)<sub>3</sub> sol?",
   r"[Fe(CN)<sub>6</sub>]<sup>4−</sup>", [r"PO<sub>4</sub><sup>3−</sup>", r"SO<sub>4</sub><sup>2−</sup>", r"Cl<sup>−</sup>"],
   [r"Positive sol → anions coagulate; charge 4− is the highest."]),
 q("260415E 240504E 201015E", r"Which ion has the minimum coagulating power for a positive ferric oxide sol?",
   r"Cl<sup>−</sup>", [r"SO<sub>4</sub><sup>2−</sup>", r"PO<sub>4</sub><sup>3−</sup>", r"[Fe(CN)<sub>6</sub>]<sup>4−</sup>"],
   [r"Lowest charge (1−) → least coagulating power."]),
 q("250422M", r"Which of the following does NOT cause coagulation of a lyophobic sol?",
   r"Adding a small amount of gelatin", [r"Adding an electrolyte", r"Mixing with an oppositely charged sol", r"Prolonged electrophoresis"],
   [r"Gelatin is a lyophilic (protective) colloid — it coats the particles and prevents coagulation."]),
], tip=r"Opposite charge does the job; bigger charge does it better (Hardy–Schulze).")

topic(T, "emulsions", "Emulsions & Applications of Colloids",
r"""<p>An <b>emulsion</b> is a liquid dispersed in another immiscible liquid.</p>
<ul><li><b>Oil-in-water (O/W)</b>: oil drops in water — milk, vanishing cream. Can be diluted with water; conducts electricity.</li>
<li><b>Water-in-oil (W/O)</b>: water drops in oil — butter, cold cream, cod-liver oil. Can be diluted with oil.</li>
<li>Emulsions are stabilised by <b>emulsifiers</b> (soap, detergents, proteins, gums) and can be broken (demulsified) by heating, freezing or centrifuging.</li></ul>
<p>Applications of colloids: cleansing by soap (micelles), artificial kidney (dialysis), smoke precipitation (Cottrell), purification of water by alum (coagulation), rubber plating, delta formation at river mouths.</p>""",
[["Type test", r"\text{dilutes with water}\Rightarrow\text{O/W};\ \text{dilutes with oil}\Rightarrow\text{W/O}"]],
[
 q("240511E 201020M", r"Which of the following is an emulsion?",
   r"Milk", [r"Smoke", r"Gold sol", r"Pumice"],
   [r"Milk = liquid fat dispersed in water. Smoke is an aerosol, gold sol is a sol, pumice is a solid foam."]),
 q("260413E", r"Which of the following is a water-in-oil emulsion?",
   r"Butter", [r"Milk", r"Vanishing cream", r"Ice cream mix"],
   [r"Butter and cold cream: water drops in fat/oil (W/O). Milk and vanishing cream are O/W."]),
 q("260417M", r"Which is NOT an example of an oil-in-water emulsion?",
   r"Cold cream", [r"Milk", r"Vanishing cream", r"Mayonnaise"],
   [r"Cold cream is a water-in-oil emulsion."]),
 q("260519E 220810M", r"Which statement is NOT true for an oil-in-water emulsion?",
   r"Oil is the dispersion medium", [r"Water is the dispersion medium", r"It can be diluted with water", r"Milk is an example"],
   [r"In O/W, oil is the DISPERSED phase and water is the dispersion medium."]),
 q("260513E", r"Which property is NOT true of emulsions?",
   r"Emulsions can never be broken into separate layers", [r"They show Tyndall effect and Brownian motion", r"They are stabilised by emulsifying agents", r"They can be diluted by the dispersion medium"],
   [r"Emulsions can be broken (demulsified) by heating, freezing, centrifuging or adding electrolytes."]),
], tip=r"Milk and vanishing cream = O/W; butter and cold cream = W/O.")

write(T, "hsc-11-chemistry-ch11-adsorption-and-colloids", "Adsorption and Colloids")
