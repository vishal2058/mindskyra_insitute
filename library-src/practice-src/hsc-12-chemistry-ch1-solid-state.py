#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 1 – Solid State (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from math import pi, sqrt
from _chem12 import Chapter, n
C = Chapter('hsc-12-chemistry-ch1-solid-state', 'Solid State')
NA = 6.022e23
C.dsl(r"""
K iso :: Crystalline solids have long-range order, a sharp melting point and are anisotropic (properties differ with direction). Amorphous solids have only short-range order, soften over a range and are isotropic.
K class :: Look at what holds the particles together: ions → ionic; a giant network of covalent bonds → covalent; positive ions in a sea of electrons → metallic; separate molecules held by weak forces → molecular.
K poly :: Isomorphism: two different substances with the same crystal structure and the same atomic ratio. Polymorphism: one substance existing in more than one crystal structure.
K lattice :: There are 7 crystal systems. Allowing extra particles at the body centre, face centres or base centres gives 14 Bravais lattices in all.
K count :: A particle at a corner is shared by 8 cells (counts 1/8), on a face by 2 cells (counts 1/2), at the body centre by only 1 cell (counts 1).
K touch :: In a unit cell the nearest particles touch each other. Find the line along which they touch, write its length in terms of $r$, and link it to the edge $a$ with Pythagoras.
K dens :: Density of the crystal = density of one unit cell = (mass of the particles in one cell) ÷ (volume of one cell). The mass of one particle is $M/N_A$.
K cells :: Mass of one unit cell $=\rho a^3$. So number of unit cells = given mass ÷ $\rho a^3$, and number of atoms = $n$ × number of unit cells.
K pack :: Particles are spheres, so they cannot fill the whole cell. Filled part: simple cubic 52.36%, bcc 68%, fcc/hcp 74%. The empty rest is the void volume.
K void :: For N close-packed particles there are N octahedral voids and 2N tetrahedral voids. A tetrahedral void is surrounded by 4 spheres, an octahedral void by 6.
K form :: Take N particles forming the ccp/hcp lattice. Count the other atoms from the fraction of voids they fill (tetrahedral = 2N, octahedral = N) and simplify the ratio.
K defect :: Schottky: equal numbers of cations and anions are missing, so density falls. Frenkel: the smaller ion shifts to an interstitial site, so density stays the same. Both keep the crystal electrically neutral.
K mag :: Unpaired electrons make a substance magnetic. All paired → diamagnetic (weakly repelled). Some unpaired → paramagnetic (weakly attracted). Domains all aligned → ferromagnetic (strongly attracted).
K dope :: Group 14 elements (Si, Ge) have 4 valence electrons. A group 15 dopant adds an extra electron (n-type); a group 13 dopant leaves a hole (p-type).

# types | Types of Solids, Isomorphism & Polymorphism
N <h4>Crystalline and amorphous</h4><ul><li><b>Crystalline:</b> regular long-range order, sharp melting point, <b>anisotropic</b> (NaCl, ice, graphite, diamond).</li><li><b>Amorphous:</b> no long-range order, softens gradually, <b>isotropic</b> (glass, rubber, plastic, tar, butter).</li></ul>
N <h4>Four types of crystalline solids</h4><table><tr><th>Type</th><th>Particles and force</th><th>Examples</th></tr><tr><td>Ionic</td><td>Ions; electrostatic</td><td>NaCl, {CaF2}, ZnS</td></tr><tr><td>Covalent network</td><td>Atoms; covalent bonds</td><td>Diamond, {SiO2}, SiC, BN</td></tr><tr><td>Molecular</td><td>Molecules; van der Waals or H-bonds</td><td>{I2}, {CO2}, ice, camphor</td></tr><tr><td>Metallic</td><td>Cations in an electron sea</td><td>Cu, Fe, Na</td></tr></table>
N <h4>Isomorphous pairs to remember</h4><p>NaF and MgO (1 : 1); {NaNO3} and {CaCO3} (1 : 1 : 3); {K2SO4} and {K2SeO4} (2 : 1 : 4). <b>NaCl and KCl are not isomorphous.</b> Polymorphs: calcite and aragonite ({CaCO3}); quartz, tridymite and cristobalite ({SiO2}).</p>
F Isomorphism :: \text{same structure + same atomic ratio}
F Polymorphism :: \text{one substance, many structures}
T “Isotropic” in the question means look for the amorphous solid (glass). “Anisotropic” means look for a crystalline solid.
Q 260514E | Which of the following substances is anisotropic?
= Sodium chloride
- Glass || Rubber || Plastic
c @iso
> Glass, rubber and plastic are amorphous: their particles have no long-range order.
> So their properties are the same in every direction, which means they are isotropic.
> Sodium chloride is crystalline. The arrangement of ions differs along different directions, so its properties also differ: it is anisotropic.
! Do not mix the words: “iso” = same in all directions, “aniso” = not the same.
Q 260415E | Which of the following is a covalent (network) crystal?
= Diamond
- Ice || Potassium chloride || Copper
c @class
> Ice is made of separate {H2O} molecules joined by hydrogen bonds: molecular.
> KCl is made of {K+} and {Cl-} ions: ionic. Copper is metallic.
> In diamond every carbon is covalently bonded to 4 others in a giant network: covalent crystal.
Q 260514M | Which of the following pairs of compounds is isomorphous?
= NaF and MgO
- NaCl and KCl || Calcite and aragonite || Quartz and cristobalite
c @poly
> Check the atomic ratio of NaF (1 : 1) and MgO (1 : 1): same ratio, and both have the same crystal structure. They are isomorphous.
> Calcite/aragonite are both {CaCO3} and quartz/cristobalite are both {SiO2}. One substance in two forms is polymorphism.
> NaCl and KCl have the same ratio but do not form the same crystal structure according to the State Board textbook.
! Same ratio alone is not enough; the crystal structure must match too.
Q 250423M | Which of the following pairs exhibits isomorphism?
= Sodium nitrate and calcium carbonate
- Calcite and aragonite || α-Quartz and cristobalite || Diamond and fullerene
c @poly
> {NaNO3} has the ratio 1 : 1 : 3 and {CaCO3} also has 1 : 1 : 3, with the same crystal structure: isomorphous.
> Calcite/aragonite and quartz/cristobalite are polymorphs of one compound.
> Diamond and fullerene are two forms of one element (carbon): allotropes.
Q 260417M | Which of the following is NOT a polymorphic form of silica?
= Aragonite
- α-Quartz || Tridymite || Cristobalite
c @poly
> Silica is {SiO2}. Its common polymorphs are quartz, tridymite and cristobalite.
> Aragonite is a form of calcium carbonate, {CaCO3}, so it is not silica at all.

# cells | Crystal Systems, Unit Cells & Coordination Number
N <h4>Seven crystal systems, 14 Bravais lattices</h4><table><tr><th>System</th><th>Number of unit cells</th></tr><tr><td>Cubic</td><td>3 (simple, bcc, fcc)</td></tr><tr><td>Orthorhombic</td><td>4 (simple, body, face, base centred)</td></tr><tr><td>Tetragonal</td><td>2 (simple, body centred)</td></tr><tr><td>Monoclinic</td><td>2 (simple, base centred)</td></tr><tr><td>Rhombohedral, triclinic, hexagonal</td><td>1 each</td></tr></table>
N <h4>Counting the particles in one cell</h4><p>Corner = 1/8, face centre = 1/2, body centre = 1. This gives the number that every numerical in this chapter needs:</p><table><tr><th>Cell</th><th>Particles, n</th><th>Coordination no.</th><th>Examples</th></tr><tr><td>Simple cubic</td><td>1</td><td>6</td><td>Polonium</td></tr><tr><td>bcc</td><td>2</td><td>8</td><td>Na, K, Fe, W</td></tr><tr><td>fcc / ccp</td><td>4</td><td>12</td><td>Cu, Ag, Au, Al</td></tr><tr><td>hcp</td><td>6</td><td>12</td><td>Mg, Zn, Cd</td></tr></table>
F Simple cubic :: n=8\times\tfrac18=1
F bcc :: n=8\times\tfrac18+1=2
F fcc :: n=8\times\tfrac18+6\times\tfrac12=4
F Base-centred :: n=8\times\tfrac18+2\times\tfrac12=2
T Learn n = 1, 2, 4 for simple, bcc, fcc. Almost half the marks of this chapter start from this one number.
Q 260515E | How many atoms per unit cell are contributed only by the particles at the face centres of an fcc unit cell?
= 3
- 4 || 1 || 6
c @count
f $\text{Contribution}=\text{number of face particles}\times\dfrac12$
> A cube has 6 faces, and an fcc cell has one particle at the centre of each face, so there are 6 face particles.
> Each face is shared by 2 cells, so each face particle counts 1/2.
> Contribution $=6\times\dfrac12=3$ atoms.
! 4 is the total for the fcc cell (3 from faces + 1 from corners). The question asks for faces only.
Q 260416E | What is the total contribution of the corner particles to a bcc unit cell?
= 1
- 2 || 8 || 4
c @count
f $\text{Contribution}=8\times\dfrac18$
> A cube has 8 corners, each with one particle.
> Every corner is shared by 8 neighbouring cubes, so each counts 1/8.
> Contribution $=8\times\dfrac18=1$.
! 2 is the total of the bcc cell, which includes the body-centre particle.
Q 260418E | A particle at a face centre of an fcc unit cell is shared by how many unit cells?
= 2
- 1 || 4 || 8
c @count
> A face is the common wall between two cubes that lie next to each other.
> So a particle at the centre of this wall belongs half to each cube: it is shared by 2 cells.
Q 260418M | How many Bravais lattices (types of unit cell) does the orthorhombic system have?
= 4
- 3 || 2 || 1
c @lattice
> Recall the split: cubic 3, orthorhombic 4, tetragonal 2, monoclinic 2, and rhombohedral, triclinic, hexagonal 1 each. The total is 14.
> The orthorhombic system is the only one that has all four types: simple, body-centred, face-centred and base-centred.
Q 260512E | How many types of unit cell are possible in the tetragonal crystal system?
= 2
- 1 || 3 || 4
c @lattice
> The tetragonal system has $a=b\neq c$ with all angles $90^\circ$.
> Only two arrangements are possible for it: simple and body-centred. So the answer is 2.
Q 240504E | How many distinct types of unit cell exist for the triclinic system?
= 1
- 2 || 3 || 4
c @lattice
> The triclinic system is the least symmetrical: $a\neq b\neq c$ and $\alpha\neq\beta\neq\gamma$.
> It has only the simple (primitive) unit cell, so the number is 1.
Q 240511E | Which type of unit cell is common to all seven crystal systems?
= Simple (primitive)
- Body-centred || Face-centred || Base-centred
c @lattice
> Every crystal system must have a unit cell with particles at least at the corners.
> A cell with particles only at the corners is the simple or primitive cell, so all seven systems have it.
Q 240516E | What is the total number of particles in a base-centred unit cell?
= 2
- 1 || 4 || 3
c @count
f $n=8\times\dfrac18+2\times\dfrac12$
> Corners: $8\times\dfrac18=1$ particle.
> A base-centred cell also has particles at the centres of only two opposite faces: $2\times\dfrac12=1$ particle.
> Total $=1+1=2$.
Q 260512M | What is the maximum number of nearest neighbours of a particle in a hexagonal close-packed (hcp) structure?
= 12
- 6 || 8 || 4
c The coordination number is the number of nearest particles that touch a given particle.
> In its own layer a sphere touches 6 others.
> It also touches 3 spheres in the layer above and 3 in the layer below.
> Total $=6+3+3=12$.
Q 260416E | What is the coordination number of silver in its crystal?
= 12
- 8 || 6 || 4
c First recall the unit cell of the metal, then its coordination number. fcc (ccp) and hcp are close packed, with coordination number 12.
> Silver, like copper and gold, crystallises in the fcc (ccp) structure.
> In fcc each atom touches 12 nearest atoms, so the coordination number is 12.

# radius | Edge Length, Radius, Density & Number of Atoms
N <h4>Where do the spheres touch?</h4><ul><li><b>Simple cubic:</b> along the edge, so $a=2r$.</li><li><b>bcc:</b> along the body diagonal, whose length is $\sqrt3a$. It holds $r+2r+r=4r$, so $\sqrt3a=4r$.</li><li><b>fcc:</b> along the face diagonal, whose length is $\sqrt2a$. It holds $4r$, so $\sqrt2a=4r$.</li></ul>
N <h4>Density in one line</h4><p>A cell holds $n$ particles, each of mass $M/N_A$, in a volume $a^3$. Divide mass by volume and you get $\rho=\dfrac{nM}{a^3N_A}$. Many CET questions give you $\rho a^3$ or $a^3N_A$ directly, so do not calculate them again.</p>
F Simple cubic :: a=2r
F bcc :: r=\dfrac{\sqrt3}{4}a=0.433a
F fcc :: r=\dfrac{a}{2\sqrt2}=0.3535a
F Density :: \rho=\dfrac{nM}{a^3N_A}
F Unit cells in mass x :: \dfrac{x}{\rho a^3}
F Atoms in mass x :: \dfrac{x\,n}{\rho a^3}=\dfrac{x\,N_A}{M}
M Write the type of cell and its n (1, 2 or 4).
M Convert the edge to cm if density is in g cm⁻³: $1\ \text{pm}=10^{-10}\ \text{cm}$, $1\ \text{Å}=10^{-8}\ \text{cm}$.
M Write the formula with the unknown alone on the left side.
M Put in the values, handle the powers of 10 separately, and check the unit.
T For fcc use $r=0.3535a$, for bcc $r=0.433a$. Two multiplications save a minute each.
Q 260515M | Which relation between the radius r of a particle and the edge length a is correct for a bcc unit cell?
= $r=\dfrac{\sqrt3}{4}a$
- $r=\dfrac{a}{2}$ || $r=\dfrac{a}{2\sqrt2}$ || $r=\dfrac{\sqrt3}{2}a$
c @touch
f $\text{Body diagonal}=\sqrt3a=4r$
> In bcc the corner particles touch the particle at the body centre, along the body diagonal.
> By Pythagoras the face diagonal is $\sqrt{a^2+a^2}=\sqrt2a$, and the body diagonal is $\sqrt{(\sqrt2a)^2+a^2}=\sqrt3a$.
> The diagonal holds radius + diameter + radius $=r+2r+r=4r$.
> So $4r=\sqrt3a$, which gives $r=\dfrac{\sqrt3}{4}a$.
! $a/(2\sqrt2)$ belongs to fcc and $a/2$ to simple cubic.

# packing | Packing Efficiency, Particle Volume & Void Volume
N <p>Particles are spheres of volume $\dfrac43\pi r^3$. Put $r$ in terms of $a$ and you get the volume of the particles in terms of the cell volume. Divide by the cell volume and you get the <b>packing efficiency</b>.</p><table><tr><th>Cell</th><th>Volume of one particle</th><th>Total filled</th><th>Void</th></tr><tr><td>Simple cubic</td><td>$\pi a^3/6$</td><td>52.36%</td><td>47.64%</td></tr><tr><td>bcc</td><td>$\sqrt3\pi a^3/16$</td><td>68%</td><td>32%</td></tr><tr><td>fcc</td><td>$\sqrt2\pi a^3/24$</td><td>74%</td><td>26%</td></tr></table>
F Packing efficiency :: \dfrac{n\times\frac43\pi r^3}{a^3}\times100
F Void volume :: V_{\text{void}}=a^3\times(1-\text{packing fraction})
F Simple / bcc / fcc void :: 47.64\%\ /\ 32\%\ /\ 26\%
M Get the cell volume $a^3$ first (from the edge, or from the radius).
M Multiply by the filled fraction for “occupied volume”, or by the void fraction for “empty volume”.
M For the volume of <b>one</b> particle divide the occupied volume by n, or use $\frac43\pi r^3$.
T Read the last words of the question: total volume, occupied volume, volume of one particle and void volume are four different answers.
Q 240515E | What is the volume of one particle in a bcc unit cell of edge a?
= $\dfrac{\sqrt3\pi a^3}{16}$
- $\dfrac{\sqrt3\pi a^3}{8}$ || $\dfrac{\pi a^3}{6}$ || $\dfrac{\sqrt2\pi a^3}{24}$
c A particle is a sphere. In bcc its radius is $r=\dfrac{\sqrt3}{4}a$ because spheres touch along the body diagonal.
f $V=\dfrac43\pi r^3$
> Put $r=\dfrac{\sqrt3}{4}a$: $V=\dfrac43\pi\left(\dfrac{\sqrt3a}{4}\right)^3$
> Cube the bracket: $\left(\dfrac{\sqrt3a}{4}\right)^3=\dfrac{3\sqrt3a^3}{64}$
> $V=\dfrac43\pi\times\dfrac{3\sqrt3a^3}{64}=\dfrac{\sqrt3\pi a^3}{16}$
! $\sqrt3\pi a^3/8$ is the volume of <b>both</b> particles of the bcc cell.

# voids | Voids & Formula of Ionic Compounds
N <p>When spheres are close packed, small gaps are left between them.</p><ul><li><b>Tetrahedral void:</b> gap between 4 spheres. Number = 2N.</li><li><b>Octahedral void:</b> gap between 6 spheres. Number = N.</li></ul><p>In an ionic solid the bigger ions (usually anions) form the ccp or hcp lattice and the smaller ions sit in some of the voids. The fraction filled gives the formula.</p>
F Octahedral voids :: N
F Tetrahedral voids :: 2N
F In 1 mole of hcp/ccp solid :: \text{octahedral}=N_A,\quad\text{tetrahedral}=2N_A
M Let the lattice-forming atoms be N.
M Atoms in tetrahedral voids = fraction × 2N. Atoms in octahedral voids = fraction × N.
M Write the ratio, cancel N, and multiply up to whole numbers.
T Tetrahedral = Two N. Octahedral = One N.
Q 260419E | Anions form an hcp lattice and cations occupy half of the tetrahedral voids. What is the formula of the compound? (cation = M, anion = X)
= MX
- {M2X} || {MX2} || {M2X3}
c @form
f $\text{Tetrahedral voids}=2N$
> Let the number of anions X be N.
> Tetrahedral voids $=2N$. Half are filled, so cations M $=\dfrac12\times2N=N$.
> Ratio M : X = N : N = 1 : 1, so the formula is MX.
Q 260413E | Element Y forms an fcc lattice and element X occupies one-third of the tetrahedral voids. What is the formula of the compound?
= {X2Y3}
- {XY3} || {X3Y2} || XY
c @form
f $\text{Tetrahedral voids}=2N$
> Let atoms of Y = N.
> Atoms of X $=\dfrac13\times2N=\dfrac{2N}{3}$.
> X : Y $=\dfrac23:1=2:3$ (multiply both sides by 3).
> Formula: {X2Y3}.
! Using N instead of 2N for tetrahedral voids gives {XY3}, which is the wrong option waiting for you.
Q 260512M | In a compound {A_xB_y}, B forms a ccp lattice and A occupies one-third of the tetrahedral voids. The value of x + y is
= 5
- 4 || 3 || 2
c @form
f $\text{Tetrahedral voids}=2N$
> Let B = N, so tetrahedral voids = 2N.
> A $=\dfrac13\times2N=\dfrac{2N}{3}$, so A : B = 2 : 3 and the formula is {A2B3}.
> $x+y=2+3=5$.
Q 260514E | In a crystal, B atoms form an hcp lattice and A atoms occupy two-thirds of the octahedral voids. The formula is
= {A2B3}
- {A3B2} || {A4B3} || {AB2}
c @form
f $\text{Octahedral voids}=N$
> Let B = N. Octahedral voids = N.
> A $=\dfrac23N$, so A : B $=\dfrac23:1=2:3$.
> Formula: {A2B3}.
! {A4B3} comes from using 2N. That is for tetrahedral voids.
Q 260515M | In a ccp arrangement of oxide ions, A occupies 1/8 of the tetrahedral voids and B occupies 1/4 of the octahedral voids. The formula of the oxide is
= {ABO4}
- {AB2O4} || {A2BO4} || {ABO2}
c @form
f $\text{Tetrahedral}=2N,\quad\text{octahedral}=N$
> Let {O^2-} = N.
> A $=\dfrac18\times2N=\dfrac N4$.
> B $=\dfrac14\times N=\dfrac N4$.
> A : B : O $=\dfrac14:\dfrac14:1=1:1:4$, so the formula is {ABO4}.
Q 260513M | Cations X occupy all the octahedral voids of a ccp lattice of anions Y. The formula of the compound is
= XY
- {X2Y} || {XY2} || {X2Y3}
c @form
f $\text{Octahedral voids}=N$
> Let Y = N. Octahedral voids = N and all are filled, so X = N.
> X : Y = 1 : 1, so the formula is XY. Sodium chloride has this structure.
Q 260416M | How many tetrahedral holes are present per sphere in an fcc (ccp) structure?
= 2
- 1 || 4 || 8
c @void
> N close-packed spheres have 2N tetrahedral voids.
> Per sphere: $\dfrac{2N}{N}=2$.
! 8 is the number of tetrahedral voids per fcc unit cell (4 spheres × 2).

# defects | Crystal Defects
N <h4>Point defects</h4><ul><li><b>Schottky:</b> equal cations and anions missing. Density decreases. Seen when ions have nearly equal size and high coordination number: NaCl, KCl, AgBr, CsCl.</li><li><b>Frenkel:</b> the smaller ion leaves its place and sits in an interstitial site. Density unchanged. Seen when ions differ a lot in size: ZnS, AgCl, AgBr, AgI, {CaF2}.</li><li><b>Impurity:</b> foreign atoms. Brass (Zn replaces Cu) is <b>substitutional</b>; steel (small C atoms in the gaps of Fe) is <b>interstitial</b>.</li></ul><p><b>AgBr shows both</b> Schottky and Frenkel defects.</p>
F Schottky :: \text{ions missing}\Rightarrow\rho\ \text{decreases}
F Frenkel :: \text{ion shifted}\Rightarrow\rho\ \text{unchanged}
T Schottky = Sent out (density falls). Frenkel = Found nearby (density same).
Q 260420E | Which of the following defects is observed in steel?
= Interstitial impurity defect
- Substitutional impurity defect || Schottky defect || Frenkel defect
c Impurity atoms can either replace the host atoms (substitutional, needs similar size) or fit in the gaps between them (interstitial, needs a very small atom).
> Steel is iron with a little carbon.
> A carbon atom is much smaller than an iron atom, so it fits into the gaps of the iron lattice.
> So the defect is interstitial impurity defect.
! Brass is the example of substitutional impurity: Zn and Cu atoms have similar sizes.
Q 260419E | Which statement about the Schottky defect is true?
= It decreases the density of the crystal
- It is seen when cation and anion differ greatly in size || Ions move to interstitial positions || The crystal loses its electrical neutrality
c @defect
> In a Schottky defect ions leave the crystal in pairs, so mass falls but volume stays almost the same. Density decreases: true.
> It needs ions of nearly <b>equal</b> size, so the first wrong option describes Frenkel. Moving to interstitial positions is also Frenkel.
> Equal positive and negative charges leave together, so neutrality is kept.
Q 260519E | Which of the following salts does NOT show Frenkel defect?
= KCl
- AgCl || ZnS || AgI
c @defect
> A Frenkel defect needs a small cation and a much larger anion, so that the cation can slip into a gap. {Ag+} and {Zn^2+} are small, so AgCl, AgI and ZnS show it.
> {K+} and {Cl-} are of nearly equal size and {K+} is too big for the gaps, so KCl shows the Schottky defect.
Q 260519M | Which statement about the Frenkel defect is correct?
= The density of the crystal does not change
- Equal numbers of cations and anions are missing || It is shown by NaCl and KCl || The larger anion usually leaves its place in AgCl
c @defect
> The ion only shifts from its lattice site to an interstitial site inside the same crystal.
> Mass and volume stay the same, so density does not change.
> Missing pairs (NaCl, KCl) is the Schottky defect. In AgCl it is the smaller {Ag+} ion that shifts.

# electric | Magnetic & Electrical Properties
N <ul><li><b>Diamagnetic:</b> all electrons paired; weakly repelled ({N2}, {F2}, NaCl, {H2O}, benzene).</li><li><b>Paramagnetic:</b> unpaired electrons; weakly attracted ({O2}, {Cu^2+}, {Fe^3+}).</li><li><b>Ferromagnetic:</b> strongly attracted, can become permanent magnets (Fe, Co, Ni, Gd, {CrO2}).</li></ul>
N <h4>Semiconductors</h4><p><b>n-type:</b> Si or Ge + group 15 (P, As, Sb). <b>p-type:</b> Si or Ge + group 13 (B, Al, Ga, In). Conductivity of a semiconductor <b>increases</b> with temperature; that of a metal decreases.</p>
F n-type :: \text{group 14 + group 15 dopant}\Rightarrow\text{extra }e^-
F p-type :: \text{group 14 + group 13 dopant}\Rightarrow\text{hole}
T n for negative (extra electron, group 15). p for positive (hole, group 13).
Q 260520M | Which of the following is diamagnetic?
= {N2}
- {O2} || {Fe^3+} || {Cu^2+}
c @mag
> {O2} has 2 unpaired electrons in its antibonding π* orbitals: paramagnetic.
> {Fe^3+} is $3d^5$ (5 unpaired) and {Cu^2+} is $3d^9$ (1 unpaired): paramagnetic.
> {N2} has all its electrons paired, so it is diamagnetic.
Q 260519E | Which of the following is a ferromagnetic substance?
= {CrO2}
- {O2} || NaCl || {H2O}
c @mag
> {O2} is only paramagnetic. NaCl and {H2O} have all electrons paired: diamagnetic.
> {CrO2} has domains that stay aligned even after the field is removed: ferromagnetic. That is why it was used in recording tapes.
Q 260417E | Which element should be added to germanium to get an n-type semiconductor?
= Arsenic
- Gallium || Indium || Aluminium
c @dope
> Germanium has 4 valence electrons.
> Gallium, indium and aluminium are in group 13 (3 valence electrons), so they create holes: p-type.
> Arsenic is in group 15 (5 valence electrons). Four are used in bonding and the fifth is free to move: n-type.
Q 240511M | An n-type semiconductor is formed when
= silicon is doped with phosphorus
- silicon is doped with boron || germanium is doped with boron || germanium is doped with aluminium
c @dope
> Boron and aluminium are group 13 elements: they give p-type.
> Phosphorus is a group 15 element. It has one electron more than silicon, and this extra electron carries the current: n-type.
""")
Z = {'simple cubic': 1, 'bcc': 2, 'fcc': 4}
R = {'simple cubic': (.5, r'r=\dfrac a2', 'edge'), 'bcc': (sqrt(3) / 4, r'r=\dfrac{\sqrt3}{4}a=0.433a', 'body diagonal'), 'fcc': (1 / (2 * sqrt(2)), r'r=\dfrac{a}{2\sqrt2}=0.3535a', 'face diagonal')}
FILL = {'simple cubic': pi / 6, 'bcc': .68, 'fcc': .74}
VOID = {'simple cubic': .4764, 'bcc': .32, 'fcc': .26}
def other(cell): return [c for c in Z if c != cell]

