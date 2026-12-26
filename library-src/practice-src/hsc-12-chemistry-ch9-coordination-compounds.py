#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 9 – Coordination Compounds (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _chem12 import Chapter
C = Chapter('hsc-12-chemistry-ch9-coordination-compounds', 'Coordination Compounds')
C.dsl(r"""
K werner :: In a complex the central metal ion accepts electron pairs (Lewis acid) and the ligands donate them (Lewis bases). Primary valency = oxidation state (ionisable). Secondary valency = coordination number (inside the bracket).
K lig :: Denticity = number of donor atoms a ligand uses for one metal ion: mono (1), bi (2), hexa (6). An ambidentate ligand has two different donor atoms but uses only one at a time.
K lcharge :: Neutral ligands: {H2O}, {NH3}, CO, en. Anionic ligands: {Cl-}, {CN-}, {OH-}, {C2O4^2-}, {NO2-}. Cationic is rare: {NO+}.
K homo :: Homoleptic: all ligands are of one kind. Heteroleptic: more than one kind of ligand.
K cn :: Coordination number = total number of donor atoms joined to the metal = sum of (number of ligands × denticity).
K ox :: Oxidation state of the metal: let it be x. Then x + charges of ligands = charge on the coordination sphere.
K ean :: EAN = electrons on the metal ion + electrons donated by the ligands = $Z-X+Y$. A complex obeys the EAN rule if this equals the atomic number of the next noble gas (36, 54 or 86).
K iso :: Same formula but different arrangement = isomers. Structural isomers differ in which atoms are joined; stereoisomers differ only in the arrangement in space.
K geo :: Geometrical (cis–trans) isomers need two like ligands that can be next to each other (cis) or opposite (trans): square planar {MA2B2} and octahedral {MA4B2}, {MA4BC}.
K opt :: A complex is optically active if it cannot be superimposed on its mirror image, that is, it has no plane of symmetry. Common case: octahedral complexes with two or three chelate rings.
K vbt :: Valence bond theory: the metal ion offers empty hybrid orbitals. $sp^3$ tetrahedral, $dsp^2$ square planar, $dsp^3$ trigonal bipyramidal, $d^2sp^3$ (inner) or $sp^3d^2$ (outer) octahedral.
K cft :: Crystal field theory: ligands split the d orbitals. Strong-field ligands give a large gap (Δ), so electrons pair up (low spin). Weak-field ligands give a small gap, so electrons stay unpaired (high spin).
K spec :: Spectrochemical series: {I-} &lt; {Br-} &lt; {Cl-} &lt; {F-} &lt; {OH-} &lt; {C2O4^2-} &lt; {H2O} &lt; {NCS-} &lt; EDTA &lt; {NH3} &lt; en &lt; {CN-} &lt; CO.
K gap :: The gap Δ increases with (i) a higher charge on the metal ion and (ii) a stronger-field ligand.
K colour :: A complex absorbs one colour and shows the complementary colour. The ligands around the metal decide which colour is absorbed.

# basics | Terms, Ligands & Coordination Number
N <h4>Read a formula</h4><p>In {K4[Fe(CN)6]}: central ion {Fe^2+}, ligand {CN-}, coordination sphere {[Fe(CN)6]^4-}, counter ion {K+}, coordination number 6.</p>
N <h4>Ligands</h4><table><tr><th>Type</th><th>Examples</th></tr><tr><td>Monodentate</td><td>{NH3}, {H2O}, {Cl-}, {OH-}, {CN-}, CO</td></tr><tr><td>Bidentate</td><td>en (ethylenediamine), {C2O4^2-} (oxalate)</td></tr><tr><td>Hexadentate</td><td>{EDTA^4-}</td></tr><tr><td>Ambidentate</td><td>{NO2-} (N or O), {SCN-} (S or N)</td></tr></table>
F Coordination number :: \text{CN}=\sum(\text{number}\times\text{denticity})
F Oxidation state :: x+\sum(\text{charge of ligands})=\text{charge of sphere}
M Split off the counter ions to get the charge on the bracket.
M Write each ligand's charge and denticity.
M Solve for x (oxidation state) and add donor atoms (coordination number).
T en and oxalate count <b>twice</b>, EDTA counts <b>six</b>. This is the most common coordination number trap.
Q 260515M | Which of the following is a homoleptic complex?
= {[Co(NH3)6]^3+}
- {[Co(NH3)4Cl2]+} || {[Pt(NH3)2Cl2]} || {[Co(NH3)5Br]^2+}
c @homo
> {[Co(NH3)6]^3+} has only {NH3} as ligand: homoleptic.
> The others have {NH3} together with {Cl-} or {Br-}: heteroleptic.
Q 260420E | Which of the following is a heteroleptic complex?
= {[Co(NH3)4Cl2]+}
- {[Fe(CN)6]^4-} || {[Cu(NH3)4]^2+} || {[Ni(CO)4]}
c @homo
> {[Co(NH3)4Cl2]+} has two kinds of ligand, {NH3} and {Cl-}.
> Each of the others has a single kind of ligand.
Q 260513M | Which of the following is a hexadentate ligand?
= {EDTA^4-}
- Ethylenediamine || Oxalate ion || Ammonia
c @lig
> EDTA⁴⁻ has 2 nitrogen and 4 oxygen donor atoms: 6 in all.
> Ethylenediamine and oxalate are bidentate, ammonia is monodentate.
Q 260413M | Which of the following is a negative ligand?
= Oxalate
- Ammonia || Carbon monoxide || Ethylenediamine
c @lcharge
> Oxalate is {C2O4^2-}, with charge −2.
> {NH3}, CO and en are neutral molecules.
Q 260411E | Which of the following is an ambidentate ligand?
= {SCN-}
- {NH3} || {C2O4^2-} || {OH-}
c @lig
> {SCN-} can bond through S (thiocyanato) or through N (isothiocyanato), one at a time.
> {C2O4^2-} also has two donor atoms, but it uses both together: it is bidentate, not ambidentate.
Q 260411E | Which set contains NO ambidentate ligand?
= {NH3}, {H2O}, {C2O4^2-}
- {NO2-}, {NH3}, {Cl-} || {SCN-}, {H2O}, CO || {NH3}, {NO2-}, {SCN-}
c @lig
> {NO2-} (N or O) and {SCN-} (S or N) are ambidentate.
> Only the first set has neither of them.
Q 260419E | Which complex contains only neutral ligands?
= {[Ni(CO)4]}
- {[Ni(CN)4]^2-} || {[Fe(C2O4)3]^3-} || {[CoCl4]^2-}
c @lcharge
> CO is a neutral molecule.
> {CN-}, {C2O4^2-} and {Cl-} are anions.
Q 260420E | Which of the following is a neutral complex?
= {[Co(NH3)3Cl3]}
- {[Co(NH3)6]Cl3} || {K4[Fe(CN)6]} || {[Cu(NH3)4]SO4}
c A neutral complex has zero charge on the coordination sphere, so it has no counter ion.
> {[Co(NH3)3Cl3]}: $+3+0+3(-1)=0$. No counter ion: neutral.
> The others have counter ions {Cl-}, {K+} or {SO4^2-}, so their spheres are charged.
Q 260420M | The coordination number of cobalt in {[Co(en)3]^3+} is
= 6
- 3 || 4 || 2
c @cn
f $\text{CN}=\text{number of ligands}\times\text{denticity}$
> en is {H2N-CH2-CH2-NH2} with two donor N atoms: bidentate.
> $\text{CN}=3\times2=6$
! 3 is the number of ligands, not of donor atoms.
Q 260419M | The oxidation state of cobalt in {[Co(NH3)6]^3+} is
= +3
- +2 || +6 || 0
c @ox
> {NH3} is neutral.
> $x+6(0)=+3$, so $x=+3$.
Q 260416M | The oxidation state of cobalt in {[Co(NH3)5Br]SO4} is
= +3
- +2 || +1 || +4
c @ox
> The counter ion is {SO4^2-}, so the sphere has charge +2: {[Co(NH3)5Br]^2+}.
> $x+5(0)+(-1)=+2$, so $x=+3$.
! Do not forget the −1 of {Br-} inside the bracket.
Q 260415M | The sum of the coordination number and the oxidation number of M in {[M(en)2(C2O4)]Cl} is
= 9
- 8 || 7 || 6
c @cn
> Coordination number: en is bidentate, oxalate is bidentate: $2\times2+2=6$.
> Counter ion {Cl-}, so the sphere is +1: $x+2(0)+(-2)=+1$, $x=+3$.
> Sum $=6+3=9$.
Q 260417M | How many of these complexes contain only monodentate ligands? (a) {[Ni(CN)4]^2-} (b) {[AlF6]^3-} (c) {[Cu(NH3)4]^2+} (d) {[Al(C2O4)3]^3-}
= 3
- 1 || 2 || 4
c @lig
> {CN-}, {F-} and {NH3} are monodentate: a, b and c.
> {C2O4^2-} is bidentate: d is out. So 3 complexes.
Q 260415M | In potassium hexacyanoferrate(II), the central metal ion acts as
= a Lewis acid
- a Lewis base || a ligand || a counter ion
c @werner
> {Fe^2+} accepts lone pairs from six {CN-} ions.
> An electron-pair acceptor is a Lewis acid.
Q 260416E | The number of ligand donor atoms directly bonded to the metal ion in a complex is its
= coordination number
- oxidation number || primary valency || effective atomic number
c @cn
> By definition, the number of donor atoms attached to the metal ion is the coordination number (Werner's secondary valency).
Q 260512M | How many electron pairs are used in forming the coordinate bonds of cisplatin, {[Pt(NH3)2Cl2]}?
= 4
- 2 || 6 || 8
c Each coordinate bond is made by one lone pair from a donor atom.
> Four monodentate ligands: 2 {NH3} + 2 {Cl-}.
> 4 donor atoms give 4 electron pairs (8 electrons).
Q 250427E | How many moles of donor atoms are present in one mole of {K4[Fe(CN)6]}?
= 6
- 4 || 10 || 12
c @cn
> Each {CN-} donates through one atom (C): monodentate.
> 6 {CN-} per formula unit give 6 donor atoms, so 1 mole has 6 moles of donor atoms.
Q 260416M | Which ion in haemoglobin is responsible for the transport of oxygen?
= {Fe^2+}
- {Fe^3+} || {Mg^2+} || {Co^3+}
c Many biological molecules are complexes: haemoglobin (Fe), chlorophyll (Mg), vitamin {B12} (Co).
> Haemoglobin is a complex of {Fe^2+} with a porphyrin ring. {O2} binds to this ion.
> {Mg^2+} is in chlorophyll and Co in vitamin {B12}.

# naming | IUPAC Names & EAN Rule
N <h4>Naming rules</h4><ol><li>Cation first, then anion.</li><li>Inside the bracket: ligands in alphabetical order, then the metal, then its oxidation state in Roman numerals.</li><li>Anionic ligands end in -o or -ido (chlorido, cyanido, oxalato). Neutral: {H2O} aqua, {NH3} ammine, CO carbonyl.</li><li>Use bis, tris for ligands that already have a number word (en).</li><li>If the complex is an <b>anion</b>, the metal ends in -ate (ferrate, cuprate, platinate).</li></ol>
N <h4>EAN of common complexes</h4><table><tr><th>Complex</th><th>Z − X + Y</th><th>Obeys?</th></tr><tr><td>{[Fe(CN)6]^4-}</td><td>26 − 2 + 12 = 36</td><td>Yes</td></tr><tr><td>{[Fe(CN)6]^3-}</td><td>26 − 3 + 12 = 35</td><td>No</td></tr><tr><td>{[Co(NH3)6]^3+}</td><td>27 − 3 + 12 = 36</td><td>Yes</td></tr><tr><td>{[Cu(NH3)4]^2+}</td><td>29 − 2 + 8 = 35</td><td>No</td></tr><tr><td>{[Pt(NH3)6]^4+}</td><td>78 − 4 + 12 = 86</td><td>Yes</td></tr></table>
F Effective atomic number :: \text{EAN}=Z-X+Y
F Y (electrons donated) :: Y=2\times\text{coordination number}
M Find the oxidation state X.
M Find the coordination number and double it to get Y.
M $\text{EAN}=Z-X+Y$. Compare with 36, 54, 86.
T Atomic numbers you need: Cr 24, Mn 25, Fe 26, Co 27, Ni 28, Cu 29, Zn 30, Pd 46, Pt 78.
Q 260420M | The formula of bis(ethylenediamine)dithiocyanatoplatinum(IV) ion is
= {[Pt(en)2(SCN)2]^2+}
- {[Pt(en)2(SCN)2]^4+} || {[Pt(en)(SCN)2]^2+} || {[Pt(en)2(SCN)2]}
c @ox
> “bis(ethylenediamine)” = 2 en, “dithiocyanato” = 2 {SCN-}, Pt is +4.
> Charge $=+4+2(0)+2(-1)=+2$.
Q P | The IUPAC name of {[Co(NH3)5Cl]Cl2} is
= pentaamminechloridocobalt(III) chloride
- pentaamminechloridocobalt(II) chloride || chloridopentaamminecobaltate(III) || pentaamminetrichloridocobalt(III)
c Name the cation first, ligands in alphabetical order, then the metal with its oxidation state.
> Two {Cl-} are outside, so the sphere is +2: $x-1=+2$, $x=+3$.
> Ligands: ammine before chlorido. The complex is a cation, so the metal stays “cobalt”.
> Name: pentaamminechloridocobalt(III) chloride.

# isomerism | Isomerism
N <table><tr><th>Type</th><th>What changes</th><th>Example</th></tr><tr><td>Ionisation</td><td>Ligand and counter ion exchange places</td><td>{[Co(NH3)5SO4]Br} and {[Co(NH3)5Br]SO4}</td></tr><tr><td>Linkage</td><td>Different donor atom of an ambidentate ligand</td><td>–{NO2} and –ONO</td></tr><tr><td>Coordination</td><td>Ligands exchange between two complex ions</td><td>{[Co(NH3)6][Cr(CN)6]} and {[Cr(NH3)6][Co(CN)6]}</td></tr><tr><td>Solvate (hydrate)</td><td>Water inside or outside the sphere</td><td>{[Cr(H2O)6]Cl3} and {[Cr(H2O)5Cl]Cl2.H2O}</td></tr><tr><td>Geometrical</td><td>cis or trans</td><td>{[Pt(NH3)2Cl2]}</td></tr><tr><td>Optical</td><td>Mirror images</td><td>{[Co(en)3]^3+}, cis-{[Co(en)2Cl2]+}</td></tr></table>
F Shows cis–trans :: \text{MA}_2\text{B}_2\ (\text{square planar}),\ \text{MA}_4\text{B}_2\ (\text{octahedral})
F Never cis–trans :: \text{tetrahedral complexes}
T Two complex ions in one formula → coordination. {NO2-} or {SCN-} → linkage. Water moving out → solvate.
Q 260520M | {[Co(NH3)5SO4]Br} and {[Co(NH3)5Br]SO4} are
= ionisation isomers
- linkage isomers || coordination isomers || solvate isomers
c @iso
> In the first, {SO4^2-} is a ligand and {Br-} is the counter ion. In the second they have exchanged places.
> They give different ions in water ({Br-} or {SO4^2-}), so they are ionisation isomers.
Q 260519M | {[Co(NH3)6][Cr(CN)6]} and {[Cr(NH3)6][Co(CN)6]} show
= coordination isomerism
- ionisation isomerism || linkage isomerism || geometrical isomerism
c @iso
> Both the cation and the anion are complex ions.
> The ligands {NH3} and {CN-} are exchanged between the two metals: coordination isomerism.
Q 260519E | Which of the following can show linkage isomerism?
= {[Co(NH3)5(NO2)]Cl2}
- {[Co(NH3)5Cl]Cl2} || {[Co(NH3)6]Cl3} || {[Cr(H2O)6]Cl3}
c @iso
> Linkage isomerism needs an ambidentate ligand.
> {NO2-} can bond through N (nitro, yellow) or O (nitrito, red). {Cl-}, {NH3} and {H2O} have only one donor atom.
Q 260512M | {[Co(NH3)5(NO2)]^2+} and {[Co(NH3)5(ONO)]^2+} are examples of
= linkage isomers
- ionisation isomers || optical isomers || solvate isomers
c @iso
> The only difference is the donor atom of {NO2-}: N in the first, O in the second.
> So they are linkage isomers.
Q 260515E | Which pair represents solvate isomers?
= {[Cr(H2O)6]Cl3} and {[Cr(H2O)5Cl]Cl2.H2O}
- {[Co(NH3)5SO4]Br} and {[Co(NH3)5Br]SO4} || {[Co(NH3)6][Cr(CN)6]} and {[Cr(NH3)6][Co(CN)6]} || cis- and trans-{[Pt(NH3)2Cl2]}
c @iso
> In the first compound all 6 water molecules are ligands. In the second, one water is outside the sphere as water of crystallisation.
> The place of the solvent (water) differs: solvate or hydrate isomers.
Q 260416E | The ionisation isomer of {[Cr(H2O)4Cl(NO2)]Cl} is
= {[Cr(H2O)4Cl2]NO2}
- {[Cr(H2O)4Cl(ONO)]Cl} || {[Cr(H2O)4(NO2)2]Cl} || {[Cr(H2O)4Cl2](NO2)2}
c @iso
> Counter ion here is {Cl-}. Exchange it with the ligand {NO2-}.
> Now both {Cl-} are inside and {NO2-} is outside: {[Cr(H2O)4Cl2]NO2}.
! {[Cr(H2O)4Cl(ONO)]Cl} is the <b>linkage</b> isomer.
Q 260513E | Which complex exhibits geometrical isomerism?
= {[Pt(NH3)2Cl2]}
- {[Ni(CO)4]} || {[Zn(NH3)4]^2+} || {[Co(NH3)6]^3+}
c @geo
> {[Pt(NH3)2Cl2]} is square planar of type {MA2B2}: cis and trans forms exist.
> {[Ni(CO)4]} and {[Zn(NH3)4]^2+} are tetrahedral, and {[Co(NH3)6]^3+} has all ligands alike.
Q 260419E | How many geometrical isomers (diastereoisomers) does an octahedral complex {MA4BC} have?
= 2
- 1 || 3 || 4
c @geo
> Look only at B and C, because the four A ligands are the same.
> B and C can be next to each other (cis) or opposite (trans): 2 isomers.
Q 260520M | Which complex exhibits optical isomerism?
= {[Co(en)3]^3+}
- {[Co(NH3)6]^3+} || {[Pt(NH3)2Cl2]} || {[Ni(CN)4]^2-}
c @opt
> Three en rings around the metal are arranged like a propeller. It has no plane of symmetry.
> Its mirror image cannot be placed on it, so d and l forms exist.
> The others all have a plane of symmetry.

# bonding | Valence Bond Theory & Geometry
N <table><tr><th>Complex</th><th>d electrons</th><th>Hybridisation</th><th>Geometry</th><th>Unpaired</th></tr><tr><td>{[Co(NH3)6]^3+}</td><td>$d^6$</td><td>$d^2sp^3$</td><td>Octahedral (inner)</td><td>0</td></tr><tr><td>{[CoF6]^3-}</td><td>$d^6$</td><td>$sp^3d^2$</td><td>Octahedral (outer)</td><td>4</td></tr><tr><td>{[Ni(CN)4]^2-}</td><td>$d^8$</td><td>$dsp^2$</td><td>Square planar</td><td>0</td></tr><tr><td>{[NiCl4]^2-}</td><td>$d^8$</td><td>$sp^3$</td><td>Tetrahedral</td><td>2</td></tr><tr><td>{[Fe(CO)5]}</td><td>$d^8$</td><td>$dsp^3$</td><td>Trigonal bipyramidal</td><td>0</td></tr></table>
F Magnetic moment :: \mu=\sqrt{n(n+2)}\ \text{BM}
F Strong ligand (CN⁻, CO, NH₃ with Co³⁺) :: \text{electrons pair}\Rightarrow\text{inner orbital}
F Weak ligand (F⁻, Cl⁻, H₂O) :: \text{no pairing}\Rightarrow\text{outer orbital}
M Find the oxidation state and the number of d electrons.
M Strong or weak ligand? Pair the electrons only for strong ligands.
M Count empty orbitals needed (= coordination number) and name the hybridisation.
M Count unpaired electrons for magnetism.
T Coordination number 4: strong ligand with $d^8$ → square planar; weak ligand → tetrahedral.
Q 260519E | The geometry of {[NiCl4]^2-} is
= tetrahedral
- square planar || octahedral || trigonal bipyramidal
c @vbt
> Ni is +2: $3d^8$, with 2 unpaired electrons.
> {Cl-} is a weak-field ligand, so the electrons do not pair and no 3d orbital becomes free.
> One 4s and three 4p orbitals are used: $sp^3$, tetrahedral.
Q 260419M | The hybridisation of nickel in {[NiCl4]^2-} is
= $sp^3$
- $dsp^2$ || $sp^3d^2$ || $d^2sp^3$
c @vbt
> {Ni^2+} is $3d^8$ and {Cl-} is weak: no pairing.
> 4 ligands need 4 empty orbitals: 4s + three 4p = $sp^3$. It is paramagnetic with 2 unpaired electrons.
Q 260512E | The geometry of {[Ni(CN)4]^2-} is
= square planar
- tetrahedral || octahedral || trigonal bipyramidal
c @vbt
> {Ni^2+} is $3d^8$. {CN-} is a strong-field ligand and pairs up the electrons.
> One 3d orbital becomes empty. Orbitals used: one 3d + 4s + two 4p = $dsp^2$.
> $dsp^2$ is square planar, and the complex is diamagnetic.
Q 260515E | The hybridisation of cobalt in {[CoF6]^3-} is
= $sp^3d^2$
- $d^2sp^3$ || $dsp^2$ || $sp^3$
c @vbt
> Co is +3: $3d^6$. {F-} is a weak ligand, so the electrons are not paired.
> No 3d orbital is free, so outer 4d orbitals are used: 4s + three 4p + two 4d = $sp^3d^2$.
Q 260515M | The geometry of {[CoF6]^3-} is
= octahedral
- square planar || tetrahedral || square pyramidal
c @vbt
> Coordination number = 6.
> Six ligands around a metal ion are arranged at the corners of an octahedron ($sp^3d^2$).
Q 260514M | The hybridisation and magnetic nature of {[CoF6]^3-} are
= $sp^3d^2$ and paramagnetic
- $d^2sp^3$ and diamagnetic || $sp^3d^2$ and diamagnetic || $d^2sp^3$ and paramagnetic
c @vbt
> {Co^3+} $3d^6$ with weak {F-}: electrons stay as 1 pair + 4 unpaired.
> Outer orbitals are used: $sp^3d^2$. Four unpaired electrons make it paramagnetic ($\mu=4.9$ BM).
! {[Co(NH3)6]^3+} is the diamagnetic $d^2sp^3$ case.
Q 260514E | Which complex has four unpaired electrons?
= {[CoF6]^3-}
- {[Co(NH3)6]^3+} || {[Ni(CN)4]^2-} || {[Fe(CN)6]^4-}
c @cft
> {[CoF6]^3-}: $d^6$ with a weak ligand, 4 unpaired.
> {[Co(NH3)6]^3+} and {[Fe(CN)6]^4-}: $d^6$ with strong ligands, all paired. {[Ni(CN)4]^2-}: $d^8$, all paired.
Q 260416M | The number of unpaired electrons and the geometry of {[Co(NH3)6]^3+} are
= 0 and octahedral
- 4 and octahedral || 0 and square planar || 2 and tetrahedral
c @vbt
> {Co^3+} is $3d^6$. {NH3} acts as a strong ligand with {Co^3+}, so the 6 electrons form 3 pairs.
> Two 3d orbitals become free: $d^2sp^3$, octahedral, no unpaired electron.
Q 260411M | The hybridisation of the central metal in {[Fe(CO)5]} is
= $dsp^3$
- $sp^3d$ || $d^2sp^3$ || $sp^3$
c @vbt
> Fe is in the 0 state: 8 outer electrons. Strong CO pairs them all into four 3d orbitals.
> One 3d orbital is free: 3d + 4s + three 4p = $dsp^3$, trigonal bipyramidal.
Q 260413E | Which statement about {[Mn(CN)6]^3-} (Z of Mn = 25) is correct?
= It is an inner-orbital complex with 2 unpaired electrons
- It is an outer-orbital complex with 4 unpaired electrons || It is diamagnetic || It is tetrahedral
c @vbt
> Mn is +3: $3d^4$.
> Strong {CN-} forces the 4 electrons into three 3d orbitals: one pair + 2 unpaired.
> Two 3d orbitals are free: $d^2sp^3$, an inner-orbital octahedral complex, paramagnetic.

# crystal | Crystal Field Theory, Field Strength & Colour
N <p>In an <b>octahedral</b> field the d orbitals split into lower $t_{2g}$ (3 orbitals) and higher $e_g$ (2 orbitals). In a <b>tetrahedral</b> field the order is reversed and the gap is smaller: $\Delta_t=\frac49\Delta_o$.</p><ul><li>Δ &gt; P (pairing energy): low spin. Δ &lt; P: high spin.</li><li>Absorbs red → looks green. Absorbs orange → blue. Absorbs yellow → violet.</li></ul>
F Splitting relation :: \Delta_t=\dfrac49\,\Delta_o
F Weak to strong :: \text{I}^-<\text{Br}^-<\text{Cl}^-<\text{F}^-<\text{H}_2\text{O}<\text{NH}_3<\text{en}<\text{CN}^-<\text{CO}
T Donor atom shortcut: halogens &lt; O &lt; N &lt; C. Halide ligands are weakest, carbon donors ({CN-}, CO) strongest.
Q 260418E | The correct increasing order of ligand field strength is
= {Cl-} &lt; {H2O} &lt; {NH3} &lt; {CN-}
- {CN-} &lt; {NH3} &lt; {H2O} &lt; {Cl-} || {H2O} &lt; {Cl-} &lt; {CN-} &lt; {NH3} || {NH3} &lt; {Cl-} &lt; {H2O} &lt; {CN-}
c @spec
> Donor atoms: Cl (halogen), O, N, C.
> Strength rises as halogen &lt; O &lt; N &lt; C, so {Cl-} &lt; {H2O} &lt; {NH3} &lt; {CN-}.
Q 260418M | Which ligand has the highest field strength?
= CO
- {NH3} || {H2O} || {F-}
c @spec
> CO is at the strong end of the spectrochemical series.
> Order here: {F-} &lt; {H2O} &lt; {NH3} &lt; CO.
Q 260417E | Which ligand has the lowest field strength?
= {Br-}
- {F-} || {OH-} || {NH3}
c @spec
> Among halides the field strength is {I-} &lt; {Br-} &lt; {Cl-} &lt; {F-}.
> {F-}, {OH-} and {NH3} are all stronger than {Br-}.
Q 260415E | Which ligand causes the greatest splitting of the d orbitals?
= {CN-}
- {Cl-} || {H2O} || {NH3}
c @spec
> Greatest splitting means strongest field.
> {Cl-} &lt; {H2O} &lt; {NH3} &lt; {CN-}, so {CN-}.
Q 260415E | Which complex has the highest number of unpaired electrons?
= {[FeF6]^3-}
- {[Fe(CN)6]^3-} || {[Co(NH3)6]^3+} || {[Ni(CN)4]^2-}
c @cft
> {[FeF6]^3-}: {Fe^3+} $d^5$, weak ligand, all 5 unpaired.
> {[Fe(CN)6]^3-}: $d^5$, strong ligand, 1 unpaired. The other two have 0.
Q 260413M | Which comparison of the crystal field splitting $\Delta_o$ is correct?
= {[Co(H2O)6]^2+} &lt; {[Co(H2O)6]^3+} and {[Fe(H2O)6]^3+} &lt; {[Fe(CN)6]^3-}
- {[Co(H2O)6]^2+} &gt; {[Co(H2O)6]^3+} and {[Fe(H2O)6]^3+} &lt; {[Fe(CN)6]^3-} || {[Co(H2O)6]^2+} &lt; {[Co(H2O)6]^3+} and {[Fe(H2O)6]^3+} &gt; {[Fe(CN)6]^3-} || {[Co(H2O)6]^2+} &gt; {[Co(H2O)6]^3+} and {[Fe(H2O)6]^3+} &gt; {[Fe(CN)6]^3-}
c @gap
> Same ligand, different charge: {Co^3+} attracts ligands more than {Co^2+}, so its $\Delta_o$ is larger.
> Same ion, different ligand: {CN-} is stronger than {H2O}, so {[Fe(CN)6]^3-} has the larger $\Delta_o$.
Q 260411E | A coordination compound absorbs red light. The colour observed is
= green
- red || blue || yellow
c @colour
> The colour seen is the complementary colour of the colour absorbed.
> Red and green are complementary, so it looks green.
Q 260515M | An aqueous solution of cobalt(II) chloride is pink because of the ion
= {[Co(H2O)6]^2+}
- {[CoCl4]^2-} || {[Co(H2O)4]^2+} || {[Co(OH)6]^4-}
c @colour
> In water, {Co^2+} is surrounded by six water molecules: {[Co(H2O)6]^2+}.
> This octahedral complex is pink.
Q 260514M | Pink {[Co(H2O)6]^2+} turns deep blue when concentrated HCl is added, because
= tetrahedral {[CoCl4]^2-} is formed
- {Co^2+} is oxidised to {Co^3+} || {[Co(H2O)6]^3+} is formed || {CoCl2} is precipitated
c @colour
> {[Co(H2O)6]^2+ + 4Cl- <=> [CoCl4]^2- + 6H2O}
> The ligand changes from {H2O} to {Cl-} and the shape from octahedral to tetrahedral. The gap changes, so the absorbed light and the colour change. Cobalt stays +2.
""")
def ean(codes, q, cx, Z, X, cn, right=None):
    Y = 2 * cn; v = Z - X + Y
    C.num('naming', codes, q, v, '', [Z + Y, Z - X + cn, v + 1, v - 1], '@ean', r'$\text{EAN}=Z-X+Y$', [f'Oxidation state of the metal in {cx}: $X={X}$', f'Coordination number = {cn}, so electrons donated $Y=2\\times{cn}={Y}$', rf'$\text{{EAN}}={Z}-{X}+{Y}={v}$' + (' This is the atomic number of a noble gas, so the rule is obeyed.' if v in (36, 54, 86) else ' This is not 36, 54 or 86, so the EAN rule is not obeyed.')], 'Count 2 electrons for every donor atom, not for every ligand.')
