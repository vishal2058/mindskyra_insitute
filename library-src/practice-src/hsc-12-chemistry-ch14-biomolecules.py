#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 14 – Biomolecules (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _chem12 import Chapter
C = Chapter('hsc-12-chemistry-ch14-biomolecules', 'Biomolecules')
C.dsl(r"""
K carb :: Carbohydrates are classified by hydrolysis: monosaccharides cannot be hydrolysed, oligosaccharides give 2–10 units, polysaccharides give very many units.
K reduce :: A sugar is reducing if it has a free anomeric (hemiacetal) –OH, which can open to a free –CHO or C=O group. If both anomeric carbons are locked in the glycosidic bond, it is non-reducing.
K glu :: Each reaction of glucose shows one part of its structure: HI → straight chain of 6 C; {NH2OH} and HCN → C=O; {Br2} water → –CHO; {HNO3} → –CHO and primary –OH; acetic anhydride → five –OH.
K poly :: Starch, cellulose and glycogen are all made of glucose. The difference is in the type of glycosidic link (α or β) and branching.
K aa :: α-Amino acids have –{NH2} and –COOH on the same carbon. All except glycine have a chiral carbon. Essential amino acids cannot be made by the body and must come from food.
K zwit :: In an amino acid the –COOH gives {H+} to the –{NH2}, forming a zwitterion {H3N+-CHR-COO-}. At the isoelectric point it has no net charge and does not move in an electric field.
K prot :: Proteins are chains of amino acids joined by peptide bonds –CO–NH–. Fibrous proteins are thread-like and insoluble in water; globular proteins are folded into balls and soluble.
K struct :: Primary structure = sequence of amino acids. Secondary = α-helix or β-sheet (hydrogen bonds). Tertiary = overall folding. Quaternary = more than one chain together.
K enz :: Enzymes are biological catalysts, nearly all proteins. Each is specific to one reaction, and the name usually ends in -ase.
K na :: A nucleotide = sugar + base + phosphate. A nucleoside = sugar + base. DNA has deoxyribose with A, G, C, T; RNA has ribose with A, G, C, U.
K pair :: In DNA, A pairs with T (2 hydrogen bonds) and G pairs with C (3 hydrogen bonds). So A = T and G = C in amount.

# carbs | Carbohydrates: Types & Glucose
N <table><tr><th>Class</th><th>Examples</th></tr><tr><td>Monosaccharides</td><td>Glucose, fructose, ribose, galactose</td></tr><tr><td>Disaccharides</td><td>Sucrose, maltose, lactose</td></tr><tr><td>Trisaccharide</td><td>Raffinose</td></tr><tr><td>Polysaccharides</td><td>Starch, cellulose, glycogen</td></tr></table>
N <h4>Reactions of glucose</h4><table><tr><th>Reagent</th><th>Product</th><th>What it proves</th></tr><tr><td>HI, heat</td><td>n-Hexane</td><td>6 carbons in a straight chain</td></tr><tr><td>{NH2OH}</td><td>Oxime</td><td>C=O group</td></tr><tr><td>{Br2} water</td><td>Gluconic acid</td><td>–CHO group</td></tr><tr><td>Dil. {HNO3}</td><td>Saccharic acid</td><td>–CHO and one –{CH2OH}</td></tr><tr><td>Acetic anhydride</td><td>Pentaacetate</td><td>Five –OH groups</td></tr></table><p>Glucose is an aldohexose (<b>dextrose</b>, dextrorotatory). Fructose is a ketohexose (laevorotatory).</p>
F Glucose, fructose :: \ce{C6H12O6}
F Stereoisomers :: 2^n\ (n=\text{chiral carbons})
F Chiral carbons :: \text{glucose (open) }4,\ \text{fructose (open) }3
T “Aldo” or “keto” tells the group, “tri, tetr, pent, hex” tells the carbons. Ribose = aldopentose, fructose = ketohexose.
Q P | Glucose on oxidation with bromine water gives
= gluconic acid
- saccharic acid || n-hexane || sorbitol
c @glu
> Bromine water is mild. It oxidises only –CHO to –COOH.
> {OHC-(CHOH)4-CH2OH ->[Br2/H2O] HOOC-(CHOH)4-CH2OH}: gluconic acid.
! Saccharic acid forms with dilute {HNO3}, which also oxidises –{CH2OH}.
Q P | Which reaction shows that glucose has five –OH groups?
= Formation of pentaacetate with acetic anhydride
- Formation of an oxime with hydroxylamine || Formation of n-hexane with HI || Formation of gluconic acid with bromine water
c @glu
> Each –OH group takes one acetyl group.
> Five acetyl groups enter, so there are five –OH groups, all on different carbons.
Q P | Fructose is
= a ketohexose
- an aldohexose || an aldopentose || a ketopentose
c @carb
> Fructose {C6H12O6} has 6 carbons: hexose.
> Its C=O is at C2, so it is a ketone: ketohexose.
Q P | Glucose reacts with dilute nitric acid to give
= saccharic acid
- gluconic acid || glucose cyanohydrin || lactic acid
c @glu
> Dilute {HNO3} oxidises both ends: –CHO and –{CH2OH} become –COOH.
> The product is a dicarboxylic acid, saccharic (glucaric) acid.

# disacch | Disaccharides & Polysaccharides
N <table><tr><th>Sugar</th><th>Units</th><th>Link</th><th>Reducing?</th></tr><tr><td>Sucrose</td><td>α-D-glucose + β-D-fructose</td><td>α,β-1,2</td><td><b>No</b></td></tr><tr><td>Maltose</td><td>2 α-D-glucose</td><td>α-1,4</td><td>Yes</td></tr><tr><td>Lactose</td><td>β-D-galactose + β-D-glucose</td><td>β-1,4</td><td>Yes</td></tr></table><table><tr><th>Polysaccharide</th><th>Structure</th></tr><tr><td>Amylose (starch, 20%)</td><td>Unbranched, α-1,4; blue with iodine</td></tr><tr><td>Amylopectin (starch, 80%)</td><td>Branched, α-1,4 and α-1,6</td></tr><tr><td>Cellulose</td><td>Straight, β-1,4; plant cell wall</td></tr><tr><td>Glycogen</td><td>Highly branched, α-1,4 and α-1,6; animal storage</td></tr></table>
F Hydrolysis of sucrose :: \ce{C12H22O11 + H2O ->}\ \text{glucose + fructose}
F Invert sugar :: \text{rotation changes from }+\text{ to }-
T Non-reducing sugar in any CET option list = sucrose.
Q P | The glycosidic linkage in maltose is
= α-1,4
- β-1,4 || α,β-1,2 || α-1,6
c @reduce
> Maltose is made of two α-D-glucose units.
> C1 of the first is joined to C4 of the second: α-1,4.
Q P | Cellulose is a polymer of
= β-D-glucose with β-1,4 links
- α-D-glucose with α-1,4 links || β-D-fructose with β-1,2 links || α-D-glucose with α-1,6 links
c @poly
> β-1,4 links make long straight chains, held side by side by hydrogen bonds.
> This gives strong fibres for plant cell walls. Humans have no enzyme to break β-links, so we cannot digest it.
Q P | Hydrolysis of lactose gives
= glucose and galactose
- glucose and fructose || two glucose units || galactose and fructose
c @carb
> Lactose is milk sugar, a disaccharide.
> {C12H22O11 + H2O} gives glucose + galactose. (Sucrose gives glucose + fructose, maltose gives 2 glucose.)
Q P | Which storage polysaccharide is present in animals?
= Glycogen
- Amylose || Cellulose || Amylopectin
c @poly
> Animals store glucose as glycogen in the liver and muscles.
> Amylose and amylopectin are parts of plant starch.

# proteins | Amino Acids & Proteins
N <ul><li><b>Essential amino acids:</b> valine, leucine, isoleucine, lysine, threonine, methionine, phenylalanine, tryptophan, histidine (arginine is semi-essential).</li><li><b>Acidic:</b> aspartic acid, glutamic acid. <b>Basic:</b> lysine, arginine, histidine.</li><li><b>With sulphur:</b> cysteine, methionine. <b>Achiral:</b> glycine.</li></ul>
N <table><tr><th></th><th>Fibrous</th><th>Globular</th></tr><tr><td>Shape</td><td>Thread-like</td><td>Folded, round</td></tr><tr><td>In water</td><td>Insoluble</td><td>Soluble</td></tr><tr><td>Examples</td><td>Keratin (hair, nails), myosin (muscles), collagen</td><td>Insulin, albumin, haemoglobin, enzymes</td></tr></table><p><b>Denaturation</b> (heat, acid) destroys secondary and tertiary structures. The primary structure stays.</p>
F Peptide bond :: -\text{CO}-\text{NH}-
F Bonds in a chain :: n\ \text{amino acids}\to(n-1)\ \text{peptide bonds}
F Zwitterion :: \ce{H3N+-CHR-COO-}
T Tripeptide = 3 amino acids but only 2 peptide bonds.
Q P | How many peptide bonds are present in a tetrapeptide?
= 3
- 4 || 2 || 5
c Each peptide bond joins two amino acids and removes one water molecule.
f $\text{peptide bonds}=n-1$
> Tetra = 4 amino acids, so $n=4$.
> Peptide bonds $=4-1=3$.
Q P | During denaturation of a protein, which structure is NOT destroyed?
= Primary
- Secondary || Tertiary || Quaternary
c @struct
> Heat or acid breaks weak forces such as hydrogen bonds, so the folding is lost.
> The strong covalent peptide bonds stay, so the sequence (primary structure) does not change. Example: boiling of an egg.
Q P | The α-helix structure of proteins is held by
= hydrogen bonds between C=O and N–H groups
- peptide bonds between chains || ionic bonds with metal ions || glycosidic bonds
c @struct
> The chain turns like a spiral. C=O of one amino acid forms a hydrogen bond with N–H of the fourth amino acid ahead.
> These many hydrogen bonds hold the helix.
Q P | At its isoelectric point, an amino acid
= does not move towards any electrode
- moves to the cathode || moves to the anode || breaks into ammonia and an acid
c @zwit
> At this pH the molecule is a zwitterion with one + and one − charge.
> Net charge is zero, so an electric field does not move it.

# enzymes | Enzymes & Lipids
N <table><tr><th>Enzyme</th><th>Reaction</th></tr><tr><td>Invertase (sucrase)</td><td>Sucrose → glucose + fructose</td></tr><tr><td>Zymase</td><td>Glucose → ethanol + {CO2}</td></tr><tr><td>Maltase</td><td>Maltose → glucose</td></tr><tr><td>Amylase</td><td>Starch → maltose (saliva)</td></tr><tr><td>Glucose isomerase</td><td>Glucose → fructose</td></tr><tr><td>Pepsin, trypsin</td><td>Proteins → peptides, amino acids</td></tr></table>
F Lock and key :: \text{E}+\text{S}\rightleftharpoons\text{ES}\to\text{E}+\text{P}
F Enzyme lowers :: E_a\ (\text{not }\Delta H)
T The first part of the name is the substance acted on: malt-ase on maltose, lact-ase on lactose.
Q P | Which enzyme converts glucose into ethanol?
= Zymase
- Invertase || Maltase || Amylase
c @enz
> {C6H12O6 ->[zymase] 2C2H5OH + 2CO2}: fermentation.
> Invertase acts on sucrose, maltase on maltose and amylase on starch.

# nucleic | Nucleic Acids: DNA & RNA
N <table><tr><th></th><th>DNA</th><th>RNA</th></tr><tr><td>Sugar</td><td>2-Deoxyribose</td><td>Ribose</td></tr><tr><td>Bases</td><td>A, G, C, <b>T</b></td><td>A, G, C, <b>U</b></td></tr><tr><td>Strands</td><td>Double helix</td><td>Usually single</td></tr></table><ul><li><b>Purines</b> (two rings): adenine, guanine. <b>Pyrimidines</b> (one ring): cytosine, thymine, uracil.</li><li>Nucleotides are joined by phosphodiester bonds between 3′ and 5′ carbons.</li></ul>
F Nucleoside :: \text{base + sugar}
F Nucleotide :: \text{base + sugar + phosphate}
F Chargaff's rule :: A=T,\ G=C
T Purines are AG (“pure silver”, Ag). CUT are pyrimidines (C, U, T).
Q P | The number of hydrogen bonds between guanine and cytosine in DNA is
= 3
- 2 || 1 || 4
c @pair
> A and T are joined by 2 hydrogen bonds.
> G and C are joined by 3, so DNA with more G–C pairs is harder to separate.
Q P | A sample of double-stranded DNA has 30% adenine. The percentage of guanine is
= 20%
- 30% || 40% || 70%
c @pair
f $A=T,\quad G=C,\quad A+T+G+C=100\%$
> A = 30%, so T = 30%. Together 60%.
> G + C = 100 − 60 = 40%.
> G = C, so G = 20%.
Q P | Which base is a purine?
= Guanine
- Cytosine || Thymine || Uracil
c @na
> Purines have two joined rings: adenine and guanine.
> Cytosine, thymine and uracil have one ring: pyrimidines.
Q P | A nucleoside is made of
= a base and a sugar
- a base, a sugar and a phosphate || a sugar and a phosphate || a base and a phosphate
c @na
> Nucleo<b>s</b>ide: base + sugar only.
> Adding phosphate gives a nucleo<b>t</b>ide.
""")
C.bank('Biomolecules', {'Structure of glucose': ('carbs', '@glu'), 'Disaccharides': ('disacch', '@carb'), 'Proteins': ('proteins', '@prot'), 'Nucleic acids': ('nucleic', '@na'), 'Amino acids': ('proteins', '@aa'), 'Carbohydrates: classification': ('carbs', '@carb'), 'Lipids': ('enzymes', 'In omega-3 fatty acids the first C=C bond is at the third carbon counted from the {CH3} end.'),
       'Proteins: functions': ('proteins', '@prot'), 'Proteins: structure': ('proteins', '@prot'), 'Reducing and non-reducing sugars': ('disacch', '@reduce'), 'Enzymes': ('enzymes', '@enz')})
C.write()
