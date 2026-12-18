#!/usr/bin/env python3
"""HSC Class 11 Chemistry Ch 12 – Chemical Equilibrium (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _chem import topic, write, q
T = []

topic(T, "basics", "Reversible Reactions & Characteristics of Equilibrium",
r"""<p>In a <b>reversible reaction</b> products change back into reactants. <b>Chemical equilibrium</b> is reached when the rates of the forward and backward reactions become equal — concentrations then stay constant (dynamic, not static).</p>
<ul><li>Equilibrium can be reached from either side, only in a closed system, at constant temperature.</li>
<li>A catalyst does not change the equilibrium position; it only makes equilibrium reach faster.</li>
<li><b>Homogeneous</b> equilibrium: all species in one phase (N<sub>2</sub> + 3H<sub>2</sub> ⇌ 2NH<sub>3</sub>). <b>Heterogeneous</b>: more than one phase (CaCO<sub>3</sub>(s) ⇌ CaO(s) + CO<sub>2</sub>(g)).</li>
<li>Physical equilibria: ice ⇌ water at 273 K, liquid ⇌ vapour in a closed vessel, dissolution of a solid in a saturated solution.</li></ul>""",
[["At equilibrium", r"r_f=r_b"]],
[
 q("P", r"At chemical equilibrium,",
   r"the rates of the forward and backward reactions are equal", [r"both reactions stop", r"the concentrations of reactants and products are always equal", r"only the forward reaction occurs"],
   [r"Equilibrium is dynamic: both reactions continue at the same rate, so concentrations stay constant (not necessarily equal)."]),
 q("P", r"Which is an example of heterogeneous equilibrium?",
   r"CaCO<sub>3</sub>(s) ⇌ CaO(s) + CO<sub>2</sub>(g)", [r"N<sub>2</sub>(g) + 3H<sub>2</sub>(g) ⇌ 2NH<sub>3</sub>(g)", r"H<sub>2</sub>(g) + I<sub>2</sub>(g) ⇌ 2HI(g)", r"CH<sub>3</sub>COOH(l) + C<sub>2</sub>H<sub>5</sub>OH(l) ⇌ ester + water"],
   [r"Two solid phases and a gas phase are present."]),
 q("P", r"Adding a catalyst to a reaction at equilibrium",
   r"does not change the equilibrium composition", [r"increases the yield of product", r"shifts the equilibrium to the left", r"changes the value of K"],
   [r"A catalyst speeds up the forward and backward reactions equally."]),
 q("P", r"A chemical equilibrium can be established only in a",
   r"closed system", [r"open system", r"system where products escape", r"system at changing temperature"],
   [r"If a product escapes (e.g. CO₂ from an open vessel), the reaction just goes to completion."]),
], tip=r"Equilibrium is dynamic: rate forward = rate backward; concentrations constant, not equal.")

topic(T, "k", "Law of Mass Action, K<sub>c</sub>, K<sub>p</sub> & Reaction Quotient",
r"""<p>For aA + bB ⇌ cC + dD: $K_c=\dfrac{[C]^c[D]^d}{[A]^a[B]^b}$. Pure solids and liquids are left out (their activity is 1).</p>
<ul><li>K<sub>p</sub> uses partial pressures. Relation: $K_p=K_c(RT)^{\Delta n}$, Δn = moles of gaseous products − moles of gaseous reactants. If Δn = 0, K<sub>p</sub> = K<sub>c</sub>.</li>
<li><b>Reverse</b> reaction: K′ = 1/K. Equation <b>multiplied by n</b>: K′ = K<sup>n</sup>. Equation halved: K′ = √K. Adding equations: multiply their K values.</li>
<li>K depends <b>only on temperature</b> (not on concentration, pressure or catalyst).</li>
<li>Large K (&gt; 10<sup>3</sup>) → products favoured; small K (&lt; 10<sup>−3</sup>) → reactants favoured.</li>
<li><b>Reaction quotient Q</b> (same expression, any moment): Q &lt; K → reaction goes forward; Q &gt; K → backward; Q = K → at equilibrium.</li></ul>""",
[["Equilibrium constant", r"K_c=\dfrac{[C]^c[D]^d}{[A]^a[B]^b}"], ["K_p and K_c", r"K_p=K_c(RT)^{\Delta n_g}"],
 ["Reverse / multiplied equations", r"K_{\text{rev}}=\dfrac1K,\quad K_{(\times n)}=K^n"]],
[
 q("201016E", r"The equilibrium constant of a reaction is 20. The equilibrium constant of the reverse reaction is",
   r"0.05", [r"20", r"−20", r"400"],
   [r"$K_{\text{rev}}=\dfrac1K=\dfrac1{20}=0.05$"]),
 q("P", r"For N<sub>2</sub> + 3H<sub>2</sub> ⇌ 2NH<sub>3</sub>, K = 64. The equilibrium constant for ½N<sub>2</sub> + 3/2 H<sub>2</sub> ⇌ NH<sub>3</sub> is",
   r"8", [r"32", r"64", r"4096"],
   [r"Halving the equation gives K′ = √K = √64 = 8."]),
 q("P", r"For which reaction is K<sub>p</sub> = K<sub>c</sub>?",
   r"H<sub>2</sub>(g) + I<sub>2</sub>(g) ⇌ 2HI(g)", [r"N<sub>2</sub>(g) + 3H<sub>2</sub>(g) ⇌ 2NH<sub>3</sub>(g)", r"PCl<sub>5</sub>(g) ⇌ PCl<sub>3</sub>(g) + Cl<sub>2</sub>(g)", r"2SO<sub>2</sub>(g) + O<sub>2</sub>(g) ⇌ 2SO<sub>3</sub>(g)"],
   [r"Δn = 2 − 2 = 0, so (RT)⁰ = 1."]),
 q("P", r"For PCl<sub>5</sub>(g) ⇌ PCl<sub>3</sub>(g) + Cl<sub>2</sub>(g), the relation between K<sub>p</sub> and K<sub>c</sub> is",
   r"K<sub>p</sub> = K<sub>c</sub>(RT)", [r"K<sub>p</sub> = K<sub>c</sub>", r"K<sub>p</sub> = K<sub>c</sub>/(RT)", r"K<sub>p</sub> = K<sub>c</sub>(RT)<sup>2</sup>"],
   [r"Δn = 2 − 1 = +1."]),
 q("P", r"For CaCO<sub>3</sub>(s) ⇌ CaO(s) + CO<sub>2</sub>(g), the equilibrium constant K<sub>p</sub> equals",
   r"p<sub>CO₂</sub>", [r"p<sub>CaO</sub> × p<sub>CO₂</sub> / p<sub>CaCO₃</sub>", r"1/p<sub>CO₂</sub>", r"[CaO][CO<sub>2</sub>]"],
   [r"Pure solids are omitted from the expression, leaving only the gas."]),
 q("P", r"At 500 K, [H<sub>2</sub>] = 0.2 M, [I<sub>2</sub>] = 0.2 M and [HI] = 0.8 M at equilibrium for H<sub>2</sub> + I<sub>2</sub> ⇌ 2HI. K<sub>c</sub> is",
   r"16", [r"20", r"4", r"0.0625"],
   [r"$K_c=\dfrac{(0.8)^2}{0.2\times0.2}=\dfrac{0.64}{0.04}=16$"]),
 q("P", r"For a reaction Q = 5 while K = 20. The reaction will",
   r"proceed in the forward direction", [r"proceed in the backward direction", r"be at equilibrium", r"stop"],
   [r"Q < K: too few products, so more products form until Q = K."]),
 q("P", r"The value of the equilibrium constant of a given reaction changes with",
   r"temperature only", [r"concentration of reactants", r"pressure", r"addition of a catalyst"],
   [r"K is constant at a fixed temperature; for exothermic reactions it decreases as T rises."]),
 q("P", r"K<sub>1</sub> and K<sub>2</sub> are the equilibrium constants of A ⇌ B and B ⇌ C. The equilibrium constant of A ⇌ C is",
   r"K<sub>1</sub> × K<sub>2</sub>", [r"K<sub>1</sub> + K<sub>2</sub>", r"K<sub>1</sub>/K<sub>2</sub>", r"K<sub>2</sub> − K<sub>1</sub>"],
   [r"Adding equations multiplies their equilibrium constants."]),
], tip=r"Reverse → 1/K; ×n → Kⁿ; add equations → multiply K. Kp = Kc(RT)^Δn.")

topic(T, "le-chatelier", "Le Chatelier’s Principle & Industrial Applications",
r"""<p><b>Le Chatelier</b>: if a system at equilibrium is disturbed, it shifts so as to <b>oppose the change</b>.</p>
<ul><li><b>Concentration</b>: adding a reactant (or removing a product) shifts forward.</li>
<li><b>Pressure</b> (gases): increasing pressure shifts towards <b>fewer gas moles</b>. No effect when Δn<sub>g</sub> = 0. Adding inert gas at constant volume: no effect.</li>
<li><b>Temperature</b>: raising T favours the <b>endothermic</b> direction (and changes K). For exothermic reactions (Haber, contact process) lower T increases yield.</li>
<li><b>Haber</b>: N<sub>2</sub> + 3H<sub>2</sub> ⇌ 2NH<sub>3</sub>, ΔH &lt; 0 — high pressure (~200 atm), moderate temperature (~700 K), Fe catalyst. <b>Contact process</b>: 2SO<sub>2</sub> + O<sub>2</sub> ⇌ 2SO<sub>3</sub>, ΔH &lt; 0 — V<sub>2</sub>O<sub>5</sub>, ~720 K, ~2 bar.</li></ul>""",
[["Pressure effect", r"P\uparrow\Rightarrow\text{shift towards fewer gaseous moles}"], ["Temperature effect", r"T\uparrow\Rightarrow\text{shift in the endothermic direction}"]],
[
 q("P", r"For N<sub>2</sub>(g) + 3H<sub>2</sub>(g) ⇌ 2NH<sub>3</sub>(g), ΔH = −92 kJ, the yield of NH<sub>3</sub> increases by",
   r"increasing pressure and lowering temperature", [r"decreasing pressure and raising temperature", r"adding a catalyst", r"removing N<sub>2</sub>"],
   [r"4 gas moles → 2: high pressure favours NH₃. Exothermic: lower temperature favours NH₃."]),
 q("P", r"Pressure has no effect on the equilibrium",
   r"H<sub>2</sub>(g) + I<sub>2</sub>(g) ⇌ 2HI(g)", [r"N<sub>2</sub>O<sub>4</sub>(g) ⇌ 2NO<sub>2</sub>(g)", r"PCl<sub>5</sub>(g) ⇌ PCl<sub>3</sub>(g) + Cl<sub>2</sub>(g)", r"2SO<sub>2</sub>(g) + O<sub>2</sub>(g) ⇌ 2SO<sub>3</sub>(g)"],
   [r"Equal gaseous moles on both sides (Δn = 0)."]),
 q("P", r"For the endothermic reaction N<sub>2</sub>O<sub>4</sub>(g) ⇌ 2NO<sub>2</sub>(g), raising the temperature",
   r"shifts the equilibrium forward (more brown NO<sub>2</sub>)", [r"shifts it backward", r"has no effect", r"stops the reaction"],
   [r"Heat behaves like a reactant in an endothermic reaction; adding heat pushes it forward and K increases."]),
 q("P", r"In PCl<sub>5</sub> ⇌ PCl<sub>3</sub> + Cl<sub>2</sub>, adding more Cl<sub>2</sub> at constant temperature",
   r"shifts the equilibrium backward (more PCl<sub>5</sub>)", [r"shifts it forward", r"changes K", r"has no effect"],
   [r"The system uses up the added Cl₂ by forming PCl₅; K is unchanged."]),
 q("P", r"In the contact process 2SO<sub>2</sub> + O<sub>2</sub> ⇌ 2SO<sub>3</sub>, the catalyst used is",
   r"V<sub>2</sub>O<sub>5</sub>", [r"Fe", r"Ni", r"Pt/Rh gauze"],
   [r"Vanadium pentoxide at about 720 K."]),
 q("P", r"Adding an inert gas to an equilibrium mixture at constant volume",
   r"does not change the equilibrium", [r"shifts it towards fewer moles", r"shifts it towards more moles", r"doubles K"],
   [r"At constant volume the partial pressures (concentrations) of the reacting gases are unchanged."]),
], tip=r"Le Chatelier: the system always works AGAINST the change you make.")

topic(T, "dissociation", "Degree of Dissociation (Weak Electrolytes)",
r"""<p>For a weak acid HA ⇌ H<sup>+</sup> + A<sup>−</sup> of concentration c and degree of dissociation α (fraction ionised), <b>Ostwald’s dilution law</b>: $K_a=\dfrac{c\alpha^2}{1-\alpha}\approx c\alpha^2$ (α small). So $\alpha=\sqrt{K_a/c}$ — dilution increases α. Percent dissociation = α × 100.</p>""",
[["Ostwald’s dilution law", r"K_a\approx c\alpha^2\ \Rightarrow\ \alpha=\sqrt{\dfrac{K_a}{c}}"], ["Hydrogen-ion concentration", r"[\text{H}^+]=c\alpha=\sqrt{K_ac}"]],
[
 q("230510E", r"A 0.1 M weak acid HX has K<sub>a</sub> = 1 × 10<sup>−5</sup>. Its percent dissociation is",
   r"1 %", [r"0.1 %", r"10 %", r"0.01 %"],
   [r"$\alpha=\sqrt{\dfrac{10^{-5}}{0.1}}=\sqrt{10^{-4}}=0.01$", r"Percent = 1 %."]),
 q("210920E", r"A weak monobasic acid is 0.5 % dissociated and has K<sub>a</sub> = 2.5 × 10<sup>−5</sup>. Its molar concentration is",
   r"1.0 M", [r"0.1 M", r"0.5 M", r"2.5 M"],
   [r"α = 0.005. $c=\dfrac{K_a}{\alpha^2}=\dfrac{2.5\times10^{-5}}{2.5\times10^{-5}}=1.0$ M"]),
 q("P", r"On diluting a weak acid solution, its degree of dissociation",
   r"increases", [r"decreases", r"remains constant", r"becomes zero"],
   [r"α = √(K/c): smaller c → larger α."]),
], tip=r"α = √(K/c) for a weak electrolyte; dilution increases α.")

write(T, "hsc-11-chemistry-ch12-chemical-equilibrium", "Chemical Equilibrium")
