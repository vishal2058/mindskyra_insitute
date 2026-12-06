#!/usr/bin/env python3
"""HSC Class 11 Physics Ch 14 – Semiconductors (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _common import topic, write
T = []

topic(T, "bands", "Energy Bands: Conductors, Insulators & Semiconductors",
r"""<p>In a solid, atomic energy levels spread into bands. The <b>valence band</b> (VB) holds bonding electrons; the <b>conduction band</b> (CB) holds free electrons. The gap between them is the <b>band gap</b> $E_g$.</p>
<ul><li><b>Conductors:</b> VB and CB overlap — plenty of free electrons, no holes needed. Resistivity <b>rises</b> with temperature.</li>
<li><b>Insulators:</b> $E_g>3\ \text{eV}$; CB is empty; conductivity is extremely low.</li>
<li><b>Semiconductors:</b> $E_g\approx1\ \text{eV}$ (Si $1.1\ \text{eV}$, Ge $0.7\ \text{eV}$). At $0\ \text{K}$ they behave like insulators; resistivity <b>falls</b> as temperature rises.</li></ul>""",
[["Band gap", r"E_g=E_C-E_V"], ["Typical gaps", r"E_g(\text{Si})\approx1.1\ \text{eV},\ E_g(\text{Ge})\approx0.7\ \text{eV}"], ["Conductivity", r"\sigma=e\,(n_e\mu_e+n_h\mu_h)"]],
[
 ("MHT-CET 2026 · 11 Apr (E)", r"In the band diagram of an insulator,",
  r"the band gap is large (more than about $3\ \text{eV}$) and the conduction band is empty", [r"the valence and conduction bands overlap", r"the band gap is about $1\ \text{eV}$", r"the conduction band is partly filled"],
  [r"Electrons cannot gain enough energy to jump the wide gap, so there are no free carriers"]),
 ("MHT-CET 2026 · 16 Apr (E)", r"The electrical conductivity of an insulator is",
  r"extremely low", [r"very high", r"equal to that of a semiconductor", r"infinite at room temperature"],
  [r"Almost no electrons reach the conduction band"]),
 ("MHT-CET 2026 · 13 May (M)", r"There is no hole current in good conductors because",
  r"their valence and conduction bands overlap", [r"they have a large band gap", r"holes move too slowly", r"they have no free electrons"],
  [r"Overlapping bands give abundant free electrons without leaving vacancies (holes) in a separate valence band"]),
 ("MHT-CET 2025 · 23 Apr (E)", r"When temperature rises, the resistivity of",
  r"a conductor increases and a semiconductor decreases", [r"both increase", r"both decrease", r"a conductor decreases and a semiconductor increases"],
  [r"Conductor: more lattice vibrations scatter electrons", r"Semiconductor: many more carriers are freed"]),
 ("MHT-CET 2025 · 25 Apr (E)", r"A semiconductor is connected in series with a battery. As its temperature rises, the current",
  r"increases", [r"decreases", r"stays constant", r"becomes zero"],
  [r"More electron–hole pairs ⇒ lower resistance ⇒ more current"]),
 ("MHT-CET 2026 · 19 Apr (M)", r"A material suitable for a solar cell should have a band gap of about",
  r"$1.5\ \text{eV}$", [r"$0.01\ \text{eV}$", r"$6\ \text{eV}$", r"$10\ \text{eV}$"],
  [r"Sunlight photons are mostly $1$–$3\ \text{eV}$; a gap near $1.5\ \text{eV}$ absorbs most of them"]),
 ("Practice (CET pattern)", r"At absolute zero, a pure semiconductor behaves as",
  r"an insulator", [r"a conductor", r"a superconductor", r"an n-type semiconductor"],
  [r"No electron has the energy to cross the band gap at $0\ \text{K}$"]),
 ("Practice (CET pattern)", r"A semiconductor has electron density $10^{19}\ \text{m}^{-3}$ and electron mobility $0.39\ \text{m}^2/\text{V s}$; holes are negligible. Its conductivity is about",
  r"$0.62\ \text{S/m}$", [r"$6.2\ \text{S/m}$", r"$0.062\ \text{S/m}$", r"$2.6\ \text{S/m}$"],
  [r"$\sigma=en\mu=1.6\times10^{-19}\times10^{19}\times0.39\approx0.62\ \text{S/m}$"]),
], tip=r"Conductor: bands overlap. Insulator: gap above 3 eV. Semiconductor: gap about 1 eV, and it conducts better when hot.")

topic(T, "intrinsic-extrinsic", "Intrinsic & Extrinsic Semiconductors",
r"""<p><b>Intrinsic</b> (pure Si/Ge): every broken covalent bond gives one electron and one hole, so $n_e=n_h=n_i$.</p>
<ul><li><b>n-type:</b> doped with a <b>pentavalent</b> donor (P, As, Sb). Donor levels lie <b>just below the conduction band</b>. Electrons are majority carriers.</li>
<li><b>p-type:</b> doped with a <b>trivalent</b> acceptor (B, Al, Ga, In). Acceptor levels lie <b>just above the valence band</b>. Holes are majority carriers.</li>
<li>Both types remain <b>electrically neutral</b>. Doping lowers resistivity.</li>
<li>Mass-action law: $n_en_h=n_i^2$.</li></ul>""",
[["Intrinsic", r"n_e=n_h=n_i"], ["Mass-action law", r"n_e\,n_h=n_i^2"], ["n-type (heavy doping)", r"n_e\approx N_D,\quad n_h=\dfrac{n_i^2}{N_D}"], ["p-type", r"n_h\approx N_A,\quad n_e=\dfrac{n_i^2}{N_A}"]],
[
 ("MHT-CET 2026 · 14 May (E)", r"In an intrinsic semiconductor, the electron density $n_e$ and hole density $n_h$ are related by",
  r"$n_e=n_h$", [r"$n_e>n_h$", r"$n_e<n_h$", r"$n_e\,n_h=0$"],
  [r"Each broken bond creates one free electron and one hole"]),
 ("MHT-CET 2026 · 11 Apr (M)", r"A semiconductor whose conductivity is due only to the breaking of covalent bonds is",
  r"intrinsic", [r"n-type", r"p-type", r"degenerate"],
  [r"No impurity carriers — only thermally generated electron–hole pairs"]),
 ("MHT-CET 2026 · 19 Apr (M)", r"When a pentavalent impurity is added to silicon, it becomes",
  r"n-type with electrons as majority carriers", [r"p-type with holes as majority carriers", r"n-type with holes as majority carriers", r"an intrinsic semiconductor"],
  [r"Four valence electrons bond; the fifth is nearly free"]),
 ("MHT-CET 2026 · 20 Apr (M)", r"In an n-type semiconductor the donor energy level lies",
  r"just below the conduction band", [r"just above the valence band", r"in the middle of the band gap", r"inside the conduction band"],
  [r"The donor’s extra electron needs only about $0.01$–$0.05\ \text{eV}$ to become free"]),
 ("MHT-CET 2026 · 19 May (E)", r"In a p-type semiconductor the acceptor energy level lies",
  r"just above the valence band", [r"just below the conduction band", r"in the middle of the band gap", r"inside the valence band"],
  [r"A valence electron easily jumps into the acceptor level, leaving a hole behind"]),
 ("MHT-CET 2026 · 15 May (E)", r"At room temperature a p-type semiconductor has",
  r"more holes than free electrons, but is electrically neutral", [r"more electrons than holes", r"a net positive charge", r"no free electrons at all"],
  [r"Every extra hole is balanced by a fixed negative acceptor ion"]),
 ("MHT-CET 2025 · 27 Apr (E)", r"Which statement is true for an n-type semiconductor?",
  r"Electrons are majority carriers and the crystal is neutral", [r"Holes are majority carriers", r"The crystal is negatively charged", r"It is doped with a trivalent impurity"],
  [r"Extra electrons come from neutral donor atoms, so overall charge is zero"]),
 ("MHT-CET 2026 · 16 Apr (M)", r"Adding impurity atoms to a pure semiconductor makes its resistivity",
  r"decrease", [r"increase", r"remain unchanged", r"become infinite"],
  [r"Doping adds many charge carriers"]),
 ("MHT-CET 2026 · 12 May (E)", r"Pure silicon at $300\ \text{K}$ has $n_i=1.5\times10^{16}\ \text{m}^{-3}$. It is doped with indium to give $4.5\times10^{22}$ holes per $\text{m}^3$. The electron concentration becomes",
  r"$5\times10^{9}\ \text{m}^{-3}$", [r"$1.5\times10^{16}\ \text{m}^{-3}$", r"$3\times10^{6}\ \text{m}^{-3}$", r"$4.5\times10^{22}\ \text{m}^{-3}$"],
  [r"$n_e=\dfrac{n_i^2}{n_h}=\dfrac{2.25\times10^{32}}{4.5\times10^{22}}=5\times10^9\ \text{m}^{-3}$"]),
 ("MHT-CET 2026 · 13 Apr (E)", r"Pure silicon ($n_i=1.5\times10^{16}\ \text{m}^{-3}$) is doped with phosphorus giving $10^{21}$ electrons per $\text{m}^3$. The hole concentration becomes",
  r"$2.25\times10^{11}\ \text{m}^{-3}$", [r"$1.5\times10^{16}\ \text{m}^{-3}$", r"$10^{21}\ \text{m}^{-3}$", r"$1.5\times10^{5}\ \text{m}^{-3}$"],
  [r"$n_h=\dfrac{(1.5\times10^{16})^2}{10^{21}}=2.25\times10^{11}\ \text{m}^{-3}$"]),
 ("MHT-CET 2024 · 11 May (M)", r"A semiconductor is heavily doped with phosphorus. Then",
  r"electrons far outnumber holes", [r"holes far outnumber electrons", r"electrons and holes are equal", r"there are no electrons"],
  [r"Phosphorus is pentavalent (donor) ⇒ n-type"]),
 ("Practice (CET pattern)", r"Which impurity makes germanium p-type?",
  r"Gallium", [r"Arsenic", r"Antimony", r"Phosphorus"],
  [r"Gallium is trivalent — an acceptor"]),
], tip=r"Penta → n-type (donor level just below CB). Tri → p-type (acceptor level just above VB). Always $n_en_h=n_i^2$.")

topic(T, "pn-junction", "p-n Junction: Depletion Layer & Biasing",
r"""<p>When p and n regions are joined, electrons and holes diffuse across and recombine, leaving a <b>depletion layer</b> of immobile ions with no free carriers. Its field creates a <b>barrier potential</b> (about $0.7\ \text{V}$ for Si, $0.3\ \text{V}$ for Ge).</p>
<ul><li><b>Unbiased:</b> diffusion current $=$ drift current, so net current is zero.</li>
<li><b>Forward bias</b> (p to $+$, n to $-$): barrier and depletion width decrease; large current.</li>
<li><b>Reverse bias</b> (p to $-$): barrier and depletion width increase; tiny current of minority carriers.</li>
<li>Ideal diode: zero resistance forward, infinite resistance reverse.</li></ul>""",
[["Barrier potential", r"V_B(\text{Si})\approx0.7\ \text{V},\ V_B(\text{Ge})\approx0.3\ \text{V}"], ["Forward bias", r"V_p>V_n"], ["Ideal diode", r"R_f=0,\quad R_r=\infty"]],
[
 ("MHT-CET 2026 · 20 Apr (E)", r"The depletion region of a p-n junction",
  r"contains immobile ions and no free charge carriers", [r"contains only free electrons", r"contains only holes", r"is electrically neutral at every point"],
  [r"Carriers near the junction recombine, leaving fixed donor and acceptor ions"]),
 ("MHT-CET 2026 · 14 May (M)", r"In a reverse-biased p-n junction, the middle of the depletion region",
  r"has no mobile charge carriers", [r"has a large number of free electrons", r"has a large number of holes", r"conducts heavily"],
  [r"Reverse bias widens the depletion layer and sweeps carriers away"]),
 ("MHT-CET 2025 · 19 Apr (E)", r"In an unbiased p-n junction,",
  r"the diffusion current is balanced by the drift current", [r"a large current flows from p to n", r"there is no depletion layer", r"holes flow from n to p only"],
  [r"At equilibrium the two currents are equal and opposite, so the net current is zero"]),
 ("MHT-CET 2025 · 26 Apr (M)", r"When a p-n junction is forward biased, the potential barrier",
  r"decreases", [r"increases", r"remains the same", r"becomes infinite"],
  [r"The applied voltage opposes the built-in field"]),
 ("MHT-CET 2025 · 26 Apr (E)", r"When a p-n junction is forward biased,",
  r"the depletion layer becomes thinner and the current is large", [r"the depletion layer becomes wider", r"only minority carriers flow", r"the junction resistance becomes very high"],
  [r"Majority carriers are pushed towards the junction"]),
 ("MHT-CET 2025 · 19 Apr (M)", r"In a reverse-biased p-n junction, the depletion layer",
  r"becomes wider", [r"becomes thinner", r"disappears", r"stays the same"],
  [r"Majority carriers are pulled away from the junction"]),
 ("MHT-CET 2026 · 13 May (E)", r"A p-n junction diode is forward biased when",
  r"the p-side is at a higher potential than the n-side", [r"the n-side is at a higher potential than the p-side", r"both sides are at the same potential", r"the diode is not connected"],
  [r"p to the positive terminal, n to the negative terminal"]),
 ("MHT-CET 2025 · 20 Apr (E)", r"For an ideal diode, the forward and reverse resistances are",
  r"zero and infinite", [r"infinite and zero", r"both zero", r"both infinite"],
  [r"It conducts perfectly one way and blocks completely the other way"]),
 ("Practice (CET pattern)", r"The barrier potential of a silicon p-n junction is about",
  r"$0.7\ \text{V}$", [r"$0.3\ \text{V}$", r"$7\ \text{V}$", r"$0.07\ \text{V}$"],
  [r"Si: about $0.7\ \text{V}$; Ge: about $0.3\ \text{V}$"]),
], tip=r"Forward bias shrinks the barrier; reverse bias widens it. The depletion layer has ions but no free carriers.")

write(T, "hsc-11-physics-ch14-semiconductors", "Semiconductors")
