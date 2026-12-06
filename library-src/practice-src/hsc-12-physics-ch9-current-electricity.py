#!/usr/bin/env python3
"""HSC Class 12 Physics Ch 9 – Current Electricity (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _common import topic, write
T = []

topic(T, "resistance-cells", "Resistance, Cells & Internal Resistance",
r"""<h4>Key ideas</h4>
<ul><li><b>Ohm’s law:</b> $V=IR$. Resistance of a wire $R=\rho l/A$ depends on material ($\rho$), length and area.</li>
<li><b>Cell:</b> emf $E$ with internal resistance $r$. Terminal voltage falls as current is drawn: $V=E-Ir$.</li>
<li><b>Tolerance in series:</b> absolute errors add, so the combined percentage error is a weighted average.</li>
<li><b>Thermistor (NTC):</b> a semiconductor whose resistance <b>decreases</b> sharply as temperature rises.</li></ul>""",
[["Ohm’s law & resistance", r"V=IR,\qquad R=\rho\dfrac{l}{A}"], ["Current from a cell", r"I=\dfrac{E}{R+r}"], ["Terminal voltage", r"V=E-Ir"],
 ["Power", r"P=VI=I^2R=\dfrac{V^2}{R}"], ["Series / parallel", r"R_s=R_1+R_2,\qquad \dfrac1{R_p}=\dfrac1{R_1}+\dfrac1{R_2}"]],
[
 ("MHT-CET 2026 · 15 May (M)", r"Resistors of $100\ \Omega\pm2\%$ and $200\ \Omega\pm5\%$ are connected in series. The percentage tolerance of the combination is",
  r"$4\%$", [r"$7\%$", r"$3.5\%$", r"$5\%$"],
  [r"Absolute errors: $2\ \Omega$ and $10\ \Omega$, so total $=12\ \Omega$", r"$\dfrac{12}{300}\times100=4\%$"]),
 ("MHT-CET 2026 · 20 May (M)", r"Which statement about an NTC thermistor is <b>wrong</b>?",
  r"Its resistance increases as temperature rises", [r"It is made of a semiconductor", r"It can be used to measure temperature", r"It has a large temperature coefficient of resistance"],
  [r"NTC = negative temperature coefficient", r"Its resistance <b>decreases</b> when temperature rises"]),
 ("MHT-CET 2025 · 19 Apr (E)", r"Two cells of equal emf $E$ and internal resistances $r_1>r_2$ are in series with an external resistance $R$. The potential difference across the first cell is zero when $R$ equals",
  r"$r_1-r_2$", [r"$r_1+r_2$", r"$\dfrac{r_1r_2}{r_1+r_2}$", r"$r_2-r_1$"],
  [r"$I=\dfrac{2E}{R+r_1+r_2}$", r"$E-Ir_1=0\Rightarrow R+r_1+r_2=2r_1\Rightarrow R=r_1-r_2$"]),
 ("MHT-CET 2025 · 25 Apr (E)", r"Cells of $8\ \text{V}$ and $4\ \text{V}$, each of internal resistance $1\ \Omega$, are connected in series <b>opposing</b> each other with a $2\ \Omega$ resistor. The current is",
  r"$1\ \text{A}$", [r"$3\ \text{A}$", r"$2\ \text{A}$", r"$0.5\ \text{A}$"],
  [r"Net emf $=8-4=4\ \text{V}$; total resistance $=2+1+1=4\ \Omega$", r"$I=\dfrac44=1\ \text{A}$"]),
 ("MHT-CET 2024 · 2 May (E)", r"A coil takes a current of $3\ \text{A}$ and consumes $108\ \text{W}$. Its resistance is",
  r"$12\ \Omega$", [r"$36\ \Omega$", r"$4\ \Omega$", r"$9\ \Omega$"],
  [r"$P=I^2R\Rightarrow R=\dfrac{108}{9}=12\ \Omega$"]),
 ("Practice (CET pattern)", r"A cell of emf $2\ \text{V}$ and internal resistance $0.5\ \Omega$ is connected to a $3.5\ \Omega$ resistor. The terminal voltage is",
  r"$1.75\ \text{V}$", [r"$2\ \text{V}$", r"$0.25\ \text{V}$", r"$1.5\ \text{V}$"],
  [r"$I=\dfrac{2}{3.5+0.5}=0.5\ \text{A}$", r"$V=E-Ir=2-0.25=1.75\ \text{V}$"]),
], tip=r"Terminal voltage is less than emf while the cell supplies current, and equals emf only on open circuit.")

topic(T, "kirchhoff", "Kirchhoff’s Laws",
r"""<h4>The two laws</h4>
<ul><li><b>Junction law (KCL):</b> total current entering a junction = total current leaving. It follows from <b>conservation of charge</b>.</li>
<li><b>Loop law (KVL):</b> around any closed loop, the sum of emfs = sum of $IR$ drops. It follows from <b>conservation of energy</b>.</li></ul>
<h4>Sign rule</h4><p>Going through a resistor along the current: drop $-IR$. Going through a cell from − to +: rise $+E$.</p>""",
[["Junction law", r"\sum I_{\text{in}}=\sum I_{\text{out}}"], ["Loop law", r"\sum E=\sum IR"], ["Two parallel paths", r"I_1:I_2=R_2:R_1"]],
[
 ("MHT-CET 2025 · 26 Apr (E)", r"Kirchhoff’s voltage (loop) law is based on conservation of",
  r"energy", [r"charge", r"momentum", r"mass"],
  [r"The net work done in taking a charge round a closed loop is zero", r"So the loop law expresses conservation of energy"]),
 ("MHT-CET 2024 · 11 May (E)", r"Kirchhoff’s current (junction) law is based on conservation of",
  r"charge", [r"energy", r"momentum", r"mass"],
  [r"Charge cannot pile up at a junction", r"So current in = current out"]),
 ("MHT-CET 2023 · 14 May (M)", r"Five wires meet at a junction. Currents of $2\ \text{A}$ and $4\ \text{A}$ flow in, and $3\ \text{A}$ and $1\ \text{A}$ flow out. The current in the fifth wire is",
  r"$2\ \text{A}$, flowing out", [r"$2\ \text{A}$, flowing in", r"$10\ \text{A}$, flowing out", r"zero"],
  [r"In: $2+4=6\ \text{A}$; out so far: $3+1=4\ \text{A}$", r"The fifth wire must carry $6-4=2\ \text{A}$ out"]),
 ("MHT-CET 2026 · 17 Apr (E)", r"A current of $9\ \text{A}$ enters corner P of a triangle PQR made of three equal resistors and leaves at Q. The current in side PQ is",
  r"$6\ \text{A}$", [r"$3\ \text{A}$", r"$4.5\ \text{A}$", r"$9\ \text{A}$"],
  [r"Direct path PQ has resistance $R$; path P→R→Q has $2R$", r"Current divides inversely: $\dfrac{2R}{3R}\times9=6\ \text{A}$ in PQ"]),
 ("MHT-CET 2025 · 23 Apr (M)", r"In a balanced network, no current flows through one of the resistors. That resistor can be",
  r"removed without changing any other current", [r"replaced by a short only", r"replaced by a cell", r"doubled to balance the circuit"],
  [r"Both of its ends are at the same potential", r"So removing it (or shorting it) changes nothing"]),
 ("Practice (CET pattern)", r"Two resistors of $4\ \Omega$ and $12\ \Omega$ are in parallel and draw a total current of $8\ \text{A}$. The current in the $4\ \Omega$ resistor is",
  r"$6\ \text{A}$", [r"$2\ \text{A}$", r"$4\ \text{A}$", r"$5.3\ \text{A}$"],
  [r"$I_{4}=\dfrac{12}{4+12}\times8=6\ \text{A}$"]),
], tip=r"Current divides in the <b>inverse</b> ratio of resistances — the smaller resistor takes the larger share.")

topic(T, "wheatstone-metre-bridge", "Wheatstone Bridge & Metre Bridge",
r"""<h4>Wheatstone bridge</h4><p>Four resistors $P, Q, R, S$ with a galvanometer across the middle. It is <b>balanced</b> (no galvanometer current) when $\dfrac PQ=\dfrac RS$. At balance the galvanometer branch can be ignored.</p>
<h4>Metre bridge</h4><p>A practical Wheatstone bridge with a 1 m uniform wire. If the null point is at $l$ cm from the left end, $\dfrac{R_{\text{left}}}{R_{\text{right}}}=\dfrac{l}{100-l}$.</p>""",
[["Balance condition", r"\dfrac PQ=\dfrac RS"], ["Metre bridge", r"\dfrac{X}{R}=\dfrac{l}{100-l}"], ["Specific resistance", r"\rho=\dfrac{XA}{L}=\dfrac{X\pi r^2}{L}"]],
[
 ("MHT-CET 2026 · 15 Apr (E)", r"Resistances of $15\ \Omega$ and $45\ \Omega$ are in the left and right gaps of a metre bridge. The null point is at a distance from the centre of the wire of",
  r"$25\ \text{cm}$", [r"$50\ \text{cm}$", r"$75\ \text{cm}$", r"$12.5\ \text{cm}$"],
  [r"$\dfrac{l}{100-l}=\dfrac{15}{45}=\dfrac13\Rightarrow l=25\ \text{cm}$", r"Distance from centre $=50-25=25\ \text{cm}$"]),
 ("MHT-CET 2026 · 13 Apr (M)", r"Two wires A and B of the same length and thickness are in the left and right gaps of a metre bridge. The null point is at $40\ \text{cm}$. The ratio of their resistivities $\rho_A:\rho_B$ is",
  r"$2:3$", [r"$3:2$", r"$4:9$", r"$2:5$"],
  [r"$\dfrac{R_A}{R_B}=\dfrac{40}{60}=\dfrac23$", r"Same $l$ and $A$, so $\rho\propto R$: $\ 2:3$"]),
 ("MHT-CET 2026 · 19 Apr (E)", r"In a metre bridge, resistances $X$ and $3X$ are in the left and right gaps. When they are interchanged, the null point shifts by",
  r"$50\ \text{cm}$", [r"$25\ \text{cm}$", r"$75\ \text{cm}$", r"zero"],
  [r"First: $\dfrac{l}{100-l}=\dfrac13\Rightarrow l=25\ \text{cm}$", r"After swapping: $l=75\ \text{cm}$. Shift $=75-25=50\ \text{cm}$"]),
 ("MHT-CET 2026 · 19 Apr (M)", r"A metre bridge is balanced at the midpoint with equal resistances $R$ in both gaps. The left resistance is now shunted by an equal resistance $R$. The new null point is at",
  r"$33.3\ \text{cm}$", [r"$25\ \text{cm}$", r"$66.7\ \text{cm}$", r"$50\ \text{cm}$"],
  [r"Left gap becomes $R\parallel R=\dfrac R2$", r"$\dfrac{l}{100-l}=\dfrac{R/2}{R}=\dfrac12\Rightarrow l=33.3\ \text{cm}$"]),
 ("MHT-CET 2024 · 9 May (M)", r"In a metre bridge, $10\ \Omega$ is in the left gap and $30\ \Omega$ in the right gap. A resistance $X$ is connected in parallel with the $30\ \Omega$ so that the null point comes to the middle. Then $X$ is",
  r"$15\ \Omega$", [r"$20\ \Omega$", r"$10\ \Omega$", r"$7.5\ \Omega$"],
  [r"Balance at the middle needs right gap $=10\ \Omega$", r"$\dfrac1X=\dfrac1{10}-\dfrac1{30}=\dfrac{2}{30}\Rightarrow X=15\ \Omega$"]),
 ("MHT-CET 2026 · 20 May (M)", r"Four $10\ \Omega$ resistors form a balanced Wheatstone bridge connected to a $2\ \text{V}$ battery of negligible resistance. The current drawn from the battery is",
  r"$0.2\ \text{A}$", [r"$0.1\ \text{A}$", r"$0.4\ \text{A}$", r"$0.05\ \text{A}$"],
  [r"Balanced: ignore the galvanometer. Two paths of $20\ \Omega$ in parallel $=10\ \Omega$", r"$I=\dfrac{2}{10}=0.2\ \text{A}$"]),
 ("MHT-CET 2024 · 4 May (E)", r"A Wheatstone bridge with resistances $P, Q, R, S$ (in order) is balanced when",
  r"$\dfrac PQ=\dfrac RS$", [r"$PQ=RS$", r"$P+Q=R+S$", r"$\dfrac PR=\dfrac SQ$"],
  [r"At balance the galvanometer ends are at equal potential", r"That gives $\dfrac PQ=\dfrac RS$"]),
 ("Practice (CET pattern)", r"An unknown resistance $X$ in the left gap and $10\ \Omega$ in the right gap balance at $40\ \text{cm}$. Then $X$ is",
  r"$6.67\ \Omega$", [r"$15\ \Omega$", r"$4\ \Omega$", r"$25\ \Omega$"],
  [r"$X=10\times\dfrac{40}{60}=6.67\ \Omega$"]),
], tip=r"Always measure $l$ from the end next to the left-gap resistor. Swapping the two resistors moves the null point to $100-l$.")

topic(T, "potentiometer", "Potentiometer",
r"""<h4>Principle</h4><p>With a steady current in a uniform wire, the potential drop is proportional to length: $V=Kl$, where $K$ is the <b>potential gradient</b> (V/m).</p>
<h4>Uses</h4><ul><li>Compare emfs: $\dfrac{E_1}{E_2}=\dfrac{l_1}{l_2}$</li><li>Internal resistance of a cell: $r=R\left(\dfrac{l_1}{l_2}-1\right)$</li></ul>
<h4>Why better than a voltmeter?</h4><p>At balance <b>no current</b> is drawn from the cell, so it measures the true emf.</p>""",
[["Potential gradient", r"K=\dfrac{V_{\text{wire}}}{L}=\dfrac{I\,R_{\text{wire}}}{L}"], ["Emf of a cell", r"E=Kl"], ["Comparing emfs", r"\dfrac{E_1}{E_2}=\dfrac{l_1}{l_2}"],
 ["Sum & difference method", r"\dfrac{E_1}{E_2}=\dfrac{l_1+l_2}{l_1-l_2}"], ["Internal resistance", r"r=R\left(\dfrac{l_1}{l_2}-1\right)"]],
[
 ("MHT-CET 2026 · 16 Apr (M)", r"A $4\ \text{m}$ potentiometer wire has $3\ \text{V}$ across it. A cell balances at $100\ \text{cm}$. Its emf is",
  r"$0.75\ \text{V}$", [r"$1.33\ \text{V}$", r"$3\ \text{V}$", r"$0.5\ \text{V}$"],
  [r"$K=\dfrac34=0.75\ \text{V/m}$", r"$E=Kl=0.75\times1=0.75\ \text{V}$"]),
 ("MHT-CET 2025 · 26 Apr (M)", r"A $5\ \text{m}$ potentiometer wire has $4\ \text{V}$ across it. The emf of a cell balanced at $200\ \text{cm}$ is",
  r"$1.6\ \text{V}$", [r"$0.8\ \text{V}$", r"$2\ \text{V}$", r"$2.5\ \text{V}$"],
  [r"$K=\dfrac45=0.8\ \text{V/m}$", r"$E=0.8\times2=1.6\ \text{V}$"]),
 ("MHT-CET 2025 · 5 May (E)", r"A $2.5\ \text{V}$ battery maintains the potential across a potentiometer wire. A $1.08\ \text{V}$ cell balances at $2.16\ \text{m}$. The length of the wire is",
  r"$5\ \text{m}$", [r"$4\ \text{m}$", r"$2.5\ \text{m}$", r"$10\ \text{m}$"],
  [r"$K=\dfrac{1.08}{2.16}=0.5\ \text{V/m}$", r"$L=\dfrac{2.5}{0.5}=5\ \text{m}$"]),
 ("MHT-CET 2024 · 11 May (E)", r"$6\ \text{V}$ is applied across a $3\ \text{m}$ uniform wire. The potential difference between two points $50\ \text{cm}$ apart on it is",
  r"$1\ \text{V}$", [r"$2\ \text{V}$", r"$0.5\ \text{V}$", r"$3\ \text{V}$"],
  [r"$K=\dfrac63=2\ \text{V/m}$", r"$V=2\times0.5=1\ \text{V}$"]),
 ("MHT-CET 2026 · 14 May (M)", r"A cell balances at $120\ \text{cm}$ on a $4\ \text{m}$ potentiometer wire. The wire is replaced by a $6\ \text{m}$ wire of the same material with the same driving voltage. The new balancing length is",
  r"$180\ \text{cm}$", [r"$80\ \text{cm}$", r"$120\ \text{cm}$", r"$240\ \text{cm}$"],
  [r"Same voltage over a longer wire: $K$ becomes $\dfrac46$ of its value", r"$l\propto\dfrac1K\Rightarrow l'=120\times\dfrac64=180\ \text{cm}$"]),
 ("MHT-CET 2025 · 20 Apr (M)", r"A cell balances at $300\ \text{cm}$ on open circuit. When it is shunted by a $10\ \Omega$ resistor, the balancing length becomes $200\ \text{cm}$. Its internal resistance is",
  r"$5\ \Omega$", [r"$15\ \Omega$", r"$10\ \Omega$", r"$3.3\ \Omega$"],
  [r"$r=R\left(\dfrac{l_1}{l_2}-1\right)=10\left(\dfrac{300}{200}-1\right)=5\ \Omega$"]),
 ("MHT-CET 2025 · 19 Apr (E)", r"The balancing length of a cell is $400\ \text{cm}$ on open circuit and $250\ \text{cm}$ when shunted by $5\ \Omega$. The internal resistance is",
  r"$3\ \Omega$", [r"$8\ \Omega$", r"$2\ \Omega$", r"$1.6\ \Omega$"],
  [r"$r=5\left(\dfrac{400}{250}-1\right)=5\times0.6=3\ \Omega$"]),
 ("MHT-CET 2024 · 10 May (M)", r"Two cells balance at $80\ \text{cm}$ when joined in series assisting, and at $20\ \text{cm}$ when joined opposing. The ratio of their emfs is",
  r"$5:3$", [r"$4:1$", r"$3:5$", r"$2:1$"],
  [r"$\dfrac{E_1+E_2}{E_1-E_2}=\dfrac{80}{20}=4$", r"$E_1+E_2=4E_1-4E_2\Rightarrow 3E_1=5E_2\Rightarrow E_1:E_2=5:3$"]),
 ("MHT-CET 2026 · 13 May (E)", r"A current of $0.2\ \text{A}$ flows through a potentiometer wire of resistance $4\ \Omega/\text{m}$. The potential gradient is",
  r"$0.8\ \text{V/m}$", [r"$0.05\ \text{V/m}$", r"$20\ \text{V/m}$", r"$4.2\ \text{V/m}$"],
  [r"$K=I\times(\text{resistance per metre})=0.2\times4=0.8\ \text{V/m}$"]),
 ("MHT-CET 2024 · 4 May (M)", r"A $1\ \text{m}$ potentiometer wire of resistance $10\ \Omega$ is in series with $40\ \Omega$ and a $2\ \text{V}$ battery (no internal resistance). The potential gradient along the wire is",
  r"$0.4\ \text{V/m}$", [r"$2\ \text{V/m}$", r"$0.04\ \text{V/m}$", r"$1.6\ \text{V/m}$"],
  [r"$I=\dfrac{2}{50}=0.04\ \text{A}$; $V_{\text{wire}}=0.04\times10=0.4\ \text{V}$", r"$K=\dfrac{0.4}{1}=0.4\ \text{V/m}$"]),
 ("MHT-CET 2023 · 12 May (M)", r"A potentiometer is preferred to a voltmeter for measuring the emf of a cell because",
  r"it draws no current from the cell at balance", [r"its wire has high resistance", r"it is more sensitive to temperature", r"it has a scale in volts"],
  [r"At the null point the galvanometer shows zero current", r"So there is no $Ir$ drop inside the cell — the true emf is measured"]),
], tip=r"Longer wire or smaller driving current → smaller $K$ → longer balancing length (better sensitivity).")

topic(T, "galvanometer", "Galvanometer, Ammeter & Voltmeter",
r"""<h4>Converting a galvanometer</h4>
<ul><li><b>Ammeter:</b> connect a <b>small shunt</b> $S$ in <b>parallel</b>, so most current bypasses the coil.</li>
<li><b>Voltmeter:</b> connect a <b>large resistance</b> $R$ in <b>series</b>, so only a tiny current flows.</li></ul>
<p>An ideal ammeter has zero resistance; an ideal voltmeter has infinite resistance. Order of resistance: voltmeter &gt; galvanometer &gt; ammeter.</p>""",
[["Shunt for ammeter", r"S=\dfrac{I_gG}{I-I_g}"], ["Shunt for n-fold range", r"S=\dfrac{G}{n-1}"], ["Series resistance for voltmeter", r"R=\dfrac{V}{I_g}-G"],
 ["Voltmeter range × n", r"R_{\text{extra}}=(n-1)R_V"]],
[
 ("MHT-CET 2025 · 25 Apr (M)", r"A galvanometer of resistance $G$ is shunted so that only $10\%$ of the main current passes through it. The shunt is",
  r"$\dfrac G9$", [r"$\dfrac G{10}$", r"$9G$", r"$\dfrac G{11}$"],
  [r"$I_g=0.1I$, so the shunt carries $0.9I$", r"Same voltage: $0.1I\cdot G=0.9I\cdot S\Rightarrow S=\dfrac G9$"]),
 ("MHT-CET 2024 · 4 May (E)", r"To increase the current range of a galvanometer (resistance $G$) $n$ times, the shunt needed is",
  r"$\dfrac{G}{n-1}$", [r"$\dfrac Gn$", r"$(n-1)G$", r"$\dfrac{G}{n+1}$"],
  [r"$I_g G=(nI_g-I_g)S$", r"$S=\dfrac{G}{n-1}$"]),
 ("MHT-CET 2024 · 16 May (M)", r"A galvanometer used as a voltmeter has its range doubled by adding $100\ \Omega$ in series. The resistance of the galvanometer is",
  r"$100\ \Omega$", [r"$50\ \Omega$", r"$200\ \Omega$", r"$25\ \Omega$"],
  [r"Same full-scale current: $V=I_gG$ and $2V=I_g(G+100)$", r"$2G=G+100\Rightarrow G=100\ \Omega$"]),
 ("MHT-CET 2024 · 16 May (E)", r"A galvanometer of resistance $50\ \Omega$ reads up to $V$ volt. The series resistance needed to make it read up to $3V$ is",
  r"$100\ \Omega$", [r"$150\ \Omega$", r"$50\ \Omega$", r"$25\ \Omega$"],
  [r"$R=(n-1)G=(3-1)\times50=100\ \Omega$"]),
 ("MHT-CET 2025 · 22 Apr (M)", r"A voltmeter of resistance $1000\ \Omega$ has a range of $10\ \text{V}$. To make its range $15\ \text{V}$, the resistance to be added in series is",
  r"$500\ \Omega$", [r"$1500\ \Omega$", r"$1000\ \Omega$", r"$250\ \Omega$"],
  [r"Full-scale current $=\dfrac{10}{1000}=0.01\ \text{A}$", r"Total needed $=\dfrac{15}{0.01}=1500\ \Omega$; add $500\ \Omega$"]),
 ("MHT-CET 2025 · 21 Apr (E)", r"To convert a galvanometer into an ammeter, we connect",
  r"a low resistance in parallel", [r"a high resistance in series", r"a low resistance in series", r"a high resistance in parallel"],
  [r"The shunt must carry most of the current", r"So it is a small resistance across (in parallel with) the coil"]),
 ("MHT-CET 2024 · 15 May (E)", r"A galvanometer, an ammeter and a voltmeter are made from identical coils. Their resistances are in the order",
  r"$R_V>R_G>R_A$", [r"$R_A>R_G>R_V$", r"$R_G>R_V>R_A$", r"$R_V=R_G=R_A$"],
  [r"Voltmeter = coil + large series resistance", r"Ammeter = coil with small shunt in parallel"]),
 ("Practice (CET pattern)", r"A galvanometer of resistance $25\ \Omega$ gives full-scale deflection for $1\ \text{mA}$. To use it as a voltmeter of range $10\ \text{V}$, the series resistance is",
  r"$9975\ \Omega$", [r"$10025\ \Omega$", r"$10000\ \Omega$", r"$975\ \Omega$"],
  [r"$R=\dfrac{V}{I_g}-G=\dfrac{10}{10^{-3}}-25=9975\ \Omega$"]),
], tip=r"Ammeter → <b>S</b>mall <b>S</b>hunt in parallel. Voltmeter → big resistance in series.")

MORE = {
 "wheatstone-metre-bridge": [
  ("MHT-CET 2023 · 14 May (M)", r"A wire $1.5\ \text{m}$ long is in the left gap and $2\ \Omega$ in the right gap of a metre bridge; the null point is at $60\ \text{cm}$. The length of this wire that has a resistance of $1\ \Omega$ is",
   r"$0.5\ \text{m}$", [r"$0.75\ \text{m}$", r"$1\ \text{m}$", r"$0.33\ \text{m}$"],
   [r"$R_{\text{wire}}=2\times\dfrac{60}{40}=3\ \Omega$ for $1.5\ \text{m}$, i.e. $2\ \Omega/\text{m}$", r"$1\ \Omega$ needs $0.5\ \text{m}$"]),
  ("MHT-CET 2023 · 12 May (E)", r"Two resistances in a metre bridge balance at $30\ \text{cm}$. When $10\ \Omega$ is added in series with the smaller one, the null point moves to $50\ \text{cm}$. The smaller resistance is",
   r"$7.5\ \Omega$", [r"$17.5\ \Omega$", r"$10\ \Omega$", r"$4.3\ \Omega$"],
   [r"$\dfrac PQ=\dfrac{30}{70}\Rightarrow 7P=3Q$", r"$P+10=Q\Rightarrow 7P=3P+30\Rightarrow P=7.5\ \Omega$"]),
  ("Practice (CET pattern)", r"In a metre bridge experiment, the null point is best kept near the middle of the wire because",
   r"it reduces the effect of end resistances", [r"the wire is thickest there", r"the current is maximum there", r"the galvanometer is most sensitive to heating there"],
   [r"Small extra resistances at the wire ends (end errors) matter least when $l\approx100-l$"]),
 ],
 "potentiometer": [
  ("MHT-CET 2023 · 12 May (M)", r"A $1\ \text{m}$ potentiometer wire has resistance $10\ \Omega$. A $1\ \text{V}$ cell balances at $50\ \text{cm}$. The current in the wire is",
   r"$0.2\ \text{A}$", [r"$0.1\ \text{A}$", r"$2\ \text{A}$", r"$0.05\ \text{A}$"],
   [r"$K=\dfrac{1}{0.5}=2\ \text{V/m}$, so $2\ \text{V}$ across the whole wire", r"$I=\dfrac{2}{10}=0.2\ \text{A}$"]),
  ("MHT-CET 2023 · 14 May (E)", r"Two cells balance at lengths $l_1$ (series aiding) and $l_2$ (series opposing) on a potentiometer. The ratio $E_1/E_2$ is",
   r"$\dfrac{l_1+l_2}{l_1-l_2}$", [r"$\dfrac{l_1-l_2}{l_1+l_2}$", r"$\dfrac{l_1}{l_2}$", r"$\dfrac{l_2}{l_1}$"],
   [r"$E_1+E_2=Kl_1$ and $E_1-E_2=Kl_2$", r"Add and subtract: $\dfrac{E_1}{E_2}=\dfrac{l_1+l_2}{l_1-l_2}$"]),
 ],
 "galvanometer": [
  ("MHT-CET 2026 · 18 Apr (M)", r"A galvanometer with $1000\ \Omega$ in series reads up to $V$; with $2500\ \Omega$ in series it reads up to $2V$. The resistance of the galvanometer is",
   r"$500\ \Omega$", [r"$1500\ \Omega$", r"$250\ \Omega$", r"$1000\ \Omega$"],
   [r"Same full-scale current: $\dfrac{G+2500}{G+1000}=2$", r"$G+2500=2G+2000\Rightarrow G=500\ \Omega$"]),
  ("MHT-CET 2024 · 2 May (M)", r"A galvanometer of $90\ \Omega$ is shunted by $10\ \Omega$. To keep the main current unchanged, the resistance to be added in series with the combination is",
   r"$81\ \Omega$", [r"$9\ \Omega$", r"$90\ \Omega$", r"$100\ \Omega$"],
   [r"Shunted resistance $=\dfrac{90\times10}{100}=9\ \Omega$", r"To restore $90\ \Omega$, add $90-9=81\ \Omega$"]),
  ("MHT-CET 2025 · 19 Apr (M)", r"A galvanometer of resistance $100\ \Omega$ has 50 divisions and a figure of merit of $20\ \mu\text{A}$ per division. To read up to $5\ \text{V}$, the series resistance needed is",
   r"$4900\ \Omega$", [r"$5000\ \Omega$", r"$5100\ \Omega$", r"$250\ \Omega$"],
   [r"$I_g=50\times20\ \mu\text{A}=1\ \text{mA}$", r"$R=\dfrac{5}{10^{-3}}-100=4900\ \Omega$"]),
 ],
}
for t in T:
    t["qs"] += MORE.get(t["id"], [])

write(T, "hsc-12-physics-ch9-current-electricity", "Current Electricity")
