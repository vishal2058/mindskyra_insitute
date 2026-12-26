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
C.bank('Green Chemistry and Nanochemistry', {'Nanomaterials': ('nano', '@nano'), 'Principles of green chemistry': ('green', '@atom'), 'Classification of nanomaterials': ('nano', '@nano')})
C.write()