# radius from edge / edge from radius
for codes, q, cell, a in [('260519M', 'A metal forms an fcc unit cell of edge length 200 pm. Calculate the radius of its atom.', 'fcc', 200),
                          ('260513E', 'Copper crystallises in an fcc structure with edge length 361 pm. What is the radius of a copper atom?', 'fcc', 361),
                          ('260419M', 'Gold crystallises in an fcc lattice with edge length 408 pm. Calculate the atomic radius of gold.', 'fcc', 408),
                          ('240511E', 'An element with a bcc structure has edge length 287 pm. Its atomic radius is', 'bcc', 287),
                          ('240502E', 'A metal crystallises in a simple cubic structure with edge length 380 pm. Its atomic radius is', 'simple cubic', 380)]:
    k, f, d = R[cell]
    C.num('radius', codes, q, a * k, r'\text{pm}', [a * R[o][0] for o in other(cell)] + [a / k / 4], '@touch', f'${f}$',
          [f'The cell is {cell}, so the particles touch along the {d}.', rf'So use ${f}$ with $a={a}$ pm.', rf'$r={n(k, 4)}\times{a}={n(a * k, 4)}$ pm'],
          'Each cubic cell has its own relation. Using the bcc relation for fcc (or the reverse) gives one of the wrong options.')
