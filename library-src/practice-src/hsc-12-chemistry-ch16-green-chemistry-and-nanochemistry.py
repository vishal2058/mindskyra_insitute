#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 16 – Green Chemistry and Nanochemistry (MHT-CET PYQ practice)."""
from _chem12 import Chapter
C = Chapter('hsc-12-chemistry-ch16-green-chemistry-and-nanochemistry', 'Green Chemistry and Nanochemistry')
C.dsl(r"""
K green :: Green chemistry means designing products and processes that reduce or remove the use and formation of hazardous substances. It has 12 principles.
K atom :: Atom economy shows how much of the mass of all reactants ends up in the desired product. A high value means less waste.
K rearr :: In addition and rearrangement reactions all atoms of the reactants enter the product, so atom economy is 100%. In substitution and elimination some atoms leave as by-products.
K nano :: A nanomaterial has at least one dimension between 1 and 100 nm. Count how many dimensions are <b>larger</b> than 100 nm to get its type (0-D, 1-D, 2-D, 3-D).
K surf :: Smaller particles have a much larger surface area for the same mass. More atoms are on the surface, so reactivity, colour, melting point and strength change.
K tool :: Different instruments give different information about nanomaterials: size, shape, crystal structure or bonds.
K make :: Top-down: break a big piece into nanoparticles. Bottom-up: build nanoparticles from atoms or molecules (sol-gel is an example).

# green | Green Chemistry & Atom Economy
N <h4>The 12 principles in short</h4><ol><li>Prevent waste</li><li>Atom economy</li><li>Less hazardous synthesis</li><li>Safer chemicals</li><li>Safer solvents</li><li>Energy efficiency</li><li>Renewable raw materials</li><li>Fewer derivatives</li><li>Catalysis</li><li>Design for degradation</li><li>Real-time analysis for pollution</li><li>Safer chemistry to prevent accidents</li></ol><p>Paul Anastas and John Warner gave these principles. Paul T. Anastas is called the father of green chemistry.</p>
F Atom economy :: \dfrac{\text{formula mass of desired product}}{\text{sum of formula masses of all reactants}}\times100
F Addition, rearrangement :: 100\%\ \text{atom economy}
M Write the balanced equation.
M Find the mass of the desired product and of all reactants, with coefficients.
M Divide and multiply by 100.
T Atom economy is not the same as percentage yield. Yield compares with theory; atom economy looks at waste in the equation itself.
Q P | The atom economy for the formation of 1-bromobutane in {C4H9OH + NaBr + H2SO4 -> C4H9Br + NaHSO4 + H2O} is about (H 1, C 12, O 16, Na 23, S 32, Br 80)
= 49.8%
- 100% || 87.1% || 25.0%
c @atom
f $\dfrac{M(\text{product})}{\sum M(\text{reactants})}\times100$
> {C4H9Br}: $48+9+80=137$
> Reactants: {C4H9OH} $=74$, NaBr $=103$, {H2SO4} $=98$. Sum $=275$.
> Atom economy $=\dfrac{137}{275}\times100=49.8\%$. Half of the mass is waste, even if the yield is 100%.
Q P | Which type of reaction has 100% atom economy?
= Addition reaction
- Substitution reaction || Elimination reaction || Condensation with loss of water
c @rearr
> In an addition such as {C2H4 + H2 -> C2H6}, every atom goes into the product.
> In the other three a small molecule leaves as by-product.
Q P | Which of the following follows the principle of using renewable raw materials?
= Making plastic (PLA) from corn starch
- Making polythene from petroleum || Using benzene as a solvent || Using DDT as an insecticide
c @green
> Renewable raw materials can be grown again, like corn.
> Petroleum is non-renewable. Benzene and DDT are harmful chemicals.
Q P | Who is known as the father of green chemistry?
= Paul T. Anastas
- Richard Feynman || Norio Taniguchi || Alfred Werner
c @green
> Paul T. Anastas defined the field and gave its 12 principles with John C. Warner.
> Feynman is linked with nanotechnology and Werner with coordination compounds.
Q P | Using supercritical {CO2} in place of chlorinated solvents is an example of
= use of safer solvents
- atom economy || use of renewable feedstock || real-time analysis
c @green
> Chlorinated solvents such as {CCl4} are poisonous and harm the environment.
> {CO2} is non-toxic and easy to remove, so it is a safer solvent (principle 5).

# nano | Nanochemistry
N <table><tr><th>Type</th><th>Dimensions above 100 nm</th><th>Examples</th></tr><tr><td>0-D</td><td>None</td><td>Nanoparticles, quantum dots, nanoshells</td></tr><tr><td>1-D</td><td>One (length)</td><td>Nanowires, nanotubes, nanorods, fibres</td></tr><tr><td>2-D</td><td>Two (length, breadth)</td><td>Thin films, layers, coatings, graphene</td></tr></table>
N <h4>Instruments</h4><table><tr><th>Instrument</th><th>Gives</th></tr><tr><td>XRD</td><td>Crystal structure, particle size</td></tr><tr><td>SEM</td><td>Structure of the surface</td></tr><tr><td>TEM</td><td>Particle size and shape</td></tr><tr><td>FTIR</td><td>Functional groups, bonds</td></tr><tr><td>UV–visible</td><td>Preliminary confirmation of formation</td></tr></table>
N <h4>Uses</h4><p>{TiO2} and ZnO in sunscreen; silver nanoparticles in water purifiers (kill bacteria); carbon black in tyres; {SiO2} nanoparticles for water-repelling surfaces (lotus effect); gold nanoparticles in catalysis and medicine.</p>
F Nanoscale :: 1\ \text{to}\ 100\ \text{nm},\quad1\ \text{nm}=10^{-9}\ \text{m}
F Surface to volume (sphere) :: \dfrac{4\pi r^2}{\frac43\pi r^3}=\dfrac3r
T Dimension number = number of directions that are <b>not</b> nano. Particle 0, wire 1, film 2.
Q P | A carbon nanotube is an example of a
= one-dimensional nanostructure
- zero-dimensional nanostructure || two-dimensional nanostructure || three-dimensional nanostructure
c @nano
> Its diameter is in nanometres (two directions are nano), but its length is much larger.
> One direction is larger than 100 nm: 1-D.
Q P | Which instrument is used to find the particle size of a nanomaterial?
= Transmission electron microscope
- FTIR spectrophotometer || Polarimeter || Conductometer
c @tool
> TEM passes electrons through the sample and gives an image of single particles, so size can be measured.
> FTIR gives the functional groups. The other two do not study particle size.
Q P | If the radius of a spherical particle is reduced from 100 nm to 10 nm, its surface area to volume ratio becomes
= 10 times
- 100 times || 1/10 times || 1000 times
c @surf
f $\dfrac{\text{surface area}}{\text{volume}}=\dfrac3r$
> The ratio is inversely proportional to r.
> r becomes $\dfrac1{10}$, so the ratio becomes 10 times. This explains the high reactivity of nanoparticles.
Q P | Silver nanoparticles are used in water purifiers because they
= kill bacteria
- remove the hardness of water || add minerals || absorb UV light
c @surf
> Silver ions released from the large surface damage bacterial cells.
> So silver nanoparticles are used in filters, bandages and socks.
Q P | The sol-gel method of making nanoparticles is an example of
= the bottom-up approach
- the top-down approach || mechanical grinding || laser cutting of bulk metal
c @make
> In sol-gel, molecules of a precursor (metal alkoxide) hydrolyse and condense to build up particles.
> Building from small to big is bottom-up. Grinding and cutting go from big to small: top-down.
Q P | Nanoparticles used in sunscreen lotions to protect skin from UV rays are
= ZnO and {TiO2}
- Ag and Au || {SiO2} and Fe || Carbon black and Cu
c @surf
> Nano-sized ZnO and {TiO2} absorb and reflect UV light.
> They are so small that they do not leave a white layer on the skin.
""")
# ── more dated PYQs and practice sets ──
AE = r'$\%\text{ atom economy}=\dfrac{\text{formula mass of desired product}}{\text{sum of formula masses of reactants}}\times100$'
def ae(cd, p, r, txt_=''):
    v = p / r * 100; f = lambda x: f'{x:.1f}'.rstrip('0').rstrip('.') + '%'
    cand = [x for x in (100 - v, v / 2, v + 15, r / p * 50, v - 12) if 1 < x < 100 and abs(x - v) > 2]
    C.add('green', cd, txt_ or f'The desired product has formula mass {p} u and the sum of formula masses of the reactants is {r} u. The percentage atom economy is', f(v), [f(x) for x in cand[:3]], '@atom', AE, [f'Desired product = {p} u, reactants = {r} u.', f'$\\%=\\dfrac{{{p}}}{{{r}}}\\times100$', f'$={v:.1f}\\%$'])
