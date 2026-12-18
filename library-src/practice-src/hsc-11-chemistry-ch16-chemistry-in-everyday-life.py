#!/usr/bin/env python3
"""HSC Class 11 Chemistry Ch 16 – Chemistry in Everyday Life (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _chem import topic, write, q
T = []

topic(T, "food", "Food Chemistry: Rancidity, Antioxidants, Preservatives & Sweeteners",
r"""<ul><li><b>Rancidity</b>: fats and oils develop a bad smell/taste. <b>Oxidative rancidity</b> is caused by <b>oxidation</b> (free-radical auto-oxidation by air) of unsaturated fatty acids; hydrolytic rancidity is caused by hydrolysis.</li>
<li><b>Antioxidants</b> slow oxidation. Natural: <b>vitamin E (tocopherols)</b>, vitamin C, β-carotene. Synthetic: <b>BHA</b> (butylated hydroxyanisole, C<sub>11</sub>H<sub>16</sub>O<sub>2</sub>), <b>BHT</b> (butylated hydroxytoluene, 2,6-di-tert-butyl-4-methylphenol — 7 methyl groups), propyl gallate.</li>
<li><b>Preservatives</b>: salt, sugar, vinegar, sodium benzoate, potassium metabisulphite. <b>Baking powder</b> = NaHCO<sub>3</sub> + tartaric acid/cream of tartar + starch.</li>
<li><b>Artificial sweeteners</b>: saccharin, aspartame, alitame, <b>sucralose</b> (a chlorinated sugar — contains Cl).</li></ul>""",
[["Antioxidant action", r"\text{ROO}^\bullet+\text{ArOH}\to\text{ROOH}+\text{ArO}^\bullet\ (\text{stable})"]],
[
 q("260416M", r"Oxidative rancidity of fats and oils is due to",
   r"oxidation (free-radical auto-oxidation by air)", [r"hydrolysis", r"reduction", r"polymerisation"],
   [r"Oxygen attacks the C=C of unsaturated fatty acids via free radicals, forming smelly aldehydes and ketones."]),
 q("260514M", r"Which substance is a natural antioxidant?",
   r"Vitamin E (tocopherol)", [r"BHA", r"BHT", r"Sodium benzoate"],
   [r"Vitamin E occurs naturally in vegetable oils. BHA and BHT are synthetic antioxidants; sodium benzoate is a preservative."]),
 q("260512E 201016M", r"Which of the following is a synthetic antioxidant?",
   r"BHT (butylated hydroxytoluene)", [r"Vitamin E", r"Vitamin C", r"β-Carotene"],
   [r"BHT and BHA are added to foods to prevent oxidative rancidity."]),
 q("201020M", r"The number of methyl groups in one molecule of BHT (2,6-di-tert-butyl-4-methylphenol) is",
   r"7", [r"6", r"3", r"4"],
   [r"Each tert-butyl group has 3 CH₃ (2 × 3 = 6) plus the 4-methyl group = 7."]),
 q("201019M", r"The molecular formula of BHA (butylated hydroxyanisole) is",
   r"C<sub>11</sub>H<sub>16</sub>O<sub>2</sub>", [r"C<sub>15</sub>H<sub>24</sub>O", r"C<sub>7</sub>H<sub>8</sub>O", r"C<sub>11</sub>H<sub>14</sub>O"],
   [r"BHA = tert-butyl-4-methoxyphenol: C₆H₃(OH)(OCH₃)(C(CH₃)₃) → C₁₁H₁₆O₂."]),
 q("201016M", r"Which ingredient is NOT present in baking powder?",
   r"Sodium chloride", [r"Sodium bicarbonate", r"Tartaric acid (or cream of tartar)", r"Starch"],
   [r"Baking powder = NaHCO₃ (gives CO₂) + a solid acid + starch (keeps it dry)."]),
 q("201014E", r"Which artificial sweetener contains chlorine?",
   r"Sucralose", [r"Aspartame", r"Saccharin", r"Alitame"],
   [r"Sucralose is a trichloro derivative of sucrose — very sweet and heat stable."]),
 q("201014E", r"Which method is NOT used for food preservation?",
   r"Adding DDT", [r"Salting", r"Adding sugar syrup", r"Refrigeration"],
   [r"DDT is a poisonous insecticide — never added to food."]),
], tip=r"Natural antioxidant = vitamin E; synthetic = BHA, BHT. Sucralose contains chlorine.")

topic(T, "analgesics", "Drugs: Analgesics, Antipyretics & Aspirin",
r"""<ul><li><b>Analgesics</b> relieve pain <b>without loss of consciousness</b>. Non-narcotic (NSAIDs): aspirin, paracetamol, ibuprofen; narcotic: morphine, codeine.</li>
<li><b>Antipyretics</b> lower body temperature in fever (aspirin, paracetamol).</li>
<li><b>Aspirin</b> = <b>acetylsalicylic acid</b> (2-acetoxybenzoic acid), made by acetylating salicylic acid with acetic anhydride. Salicylic acid came from the bark of the <b>willow</b> tree (Salix). Aspirin is analgesic, antipyretic, anti-inflammatory and an anti-clotting agent; it can irritate the stomach.</li>
<li><b>Paracetamol</b> contains an <b>amide</b> linkage (–NH–CO–).</li>
<li><b>Methyl salicylate</b> (oil of wintergreen) is used as a counter-irritant ointment for muscle and joint pain.</li></ul>""",
[["Making aspirin", r"\text{salicylic acid}+(\text{CH}_3\text{CO})_2\text{O}\to\text{acetylsalicylic acid}+\text{CH}_3\text{COOH}"]],
[
 q("260413E", r"Drugs that relieve pain without causing loss of consciousness are called",
   r"analgesics", [r"anaesthetics", r"antibiotics", r"antiseptics"],
   [r"Analgesics act on pain only. Anaesthetics cause loss of sensation/consciousness."]),
 q("260512M", r"Which of the following is used as a pain-killer?",
   r"Aspirin", [r"Penicillin", r"Chloroxylenol", r"Saccharin"],
   [r"Aspirin is a common non-narcotic analgesic."]),
 q("260411M 201012E", r"Aspirin belongs to which class of drugs?",
   r"Analgesic and antipyretic (non-narcotic)", [r"Antibiotic", r"Tranquilizer", r"Antiseptic"],
   [r"Aspirin relieves pain and fever and reduces inflammation; it can irritate the stomach."]),
 q("260413M", r"Antipyretic drugs are used to",
   r"lower body temperature during fever", [r"kill bacteria", r"reduce acidity", r"induce sleep"],
   [r"Pyrexia = fever; antipyretics bring the temperature down (aspirin, paracetamol)."]),
 q("260420E 201015M", r"The chemical name of aspirin is",
   r"acetylsalicylic acid", [r"salicylic acid", r"methyl salicylate", r"phenyl salicylate"],
   [r"Aspirin = 2-acetoxybenzoic acid (o-acetylsalicylic acid)."]),
 q("201020E", r"Salicylic acid reacts with acetic anhydride. The product is",
   r"aspirin (acetylsalicylic acid)", [r"methyl salicylate", r"phenol", r"benzoic acid"],
   [r"The phenolic –OH of salicylic acid is acetylated."]),
 q("250426E 260418E", r"The natural source of salicylic acid (the parent of aspirin) is",
   r"the willow tree", [r"cinnamon", r"turmeric", r"Indian gooseberry (amla)"],
   [r"Salicin from willow (Salix) bark was the first source of salicylic acid."]),
 q("250420E 201013E", r"Which statement about aspirin is FALSE?",
   r"It is a narcotic drug", [r"It is an analgesic", r"It is an antipyretic", r"It prevents clotting of blood"],
   [r"Aspirin is NON-narcotic. Morphine and codeine are narcotic analgesics."]),
 q("250426M", r"Which medicinal compound contains an amide linkage?",
   r"Paracetamol", [r"Aspirin", r"Methyl salicylate", r"Salicylic acid"],
   [r"Paracetamol = N-(4-hydroxyphenyl)acetamide: –NH–CO–CH₃. Aspirin has an ester group."]),
 q("260418M", r"Methyl salicylate (oil of wintergreen) is used medicinally as",
   r"a counter-irritant for muscle and joint pain", [r"an antibiotic", r"an antacid", r"a tranquilizer"],
   [r"Applied as an ointment, it produces a warming sensation that masks deep pain."]),
], tip=r"Aspirin = acetylsalicylic acid, from willow; analgesic + antipyretic; non-narcotic.")

topic(T, "antimicrobials", "Antimicrobials: Antibiotics, Antiseptics, Disinfectants & Sulpha Drugs",
r"""<ul><li><b>Antibiotics</b> kill or stop microbes inside the body: penicillin, chloramphenicol (broad spectrum), <b>salvarsan</b> (arsphenamine, Paul Ehrlich, for syphilis — contains <b>arsenic</b>; it has As, C, H, N, O but no sulphur).</li>
<li><b>Sulpha drugs</b> (sulphonamides): prontosil, sulphanilamide, <b>sulphapyridine</b> — antibacterials.</li>
<li><b>Antiseptics</b> are applied to living tissue: Dettol (<b>chloroxylenol</b> = 4-chloro-3,5-dimethylphenol + terpineol), tincture of iodine, boric acid, 0.2 % phenol, <b>bithionol</b> (in medicated soap).</li>
<li><b>Disinfectants</b> are used on non-living objects: 1 % phenol, chlorine, SO<sub>2</sub>. The same substance can be antiseptic at low concentration and disinfectant at high (phenol).</li>
<li><b>Cationic detergents</b> (quaternary ammonium salts, e.g. cetyltrimethylammonium bromide) are germicidal.</li></ul>""",
[["Phenol use by concentration", r"0.2\%\to\text{antiseptic},\quad1\%\to\text{disinfectant}"]],
[
 q("260520M", r"An antibiotic that contains arsenic is",
   r"salvarsan", [r"prontosil", r"chloramphenicol", r"penicillin"],
   [r"Salvarsan (arsphenamine) was Ehrlich’s arsenic drug for syphilis."]),
 q("260515M 201015E", r"Which element is NOT present in salvarsan?",
   r"Sulphur", [r"Arsenic", r"Nitrogen", r"Oxygen"],
   [r"Salvarsan contains C, H, N, O and As (As=As linkage), but no S."]),
 q("260514E 250421E 260419M", r"Which compound has antiseptic action?",
   r"Chloroxylenol", [r"Saccharin", r"BHT", r"Aspirin"],
   [r"Chloroxylenol is the antiseptic in Dettol."]),
 q("260513M", r"The correct structure of chloroxylenol is",
   r"4-chloro-3,5-dimethylphenol", [r"2-chloro-4-methylphenol", r"4-chloro-2-methylaniline", r"2,4,6-trichlorophenol"],
   [r"Phenol ring with Cl at C4 and two CH₃ at C3 and C5."]),
 q("201014M", r"Which antiseptic is added to medicated soaps?",
   r"Bithionol", [r"Chloramphenicol", r"Iodoform", r"Equanil"],
   [r"Bithionol (bithional) gives soaps antiseptic properties."]),
 q("201019M", r"Which substance can act as an antiseptic or a disinfectant depending on its concentration?",
   r"Phenol", [r"Penicillin", r"Aspirin", r"Paracetamol"],
   [r"0.2 % phenol is antiseptic; 1 % phenol is a disinfectant."]),
 q("201019E", r"Which of the following is NOT an antiseptic?",
   r"Equanil", [r"Tincture of iodine", r"Boric acid", r"Dettol"],
   [r"Equanil (meprobamate) is a tranquilizer."]),
 q("201013M", r"Which is used as a disinfectant (on floors, drains)?",
   r"1 % phenol solution", [r"0.2 % phenol solution", r"Aspirin", r"Paracetamol"],
   [r"Disinfectants are too strong for living tissue; 1 % phenol is a disinfectant."]),
 q("201013E", r"Sulphapyridine is classified as",
   r"a sulpha drug (antibacterial)", [r"an antacid", r"a tranquilizer", r"an antihistamine"],
   [r"Sulphonamides such as sulphapyridine and sulphanilamide are antibacterial drugs."]),
 q("260515E 260415M 260416M", r"Cationic detergents (quaternary ammonium salts) are used as",
   r"germicides and in hair conditioners", [r"food sweeteners", r"rocket fuels", r"antacids"],
   [r"Cationic detergents such as cetyltrimethylammonium bromide are germicidal and good conditioners."]),
], tip=r"Salvarsan → arsenic. Dettol → chloroxylenol + terpineol. Phenol 0.2 % antiseptic, 1 % disinfectant.")

topic(T, "other-drugs", "Tranquilizers, Antihistamines, Antacids, Antifertility & Traditional Medicines",
r"""<ul><li><b>Tranquilizers</b> (CNS depressants) reduce anxiety/stress: <b>Equanil</b> (meprobamate), <b>Valium</b> (diazepam), <b>Veronal</b> (barbiturate), luminal, serotonin. <b>Iproniazid</b> and phenelzine are <b>antidepressants</b>.</li>
<li><b>Antacids</b> neutralise excess stomach acid: Mg(OH)<sub>2</sub>, Al(OH)<sub>3</sub>, NaHCO<sub>3</sub>, ranitidine, <b>cimetidine</b> (an H<sub>2</sub>-blocker with a –C≡N group).</li>
<li><b>Antifertility</b>: <b>Novestrol</b> (ethynylestradiol, a synthetic oestrogen), norethindrone.</li>
<li><b>Traditional medicines</b>: turmeric (<b>curcumin</b> — anti-inflammatory, antioxidant, antiseptic); clove (<b>eugenol</b> — analgesic/antiseptic for toothache; clove also contains caryophyllene); tulsi and neem (antimicrobial); willow (salicylic acid); tannins (astringent, from tea, amla).</li>
<li>Chemical warfare: <b>mustard gas</b> = (ClCH<sub>2</sub>CH<sub>2</sub>)<sub>2</sub>S. Insecticides: DDT (non-biodegradable, accumulates in food chains), gammexane (BHC, C<sub>6</sub>H<sub>6</sub>Cl<sub>6</sub>).</li></ul>""",
[["Mustard gas", r"\text{Cl–CH}_2\text{CH}_2\text{–S–CH}_2\text{CH}_2\text{–Cl}"]],
[
 q("201020E 201019E", r"Which of the following drugs is NOT a tranquilizer?",
   r"Novestrol", [r"Equanil", r"Valium", r"Veronal"],
   [r"Novestrol (ethynylestradiol) is a synthetic oestrogen used in birth-control pills."]),
 q("201020M", r"Drugs that depress the central nervous system and relieve anxiety are",
   r"tranquilizers", [r"antibiotics", r"antacids", r"analgesics"],
   [r"Tranquilizers (sedatives) such as Equanil and Valium calm the CNS."]),
 q("201014M", r"Which compound has antidepressant action?",
   r"Iproniazid", [r"Aspirin", r"Penicillin", r"Cimetidine"],
   [r"Iproniazid (and phenelzine) inhibit monoamine oxidase and act as antidepressants."]),
 q("201015E", r"Which of the following is a synthetic oestrogen derivative used in antifertility drugs?",
   r"Novestrol (ethynylestradiol)", [r"Equanil", r"Salvarsan", r"Cimetidine"],
   [r"Ethynylestradiol mimics oestrogen and prevents ovulation."]),
 q("201015M", r"Which of the following is NOT an antacid?",
   r"Aspirin", [r"Mg(OH)<sub>2</sub>", r"Al(OH)<sub>3</sub>", r"NaHCO<sub>3</sub>"],
   [r"Aspirin is an acid (and can irritate the stomach). The others neutralise stomach acid."]),
 q("201012M", r"Which antacid (H<sub>2</sub>-receptor blocker) contains a –C≡N group?",
   r"Cimetidine", [r"Ranitidine", r"Omeprazole", r"Milk of magnesia"],
   [r"Cimetidine has a cyanoguanidine group (–N–C≡N)."]),
 q("250422E", r"Curcumin, from turmeric, is medicinally known for its",
   r"anti-inflammatory and antioxidant (antiseptic) action", [r"tranquilizing action", r"antacid action", r"sweetening property"],
   [r"Turmeric is a traditional antiseptic; curcumin is a strong antioxidant and anti-inflammatory."]),
 q("250425M 250423M 250425E", r"Eugenol is obtained mainly from",
   r"clove", [r"turmeric", r"willow bark", r"neem"],
   [r"Clove oil is rich in eugenol, an analgesic and antiseptic used for toothache."]),
 q("201015M", r"Caryophyllene is found in",
   r"clove (and black pepper)", [r"turmeric", r"neem", r"amla"],
   [r"β-Caryophyllene is a sesquiterpene in clove and black pepper oils."]),
 q("260513E", r"Which medicinal plant is traditionally used against cold and cough for its antimicrobial compounds?",
   r"Tulsi (holy basil)", [r"Willow", r"Sugarcane", r"Cotton"],
   [r"Tulsi leaves contain eugenol and other antimicrobial compounds used for colds."]),
 q("250505E", r"Which statement about tannins is INCORRECT?",
   r"They are synthetic drugs", [r"They are polyphenolic compounds", r"They have astringent properties", r"They occur in tea leaves and amla"],
   [r"Tannins are natural plant polyphenols, not synthetic drugs."]),
 q("250422M 210924M", r"The formula of mustard gas is",
   r"(ClCH<sub>2</sub>CH<sub>2</sub>)<sub>2</sub>S", [r"(ClCH<sub>2</sub>CH<sub>2</sub>)<sub>2</sub>O", r"CCl<sub>3</sub>NO<sub>2</sub>", r"COCl<sub>2</sub>"],
   [r"Mustard gas = bis(2-chloroethyl) sulphide. (CCl₃NO₂ is tear gas; COCl₂ is phosgene.)"]),
 q("260513M", r"Which is a property of DDT?",
   r"It is non-biodegradable and accumulates in food chains", [r"It is easily biodegradable", r"It is a sweetener", r"It is an antibiotic"],
   [r"DDT persists in the environment and builds up in fatty tissue (biomagnification)."]),
 q("230511M", r"Which statement about gammexane is TRUE?",
   r"It is an insecticide, hexachlorocyclohexane (C<sub>6</sub>H<sub>6</sub>Cl<sub>6</sub>)", [r"It is an antibiotic", r"It is an aromatic compound with a benzene ring", r"It is an artificial sweetener"],
   [r"Gammexane (BHC, 666) is the γ-isomer of C₆H₆Cl₆, used as an insecticide."]),
], tip=r"Equanil, Valium, Veronal = tranquilizers; Novestrol = antifertility; clove = eugenol; turmeric = curcumin.")

topic(T, "cleansing", "Cleansing Agents: Soaps & Synthetic Detergents",
r"""<ul><li><b>Soap</b> = sodium or potassium salt of a long-chain fatty acid (sodium stearate C<sub>17</sub>H<sub>35</sub>COONa). Made by saponification of fats with NaOH (hard soap) or <b>KOH (soft soap)</b>.</li>
<li>A soap ion has a <b>hydrophobic hydrocarbon tail</b> (dissolves in oil/grease) and a <b>hydrophilic –COO<sup>−</sup> head</b> (dissolves in water). Micelles trap grease.</li>
<li>In <b>hard water</b>, soap forms insoluble calcium/magnesium salts (<b>scum</b>) and is wasted.</li>
<li><b>Synthetic detergents</b> work in hard water too. Anionic: <b>sodium lauryl sulphate</b> (C<sub>12</sub>H<sub>25</sub>OSO<sub>3</sub><sup>−</sup>Na<sup>+</sup>), sodium alkylbenzenesulphonates; cationic: quaternary ammonium salts; non-ionic: polyethylene glycol esters.</li></ul>""",
[["Saponification", r"\text{fat}+3\text{NaOH}\to3\,\text{RCOONa}\ (\text{soap})+\text{glycerol}"],
 ["Scum in hard water", r"2\text{RCOONa}+\text{Ca}^{2+}\to(\text{RCOO})_2\text{Ca}\downarrow+2\text{Na}^+"]],
[
 q("260411E", r"When soap is used in hard water,",
   r"an insoluble scum of calcium/magnesium salts is formed", [r"more lather is formed", r"the water becomes soft without loss of soap", r"soap acts as a cationic detergent"],
   [r"Ca²⁺/Mg²⁺ precipitate the fatty-acid anions, wasting soap."]),
 q("220811E 220810E", r"Which of the following is a soap molecule?",
   r"C<sub>17</sub>H<sub>35</sub>COONa", [r"C<sub>12</sub>H<sub>25</sub>OSO<sub>3</sub>Na", r"CH<sub>3</sub>COONa", r"C<sub>6</sub>H<sub>5</sub>SO<sub>3</sub>Na"],
   [r"Soap = sodium salt of a long-chain fatty acid (sodium stearate). C₁₂H₂₅OSO₃Na is a detergent; CH₃COONa is too short."]),
 q("201013E", r"Which alkali metal hydroxide is used to make soft soap?",
   r"KOH", [r"NaOH", r"LiOH", r"CsOH"],
   [r"Potassium soaps are softer and more soluble (shaving creams, liquid soaps)."]),
 q("201012E", r"The long hydrocarbon part of a soap molecule dissolves in",
   r"oil and grease", [r"water", r"acids", r"salt solution"],
   [r"The non-polar tail is hydrophobic/lipophilic; the –COO⁻ head is hydrophilic."]),
 q("250420M", r"Which statement about sodium lauryl sulphate is correct?",
   r"It is an anionic synthetic detergent", [r"It is a cationic detergent", r"It is a soap", r"It is a non-ionic detergent"],
   [r"C₁₂H₂₅OSO₃⁻ Na⁺: the active part is the negative sulphate ion → anionic detergent; works in hard water."]),
], tip=r"Soap = Na/K salt of fatty acid; KOH → soft soap. Detergents work in hard water; soaps form scum.")

write(T, "hsc-11-chemistry-ch16-chemistry-in-everyday-life", "Chemistry in Everyday Life")