for codes, q, cell, r in [('240511M', 'Metallic silver has an fcc structure. If the radius of a silver atom is 144 pm, the edge length of the unit cell is', 'fcc', 144),
                          ('240502M', 'An fcc metal has atomic radius 139 pm. Calculate the edge length of its unit cell.', 'fcc', 139),
                          ('230514E', 'An element with a bcc structure has atomic radius 227 pm. Its edge length is', 'bcc', 227)]:
    k, f, d = R[cell]; inv = {'fcc': (r'a=2\sqrt2\,r', 2.828), 'bcc': (r'a=\dfrac{4r}{\sqrt3}', 2.309)}[cell]
    C.num('radius', codes, q, r / k, r'\text{pm}', [r / R[o][0] for o in other(cell)] + [r * k * 4], '@touch', f'${inv[0]}$',
          [f'In {cell} the particles touch along the {d}: ${f}$', f'Turn it round to get the edge: ${inv[0]}$', rf'$a={inv[1]}\times{r}={n(r / k, 4)}$ pm'],
          '$a=2r$ is true only for a simple cubic cell.')

# density family
def rho(codes, q, find, cell=None, M=None, d=None, apm=None, a3N=None, dN=None, cand=(), u=None):
    z = Z.get(cell); s = []
    if cell: s.append(f'{cell} unit cell, so $n={z}$.')
    if apm: a = apm * 1e-10; a3 = a ** 3; s.append(rf'Edge in cm: $a={apm}\ \text{{pm}}={n(a)}$ cm, so $a^3={n(a3)}\ \text{{cm}}^3$.'); A = a3 * NA
    if a3N: A = a3N; s.append(rf'The question already gives $a^3N_A={n(a3N)}\ \text{{cm}}^3\,\text{{mol}}^{{-1}}$, so use it directly.')
    A_ = rf'({n(A / NA)})(6.022\times10^{{23}})' if apm else (n(A) if a3N else '')
    if find == 'd':
        v = z * M / A; f = r'$\rho=\dfrac{nM}{a^3N_A}$'; s += [rf'$\rho=\dfrac{{{z}\times{M}}}{{{A_}}}$', rf'$\rho={n(v)}\ \text{{g cm}}^{{-3}}$']; un = r'\text{g cm}^{-3}'; c = [M / A * o for o in (1, 2, 4) if o != z] + [v / 2]
    if find == 'M':
        v = d * A / z; f = r'$M=\dfrac{\rho\,a^3N_A}{n}$'; s += [r'Rearrange $\rho=\dfrac{nM}{a^3N_A}$ to get $M=\dfrac{\rho\,a^3N_A}{n}$', rf'$M=\dfrac{{{d}\times{A_}}}{{{z}}}={n(v)}\ \text{{g mol}}^{{-1}}$']; un = r'\text{g mol}^{-1}'; c = [d * A / o for o in (1, 2, 4) if o != z]
    if find == 'n':
        v = d * A / M; f = r'$n=\dfrac{\rho\,a^3N_A}{M}$'; s += [rf'$n=\dfrac{{{d}\times{A_}}}{{{M}}}={n(v, 3)}\approx{round(v)}$']; return v, f, s
    if find == 'V':
        v = z * M / dN; f = r'$a^3=\dfrac{nM}{\rho N_A}$'; s += [rf'$\rho N_A={n(dN)}\ \text{{g cm}}^{{-3}}\,\text{{mol}}^{{-1}}$ is given.', rf'$a^3=\dfrac{{{z}\times{M}}}{{{n(dN)}}}={n(v)}\ \text{{cm}}^3$']; un = r'\text{cm}^3'; c = [M / dN * o for o in (1, 2, 4) if o != z]
    C.num('radius', codes, q, v, un, c, '@dens', f, s, 'The usual slip is a wrong n: simple cubic 1, bcc 2, fcc 4.')