for cd, p, r in [('260419M', 65, 130), ('240511M', 70, 140), ('230514M', 175, 225), ('230511E', 75, 225), ('220807E', 27, 36), ('220807M', 35, 45), ('210924E', 123, 246), ('P', 60, 80), ('P', 90, 150), ('P', 44, 110), ('P', 112, 140), ('P', 48, 160)]: ae(cd, p, r)
ae('250425M', 46, 120.5, 'Ethanol (46 u) is prepared from {C2H5Cl} (64.5 u) and KOH (56 u). The percentage atom economy is')
ae('250420M', 180, 240, 'Aspirin (180 u) is prepared from salicylic acid (138 u) and acetic anhydride (102 u). The percentage atom economy is')
ae('P', 137, 275, 'Butan-1-ol (74 u) + NaBr (103 u) + {H2SO4} (98 u) give 1-bromobutane (137 u). The percentage atom economy is')
def aeb(cd, q, val, steps, o): C.add('green', cd, q, f'{val} u', [f'{x} u' for x in o], '@atom', AE, steps)
aeb('250419M', 'The sum of formula masses of the reactants is 274 u and the atom economy is 50%. The formula mass of the product is', 137, [r'$50=\dfrac{M}{274}\times100$', r'$M=0.50\times274=137$ u'], [274, 548, 68.5])
aeb('220806E', 'A product of formula mass 54 u is formed with 75% atom economy. The sum of formula masses of the reactants is', 72, [r'$75=\dfrac{54}{R}\times100$', r'$R=\dfrac{54\times100}{75}=72$ u'], [40.5, 129, 108])
aeb('P', 'The atom economy is 80% and the reactants add up to 150 u. The formula mass of the product is', 120, [r'$M=0.80\times150=120$ u'], [187.5, 80, 30])
aeb('P', 'A product of 90 u is formed with 60% atom economy. The sum of formula masses of the reactants is', 150, [r'$R=\dfrac{90\times100}{60}=150$ u'], [54, 144, 120])
RT = {'100%': {'{C2H4 + H2 -> C2H6}': 'addition, nothing is lost: 100%', '{CH3CHO + HCN -> CH3CH(OH)CN}': 'addition, nothing is lost: 100%', '{C2H4 + Br2 -> C2H4Br2}': 'addition, nothing is lost: 100%'}, 'less': {'{CH3Cl + NaOH -> CH3OH + NaCl}': 'NaCl is waste', '{C2H5Br + KOH -> C2H4 + KBr + H2O}': 'KBr and {H2O} are waste', '{CH4 + Cl2 -> CH3Cl + HCl}': 'HCl is waste', '{C2H5OH + SOCl2 -> C2H5Cl + SO2 + HCl}': '{SO2} and HCl are waste'}}
C.pick('green', 'Which reaction has 100% atom economy?', RT, '100%', '@atom', codes='240510E', extra=2)
C.add('green', '210922M', 'Atom economy is calculated as', '(formula mass of desired product ÷ sum of formula masses of reactants) × 100', ['(actual yield ÷ theoretical yield) × 100', '(formula mass of waste ÷ formula mass of product) × 100', '(sum of formula masses of reactants ÷ formula mass of product) × 100'], '@atom', None, ['Atom economy compares useful atoms with all atoms used.', 'Actual ÷ theoretical is percentage yield, not atom economy.'])
PR = {'treating a disease with fewer protecting-group steps in a synthesis'.replace('treating a disease with fewer protecting-group steps in a synthesis', 'avoiding protecting groups in a synthesis'): ('Reduce derivatives', 'Protection and deprotection add steps and waste.'), 'using sugar cane instead of petroleum as raw material': ('Use renewable feedstocks', 'Plants grow again, petroleum does not.'), 'using a catalyst in place of a large amount of reagent': ('Use of catalysis', 'A catalyst is used again and again.'), 'running a reaction at room temperature and pressure': ('Design for energy efficiency', 'No heating or high pressure is needed.'), 'making a plastic that breaks down after use': ('Design for degradation', 'It does not stay in soil and water.'), 'using water or supercritical {CO2} in place of benzene': ('Safer solvents and auxiliaries', 'Benzene is toxic, water and {CO2} are not.'), 'designing a process in which no waste is formed': ('Prevention of waste', 'It is better to prevent waste than to clean it.')}
C.ask('green', 'Which principle of green chemistry is followed in @?', PR, '@green', codes={'avoiding protecting groups in a synthesis': '250505E 250423M', 'using sugar cane instead of petroleum as raw material': '250421M'})
GS = {'green': {'Water': 'safe and cheap', 'Supercritical {CO2}': 'non-toxic and can be used again', 'Ionic liquids': 'do not evaporate'}, 'not': {'Benzene': 'causes cancer', 'Carbon tetrachloride': 'damages the liver and ozone', 'Chloroform': 'toxic', 'Toluene': 'toxic vapour', 'Dichloromethane': 'toxic and volatile'}}
C.pick('green', 'Which of the following is a green solvent?', GS, 'green', '@green', codes='260515M 250422M 240509M', extra=1); C.pick('green', 'Which solvent helps to avoid pollution?', GS, 'green', '@green', codes='250419E')
NP = {'n': {'Use of more reagents than needed': 'it makes waste', 'Production of more waste': 'against prevention of waste', 'Use of non-renewable raw materials': 'against renewable feedstocks', 'Use of toxic solvents': 'against safer solvents', 'High energy consumption': 'against energy efficiency'}, 'y': {'Prevention of waste': 'a principle', 'Atom economy': 'a principle', 'Use of catalysts': 'a principle', 'Design for degradation': 'a principle', 'Safer solvents': 'a principle', 'Use of renewable feedstocks': 'a principle'}}
C.pick('green', 'Which is NOT a principle of green chemistry?', NP, 'n', '@green', codes='220806M 240503M 230510M 220811M', extra=1); C.pick('green', 'Which is a principle of green chemistry?', NP, 'y', '@green', codes='260519M', extra=3)
for cd in ('250505E', '250421M'): C.add('green', cd, 'Which gas is responsible for depletion of the ozone layer?', 'Chlorofluorocarbon (CFC)', ['Nitrogen', 'Helium', 'Water vapour'], 'CFCs give chlorine radicals in ultraviolet light. One radical destroys many ozone molecules. NO also destroys ozone.', None, ['{Cl + O3 -> ClO + O2}', 'The chlorine radical is formed again and repeats the reaction.'])
for cd, q, r_, w, c, s in [('260520M', 'The ozone layer protects life by', 'absorbing harmful ultraviolet rays', ['absorbing visible light', 'supplying oxygen for breathing', 'stopping rain'], '@green', ['Ozone in the stratosphere absorbs UV radiation from the Sun.', 'UV can cause skin cancer and eye damage.']), ('260411M', 'Which substance can replace chlorinated solvents in dry cleaning?', 'Liquid {CO2} with a detergent', ['Tetrachloroethene', 'Benzene', 'Chloroform'], '@green', ['Tetrachloroethene is a suspected cancer-causing agent and pollutes ground water.', 'Liquid {CO2} is safe and can be collected again.']), ('240504M', 'In the green method, adipic acid is made from', 'glucose', ['benzene', 'phenol', 'toluene'], '@green', ['The old method starts from benzene, which causes cancer.', 'Glucose is renewable and safe.'])]: C.add('green', cd, q, r_, w, c, None, s)
ND = {'0-D': {'Nanoparticles': 'all three dimensions below 100 nm: 0-D', 'Quantum dots': 'all three dimensions below 100 nm: 0-D', 'Nanoshells': 'all three dimensions below 100 nm: 0-D'}, '1-D': {'Nanowires': 'two dimensions below 100 nm: 1-D', 'Nanotubes': 'two dimensions below 100 nm: 1-D', 'Nanorods': 'two dimensions below 100 nm: 1-D'}, '2-D': {'Thin films': 'one dimension below 100 nm: 2-D', 'Nanolayers': 'one dimension below 100 nm: 2-D', 'Nanocoatings': 'one dimension below 100 nm: 2-D'}}
nm = {'0-D': 'zero', '1-D': 'one', '2-D': 'two'}
for t, cd in [('0-D', '240504E 230512M'), ('1-D', '240516M 240511E'), ('2-D', '230514E 220808M')]: C.pick('nano', f'Which is an example of a {nm[t]}-dimensional ({t}) nanomaterial?', ND, t, '@nano', codes=cd, extra=3)
for q, t, cd in [('all three dimensions', '0-D', '260411E'), ('two dimensions', '1-D', '240502E'), ('only one dimension', '2-D', '260420E')]:
    C.pick('nano', f'Which nanomaterial has {q} in the nanoscale (below 100 nm)?', ND, t, '@nano', codes=cd, extra=2)
    C.add('nano', 'P', f'A nanomaterial with {q} below 100 nm is called', f'{t} nanomaterial', [f'{x} nanomaterial' for x in ('0-D', '1-D', '2-D', '3-D') if x != t], '@nano', None, ['The number before D counts the dimensions that are NOT in the nanoscale.', f'{q.capitalize()} below 100 nm leaves {t[0]}: {t}.'])
