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
# ── more dated PYQs and practice sets ──
SU = {'monosaccharide': {'Glucose': 'single sugar unit', 'Fructose': 'single sugar unit', 'Galactose': 'single sugar unit', 'Ribose': 'single sugar unit', 'Mannose': 'single sugar unit'}, 'disaccharide': {'Sucrose': 'glucose + fructose', 'Maltose': 'glucose + glucose', 'Lactose': 'glucose + galactose'}, 'trisaccharide': {'Raffinose': 'glucose + fructose + galactose'}, 'polysaccharide': {'Starch': 'many α-glucose units', 'Cellulose': 'many β-glucose units', 'Glycogen': 'many α-glucose units'}}
KC = 'Monosaccharides cannot be hydrolysed. Oligosaccharides give 2 to 10 units. Polysaccharides give very many units.'
C.pick('carbs', 'Which of the following is NOT a disaccharide?', {'a': SU['monosaccharide'] | SU['trisaccharide'], 'disaccharide': SU['disaccharide']}, 'a', KC, codes='260519M', extra=2)
C.pick('carbs', 'Which of the following is an oligosaccharide?', {'o': SU['disaccharide'] | SU['trisaccharide'], 'm': SU['monosaccharide'], 'p': SU['polysaccharide']}, 'o', KC, codes='260419M', extra=2)
for t in ('monosaccharide', 'polysaccharide'): C.pick('carbs', f'Which of the following is a {t}?', SU, t, KC, extra=3)
AK = {'aldohexose': {'Glucose': '6 C with –CHO', 'Galactose': '6 C with –CHO', 'Mannose': '6 C with –CHO'}, 'ketohexose': {'Fructose': '6 C with C=O at C2'}, 'aldopentose': {'Ribose': '5 C with –CHO', 'Xylose': '5 C with –CHO', '2-Deoxyribose': '5 C with –CHO'}, 'ketotriose': {'Dihydroxyacetone': '3 C with a ketone group'}, 'aldotetrose': {'Erythrose': '4 C with –CHO'}}
C.pick('carbs', 'Which of the following is an aldohexose?', AK, 'aldohexose', '@carb', codes='260419M', extra=2); C.pick('carbs', 'Which of the following is an aldopentose?', AK, 'aldopentose', '@carb', extra=2); C.pick('carbs', 'Which of the following is a ketose?', {'k': AK['ketohexose'] | AK['ketotriose'], 'a': AK['aldohexose'] | AK['aldopentose']}, 'k', '@carb', extra=1)
HY = {'sucrose': ('glucose and fructose', 'This 1 : 1 mixture is called invert sugar.'), 'maltose': ('only glucose', 'Two glucose units.'), 'lactose': ('glucose and galactose', 'Lactose is milk sugar.'), 'raffinose': ('glucose, galactose and fructose', 'It is a trisaccharide.')}
C.ask('disacch', 'Hydrolysis of @ gives', HY, 'Learn the units of each sugar: they are asked almost every year.', codes={'sucrose': '260515E'})
C.add('disacch', '250505E', 'Which carbohydrate gives glucose, galactose and fructose on hydrolysis?', 'Raffinose', ['Sucrose', 'Lactose', 'Maltose'], 'Learn the units of each sugar: they are asked almost every year.', None, ['Three different units are formed, so it is a trisaccharide: raffinose.'])
C.add('disacch', '250421E', 'Which sugar gives invert sugar on hydrolysis?', 'Sucrose', ['Maltose', 'Lactose', 'Cellulose'], 'Learn the units of each sugar: they are asked almost every year.', None, ['Sucrose is dextrorotatory. The mixture of glucose and fructose formed is laevorotatory.', 'The sign is inverted, so the mixture is called invert sugar.'])
C.add('disacch', '260419E', 'Which pair of sugars contains galactose units in both?', 'Lactose and raffinose', ['Sucrose and maltose', 'Maltose and lactose', 'Sucrose and raffinose'], 'Learn the units of each sugar: they are asked almost every year.', None, ['Lactose = glucose + galactose.', 'Raffinose = galactose + glucose + fructose.'])
LK = {'sucrose': ('α,β-1,2-glycosidic', 'C1 of α-glucose is joined to C2 of β-fructose.'), 'maltose': ('α-1,4-glycosidic', 'C1 of one α-glucose is joined to C4 of the next.'), 'lactose': ('β-1,4-glycosidic', 'C1 of β-galactose is joined to C4 of glucose.'), 'cellulose': ('β-1,4-glycosidic', 'β-glucose units are joined C1 to C4.'), 'amylose': ('α-1,4-glycosidic', 'α-glucose units are joined C1 to C4 in a straight chain.'), 'the branch points of amylopectin': ('α-1,6-glycosidic', 'The chain is α-1,4 and each branch starts with α-1,6.')}
C.ask('disacch', 'The linkage present in @ is', LK, '@glu', codes={'lactose': '260512E 260418E', 'maltose': '260420M 250425M', 'cellulose': '250423M', 'amylose': '250425E'})
RS = {'non-reducing': {'Sucrose': 'both anomeric carbons are used in the bond: non-reducing'}, 'reducing': {'Maltose': 'one free anomeric carbon: reducing', 'Lactose': 'one free anomeric carbon: reducing', 'Glucose': 'free –CHO: reducing', 'Fructose': 'changes to an aldose in alkali: reducing'}}
C.pick('disacch', 'Which of the following is a non-reducing sugar?', RS, 'non-reducing', '@reduce', codes='260515M'); C.pick('disacch', 'Which of the following is a reducing sugar?', {'r': RS['reducing'], 'n': {'Sucrose': 'non-reducing', 'Starch': 'polysaccharide, non-reducing', 'Cellulose': 'polysaccharide, non-reducing', 'Glycogen': 'polysaccharide, non-reducing'}}, 'r', '@reduce', extra=3)
GX = {'{HI}, heat': ('n-hexane', 'It proves that the 6 carbons are in a straight chain.'), '{Br2} water': ('gluconic acid', 'Mild oxidation changes –CHO to –COOH.'), 'dilute {HNO3}': ('saccharic acid', 'Both –CHO and {-CH2OH} become –COOH.'), '{NH2OH}': ('glucose oxime', 'It proves the presence of a C=O group.'), 'acetic anhydride': ('glucose pentaacetate', 'It proves the presence of five –OH groups.'), 'HCN': ('glucose cyanohydrin', 'It proves the presence of a C=O group.')}
C.ask('carbs', 'Glucose reacts with @ to give', GX, 'Each reaction of glucose proves one part of its open-chain structure.', codes={'{Br2} water': '260420E'})
GP = {'{NH2OH}': ('a carbonyl (C=O) group', 'An oxime forms only from C=O.'), 'acetic anhydride': ('five –OH groups', 'Five acetyl groups enter: pentaacetate.'), 'hot HI': ('a straight chain of six carbons', 'n-Hexane is formed.'), '{Br2} water': ('an aldehyde group', 'Only –CHO is oxidised by this mild reagent.'), 'dilute {HNO3}': ('a primary alcohol group', 'A dicarboxylic acid with 6 C is formed, so the other end is {-CH2OH}.')}
C.ask('carbs', 'The reaction of glucose with @ confirms the presence of', GP, 'Each reaction of glucose proves one part of its open-chain structure.', avoid={'{Br2} water': ['a carbonyl (C=O) group'], '{NH2OH}': ['an aldehyde group']}, codes={'{NH2OH}': '260415M', 'acetic anhydride': '260411M'})
AA = {'Glycine': ('–H', 'neutral'), 'Alanine': ('–{CH3}', 'neutral'), 'Valine': ('–{CH(CH3)2}', 'neutral'), 'Leucine': ('–{CH2CH(CH3)2}', 'neutral'), 'Serine': ('–{CH2OH}', 'neutral'), 'Cysteine': ('–{CH2SH}', 'neutral'), 'Aspartic acid': ('–{CH2COOH}', 'acidic'), 'Glutamic acid': ('–{CH2CH2COOH}', 'acidic'), 'Asparagine': ('–{CH2CONH2}', 'neutral'), 'Lysine': ('–{(CH2)4NH2}', 'basic'), 'Phenylalanine': ('–{CH2C6H5}', 'neutral')}
C.ask('proteins', 'The side chain (R) of the amino acid @ is', {k.lower(): (a, f'General formula: {{H2N-CH(R)-COOH}}. > For {k.lower()}, R = {a}.') for k, (a, b) in AA.items()}, '@aa', codes={'leucine': '250505E'})
C.ask('proteins', 'Which amino acid has the side chain @?', {a: (k, f'General formula: {{H2N-CH(R)-COOH}}. > R = {a} belongs to {k.lower()}.') for k, (a, b) in AA.items()}, '@aa', codes={'–{CH2CONH2}': '260514M', '–{CH3}': '250422E'}, only=['–{CH2CONH2}', '–{CH3}', '–H', '–{CH2SH}', '–{CH2OH}', '–{(CH2)4NH2}'])
ND = {t: {k: f'side chain {a}: {b}' for k, (a, b) in AA.items() if b == t} for t in ('neutral', 'acidic', 'basic')}; ND['basic'] |= {'Arginine': 'extra basic group in the side chain: basic', 'Histidine': 'basic ring in the side chain: basic'}
for t, cd in [('acidic', '250426E 250423E'), ('basic', ''), ('neutral', '250426M 250420E')]: C.pick('proteins', f'Which of the following is {"an" if t[0] == "a" else "a"} {t} amino acid?', ND, t, '@aa', codes=cd, extra=2)
ES = {'essential': {x: 'not made in the body: essential' for x in ('Valine', 'Leucine', 'Lysine', 'Tryptophan', 'Phenylalanine', 'Methionine', 'Threonine')}, 'non-essential': {x: 'made in the body: non-essential' for x in ('Glycine', 'Alanine', 'Serine', 'Aspartic acid', 'Glutamic acid', 'Proline', 'Asparagine')}}
KE = 'Essential amino acids cannot be made in the body and must come from food. Memory aid: PVT TIM HALL.'
C.pick('proteins', 'Which of the following is an essential amino acid?', ES, 'essential', KE, codes='260420M', extra=3); C.pick('proteins', 'Which amino acid is NOT synthesised in the human body?', ES, 'essential', KE, codes='250421M', extra=1); C.pick('proteins', 'Which of the following is a non-essential amino acid?', ES, 'non-essential', KE, extra=3)
C.add('proteins', '260513E', 'Tryptophan is called an essential amino acid because', 'the body cannot make it, so it must come from food', ['the body makes it in large amounts', 'it is present in every protein', 'it is the simplest amino acid'], KE, None, ['“Essential” means essential in the diet.'])
C.add('proteins', '250421E', 'Which amino acid contains sulphur in its side chain?', 'Methionine', ['Serine', 'Tyrosine', 'Lysine'], '@aa', None, ['Methionine: –{CH2CH2SCH3}. Cysteine is the other one: –{CH2SH}.'])
C.add('proteins', '260419E', 'In which amino acid is the side chain joined at two points (to the α-carbon and to N)?', 'Proline', ['Glycine', 'Valine', 'Histidine'], '@aa', None, ['The side chain of proline closes a five-membered ring with N.', 'So proline has a secondary amino group.'])
C.add('proteins', '250422M', 'Which amino acid has a heterocyclic ring in its side chain?', 'Histidine', ['Phenylalanine', 'Leucine', 'Aspartic acid'], '@aa', None, ['Histidine has an imidazole ring with N atoms.', 'The ring of phenylalanine has only carbon.'])
for cd, q in [('260512M', 'A dipolar ion formed by an amino acid is called'), ('260416E', 'In aqueous solution an amino acid exists as {H3N+-CH(R)-COO-}. This form is called')]: C.add('proteins', cd, q.replace('{H3N+-CH(R)-COO-}', '$^+$H₃N–CHR–COO$^-$'), 'a zwitter ion', ['a carbocation', 'an anomer', 'a nucleoside'], '@zwit', None, ['–COOH gives its {H+} to –{NH2} in the same molecule.', 'One end is + and the other −: zwitter ion.'])
C.add('proteins', '260513E', 'The building blocks of proteins are', 'α-amino acids', ['monosaccharides', 'nucleotides', 'fatty acids'], '@prot', None, ['α-Amino acids join by peptide bonds, –CO–NH–.'])
PF = {'globular': {'Insulin': 'folded and soluble: globular', 'Egg albumin': 'folded and soluble: globular', 'Serum albumin': 'folded and soluble: globular', 'Legumelin': 'folded and soluble: globular', 'Haemoglobin': 'folded and soluble: globular'}, 'fibrous': {'Keratin': 'long and insoluble: fibrous', 'Myosin': 'long and insoluble: fibrous', 'Collagen': 'long and insoluble: fibrous', 'Fibroin (silk)': 'long and insoluble: fibrous'}}
C.pick('proteins', 'Which of the following is a globular protein?', PF, 'globular', '@prot', codes='260413M', extra=2); C.pick('proteins', 'Which of the following is NOT a globular protein?', PF, 'fibrous', '@prot', codes='260418M 250425M', extra=1)
C.add('proteins', '260420E', 'Legumelin is', 'a globular protein', ['a fibrous protein', 'a polysaccharide', 'an enzyme inhibitor'], '@prot', None, ['Legumelin, from pulses, is folded and soluble in water.'])
C.add('proteins', '260417E', 'The protein present in muscles is', 'myosin', ['keratin', 'insulin', 'albumin'], '@prot', None, ['Myosin is the fibrous protein of muscles.', 'Keratin is in hair, nails and wool.'])
ST = {'primary': ('the sequence of amino acids', 'It is held by peptide bonds.'), 'secondary': ('α-helix and β-pleated sheet, held by hydrogen bonds', 'The bonds are between C=O and N–H of the chain.'), 'tertiary': ('overall three-dimensional folding of one chain', 'Side chains attract each other.'), 'quaternary': ('arrangement of two or more folded chains', 'Example: haemoglobin with 4 chains.')}
C.ask('proteins', 'The @ structure of a protein describes', ST, '@struct', codes={'primary': '260520M'})
C.add('proteins', '260513M', 'The number of subunits (polypeptide chains) in haemoglobin is', '4', ['2', '3', '6'], '@struct', None, ['Two α chains and two β chains: $2+2=4$.'])
C.add('proteins', '260415E', 'Which structure of a protein remains unchanged during denaturation?', 'Primary', ['Secondary', 'Tertiary', 'Quaternary'], '@struct', None, ['Heat or acid breaks hydrogen bonds and folding.', 'Peptide bonds are not broken, so the sequence stays the same.'])
C.add('proteins', '260411M', 'The secondary structure of a protein is held mainly by', 'hydrogen bonds between C=O and N–H groups', ['peptide bonds', 'ionic bonds between side chains', 'phosphodiester bonds'], '@struct', None, ['The α-helix and the β-sheet both need regular H-bonds along the chain.'])
EN = {'sucrose': ('Invertase', 'It gives glucose and fructose.'), 'maltose': ('Maltase', 'It gives two glucose units.'), 'lactose': ('Lactase', 'It gives glucose and galactose.'), 'starch': ('Amylase', 'It gives maltose.'), 'urea': ('Urease', 'It gives {NH3} and {CO2}.'), 'proteins': ('Pepsin', 'It breaks peptide bonds in the stomach.')}
C.ask('enzymes', 'The enzyme that hydrolyses @ is', EN, '@enz', codes={'sucrose': '260417E'})
C.add('enzymes', '260411E', 'Which statement about enzymes is true?', 'They are highly specific biological catalysts', ['They are used up in the reaction', 'They increase the activation energy', 'They work best at 100 °C'], '@enz', None, ['An enzyme fits only its own substrate.', 'It lowers the activation energy, is not used up and is destroyed by strong heat.'])
BS = {'purine': {'Adenine': 'two fused rings: purine', 'Guanine': 'two fused rings: purine'}, 'pyrimidine': {'Cytosine': 'one ring: pyrimidine', 'Thymine': 'one ring: pyrimidine', 'Uracil': 'one ring: pyrimidine'}}
C.pick('nucleic', 'Which of the following is a purine base?', BS, 'purine', '@na', codes='250427E', extra=1)
for a, b, c_, cd in [('guanine', 'Cytosine', 'three', '260514E'), ('adenine', 'Thymine', 'two', 'P'), ('cytosine', 'Guanine', 'three', 'P'), ('thymine', 'Adenine', 'two', 'P')]: C.add('nucleic', cd, f'In DNA, the base that pairs with {a} is', b, [x for x in ('Adenine', 'Guanine', 'Cytosine', 'Thymine', 'Uracil') if x not in (b, a.capitalize())][:3], '@pair', None, ['A pairs with T (2 H-bonds). G pairs with C (3 H-bonds).', f'{a.capitalize()} pairs with {b.lower()} through {c_} hydrogen bonds.'])
for cd, q, r_, w, c, s in [('260519E', 'Which base is absent in RNA?', 'Thymine', ['Uracil', 'Adenine', 'Cytosine'], '@na', ['RNA has A, G, C and U.', 'Thymine is present only in DNA.']), ('250422M', 'Which nitrogen base has no –{NH2} group?', 'Uracil', ['Adenine', 'Guanine', 'Cytosine'], '@na', ['Uracil and thymine have two C=O groups and no –{NH2}.']), ('260515M', 'Which base contains two keto (C=O) groups?', 'Thymine', ['Adenine', 'Guanine', 'Cytosine'], '@na', ['Thymine and uracil: 2 C=O. Guanine and cytosine: 1. Adenine: none.']), ('250426M', 'The positions of the N atoms in the purine ring are', '1, 3, 7 and 9', ['1, 3, 5 and 7', '2, 4, 7 and 9', '1 and 3 only'], '@na', ['Six-membered ring: N1 and N3.', 'Five-membered ring: N7 and N9.']), ('250420E', 'The positions of the N atoms in the pyrimidine ring are', '1 and 3', ['1 and 2', '1 and 4', '2 and 5'], '@na', ['Pyrimidine is a six-membered ring with N at 1 and 3.']), ('250425E', 'The number of carbon atoms in the sugar of RNA is', '5', ['4', '6', '3'], '@na', ['The sugar is ribose, {C5H10O5}: a pentose.']), ('260515E', 'A ribonucleoside is made up of', 'ribose and a base', ['ribose, base and phosphate', 'deoxyribose and phosphate', 'base and phosphate'], '@na', ['Nucleoside = sugar + base. Nucleotide = sugar + base + phosphate.']), ('250423M', 'The number of –OH groups in the sugar part of a ribonucleoside is', '3', ['2', '4', '1'], '@na', ['Free ribose ring has –OH at C1′, C2′, C3′ and C5′.', 'The –OH at C1′ is lost in joining the base.', '$4-1=3$']), ('260416M', 'The linkage in the backbone of a DNA strand is', 'phosphodiester linkage', ['glycosidic linkage', 'peptide linkage', 'hydrogen bond'], '@na', ['Phosphate joins C3′ of one sugar to C5′ of the next.']), ('260415M', 'Genetic information in DNA is stored in', 'the sequence of nitrogen bases', ['the phosphate groups', 'the sugar units', 'the hydrogen bonds'], '@na', ['Sugar and phosphate repeat in the same way everywhere.', 'Only the order of bases changes from gene to gene.']), ('260513M', 'Which statement about DNA is true?', 'The two strands run in opposite directions', ['It contains uracil', 'Its sugar is ribose', 'Adenine pairs with guanine'], '@na', ['One strand is 5′→3′ and the other 3′→5′ (antiparallel).', 'DNA has deoxyribose, thymine and A–T, G–C pairs.'])]: C.add('nucleic', cd, q, r_, w, c, None, s)
for cd in ('260417M', '250426E'): C.add('nucleic', cd, 'In 2-deoxyribose, the carbon atom that has no –OH group (compared with ribose) is', 'C-2′', ['C-3′', 'C-5′', 'C-1′'], '@na', None, ['“2-deoxy” means oxygen is missing at carbon 2.'])
SQ = lambda s: ''.join({'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}[x] for x in s)
for cd, s in [('260413E', 'GACGTAC'), ('P', 'ATGCCGT'), ('P', 'TTAGCAC'), ('P', 'CGATTGA')]: C.add('nucleic', cd, f'One DNA strand is 5′-{s}-3′. The complementary strand is', f'3′-{SQ(s)}-5′', [f'5′-{SQ(s)}-3′', f'3′-{s}-5′', f'3′-{SQ(s).replace("T", "U")}-5′'], '@pair', None, ['Write the partner of each base: A–T and G–C.', f'{s} → {SQ(s)}', 'The new strand runs the opposite way, so it starts with 3′.'], 'Check the 5′ and 3′ ends. The same letters with wrong ends is a wrong answer.')
for cd in ('250427E', '250423E'): C.add('carbs', cd, 'n mol of a triglyceride is completely hydrolysed. The number of moles of glycerol formed is', 'n', ['3n', 'n/3', '2n'], 'A triglyceride has one glycerol joined to three fatty acids.', None, ['1 mol of triglyceride + 3 {H2O} → 1 mol of glycerol + 3 mol of fatty acids.', 'So n mol give n mol of glycerol.'])
for cd, q, r_, w, c, s in [('260418M', '1 mol of sucrose (342 g) is completely hydrolysed. The total mass of the products is', '360 g', ['342 g', '180 g', '324 g'], '@glu', ['{C12H22O11 + H2O -> C6H12O6 + C6H12O6}', '$342+18=360$ g']), ('260519M', 'The numbers of chiral carbons in the open-chain forms of glucose and fructose are respectively', '4 and 3', ['4 and 4', '3 and 4', '5 and 4'], '@carb', ['Glucose: C2, C3, C4, C5.', 'Fructose: C3, C4, C5.']), ('260413M', 'In glucose, the carbons that take part in forming the ring hemiacetal are', 'C-1 and C-5', ['C-1 and C-6', 'C-2 and C-5', 'C-1 and C-4'], '@carb', ['The –OH of C5 adds to the –CHO of C1.', 'A six-membered ring with O forms.']), ('250421M', 'The anomeric carbon in glucopyranose is', 'C-1', ['C-2', 'C-5', 'C-6'], '@carb', ['C1 was the –CHO carbon and becomes a new chiral centre in the ring.']), ('260416E', 'In D-glucose the letter ‘D’ shows', 'the configuration of the –OH on the lowest chiral carbon (C-5)', ['that it is dextrorotatory', 'that it is a dihydroxy compound', 'the size of the ring'], '@carb', ['–OH on C5 to the right in the Fischer formula = D.', 'The sign of rotation is shown by (+) or (−), not by D or L.']), ('260514E', 'The polymer stored in the liver of animals is', 'glycogen', ['cellulose', 'amylose', 'amylopectin'], '@poly', ['Glycogen is called animal starch.']), ('260413E', 'Which monomer forms starch?', 'α-Glucose', ['β-Glucose', 'Fructose', 'Galactose'], '@poly', ['Starch = amylose + amylopectin, both of α-glucose.', 'β-Glucose gives cellulose.']), ('250427E', 'Which carbohydrate acts as dietary fibre?', 'Cellulose', ['Starch', 'Sucrose', 'Glycogen'], '@poly', ['Humans have no enzyme to break β-1,4 links, so cellulose passes undigested.']), ('260512E', 'Which statement about oligosaccharides is false?', 'They cannot be hydrolysed', ['They give 2 to 10 monosaccharide units', 'Sucrose is an example', 'Raffinose is an example'], KC, ['Only monosaccharides cannot be hydrolysed.'])]: C.add('carbs', cd, q, r_, w, c, None, s)
for cd in ('260420M', '260415E'): C.add('enzymes', cd, 'Which is a natural source of ascorbic acid (vitamin C)?', 'Citrus fruits', ['Butter', 'Rice', 'Egg yolk'], 'Vitamins are needed in small amounts and come from food. Vitamin C is water soluble.', None, ['Lemon, orange and amla are rich in vitamin C.'])
C.add('disacch', '250422E', 'In sucrose, the glycosidic bond joins', 'C-1 of glucose and C-2 of fructose', ['C-1 of glucose and C-4 of glucose', 'C-1 of galactose and C-4 of glucose', 'C-1 of glucose and C-6 of fructose'], '@glu', None, ['Both are anomeric carbons, so sucrose is non-reducing.'])
VT = {'vitamin A': ('Night blindness', 'Fat soluble; from carrots and fish oil.'), 'vitamin {B1}': ('Beriberi', 'Water soluble; from whole grains.'), 'vitamin C': ('Scurvy', 'Water soluble; from citrus fruits.'), 'vitamin D': ('Rickets', 'Fat soluble; made in skin in sunlight.'), 'vitamin {B12}': ('Pernicious anaemia', 'It contains cobalt.')}
C.ask('enzymes', 'Lack of @ causes', VT, 'Fat-soluble vitamins: A, D, E, K. Water-soluble vitamins: B group and C.')
# ── end of sets ──
C.bank('Biomolecules', {'Structure of glucose': ('carbs', '@glu'), 'Disaccharides': ('disacch', '@carb'), 'Proteins': ('proteins', '@prot'), 'Nucleic acids': ('nucleic', '@na'), 'Amino acids': ('proteins', '@aa'), 'Carbohydrates: classification': ('carbs', '@carb'), 'Lipids': ('enzymes', 'In omega-3 fatty acids the first C=C bond is at the third carbon counted from the {CH3} end.'),
       'Proteins: functions': ('proteins', '@prot'), 'Proteins: structure': ('proteins', '@prot'), 'Reducing and non-reducing sugars': ('disacch', '@reduce'), 'Enzymes': ('enzymes', '@enz')})
C.write()