rho('260520M', r'Calculate the density of a compound of molar mass 58.5 g mol⁻¹ that forms an fcc unit cell of edge length 564 pm. ($N_A=6.022\times10^{23}$)', 'd', 'fcc', M=58.5, apm=564)
rho('260515E', 'A metal of density 10 g cm⁻³ forms an fcc structure with edge length 400 pm. Its molar mass is', 'M', 'fcc', d=10, apm=400)
rho('240511E', r'A metal has a bcc structure with edge length $4\times10^{-8}$ cm and density 10 g cm⁻³. What is its molar mass?', 'M', 'bcc', d=10, apm=400)
rho('260415M', r'An element forms an fcc unit cell of edge length $3.608\times10^{-8}$ cm. If its density is 8.92 g cm⁻³, calculate its atomic mass.', 'M', 'fcc', d=8.92, apm=360.8)
rho('260420M', r'An element of molar mass 225 g mol⁻¹ forms a bcc structure. If $a^3N_A=75\ \text{cm}^3\,\text{mol}^{-1}$, its density is', 'd', 'bcc', M=225, a3N=75)
rho('240510E', r'A metal of molar mass 197 g mol⁻¹ forms an fcc unit cell with $a^3N_A=40\ \text{cm}^3\,\text{mol}^{-1}$. Calculate its density.', 'd', 'fcc', M=197, a3N=40)
rho('240509E', r'An element with a bcc structure has density 5.6 g cm⁻³ and $a^3N_A=75\ \text{cm}^3\,\text{mol}^{-1}$. Its molar mass is', 'M', 'bcc', d=5.6, a3N=75)
rho('240510M', r'Calculate the volume of a bcc unit cell of an element with molar mass 92 g mol⁻¹. ($\rho N_A=5.0\times10^{24}\ \text{g cm}^{-3}\,\text{mol}^{-1}$)', 'V', 'bcc', M=92, dN=5e24)
rho('240503E', r'An fcc metal has molar mass 63.5 g mol⁻¹ and $\rho N_A=5.5\times10^{24}\ \text{g cm}^{-3}\,\text{mol}^{-1}$. The volume of its unit cell is', 'V', 'fcc', M=63.5, dN=5.5e24)
for codes, q, kw, name in [('260514E', 'An element of molar mass 120 g mol⁻¹ and density 6.25 g cm⁻³ has edge length 400 pm. Identify the type of its cubic unit cell.', dict(M=120, d=6.25, apm=400), 'bcc'),
                           ('240515E', 'An element of molar mass 149 g mol⁻¹ and density 4 g cm⁻³ has edge length 5 Å. Its crystal structure is', dict(M=149, d=4, apm=500), 'bcc')]:
    v, f, s = rho(codes, q, 'n', **kw)
    assert round(v) == 2
    C.add('radius', codes, q, 'bcc', ['fcc', 'simple cubic', 'hcp'], 'The number of particles n found from the density formula tells the type of cubic cell: 1 = simple cubic, 2 = bcc, 4 = fcc.', f, s + ['Two particles per cell means body-centred cubic (bcc).'])
