#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 15 – Introduction to Polymer Chemistry (MHT-CET PYQ practice)."""
from _chem12 import Chapter
C = Chapter('hsc-12-chemistry-ch15-introduction-to-polymer-chemistry', 'Introduction to Polymer Chemistry')
C.dsl(r"""
K src :: By source: natural (cellulose, rubber, silk), semisynthetic (viscose rayon, cellulose nitrate) and synthetic (nylon, polythene).
K force :: By intermolecular forces: elastomers (weakest) &lt; thermoplastics &lt; fibres (strongest). Thermosetting polymers have cross-links (covalent bonds) and do not soften again.
K str :: By structure: linear chains pack closely (HDPE), branched chains pack poorly (LDPE), cross-linked chains form a hard network (Bakelite).
K add :: Addition polymers form when monomers with C=C join without losing any molecule. The polymer has the same empirical formula as the monomer.
K cond :: Condensation polymers form when monomers with two functional groups join and lose small molecules such as water.
K homo :: Homopolymer: one kind of monomer unit. Copolymer: two or more kinds.
K rub :: Natural rubber is cis-1,4-polyisoprene. Heating with sulphur (vulcanisation) makes cross-links, so it becomes stronger and more elastic.
K bio :: Biodegradable polymers have links such as ester or amide that microorganisms can break.
K mass :: Average molar mass: number-average divides total mass by number of chains. Weight-average gives more importance to heavy chains, so $M_w\ge M_n$.

# classify | Classification of Polymers
N <table><tr><th>Basis</th><th>Types with examples</th></tr><tr><td>Source</td><td>Natural: cellulose, silk. Semisynthetic: viscose rayon. Synthetic: nylon</td></tr><tr><td>Structure</td><td>Linear: PVC, HDPE. Branched: LDPE. Cross-linked: Bakelite, melamine</td></tr><tr><td>Polymerisation</td><td>Addition: polythene, PVC. Condensation: nylon, terylene</td></tr><tr><td>Forces</td><td>Elastomers: rubber, neoprene, Buna-S. Fibres: nylon 6,6, terylene. Thermoplastic: polythene, polystyrene. Thermosetting: Bakelite, urea-formaldehyde</td></tr><tr><td>Monomers</td><td>Homopolymer: polythene. Copolymer: Buna-S, nylon 6,6</td></tr></table>
F Forces :: \text{elastomer}<\text{thermoplastic}<\text{fibre}
F Degree of polymerisation :: n=\dfrac{\text{molar mass of polymer}}{\text{molar mass of repeating unit}}
T Thermo<b>plastic</b> softens on heating again and again. Thermo<b>setting</b> sets once and for ever.
Q P | Which type of polymer has the strongest intermolecular forces?
= Fibres
- Elastomers || Thermoplastic polymers || Rubbers
c @force
> Fibres (nylon, terylene) have hydrogen bonds or dipole forces between straight chains.
> So they have high tensile strength. Elastomers have the weakest forces and can be stretched.
Q P | Which of the following is a cross-linked polymer?
= Bakelite
- HDPE || LDPE || PVC
c @str
> Bakelite chains are joined to each other by covalent {-CH2-} links in a 3-D network.
> HDPE and PVC are linear, LDPE is branched.
Q P | A polymer sample has molar mass 56000 g mol⁻¹. If the monomer is ethene, its degree of polymerisation is
= 2000
- 1000 || 4000 || 560
c The degree of polymerisation is the number of monomer units in one chain.
f $n=\dfrac{M(\text{polymer})}{M(\text{monomer unit})}$
> Ethene {C2H4}: $2(12)+4(1)=28\ \text{g mol}^{-1}$
> $n=\dfrac{56000}{28}=2000$

# addition | Addition Polymers
N <table><tr><th>Polymer</th><th>Monomer</th><th>Use</th></tr><tr><td>LDP</td><td>Ethene (high pressure, trace {O2})</td><td>Films, squeeze bottles</td></tr><tr><td>HDP</td><td>Ethene (Ziegler–Natta catalyst)</td><td>Buckets, pipes</td></tr><tr><td>Teflon (PTFE)</td><td>{CF2=CF2}</td><td>Non-stick pans</td></tr><tr><td>PAN (Orlon)</td><td>{CH2=CH-CN}</td><td>Wool substitute</td></tr><tr><td>PVC</td><td>{CH2=CHCl}</td><td>Pipes, raincoats</td></tr><tr><td>Polystyrene</td><td>{C6H5CH=CH2}</td><td>Packing, toys</td></tr></table>
F General :: n\,\ce{CH2=CHX}\to[-\text{CH}_2-\text{CHX}-]_n
F Free radical steps :: \text{initiation}\to\text{propagation}\to\text{termination}
T To find the monomer of an addition polymer take two chain carbons and put a double bond between them.
Q P | The monomer of Teflon is
= tetrafluoroethene
- vinyl chloride || acrylonitrile || chlorotrifluoroethene
c @add
> Teflon is {[-CF2-CF2-]_n}.
> Two chain carbons with a double bond: {CF2=CF2}, tetrafluoroethene.
Q P | High density polythene is prepared using
= Ziegler–Natta catalyst
- traces of oxygen at high pressure || benzoyl peroxide only || conc. {H2SO4}
c @add
> Ziegler–Natta catalyst is triethylaluminium with {TiCl4}. It gives linear chains at low pressure.
> Linear chains pack closely: high density. Oxygen at high pressure gives branched LDP.
Q P | Polyacrylonitrile (PAN) is used as a substitute for
= wool
- glass || rubber || cotton
c Learn each polymer with its monomer and use.
> PAN, known as Orlon or Acrilan, is made from {CH2=CH-CN}.
> Its fibres are soft and warm, so it replaces wool in blankets and sweaters.

# condensation | Condensation Polymers
N <table><tr><th>Polymer</th><th>Monomers</th><th>Link</th></tr><tr><td>Nylon 6,6</td><td>Hexamethylenediamine + adipic acid</td><td>Amide</td></tr><tr><td>Nylon 6</td><td>ε-Caprolactam</td><td>Amide</td></tr><tr><td>Terylene (Dacron)</td><td>Ethylene glycol + terephthalic acid</td><td>Ester</td></tr><tr><td>Bakelite</td><td>Phenol + formaldehyde</td><td>{-CH2-}, cross-linked</td></tr><tr><td>Melamine</td><td>Melamine + formaldehyde</td><td>Cross-linked</td></tr><tr><td>Polycarbonate</td><td>Bisphenol A + phosgene (or diphenyl carbonate)</td><td>Carbonate</td></tr></table>
F Nylon 6,6 :: \ce{H2N(CH2)6NH2 + HOOC(CH2)4COOH}
F Terylene :: \ce{HOCH2CH2OH + HOOC-C6H4-COOH}
T The numbers in nylon count carbons: 6,6 = 6 C from the diamine and 6 C from the acid. Nylon 6 = one monomer with 6 C.
Q P | Terylene is formed from
= ethylene glycol and terephthalic acid
- phenol and formaldehyde || adipic acid and hexamethylenediamine || ethylene glycol and phthalic acid
c @cond
> Terylene is a polyester: a diol + a dicarboxylic acid, with loss of water.
> The acid is terephthalic acid, benzene-1,4-dicarboxylic acid (para). Phthalic acid is the ortho isomer.
Q P | The monomer of nylon 6 is
= ε-caprolactam
- adipic acid || hexamethylenediamine || caprolactone
c @cond
> Nylon 6 has one kind of unit with 6 carbons: {[-NH-(CH2)5-CO-]_n}.
> It is made by opening the ring of ε-caprolactam with water and heat.
Q P | Which pair of monomers gives Bakelite?
= Phenol and formaldehyde
- Urea and formaldehyde || Melamine and formaldehyde || Phenol and acetaldehyde
c @cond
> Phenol + HCHO first give novolac (linear), used in paints.
> Novolac heated with more HCHO forms cross-links: Bakelite, used for electric switches.

# rubber | Rubber, Biodegradable Polymers & Molar Mass
N <table><tr><th>Rubber</th><th>Monomers</th></tr><tr><td>Natural</td><td>Isoprene (2-methylbuta-1,3-diene), cis</td></tr><tr><td>Neoprene</td><td>Chloroprene (2-chlorobuta-1,3-diene)</td></tr><tr><td>Buna-S (SBR)</td><td>Buta-1,3-diene + styrene</td></tr><tr><td>Buna-N</td><td>Buta-1,3-diene + acrylonitrile</td></tr></table><ul><li><b>Gutta-percha</b> is trans-polyisoprene.</li><li>Sulphur: about 5% for tyres, 20–25% gives ebonite (hard).</li><li><b>Biodegradable:</b> PHBV (3-hydroxybutanoic acid + 3-hydroxypentanoic acid), nylon 2-nylon 6 (glycine + ε-aminocaproic acid).</li></ul>
F Number-average :: M_n=\dfrac{\sum N_iM_i}{\sum N_i}
F Weight-average :: M_w=\dfrac{\sum N_iM_i^2}{\sum N_iM_i}
F Dispersity :: \text{PDI}=\dfrac{M_w}{M_n}\ge1
T Buna-<b>S</b> has styrene, Buna-<b>N</b> has acrylo<b>n</b>itrile. “Bu” = butadiene, “na” = sodium catalyst.
Q P | The monomer of neoprene is
= 2-chlorobuta-1,3-diene
- 2-methylbuta-1,3-diene || buta-1,3-diene || vinyl chloride
c @rub
> Neoprene is a synthetic rubber with chlorine, made from chloroprene.
> Chloroprene = 2-chlorobuta-1,3-diene. Its methyl version (isoprene) is the unit of natural rubber.
Q P | Vulcanisation of natural rubber is carried out by heating it with
= sulphur
- sodium || carbon black only || phosphorus
c @rub
> Sulphur atoms form bridges between the chains at the reactive allylic positions.
> The bridges stop the chains from sliding, so rubber becomes strong and returns to its shape.
Q P | The monomers of the biodegradable polymer nylon 2-nylon 6 are
= glycine and ε-aminocaproic acid
- glycine and alanine || adipic acid and ethylenediamine || 3-hydroxybutanoic acid and glycine
c @bio
> “2” means a monomer with 2 carbons: glycine {H2N-CH2-COOH}.
> “6” means a monomer with 6 carbons: ε-aminocaproic acid {H2N-(CH2)5-COOH}.
Q P | Buna-N is a copolymer of buta-1,3-diene and
= acrylonitrile
- styrene || chloroprene || isobutylene
c @homo
> N in Buna-N stands for nitrile: {CH2=CH-CN}.
> It resists oil and petrol, so it is used for oil seals.
Q P | A polymer sample has 10 chains of molar mass 10000 and 10 chains of molar mass 30000. Its number-average molar mass is
= 20000
- 25000 || 40000 || 15000
c @mass
f $M_n=\dfrac{\sum N_iM_i}{\sum N_i}$
> $\sum N_iM_i=10\times10000+10\times30000=400000$
> $\sum N_i=20$
> $M_n=\dfrac{400000}{20}=20000$. (The weight-average would be 25000.)
""")
# ── more dated PYQs and practice sets ──
MO = {'Polythene': ('ethene', 'many ethene units add'), 'Teflon': ('tetrafluoroethene', '{CF2=CF2}'), 'Polyacrylonitrile (Orlon)': ('acrylonitrile', '{CH2=CH-CN}'), 'PVC': ('vinyl chloride', '{CH2=CH-Cl}'), 'Polystyrene': ('styrene', '{C6H5-CH=CH2}'), 'Neoprene': ('chloroprene', '2-chlorobuta-1,3-diene'), 'Natural rubber': ('isoprene', '2-methylbuta-1,3-diene'), 'Buna-S': ('buta-1,3-diene and styrene', 'Bu = butadiene, S = styrene'), 'Buna-N': ('buta-1,3-diene and acrylonitrile', 'Bu = butadiene, N = nitrile'), 'Nylon 6': ('ε-caprolactam', 'the ring opens and joins'), 'Nylon 6,6': ('hexamethylenediamine and adipic acid', '6 C in each monomer'), 'Terylene (dacron)': ('ethylene glycol and terephthalic acid', 'forms ester links'), 'Glyptal': ('ethylene glycol and phthalic acid', 'forms ester links'), 'Bakelite': ('phenol and formaldehyde', 'forms cross-links with {CH2} bridges'), 'PHBV': ('3-hydroxybutanoic acid and 3-hydroxypentanoic acid', 'a biodegradable polyester'), 'Nylon 2-nylon 6': ('glycine and ε-aminocaproic acid', '2 C and 6 C amino acids'), 'Melamine plastic': ('melamine and formaldehyde', 'used in crockery'), 'Urea-formaldehyde resin': ('urea and formaldehyde', 'a thermosetting resin')}
KM = 'Learn each polymer with three facts: monomer, type and use.'
CD = {'Natural rubber': '260519M 250422M', 'PHBV': '260515E 260515M 250423M', 'Polyacrylonitrile (Orlon)': '260514E 260413M 250420E', 'Glyptal': '260420M 250420M', 'Buna-S': '260416E', 'Teflon': '260411E', 'Terylene (dacron)': '260411M 250426E', 'Neoprene': '250422E'}
TP = {k: ('addition' if k in ('Polythene', 'Teflon', 'Polyacrylonitrile (Orlon)', 'PVC', 'Polystyrene', 'Neoprene', 'Natural rubber', 'Buna-S', 'Buna-N') else 'classify') for k in MO}
for k, (a, s) in MO.items(): C.ask('addition' if TP[k] == 'addition' else 'condensation', 'The monomer(s) of @ : name them.'.replace(' : name them.', ' are') if ' and ' in a else 'The monomer of @ is', {x: (b, f'{x}: {t}. > So the answer is {b}.') for x, (b, t) in MO.items()}, KM, codes=CD, only=[k])
US = {'Teflon': ('Non-stick cookware', 'It is inert and heat resistant.', '260416E'), 'Polycarbonate': ('Helmets', 'It is clear and very tough.', '260520M'), 'PVC': ('Raincoats', 'It is waterproof when plasticiser is added.', '260417M'), 'Polystyrene': ('Disposable cups and thermocol', 'It is light and a good insulator.', '260417E 250421M'), 'Glyptal': ('Paints and lacquers', 'It dissolves in solvents and leaves a hard film.', '260513M 250421E'), 'Buna-S': ('Shoe soles and tyres', 'It resists wear.', '250422M'), 'Buna-N': ('Oil seals', 'It resists oil and petrol.', '250423M'), 'Polyacrylonitrile': ('Substitute for wool', 'Its fibre is soft and warm.', '250425E'), 'Neoprene': ('Conveyor belts and hoses', 'It resists oil and heat.', '250425M'), 'Bakelite': ('Electric switches', 'It is hard and does not conduct.', 'P'), 'High density polythene': ('Buckets and water pipes', 'It is hard and strong.', '260418E'), 'Low density polythene': ('Squeeze bottles and wire insulation', 'It is flexible.', '260418E'), 'Polypropylene': ('Drinking straws and ropes', 'It is light and strong.', '250425E'), 'Polyglycolic acid–polylactic acid': ('Surgical sutures', 'It breaks down in the body.', '250427E 250426E'), 'Terylene with cotton': ('Terycot cloth', 'It is crease resistant.', '250420E')}
C.ask('rubber', '@ is used for making', {k: (a, f'{s} > So it is used for: {a.lower()}.') for k, (a, s, c_) in US.items()}, KM, codes={k: v[2] for k, v in US.items()}, avoid={'Polypropylene': ['Buckets and water pipes'], 'PVC': ['Buckets and water pipes', 'Squeeze bottles and wire insulation'], 'Buna-N': ['Shoe soles and tyres', 'Conveyor belts and hoses'], 'Neoprene': ['Oil seals'], 'Bakelite': []})
CL = {'addition': {'Polythene': 'addition, no small molecule lost', 'Teflon': 'addition', 'PVC': 'addition', 'Polystyrene': 'addition', 'Polyacrylonitrile': 'addition', 'Neoprene': 'addition', 'Buna-S': 'addition (copolymer)'}, 'condensation': {'Nylon 6,6': 'water is lost: condensation', 'Terylene': 'water is lost: condensation', 'Bakelite': 'water is lost: condensation', 'Glyptal': 'water is lost: condensation', 'PHBV': 'water is lost: condensation'}}
C.pick('classify', 'Which of the following is a condensation polymer?', CL, 'condensation', '@cond', codes='260420M 260419E 250419E', extra=2); C.pick('classify', 'Which of the following is an addition polymer?', CL, 'addition', '@add', codes='260417E 260413E 250419M', extra=2); C.pick('classify', 'Which of the following is NOT an addition polymer?', CL, 'condensation', '@cond', codes='260418M', extra=1)
TS = {'thermosetting': {'Bakelite': 'cross-linked, does not soften: thermosetting', 'Urea-formaldehyde resin': 'cross-linked: thermosetting', 'Melamine-formaldehyde resin': 'cross-linked: thermosetting'}, 'thermoplastic': {'Polythene': 'softens on heating: thermoplastic', 'PVC': 'softens on heating: thermoplastic', 'Polystyrene': 'softens on heating: thermoplastic', 'Teflon': 'softens on heating: thermoplastic'}, 'elastomer': {'Vulcanised rubber': 'weak forces, stretches: elastomer', 'Neoprene': 'weak forces, stretches: elastomer', 'Buna-S': 'weak forces, stretches: elastomer', 'Buna-N': 'weak forces, stretches: elastomer'}, 'fibre': {'Nylon 6,6': 'strong H-bonds: fibre', 'Terylene': 'strong dipole forces: fibre', 'Polyacrylonitrile': 'strong dipole forces: fibre', 'Nylon 6': 'strong H-bonds: fibre'}}
for t, cd in [('thermosetting', '260419M 250427E 250421M 260420E'), ('thermoplastic', '250420M'), ('elastomer', '260519E'), ('fibre', '250419E')]: C.pick('classify', f'Which of the following is {"an" if t[0] == "e" else "a"} {t} polymer?' if t.startswith('thermo') else f'Which of the following is {"an" if t[0] == "e" else "a"} {t}?', {k: v for k, v in TS.items() if not (t == 'thermoplastic' and k == 'fibre')}, t, '@force', codes=cd, extra=2)
SR = {'natural': {'Cellulose': 'from plants: natural', 'Starch': 'from plants: natural', 'Natural rubber': 'from latex: natural', 'Silk': 'from silkworm: natural', 'Wool': 'from sheep: natural'}, 'semisynthetic': {'Viscose rayon': 'made from cellulose: semisynthetic', 'Cellulose acetate': 'made from cellulose: semisynthetic', 'Cellulose nitrate': 'made from cellulose: semisynthetic'}, 'synthetic': {'Nylon 6': 'man-made: synthetic', 'Terylene': 'man-made: synthetic', 'Polythene': 'man-made: synthetic', 'Teflon': 'man-made: synthetic'}}
for t in SR: C.pick('classify', f'Which of the following is a {t} polymer?', SR, t, '@src', extra=2)
C.pick('classify', 'Which of the following is NOT a semisynthetic polymer?', {'n': SR['natural'] | SR['synthetic'], 's': SR['semisynthetic']}, 'n', '@src', codes='260514E', extra=1)
HM = {'copolymer': {'Buna-S': 'two monomers', 'Buna-N': 'two monomers', 'Nylon 6,6': 'two monomers', 'PHBV': 'two monomers', 'Terylene': 'two monomers'}, 'homopolymer': {'Polythene': 'only ethene', 'PVC': 'only vinyl chloride', 'Teflon': 'only tetrafluoroethene', 'Nylon 6': 'only caprolactam', 'Polystyrene': 'only styrene', 'Neoprene': 'only chloroprene'}}
C.pick('classify', 'Which of the following is a homopolymer?', HM, 'homopolymer', '@homo', codes='260417M', extra=2); C.pick('classify', 'Which of the following is a copolymer?', HM, 'copolymer', '@homo', codes='250421E', extra=2)
BD = {'biodegradable': {'PHBV': 'broken down by bacteria', 'Nylon 2-nylon 6': 'broken down by microbes', 'Polylactic acid': 'broken down in the body'}, 'not': {'Polythene': 'C–C chain, not broken down', 'PVC': 'C–C chain, not broken down', 'Teflon': 'very inert', 'Bakelite': 'cross-linked, not broken down', 'Nylon 6,6': 'not broken down', 'Polystyrene': 'not broken down'}}
C.pick('rubber', 'Which of the following is a biodegradable polymer?', BD, 'biodegradable', '@bio', codes='260513E 250423E', extra=1)
LN = {'polyester (–COO–)': {'Terylene': 'ester links', 'Glyptal': 'ester links', 'PHBV': 'ester links'}, 'polyamide (–CONH–)': {'Nylon 6': 'amide links', 'Nylon 6,6': 'amide links', 'Nylon 2-nylon 6': 'amide links'}, 'neither': {'Bakelite': 'only {CH2} bridges between rings', 'Teflon': 'only C–C links', 'Polystyrene': 'only C–C links', 'Neoprene': 'only C–C links'}}
for q, t, cd, e in [('Which polymer contains ester linkages?', 'polyester (–COO–)', '260415M 250423E', 1), ('Which polymer contains –CONH– linkages?', 'polyamide (–CONH–)', '250425M 250422E', 1), ('Which polymer contains neither –COO– nor –CONH– linkages?', 'neither', '250426M', 2)]: C.pick('condensation', q, LN, t, '@cond', codes=cd, extra=e)
C.pick('condensation', 'Which of the following is NOT a polyester?', {'n': LN['polyamide (–CONH–)'] | LN['neither'], 'p': LN['polyester (–COO–)']}, 'n', '@cond', codes='260415E', extra=1)
SH = {'linear': {'High density polythene': 'straight chains', 'PVC': 'straight chains', 'Nylon 6,6': 'straight chains'}, 'branched': {'Low density polythene': 'chains with branches'}, 'cross-linked': {'Bakelite': 'chains joined in a 3-D network', 'Melamine-formaldehyde': 'chains joined in a 3-D network'}}
C.pick('classify', 'Which of the following is a branched-chain polymer?', SH, 'branched', '@str', codes='260419E'); C.pick('classify', 'Which of the following is a cross-linked polymer?', SH, 'cross-linked', '@str', codes='250505E', extra=1); C.pick('classify', 'Which polymer has no cross-links between its chains?', {'a': SH['linear'], 'b': SH['cross-linked'] | {'Urea-formaldehyde': '3-D network', 'Vulcanised rubber': 'sulphur cross-links'}}, 'a', '@str', codes='260514M', extra=1)
for t, cd, q, r_, w, c, s in [('condensation', '260520M', 'The polymer obtained by heating nylon salt is', 'nylon 6,6', ['nylon 6', 'terylene', 'nylon 2-nylon 6'], '@cond', ['Nylon salt = salt of hexamethylenediamine and adipic acid.', 'At 553 K it loses water and gives nylon 6,6.']), ('condensation', '250426M', 'Nylon salt is formed from', 'hexamethylenediamine and adipic acid', ['caprolactam and water', 'ethylene glycol and terephthalic acid', 'urea and formaldehyde'], '@cond', ['A diamine and a dicarboxylic acid in equal moles form the salt.']), ('condensation', '260514M', 'Which polymer is made by ring-opening polymerisation?', 'Nylon 6', ['Nylon 6,6', 'Terylene', 'Bakelite'], '@cond', ['The ring of ε-caprolactam opens with a trace of water at 533 K.']), ('condensation', '260512M', 'Which polymer is a polyamide used for making fishing nets and ropes?', 'Nylon 6,6', ['Terylene', 'Teflon', 'Bakelite'], KM, ['Hydrogen bonds between –CONH– groups make nylon strong.']), ('condensation', '260419M', 'Which polymer is made from formaldehyde and urea?', 'Urea-formaldehyde resin', ['Bakelite', 'Melamine plastic', 'Glyptal'], KM, ['Bakelite needs phenol, melamine plastic needs melamine.']), ('rubber', '260513E', 'Which substance acts as an accelerator in vulcanisation?', 'Zinc oxide', ['Sulphur', 'Carbon black', 'Benzoyl peroxide'], '@rub', ['Sulphur makes the cross-links.', 'ZnO makes the process faster.']), ('rubber', '260416M', 'The process in which rubber chains are cross-linked with sulphur is', 'vulcanisation', ['hydrogenation', 'condensation', 'saponification'], '@rub', ['Rubber is heated with sulphur; –S–S– bridges form.']), ('rubber', '260415M', 'Vulcanisation of rubber improves its', 'strength and elasticity', ['solubility in petrol', 'stickiness', 'water absorption'], '@rub', ['Cross-links stop the chains from slipping.', 'Rubber becomes stronger, more elastic and less sticky.']), ('rubber', '260413M', 'Natural rubber is', 'cis-1,4-polyisoprene', ['trans-1,4-polyisoprene', 'polychloroprene', 'cis-1,4-polybutadiene'], '@rub', ['The cis form is coiled, so it stretches.', 'The trans form is gutta-percha, which is hard.']), ('rubber', '260512E', 'Acrylonitrile and buta-1,3-diene give', 'Buna-N', ['Buna-S', 'Neoprene', 'Orlon'], KM, ['Bu = butadiene, Na = sodium, N = nitrile.']), ('addition', '260413E', 'Which catalyst is used to make high density polythene?', 'Ziegler–Natta catalyst', ['Benzoyl peroxide', 'Finely divided nickel', 'Zinc oxide'], '@add', ['{TiCl4} with {Al(C2H5)3} gives straight chains that pack closely.']), ('addition', '250419M', 'The compound used as a free radical initiator is', 'benzoyl peroxide', ['zinc oxide', 'sulphur', 'sodium chloride'], '@add', ['The weak O–O bond breaks on heating and gives free radicals.']), ('addition', '260420E', 'Which polymer is fully fluorinated?', 'Teflon', ['PVC', 'Orlon', 'Neoprene'], KM, ['{(CF2-CF2)_n} has only C and F.'.replace('{(CF2-CF2)_n}', '(–{CF2}–{CF2}–)ₙ')]), ('classify', '260418E', 'The starting material for viscose rayon is', 'cellulose', ['starch', 'caprolactam', 'silk'], '@src', ['Wood pulp cellulose is treated with NaOH and {CS2}.']), ('classify', '260416M', 'Which is NOT a basis for classifying polymers?', 'Colour of the polymer', ['Source', 'Structure', 'Intermolecular forces'], 'Polymers are classified by source, structure, mode of polymerisation, forces, number of monomers and biodegradability.', ['Colour is not used.']), ('classify', '260519M', 'Which polymer contains nitrogen?', 'Polyacrylonitrile', ['Teflon', 'Neoprene', 'Polystyrene'], KM, ['Its unit is –{CH2}–CH(CN)–.'])]: C.add(t, cd, q, r_, w, c, None, s)
for cd in ('260512M', '260415E'): C.add('condensation', cd, 'Phenol and formaldehyde give the thermosetting polymer', 'bakelite', ['terylene', 'melamine', 'glyptal'], KM, None, ['Novolac forms first. More formaldehyde and heat give cross-linked bakelite.'])
# ── end of sets ──
C.bank('Introduction to Polymer Chemistry', {'Condensation polymers': ('condensation', '@cond'), 'Natural rubber': ('rubber', '@rub'), 'Biodegradable polymers': ('rubber', '@bio'), 'Synthetic rubber': ('rubber', '@homo'), 'Classification of polymers': ('classify', '@force'), 'Uses of polymers': ('condensation', 'Learn each polymer with its monomer and use.')})
C.write()