TO = {'the preliminary confirmation that nanoparticles have formed': ('UV–visible spectroscopy', 'The colour and absorption change when nanoparticles form.', '240502M'), 'the particle size and crystal structure': ('X-ray diffraction (XRD)', 'The width of the peaks gives the particle size.', '250426E'), 'the surface structure (morphology)': ('Scanning electron microscopy (SEM)', 'Electrons scan the surface.', 'P'), 'the size and shape of single particles with electrons passing through': ('Transmission electron microscopy (TEM)', 'Electrons pass through a thin sample.', 'P'), 'the functional groups on nanoparticles': ('FT-IR spectroscopy', 'Bonds absorb infrared at their own frequencies.', 'P')}
C.ask('nano', 'Which technique is used to find @?', {k: v[:2] for k, v in TO.items()}, '@tool', codes={k: v[2] for k, v in TO.items()})
AP = {'silver nanoparticles': ('Removing bacteria such as E. coli from water', 'Silver kills bacteria.', '250420E'), 'titanium dioxide and zinc oxide nanoparticles': ('Sunscreen lotions', 'They absorb UV and look clear on the skin.', '210921M'), 'carbon black nanoparticles': ('Car tyres', 'They make rubber stronger and last longer.', 'P'), 'gold nanoparticles': ('Finding and treating cancer', 'They carry drugs and absorb light.', 'P')}
C.ask('nano', 'An important use of @ is', {k: v[:2] for k, v in AP.items()}, 'Nanoparticles have a very large surface area, so a small amount does a lot of work.', codes={k: v[2] for k, v in AP.items()})
for i, (a, b) in enumerate([('10 nm', '1.0 × 10⁻⁸ m'), ('50 nm', '5.0 × 10⁻⁸ m'), ('1 nm', '1.0 × 10⁻⁹ m')]): C.add('nano', 'P', f'A particle of size {a} has size in metres', b, [b.replace('⁻⁸', '⁻⁷').replace('⁻⁹', '⁻¹⁰'), b.replace('⁻⁸', '⁻¹¹').replace('⁻⁹', '⁻⁶'), b.replace('⁻⁸', '⁻⁶').replace('⁻⁹', '⁻¹²')], '@nano', r'$1\ \text{nm}=10^{-9}\ \text{m}$', [f'{a} $={a.split()[0]}\\times10^{{-9}}$ m', f'= {b}'])
# ── end of sets ──
C.bank('Green Chemistry and Nanochemistry', {'Nanomaterials': ('nano', '@nano'), 'Principles of green chemistry': ('green', '@atom'), 'Classification of nanomaterials': ('nano', '@nano')})
C.write()