# number of unit cells / atoms
for codes, q, x, m, z in [('260418E', r'How many unit cells are present in 0.5 g of a metal if $\rho\times a^3=6.65\times10^{-23}$ g?', .5, 6.65e-23, 1),
                          ('240516E', r'Calculate the number of unit cells in 0.4 g of a metal if (density × volume of unit cell) is $1.2\times10^{-22}$ g.', .4, 1.2e-22, 1),
                          ('260418M', r'Calculate the number of atoms in 1 g of a metal with a simple cubic structure. ($\rho a^3=66.5\times10^{-24}$ g)', 1, 66.5e-24, 1),
                          ('260417E', r'How many atoms are present in 1 g of a metal with a bcc structure if $\rho a^3=6.6\times10^{-22}$ g?', 1, 6.6e-22, 2),
                          ('260416M', r'Calculate the number of atoms in 90 g of a bcc metal. ($\rho a^3=1.8\times10^{-22}$ g)', 90, 1.8e-22, 2),
                          ('260415E', r'Number of atoms in 1.625 g of a metal with bcc structure is ($\rho a^3=3.25\times10^{-22}$ g)', 1.625, 3.25e-22, 2)]:
    atoms = 'atoms' in q
    s = [rf'Mass of one unit cell $=\rho a^3={n(m)}$ g (given).', rf'Number of unit cells $=\dfrac{{{x}}}{{{n(m)}}}={n(x / m)}$']
    if atoms: s.append(rf'Each cell has $n={z}$ atom{"s" if z > 1 else ""}, so atoms $={z}\times{n(x / m)}={n(z * x / m)}$')
    C.num('radius', codes, q, z * x / m, '', [x / m * o for o in (1, 2, 4) if o != z] + [x / m * 10], '@cells', r'$\text{Unit cells}=\dfrac{x}{\rho a^3},\quad\text{atoms}=\dfrac{x\,n}{\rho a^3}$', s,
          'Read whether the question asks for unit cells or atoms. For atoms you must multiply by n.')
for codes, q, x, d, V, z in [('260513E', r'How many unit cells are present in 100 g of an element of density 9.0 g cm⁻³ if the volume of its unit cell is $4.445\times10^{-23}\ \text{cm}^3$?', 100, 9.0, 4.445e-23, 1),
                             ('260513M', r'Calculate the number of atoms in 0.6 g of a bcc element. (density 8.5 g cm⁻³, volume of unit cell $3.6\times10^{-23}\ \text{cm}^3$)', .6, 8.5, 3.6e-23, 2),
                             ('260420E', r'Calculate the number of unit cells in 18 g of a bcc metal of density 7.2 g cm⁻³ and unit cell volume $2.5\times10^{-23}\ \text{cm}^3$.', 18, 7.2, 2.5e-23, 1)]:
    m = d * V; s = [rf'Mass of one unit cell $=\rho a^3={d}\times{n(V, 4)}={n(m)}$ g', rf'Number of unit cells $=\dfrac{{{x}}}{{{n(m)}}}={n(x / m)}$']
    if z > 1: s.append(rf'bcc has 2 atoms per cell: atoms $=2\times{n(x / m)}={n(2 * x / m)}$')
    C.num('radius', codes, q, z * x / m, '', [x / m * 2 / z, x / V, x / m * 4], '@cells', r'$\text{Unit cells}=\dfrac{x}{\rho a^3}$', s, 'If the question asks only for unit cells, do not multiply by n, even when it mentions bcc.' if z == 1 else 'Do not stop at the number of unit cells; multiply by 2 for bcc.')
C.num('radius', '260417M', 'How many unit cells are present in 1 cm³ of a metal with simple cubic structure and edge length 500 pm?', 1 / (5e-8) ** 3, '', [1 / (5e-8) ** 2, 2 / (5e-8) ** 3, 4 / (5e-8) ** 3],
      'Unit cells fill the crystal completely, so number of cells = total volume ÷ volume of one cell.', r'$N=\dfrac{V}{a^3}$',
      [r'$a=500\ \text{pm}=5\times10^{-8}$ cm', r'$a^3=(5\times10^{-8})^3=125\times10^{-24}=1.25\times10^{-22}\ \text{cm}^3$', r'$N=\dfrac{1}{1.25\times10^{-22}}=8\times10^{21}$'])
C.num('radius', '260515M', 'What is the mass of 5 unit cells of sodium, which has a bcc structure? (molar mass 23 g mol⁻¹)', 10 * 23 / NA, r'\text{g}', [5 * 23 / NA, 20 * 23 / NA, 2 * 23 / NA],
      'Mass of one atom is $M/N_A$. A bcc cell has 2 atoms.', r'$\text{Mass}=\text{number of atoms}\times\dfrac{M}{N_A}$',
      ['Atoms in 5 bcc cells $=5\\times2=10$', r'Mass of one Na atom $=\dfrac{23}{6.022\times10^{23}}=3.82\times10^{-23}$ g', rf'Mass of 10 atoms $={n(230 / NA)}$ g'], 'Forgetting the 2 atoms per bcc cell gives half the answer.')

# packing / void volumes
def void(codes, q, cell, a=None, r=None, V=None, find='void'):
    s = [];
    if r: a = r / R[cell][0]; s.append(rf'For {cell}, ' + {'fcc': r'$a=2\sqrt2\,r', 'bcc': r'$a=\dfrac{4r}{\sqrt3}', 'simple cubic': '$a=2r'}[cell] + rf'={n(a, 4)}$ pm')
    if a: V = (a * 1e-10) ** 3; s.append(rf'Volume of the unit cell $=a^3=({n(a * 1e-10, 4)})^3={n(V)}\ \text{{cm}}^3$')
    else: s.append(rf'Volume of the unit cell $={n(V)}\ \text{{cm}}^3$ (given)')
    p, vo, z = FILL[cell], VOID[cell], Z[cell]
    if find == 'void':
        v = V * vo; s += [rf'In {cell} the particles fill {n(p * 100, 4)}% of the cell, so {n(vo * 100, 4)}% is empty.', rf'Void volume $={n(vo, 4)}\times{n(V)}={n(v)}\ \text{{cm}}^3$']; c = [V * p, V * VOID[other(cell)[0]], V * VOID[other(cell)[1]]]; f = rf'$V_{{\text{{void}}}}={n(vo, 4)}\,a^3$'
    C.num('packing', codes, q, v, r'\text{cm}^3', c, '@pack', f, s, 'The first big wrong option is the occupied volume. The question asks for the empty part.')