ean('260519M 260417E', 'The EAN of copper (Z = 29) in {[Cu(NH3)4]^2+} is', '{[Cu(NH3)4]^2+}', 29, 2, 4)
ean('260514M', 'The EAN of chromium (Z = 24) in {K3[Cr(C2O4)3]} is', '{[Cr(C2O4)3]^3-}', 24, 3, 6)
ean('260513M', 'The EAN of palladium (Z = 46) in {[Pd(NH3)6]^4+} is', '{[Pd(NH3)6]^4+}', 46, 4, 6)
ean('260418E', 'The EAN of iron (Z = 26) in {[Fe(CN)6]^3-} is', '{[Fe(CN)6]^3-}', 26, 3, 6)
ean('260418M', 'The EAN of iron (Z = 26) in {[Fe(CO)5]} is', '{[Fe(CO)5]}', 26, 0, 5)
ean('260417M', 'The EAN of cobalt (Z = 27) in {[Co(NH3)6]^3+} is', '{[Co(NH3)6]^3+}', 27, 3, 6)
C.add('naming', '260512E', 'Which of the following does NOT obey the EAN rule? (Z: Fe 26, Co 27, Zn 30, Pt 78)', '{[Fe(CN)6]^3-}', ['{[Fe(CN)6]^4-}', '{[Co(NH3)6]^3+}', '{[Pt(NH3)6]^4+}'], '@ean', r'$\text{EAN}=Z-X+Y$', ['{[Fe(CN)6]^4-}: $26-2+12=36$ (Kr). {[Co(NH3)6]^3+}: $27-3+12=36$ (Kr).', '{[Pt(NH3)6]^4+}: $78-4+12=86$ (Rn).', '{[Fe(CN)6]^3-}: $26-3+12=35$. Not a noble gas number.'])
C.add('naming', '250505E', 'Which complex does not follow the EAN rule? (Z: Cu 29, Zn 30, Fe 26, Ni 28)', '{[Cu(NH3)4]^2+}', ['{[Zn(NH3)4]^2+}', '{[Fe(CO)5]}', '{[Ni(CO)4]}'], '@ean', r'$\text{EAN}=Z-X+Y$', ['{[Zn(NH3)4]^2+}: $30-2+8=36$. {[Fe(CO)5]}: $26-0+10=36$. {[Ni(CO)4]}: $28-0+8=36$.', '{[Cu(NH3)4]^2+}: $29-2+8=35$, so it does not follow the rule.'])
C.bank('Coordination Compounds', {'IUPAC nomenclature': ('naming', 'Name the cation first. If the complex is an anion, the metal name ends in -ate and its oxidation state is written in Roman numerals.'), 'Effective atomic number': ('naming', '@ean'), 'Coordination number': ('basics', '@cn'), 'Isomerism': ('isomerism', '@geo'), 'Valence bond theory': ('bonding', '@vbt'),
       'Types of ligands': ('basics', '@lig'), 'Isomerism in complexes': ('isomerism', '@geo'), 'Spectrochemical series': ('crystal', '@spec'), 'Types of complexes': ('basics', '@lcharge')})
C.write()
