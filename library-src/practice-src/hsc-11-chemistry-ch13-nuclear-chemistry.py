#!/usr/bin/env python3
"""HSC Class 11 Chemistry Ch 13 – Nuclear Chemistry and Radioactivity (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _chem import topic, write, q
T = []

topic(T, "nucleus", "Nucleus, Isotopes/Isobars/Isotones, Mass Defect & Binding Energy",
r"""<ul><li>Nucleus contains protons (Z) and neutrons (N); A = Z + N. Isotopes: same Z; isobars: same A; isotones: same N.</li>
<li>Nuclear stability depends on the <b>N/Z ratio</b> (≈ 1 for light nuclei, up to ≈ 1.5 for heavy ones). Nuclei with magic numbers of p or n (2, 8, 20, 28, 50, 82, 126) are extra stable; even–even nuclei are most common.</li>
<li><b>Mass defect</b> Δm = (mass of separate nucleons) − (actual nuclear mass). It appears as <b>binding energy</b>: E = Δm c<sup>2</sup>; <b>1 u = 931.5 MeV</b>. Binding energy per nucleon is highest near Fe-56 (most stable).</li></ul>""",
[["Mass–energy relation", r"E=\Delta m\,c^2,\quad1\ \text{u}\equiv931.5\ \text{MeV}"],
 ["Mass defect", r"\Delta m=Zm_p+Nm_n-M_{\text{nucleus}}"]],
[
 q("230513M", r"Which pair of nuclides are isotones?",
   r"<sup>14</sup><sub>6</sub>C and <sup>15</sup><sub>7</sub>N", [r"<sup>12</sup><sub>6</sub>C and <sup>14</sup><sub>6</sub>C", r"<sup>40</sup><sub>18</sub>Ar and <sup>40</sup><sub>20</sub>Ca", r"<sup>1</sup><sub>1</sub>H and <sup>2</sup><sub>1</sub>H"],
   [r"C-14: 14 − 6 = 8 n; N-15: 15 − 7 = 8 n → same number of neutrons."]),
 q("220807E", r"Which statement about isotones is TRUE?",
   r"They have the same number of neutrons but different atomic numbers", [r"They have the same atomic number", r"They have the same mass number", r"They have the same number of electrons and protons"],
   [r"Isotones: equal N. (Isotopes: equal Z; isobars: equal A.)"]),
 q("Y2008", r"Which nuclide is an isobar of <sup>40</sup><sub>20</sub>Ca?",
   r"<sup>40</sup><sub>18</sub>Ar", [r"<sup>42</sup><sub>20</sub>Ca", r"<sup>39</sup><sub>19</sub>K", r"<sup>41</sup><sub>20</sub>Ca"],
   [r"Isobars have the same mass number (40) but different Z."]),
 q("Y2010", r"One atomic mass unit (1 u) is equivalent to an energy of about",
   r"931.5 MeV", [r"1.6 × 10<sup>−19</sup> J", r"9.31 MeV", r"1 MeV"],
   [r"$E=mc^2=1.6605\times10^{-27}\ \text{kg}\times(3\times10^8)^2=1.49\times10^{-10}$ J = 931.5 MeV."]),
 q("P", r"The mass defect of a nucleus is 0.1 u. Its binding energy is about",
   r"93.15 MeV", [r"931.5 MeV", r"9.315 MeV", r"0.1 MeV"],
   [r"BE = 0.1 × 931.5 = 93.15 MeV."]),
 q("P", r"Which nucleus has the highest binding energy per nucleon (most stable)?",
   r"<sup>56</sup>Fe", [r"<sup>4</sup>He", r"<sup>235</sup>U", r"<sup>2</sup>H"],
   [r"The binding energy per nucleon curve peaks near A ≈ 56 (about 8.8 MeV)."]),
 q("P", r"A nucleus with too high an N/Z ratio (too many neutrons) becomes stable by",
   r"β<sup>−</sup> emission (n → p + e<sup>−</sup>)", [r"positron emission", r"electron capture", r"α emission only"],
   [r"Converting a neutron into a proton lowers N/Z."]),
], tip=r"1 u = 931.5 MeV. Isotones = same neutrons.")

topic(T, "decay", "Radioactive Decay: α, β, γ & Displacement Laws",
r"""<ul><li><b>α-decay</b>: emits <sup>4</sup><sub>2</sub>He → A decreases by 4, Z decreases by 2.</li>
<li><b>β<sup>−</sup>-decay</b>: emits an electron (n → p) → A unchanged, Z increases by 1. <b>Positron</b> (β<sup>+</sup>) → Z decreases by 1.</li>
<li><b>γ-rays</b>: high-energy electromagnetic radiation, no change in A or Z, travel at the speed of light.</li>
<li>Penetrating power: γ &gt; β &gt; α; ionising power: α &gt; β &gt; γ.</li>
<li>Counting particles: number of α = ΔA/4; then number of β = 2(number of α) − ΔZ.</li></ul>""",
[["Number of α particles", r"n_\alpha=\dfrac{A_{\text{initial}}-A_{\text{final}}}{4}"],
 ["Number of β particles", r"n_\beta=2n_\alpha-(Z_{\text{initial}}-Z_{\text{final}})"]],
[
 q("Y2008", r"Which radiation has the greatest penetrating power?",
   r"γ-rays", [r"α-particles", r"β-particles", r"Protons"],
   [r"γ-rays are uncharged, high-energy photons; they need thick lead or concrete to be stopped."]),
 q("Y2009", r"Which of the following travels with the speed of light?",
   r"γ-rays", [r"α-particles", r"β-particles", r"Neutrons"],
   [r"γ-rays are electromagnetic waves; α and β particles have mass and move slower."]),
 q("Y2011", r"<sup>228</sup><sub>90</sub>Th emits four α-particles and one β-particle. The number of neutrons in the daughter nucleus is",
   r"129", [r"128", r"131", r"125"],
   [r"A = 228 − 4 × 4 = 212. Z = 90 − 4 × 2 + 1 = 83.", r"Neutrons = 212 − 83 = 129."]),
 q("Y2009", r"<sup>238</sup><sub>92</sub>U emits 5 α-particles and 4 β-particles. The product contains",
   r"86 protons and 132 neutrons", [r"82 protons and 136 neutrons", r"92 protons and 126 neutrons", r"84 protons and 134 neutrons"],
   [r"A = 238 − 20 = 218; Z = 92 − 10 + 4 = 86.", r"Neutrons = 218 − 86 = 132."]),
 q("Y2007 Y2008", r"How many α and β particles are emitted when <sup>232</sup><sub>90</sub>Th decays to <sup>208</sup><sub>82</sub>Pb?",
   r"6 α and 4 β", [r"4 α and 6 β", r"6 α and 6 β", r"8 α and 2 β"],
   [r"n_α = (232 − 208)/4 = 6.", r"n_β = 2 × 6 − (90 − 82) = 12 − 8 = 4."]),
 q("P", r"In β<sup>−</sup> decay, the mass number and atomic number change by",
   r"0 and +1", [r"−4 and −2", r"0 and −1", r"+1 and 0"],
   [r"A neutron becomes a proton plus an electron (emitted)."]),
 q("P", r"A nucleus emits one α-particle followed by two β-particles. The final nucleus is",
   r"an isotope of the original nucleus", [r"an isobar of the original", r"an isotone of the original", r"the same nucleus"],
   [r"Z: −2 then +1 +1 = 0 change; A decreases by 4 → same element, different mass → isotope."]),
 q("P", r"Which radiation is deflected most in an electric field?",
   r"β-particles", [r"γ-rays", r"α-particles", r"X-rays"],
   [r"β-particles are light (electrons) so they bend most; α are heavy and bend less; γ are not deflected."]),
], tip=r"α: A − 4, Z − 2. β⁻: Z + 1. n_α = ΔA/4, n_β = 2n_α − ΔZ.")

topic(T, "kinetics", "Rate of Decay, Half-life & Decay Constant",
r"""<p>Radioactive decay is a <b>first-order</b> process: rate = λN. It is not affected by temperature, pressure or chemical state.</p>
<ul><li>N = N<sub>0</sub>e<sup>−λt</sup>; λ = decay constant (unit: time<sup>−1</sup>, e.g. s<sup>−1</sup>).</li>
<li><b>Half-life</b> t<sub>½</sub> = 0.693/λ — independent of the initial amount. After n half-lives the amount left is N<sub>0</sub>/2<sup>n</sup>.</li>
<li>Average life τ = 1/λ = 1.44 t<sub>½</sub>.</li></ul>""",
[["Decay law", r"N=N_0e^{-\lambda t},\quad \lambda=\dfrac{2.303}{t}\log\dfrac{N_0}{N}"],
 ["Half-life", r"t_{1/2}=\dfrac{0.693}{\lambda}"], ["Amount after n half-lives", r"N=\dfrac{N_0}{2^n},\ \ n=\dfrac{t}{t_{1/2}}"]],
[
 q("260416M", r"Radioactive decay follows",
   r"first-order kinetics", [r"zero-order kinetics", r"second-order kinetics", r"third-order kinetics"],
   [r"The rate is proportional to the number of undecayed nuclei: −dN/dt = λN."]),
 q("Y2011", r"The SI unit of the radioactive decay constant (λ) is",
   r"s<sup>−1</sup>", [r"s", r"mol L<sup>−1</sup> s<sup>−1</sup>", r"Bq s"],
   [r"λ = rate/N has unit of (time)⁻¹."]),
 q("260512E", r"A radioactive substance has a half-life of 10 minutes. The time taken for it to decay to 1/8 of its original amount is",
   r"30 minutes", [r"80 minutes", r"20 minutes", r"40 minutes"],
   [r"1/8 = (1/2)³ → 3 half-lives = 3 × 10 = 30 min."]),
 q("Y2007", r"A sample has 600 radioactive atoms and a half-life of 30 minutes. The number left after 90 minutes is",
   r"75", [r"150", r"300", r"200"],
   [r"90/30 = 3 half-lives → 600/2³ = 75."]),
 q("Y2008", r"A radioisotope has a half-life of 10 days. After 30 days, 1 g of it remains. The initial mass was",
   r"8 g", [r"3 g", r"4 g", r"16 g"],
   [r"3 half-lives → N₀ = 1 × 2³ = 8 g."]),
 q("P", r"The decay constant of an isotope with half-life 693 s is",
   r"10<sup>−3</sup> s<sup>−1</sup>", [r"10<sup>3</sup> s<sup>−1</sup>", r"0.693 s<sup>−1</sup>", r"1 s<sup>−1</sup>"],
   [r"$\lambda=\dfrac{0.693}{693}=10^{-3}\ \text{s}^{-1}$"]),
 q("P", r"The half-life of a radioactive isotope",
   r"is independent of the initial amount and of temperature", [r"doubles when the amount is doubled", r"decreases on heating", r"depends on the chemical compound it is in"],
   [r"Nuclear decay is unaffected by physical or chemical conditions; first-order half-life has no concentration term."]),
 q("P", r"What fraction of a radioactive sample remains after 4 half-lives?",
   r"1/16", [r"1/4", r"1/8", r"1/32"],
   [r"(1/2)⁴ = 1/16."]),
], tip=r"Count half-lives: amount left = N₀ ÷ 2ⁿ. t½ = 0.693/λ.")

topic(T, "applications", "Fission, Fusion & Applications of Radioisotopes",
r"""<ul><li><b>Nuclear fission</b>: a heavy nucleus (<sup>235</sup>U) splits on neutron capture into two medium nuclei + 2–3 neutrons + huge energy → chain reaction. Nuclear reactor (atomic pile): fuel U-235 (or Pu-239), <b>moderator</b> (graphite, heavy water, beryllium) slows neutrons, <b>control rods</b> (cadmium, boron) absorb neutrons, coolant (water, liquid Na).</li>
<li><b>Nuclear fusion</b>: light nuclei combine (<sup>2</sup>H + <sup>3</sup>H → <sup>4</sup>He + n); needs about <b>10<sup>7</sup> K</b> (thermonuclear) — powers the Sun.</li>
<li><b>Radioisotopes</b>: Co-60 — cancer (radiotherapy); I-131 — thyroid; P-32 — leukaemia/agriculture; C-14 — carbon dating (t<sub>½</sub> 5730 y); Na-24 — blood clots/leaks.</li>
<li>Radioactive elements: U, Th, Ra, Po, Rn, Tc, Pm, Fr, At. Minerals: <b>pitchblende</b> (U<sub>3</sub>O<sub>8</sub>, contains U and Ra), monazite (Th).</li></ul>""",
[["Fission example", r"{}^{235}_{92}\text{U}+{}^1_0\text{n}\to{}^{141}_{56}\text{Ba}+{}^{92}_{36}\text{Kr}+3\,{}^1_0\text{n}+\text{energy}"]],
[
 q("260512E", r"Which material is used as a moderator in nuclear reactors?",
   r"Graphite (carbon)", [r"Cadmium", r"Uranium", r"Lead"],
   [r"Moderators (graphite, heavy water, Be) slow fast neutrons; cadmium/boron rods absorb neutrons (control rods)."]),
 q("Y2007", r"The fuel used in an atomic pile (nuclear reactor) is",
   r"uranium-235", [r"radium", r"thorium-232 directly", r"cadmium"],
   [r"U-235 undergoes fission with slow neutrons, releasing energy and more neutrons."]),
 q("230512E", r"Which radioisotope is used in the treatment of cancer?",
   r"Cobalt-60", [r"Carbon-14", r"Hydrogen-3", r"Uranium-238"],
   [r"Co-60 emits penetrating γ-rays used to destroy cancer cells (radiotherapy)."]),
 q("240511E", r"Which mineral contains a radioactive element?",
   r"Pitchblende", [r"Bauxite", r"Haematite", r"Calcite"],
   [r"Pitchblende (U₃O₈) is the chief ore of uranium and also contains radium."]),
 q("230512M", r"Which of the following elements is NOT radioactive?",
   r"Lead", [r"Radium", r"Polonium", r"Uranium"],
   [r"Lead (Pb-206, 207, 208) is the stable end product of natural radioactive series."]),
 q("210922E", r"Which of the following elements is radioactive?",
   r"Radium", [r"Barium", r"Calcium", r"Magnesium"],
   [r"Radium (group 2) is radioactive; the others are stable."]),
 q("Y2010", r"The temperature needed for nuclear fusion is of the order of",
   r"10<sup>7</sup> K", [r"10<sup>3</sup> K", r"10<sup>2</sup> K", r"10<sup>15</sup> K"],
   [r"Nuclei must overcome strong electrostatic repulsion; millions of kelvin are needed (thermonuclear reactions)."]),
 q("201013M", r"Which radioactive noble gas is used in radiotherapy for cancer?",
   r"Radon", [r"Neon", r"Argon", r"Helium"],
   [r"Radon (an α-emitter) sealed in tiny capsules was used to treat cancer."]),
 q("P", r"Carbon dating is based on the half-life of",
   r"carbon-14 (about 5730 years)", [r"carbon-12", r"cobalt-60", r"uranium-238 only"],
   [r"Living things keep C-14 constant; after death it decays, so the C-14 left tells the age."]),
 q("P", r"Control rods in a nuclear reactor are made of",
   r"cadmium or boron", [r"graphite", r"heavy water", r"uranium"],
   [r"Cd and B absorb neutrons strongly, so they control the rate of the chain reaction."]),
 q("P", r"Which radioisotope is used to treat thyroid disorders?",
   r"Iodine-131", [r"Cobalt-60", r"Carbon-14", r"Sodium-24"],
   [r"The thyroid absorbs iodine, so I-131 concentrates there."]),
 q("P", r"The energy of the Sun comes from",
   r"nuclear fusion of hydrogen into helium", [r"nuclear fission of uranium", r"burning of hydrogen in oxygen", r"radioactive decay of radium"],
   [r"At about 10⁷ K in the core, hydrogen nuclei fuse to helium with a loss of mass converted to energy."]),
], tip=r"Moderator slows neutrons (graphite, D₂O, Be); control rods absorb them (Cd, B). Co-60 → cancer, I-131 → thyroid, C-14 → dating.")

write(T, "hsc-11-chemistry-ch13-nuclear-chemistry", "Nuclear Chemistry and Radioactivity")