void('260515E', 'Calculate the void volume of a unit cell of polonium metal if the radius of a polonium atom is 190 pm.', 'simple cubic', r=190)
void('260519E', 'The radius of an atom of an fcc metal is 127.3 pm. Calculate the void volume of its unit cell.', 'fcc', r=127.3)
void('260513E', 'Calculate the void volume in an fcc unit cell of edge length 390 pm.', 'fcc', a=390)
void('260418M', r'The volume of an fcc unit cell is $6.4\times10^{-23}\ \text{cm}^3$. Its void volume is', 'fcc', V=6.4e-23)
void('260417E', r'A bcc unit cell has volume $8.0\times10^{-23}\ \text{cm}^3$. The void volume in it is', 'bcc', V=8e-23)
void('240504E', r'The volume of a simple cubic unit cell is $5.5\times10^{-22}\ \text{cm}^3$. Calculate its void volume.', 'simple cubic', V=5.5e-22)
for codes, q, cell, vv in [('260419E', r'The void volume of a simple cubic unit cell is $2.0\times10^{-23}\ \text{cm}^3$. The total volume of the unit cell is', 'simple cubic', 2e-23),
                           ('260418E', r'If the void volume of an fcc unit cell is $1.66\times10^{-23}\ \text{cm}^3$, calculate the volume of the unit cell.', 'fcc', 1.66e-23)]:
    vo = VOID[cell]
    C.num('packing', codes, q, vv / vo, r'\text{cm}^3', [vv / FILL[cell], vv * vo, vv / VOID[other(cell)[1]]], '@pack', r'$a^3=\dfrac{V_{\text{void}}}{\text{void fraction}}$',
          [f'{cell}: void fraction is {n(vo, 4)}.', rf'$V_{{\text{{void}}}}={n(vo, 4)}\,a^3$, so $a^3=\dfrac{{{n(vv)}}}{{{n(vo, 4)}}}$', rf'$a^3={n(vv / vo)}\ \text{{cm}}^3$'], 'Divide by the void fraction. The whole cell must be bigger than its empty part.')
for codes, q, r in [('260514M', 'Calculate the volume of one particle in an fcc unit cell if the radius of the particle is 100 pm.', 100), ('260417M', 'The radius of a particle in a simple cubic structure is 190 pm. The volume of one particle is', 190)]:
    x = r * 1e-10; v = 4 / 3 * pi * x ** 3
    C.num('packing', codes, q, v, r'\text{cm}^3', [4 * v, pi * x ** 3, 8 * x ** 3], 'A particle is a sphere. Its volume depends only on its radius, not on the type of unit cell.', r'$V=\dfrac43\pi r^3$',
          [rf'$r={r}\ \text{{pm}}={n(x)}$ cm', rf'$r^3={n(x ** 3)}\ \text{{cm}}^3$', rf'$V=\dfrac43\times3.142\times{n(x ** 3)}={n(v)}\ \text{{cm}}^3$'], 'The words “fcc” or “simple cubic” are extra here because the radius is already given.')
C.num('packing', '260420E', 'Calculate the volume occupied by one particle in an fcc unit cell of edge length 200 pm.', sqrt(2) * pi / 24 * 8e-24, r'\text{cm}^3', [.74 * 8e-24, pi / 6 * 8e-24, 8e-24], 'In fcc $r=\\dfrac{a}{2\\sqrt2}$. Put it in the volume of a sphere.', r'$V=\dfrac43\pi r^3=\dfrac{\sqrt2\pi a^3}{24}$',
      [r'$a=200\ \text{pm}=2\times10^{-8}$ cm, so $a^3=8\times10^{-24}\ \text{cm}^3$', r'$V=\dfrac{1.414\times3.142}{24}\times8\times10^{-24}=0.185\times8\times10^{-24}$', rf'$V={n(sqrt(2) * pi / 24 * 8e-24)}\ \text{{cm}}^3$'], '$0.74a^3$ is the volume of all 4 particles together. Divide it by 4 for one particle.')
C.num('packing', '260512E', 'Calculate the volume of an fcc unit cell if the radius of the particle is 180 pm.', (180e-10 * 2 * sqrt(2)) ** 3, r'\text{cm}^3', [(360e-10) ** 3, (180e-10 * 4 / sqrt(3)) ** 3, .74 * (180e-10 * 2 * sqrt(2)) ** 3], '@touch', r'$a=2\sqrt2\,r,\quad V=a^3$',
      [r'$a=2.828\times180=509.1$ pm $=5.091\times10^{-8}$ cm', rf'$V=a^3=(5.091\times10^{{-8}})^3={n((180e-10 * 2 * sqrt(2)) ** 3)}\ \text{{cm}}^3$'], 'Using $a=2r$ (simple cubic) is the common slip.')
# voids per mole
for codes, m, kind in [('260419M', .5, 'tetrahedral'), ('260416M', .8, 'tetrahedral'), ('240511M', .2, 'octahedral')]:
    k = 2 if kind == 'tetrahedral' else 1; N = m * NA
    C.num('voids', codes, f'Calculate the number of {kind} voids in {m} mol of a compound that forms an hcp structure.', k * N, '', [(3 - k) * N, 4 * N, N / 2], '@void', rf'$\text{{{kind.capitalize()} voids}}={"2N" if k == 2 else "N"}$',
          [rf'Number of particles $N={m}\times6.022\times10^{{23}}={n(N, 4)}$', rf'{kind.capitalize()} voids $={"2N" if k == 2 else "N"}={n(k * N, 4)}$'], 'Tetrahedral voids are twice the particles; octahedral voids are equal to the particles.', sig=4)
# ── more dated PYQs and practice sets ──
from fractions import Fraction
rho('240509M', r'Calculate the volume of a bcc unit cell of an element of molar mass 23 g mol⁻¹ and density 1 g cm⁻³. ($\rho N_A=6.022\times10^{23}\ \text{g cm}^{-3}\,\text{mol}^{-1}$)', 'V', 'bcc', M=23, dN=6.022e23)
rho('240504M', r'An element has a bcc structure with density 8.6 g cm⁻³ and $a^3N_A=22.0\ \text{cm}^3\,\text{mol}^{-1}$. Its molar mass is', 'M', 'bcc', d=8.6, a3N=22.0)
rho('240503M', r'A metal of molar mass 63 g mol⁻¹ forms an fcc unit cell with $a^3N_A=28\ \text{cm}^3\,\text{mol}^{-1}$. Its density is', 'd', 'fcc', M=63, a3N=28)
rho('240502M', r'An fcc metal has molar mass 27 g mol⁻¹ and $\rho N_A=16.0\times10^{23}\ \text{g cm}^{-3}\,\text{mol}^{-1}$. The volume of its unit cell is', 'V', 'fcc', M=27, dN=16e23)
rho('230514E', r'An element of molar mass 210 g mol⁻¹ forms a simple cubic structure with $a^3N_A=21.5\ \text{cm}^3\,\text{mol}^{-1}$. Its density is', 'd', 'simple cubic', M=210, a3N=21.5)
rho('230514M', r'A bcc metal has molar mass 56 g mol⁻¹ and $\rho N_A=4.8\times10^{24}\ \text{g cm}^{-3}\,\text{mol}^{-1}$. The volume of its unit cell is', 'V', 'bcc', M=56, dN=4.8e24)
void('240516M', r'The volume of an fcc unit cell is $1.25\times10^{-22}\ \text{cm}^3$. Its void volume is', 'fcc', V=1.25e-22)
void('240503E', r'The volume of a bcc unit cell is $1.5\times10^{-22}\ \text{cm}^3$. Its void volume is', 'bcc', V=1.5e-22)
def edge(codes, q, cell, r):
    k, f, d = R[cell]; inv = {'fcc': (r'a=2\sqrt2\,r', 2.828), 'bcc': (r'a=\dfrac{4r}{\sqrt3}', 2.309), 'simple cubic': ('a=2r', 2)}[cell]
    C.num('radius', codes, q, r / k, r'\text{pm}', [r / R[o][0] for o in other(cell)] + [r * 3], '@touch', f'${inv[0]}$', [f'In {cell} the particles touch along the {d}: ${f}$', f'Turn it round: ${inv[0]}$', rf'$a={inv[1]}\times{r}={n(r / k)}$ pm'])
def rad(codes, q, cell, a):
    k, f, d = R[cell]; C.num('radius', codes, q, a * k, r'\text{pm}', [a * R[o][0] for o in other(cell)] + [a / k / 4], '@touch', f'${f}$', [f'The cell is {cell}, so the particles touch along the {d}: ${f}$', rf'$r={n(k, 4)}\times{a}={n(a * k)}$ pm'], 'Check the type of cell first. Each has its own relation.')
def cnt(codes, q, x, m, z, atoms):
    s = [rf'Mass of one unit cell $=\rho a^3={n(m)}$ g', rf'Number of unit cells $=\dfrac{{{x}}}{{{n(m)}}}={n(x / m)}$'] + ([rf'Each cell has {z} atom{"s" if z > 1 else ""}: atoms $={z}\times{n(x / m)}={n(z * x / m)}$'] if atoms else [])
    v = x / m * (z if atoms else 1); C.num('radius', codes, q, v, '', [x / m * o for o in (1, 2, 4)] + [v * 10], '@cells', r'$\text{Unit cells}=\dfrac{x}{\rho a^3},\ \text{atoms}=\dfrac{x\,n}{\rho a^3}$', s, 'Read whether unit cells or atoms are asked.')
rad('240504M', 'A bcc metal has edge length 530 pm. The radius of its atom is', 'bcc', 530)
cnt('240516M', r'How many unit cells are present in 0.9 g of a bcc metal? ($\rho a^3=3\times10^{-22}$ g)', .9, 3e-22, 2, False)
cnt('240504E', r'How many atoms are present in 0.3 g of a bcc metal? ($\rho a^3=3\times10^{-22}$ g)', .3, 3e-22, 2, True)
cnt('240502E', r'The number of unit cells in 10.8 g of a metal is ($\rho a^3=7.2\times10^{-22}$ g)', 10.8, 7.2e-22, 1, False)
C.num('packing', '240515M', r'The radius of an atom in a simple cubic unit cell is $3\times10^{-8}$ cm. The total volume of atoms in the unit cell is', 4 / 3 * pi * 27e-24, r'\text{cm}^3', [216e-24, 4 / 3 * pi * 54e-24, .68 * 216e-24], '@pack', r'$V=n\times\dfrac43\pi r^3$', ['Simple cubic has 1 atom per cell.', r'$r^3=27\times10^{-24}\ \text{cm}^3$', r'$V=\dfrac43\times3.142\times27\times10^{-24}=1.13\times10^{-22}\ \text{cm}^3$'], '$2.16\\times10^{-22}$ is the volume of the whole cell.')
def cellv(codes, q, cell, r):
    a = r / R[cell][0] * 1e-10; C.num('packing', codes, q, a ** 3, r'\text{cm}^3', [(r / R[o][0] * 1e-10) ** 3 for o in other(cell)] + [a ** 3 * FILL[cell]], '@touch', r'$V=a^3$', [rf'Edge from radius: $a={n(1 / R[cell][0], 4)}\,r={n(a * 1e10, 4)}$ pm', rf'$a={n(a, 4)}$ cm', rf'$V=a^3={n(a ** 3)}\ \text{{cm}}^3$'])
cellv('240510E', 'The radius of a particle in a simple cubic structure is 400 pm. The volume of the unit cell is', 'simple cubic', 400)
cellv('240509E', 'The radius of a particle in an fcc structure is 106.05 pm. The volume of the unit cell is', 'fcc', 106.05)
for codes, q, a, w in [('240509M', 'The total number of atoms in an fcc unit cell is', '4', ['2', '1', '6']), ('240502M', 'The total number of particles in a bcc unit cell is', '2', ['1', '4', '9'])]:
    C.add('cells', codes, q, a, w, '@count', None, [f'Corners: $8\\times\\dfrac18=1$', 'Faces: $6\\times\\dfrac12=3$, total $1+3=4$' if a == '4' else 'Body centre: 1, total $1+1=2$'], 'Do not count all the corner particles as full particles.')
for codes, q, a, w, s in [('240509E', 'The coordination number of a particle in an fcc structure is', '12', ['8', '6', '4'], 'fcc is close packed: 4 neighbours in its own plane, 4 above and 4 below, total 12.'), ('240503M', 'The coordination number in an hcp structure is', '12', ['8', '6', '10'], '6 neighbours in its own layer, 3 above and 3 below: total 12.')]:
    C.add('cells', codes, q, a, w, 'The coordination number is the number of nearest particles touching a given particle.', None, [s])
def vform(codes, X, Y, lat, f, kind, second=None):
    N = 2 * f if kind == 'tetrahedral' else f; a, b = N.numerator, N.denominator
    F = lambda p, q_: '{' + X + (str(p) if p > 1 else '') + Y + (str(q_) if q_ > 1 else '') + '}'
    M = f if kind == 'tetrahedral' else 2 * f
    o = [F(b, a), F(M.numerator, M.denominator), F(1, 2), F(2, 1), F(1, 3), F(3, 1), F(3, 4), F(1, 1), F(2, 3)]; right = F(a, b); wr = []
    for x in o:
        if x != right and x not in wr: wr.append(x)
    frac = 'all' if f == 1 else f'{f.numerator}/{f.denominator} of'
    C.add('voids', codes, f'{Y} atoms form a {lat} lattice and {X} atoms occupy {frac} the {kind} voids. The formula of the compound is', right, wr[:3], '@form', rf'$\text{{{kind.capitalize()} voids}}={"2N" if kind == "tetrahedral" else "N"}$',
          [f'Let {Y} = N, so {kind} voids = {"2N" if kind == "tetrahedral" else "N"}.', rf'{X} $=\dfrac{{{f.numerator}}}{{{f.denominator}}}\times {"2N" if kind == "tetrahedral" else "N"}={"" if N == 1 else n(a) if b == 1 else rf"\dfrac{{{a}}}{{{b}}}"}N$' if f != 1 else f'{X} = {"2N" if kind == "tetrahedral" else "N"}', f'{X} : {Y} = {a} : {b}, so the formula is {right}.'], 'Tetrahedral voids are 2N, octahedral voids are N.')
vform('240515E', 'A', 'B', 'ccp', Fraction(1, 2), 'tetrahedral'); vform('240515M', 'A', 'B', 'ccp', Fraction(1, 3), 'tetrahedral'); vform('230514M', 'X', 'Y', 'hcp', Fraction(1, 3), 'tetrahedral')
for X, Y, lat, f, k in [('M', 'O', 'ccp', (1, 4), 'tetrahedral'), ('A', 'Z', 'hcp', (1, 1), 'tetrahedral'), ('P', 'Q', 'ccp', (1, 2), 'octahedral'), ('A', 'B', 'hcp', (1, 3), 'octahedral'), ('M', 'X', 'ccp', (2, 3), 'octahedral'), ('X', 'Y', 'hcp', (3, 4), 'tetrahedral'), ('A', 'O', 'hcp', (1, 8), 'tetrahedral'), ('M', 'S', 'ccp', (1, 1), 'octahedral'), ('P', 'O', 'hcp', (2, 3), 'tetrahedral')]:
    vform('P', X, Y, lat, Fraction(*f), k)
def tv(codes, m, kind):
    k = 2 if kind == 'tetrahedral' else 1; N = m * NA
    C.num('voids', codes, f'The number of {kind} voids in {m} mol of a compound with hcp structure is', k * N, '', [(3 - k) * N, 4 * N, N / 2], '@void', rf'$\text{{Voids}}={"2N" if k == 2 else "N"}$', [rf'$N={m}\times6.022\times10^{{23}}={n(N, 4)}$', rf'{kind.capitalize()} voids $={n(k * N, 4)}$'], sig=4)
tv('240516E', .6, 'tetrahedral')
for m, k in [(.4, 'octahedral'), (.25, 'tetrahedral'), (1.5, 'tetrahedral'), (.75, 'octahedral'), (.1, 'tetrahedral')]: tv('P', m, k)
for el, cell, M_, a in [('Sodium', 'bcc', 23, 429), ('Iron', 'bcc', 56, 287), ('Copper', 'fcc', 63.5, 361), ('Silver', 'fcc', 108, 409), ('Gold', 'fcc', 197, 408), ('Aluminium', 'fcc', 27, 405), ('Tungsten', 'bcc', 184, 316), ('Polonium', 'simple cubic', 209, 336), ('Nickel', 'fcc', 58.7, 352), ('Potassium', 'bcc', 39, 533)]:
    rho('P', rf'{el} (molar mass {M_} g mol⁻¹) has a {cell} structure with edge length {a} pm. Its density is ($N_A=6.022\times10^{{23}}$)', 'd', cell, M=M_, apm=a)
for cell, d, a in [('fcc', 8.9, 360), ('bcc', 7.2, 300), ('simple cubic', 6, 400), ('fcc', 2.7, 405), ('bcc', 5, 350), ('fcc', 10.5, 409)]:
    rho('P', f'An element with {cell} structure has edge length {a} pm and density {d} g cm⁻³. Its molar mass is', 'M', cell, d=d, apm=a)
for M_, d, a in [(56, 7.9, 287), (108, 10.5, 409), (52, 7.2, 288), (27, 2.7, 405), (63.5, 8.96, 361), (209, 9.2, 336)]:
    v, f, s = rho('P', '', 'n', M=M_, d=d, apm=a); z = round(v); nm = {1: 'simple cubic', 2: 'bcc', 4: 'fcc'}[z]
    C.add('radius', 'P', f'An element of molar mass {M_} g mol⁻¹ has density {d} g cm⁻³ and edge length {a} pm. Its cubic unit cell is', nm, [x for x in ('simple cubic', 'bcc', 'fcc', 'hcp') if x != nm], 'The number of particles n tells the type of cubic cell: 1 = simple cubic, 2 = bcc, 4 = fcc.', f, s + [f'$n={z}$ means {nm}.'])
for cell, a in [('fcc', 350), ('bcc', 400), ('simple cubic', 310), ('fcc', 500), ('bcc', 316), ('fcc', 392), ('bcc', 288), ('simple cubic', 336)]: rad('P', f'An element with {cell} structure has edge length {a} pm. The radius of its atom is', cell, a)
for cell, r in [('fcc', 125), ('bcc', 186), ('simple cubic', 167), ('fcc', 143), ('bcc', 137), ('fcc', 175), ('bcc', 125)]: edge('P', f'The radius of an atom in a {cell} structure is {r} pm. The edge length of the unit cell is', cell, r)
for x, m, z, cell, at in [(2, 4e-22, 4, 'an fcc', True), (5, 2.5e-22, 2, 'a bcc', True), (1, 5e-22, 1, 'a simple cubic', True), (12, 3e-22, 4, 'an fcc', False), (.8, 1.6e-22, 2, 'a bcc', False), (25, 1.25e-22, 4, 'an fcc', True)]:
    cnt('P', rf'The number of {"atoms" if at else "unit cells"} in {x} g of a metal with {cell} structure is ($\rho a^3={n(m)}$ g)', x, m, z, at)
for cell, a in [('fcc', 400), ('bcc', 300), ('simple cubic', 350), ('bcc', 500), ('fcc', 361), ('simple cubic', 500)]: void('P', f'Calculate the void volume in a {cell} unit cell of edge length {a} pm.', cell, a=a)
for cell, r in [('bcc', 150), ('fcc', 144), ('simple cubic', 200)]: cellv('P', f'The radius of an atom in a {cell} structure is {r} pm. The volume of the unit cell is', cell, r)
SOL = {'ionic': {'NaCl': 'made of {Na+} and {Cl-} ions', 'ZnS': 'made of {Zn^2+} and {S^2-} ions', '{CaF2}': 'made of {Ca^2+} and {F-} ions', 'MgO': 'made of {Mg^2+} and {O^2-} ions', '{K2SO4}': 'made of {K+} and {SO4^2-} ions'},
       'covalent network': {'Diamond': 'every C is bonded to 4 C atoms in a giant network', 'Silicon carbide': 'Si and C are bonded in a giant network', 'Quartz': '{SiO2} units form a giant network', 'Boron nitride': 'B and N are bonded in a giant network'},
       'molecular': {'Iodine': 'separate {I2} molecules held by weak forces', 'Dry ice': 'separate {CO2} molecules', 'Ice': 'separate {H2O} molecules held by hydrogen bonds', 'Naphthalene': 'separate non-polar molecules', 'Solid argon': 'separate atoms held by weak forces'},
       'metallic': {'Copper': 'metal ions in a sea of electrons', 'Iron': 'metal ions in a sea of electrons', 'Sodium': 'metal ions in a sea of electrons', 'Magnesium': 'metal ions in a sea of electrons'}}
for t in SOL: C.pick('types', f'Which of the following is {"an" if t[0] == "i" else "a"} {t} solid?', SOL, t, '@class', extra=3)
UC = {'bcc': {'Sodium': 'bcc', 'Potassium': 'bcc', 'Iron (α)': 'bcc', 'Tungsten': 'bcc', 'Chromium': 'bcc'}, 'fcc (ccp)': {'Copper': 'fcc', 'Silver': 'fcc', 'Gold': 'fcc', 'Aluminium': 'fcc', 'Nickel': 'fcc'}, 'hcp': {'Magnesium': 'hcp', 'Zinc': 'hcp', 'Cadmium': 'hcp'}}
for t in UC: C.pick('cells', f'Which metal crystallises in the {t} structure?', UC, t, 'The unit cell of common metals must be remembered: Na, K, Fe, W, Cr are bcc; Cu, Ag, Au, Al, Ni are fcc; Mg, Zn, Cd are hcp.', extra=2)
DF = {'Frenkel': {'AgCl': 'small {Ag+} shifts to a gap: Frenkel', 'ZnS': 'small {Zn^2+} shifts to a gap: Frenkel', 'AgI': 'small {Ag+} shifts to a gap: Frenkel'}, 'Schottky': {'NaCl': 'ions of similar size are missing in pairs: Schottky', 'KCl': 'ions of similar size are missing in pairs: Schottky', 'CsCl': 'ions of similar size are missing in pairs: Schottky'}, 'substitutional impurity': {'Brass': 'Zn atoms replace Cu atoms: substitutional impurity', 'Bronze': 'Sn atoms replace Cu atoms: substitutional impurity'}, 'interstitial impurity': {'Steel': 'C atoms sit in the gaps of Fe: interstitial impurity'}}
for t in DF: C.pick('defects', f'Which of the following shows {t} defect?', DF, t, '@defect', extra=3)
MG = {'diamagnetic': {'{N2}': 'all electrons are paired', '{H2O}': 'all electrons are paired', 'NaCl': 'all electrons are paired', 'Benzene': 'all electrons are paired'}, 'paramagnetic': {'{O2}': '2 unpaired electrons, weakly attracted', '{Cu^2+}': '1 unpaired electron, weakly attracted', '{Cr^3+}': '3 unpaired electrons, weakly attracted'}, 'ferromagnetic': {'{CrO2}': 'all domains stay aligned', 'Cobalt': 'all domains stay aligned', 'Gadolinium': 'all domains stay aligned'}}
for t in MG: C.pick('electric', f'Identify the {t} substance.', MG, t, '@mag', extra=3)
DP = {'n-type': {'Phosphorus': 'group 15, gives an extra electron', 'Arsenic': 'group 15, gives an extra electron', 'Antimony': 'group 15, gives an extra electron'}, 'p-type': {'Boron': 'group 13, creates a hole', 'Aluminium': 'group 13, creates a hole', 'Gallium': 'group 13, creates a hole', 'Indium': 'group 13, creates a hole'}}
C.pick('electric', 'Silicon doped with which element gives an n-type semiconductor?', DP, 'n-type', '@dope', extra=3); C.pick('electric', 'Germanium doped with which element gives a p-type semiconductor?', DP, 'p-type', '@dope', extra=4)
# ── end of sets ──
C.bank('Solid State', {'Packing efficiency': ('packing', '@pack'), 'Unit cells': ('cells', '@count'), 'Radius and edge length': ('radius', '@touch'), 'Density of unit cell': ('radius', '@dens'),
       'Defects in solids': ('defects', '@defect'), 'Crystal defects': ('defects', '@defect'), 'Voids': ('voids', '@void'), 'Types of solids': ('types', '@class'), 'Crystal systems': ('cells', '@lattice'),
       'Crystal structure determination': ('types', 'X-rays have wavelengths close to the distance between atoms, so layers of atoms in a crystal diffract them.'), '*': ('cells', 'The coordination number is the number of nearest particles touching a given particle: simple cubic 6, bcc 8, fcc and hcp 12.')})
C.write()
