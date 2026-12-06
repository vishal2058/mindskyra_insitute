#!/usr/bin/env python3
"""HSC Class 11 Physics Ch 11 – Electric Current Through Conductors (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _common import topic, write
T = []

topic(T, "current-drift", "Electric Current, Drift Velocity & Current Density",
r"""<p>Current $I=\dfrac{q}{t}=\dfrac{ne}{t}$ (ampere). In a conductor, free electrons drift slowly against the field:</p>
<ul><li>$I=nAev_d$, where $n$ is the free-electron density and $v_d$ the drift velocity (about $10^{-4}\ \text{m/s}$).</li>
<li>Current density $J=\dfrac IA=nev_d$ (A/m²). Mobility $\mu=\dfrac{v_d}{E}$.</li>
<li>For a wire of varying thickness, $I$ is the same everywhere, so $v_d\propto\dfrac1A$.</li></ul>""",
[["Current", r"I=\dfrac qt=\dfrac{Ne}{t}"], ["Drift velocity", r"I=nAe\,v_d"], ["Current density", r"J=\dfrac IA=nev_d"], ["Mobility", r"\mu=\dfrac{v_d}{E}"]],
[
 ("Practice (CET pattern)", r"$2\times10^{20}$ electrons pass a cross-section of a wire in $16\ \text{s}$. The current is",
  r"$2\ \text{A}$", [r"$0.2\ \text{A}$", r"$20\ \text{A}$", r"$3.2\ \text{A}$"],
  [r"$I=\dfrac{Ne}{t}=\dfrac{2\times10^{20}\times1.6\times10^{-19}}{16}=2\ \text{A}$"]),
 ("Practice (CET pattern)", r"A wire of area $10^{-6}\ \text{m}^2$ with $10^{29}$ free electrons per $\text{m}^3$ carries $1.6\ \text{A}$. The drift velocity is",
  r"$10^{-4}\ \text{m/s}$", [r"$10^{-2}\ \text{m/s}$", r"$1\ \text{m/s}$", r"$10^{-6}\ \text{m/s}$"],
  [r"$v_d=\dfrac{I}{nAe}=\dfrac{1.6}{10^{29}\times10^{-6}\times1.6\times10^{-19}}=10^{-4}\ \text{m/s}$"]),
 ("Practice (CET pattern)", r"A wire has a thick end and a thin end. Compared with the thick end, at the thin end",
  r"the current is the same but the drift velocity is greater", [r"the current is greater", r"the drift velocity is smaller", r"both current and drift velocity are smaller"],
  [r"Charge is conserved, so $I$ is the same", r"$v_d=\dfrac{I}{nAe}$ rises where $A$ is smaller"]),
 ("Practice (CET pattern)", r"A current of $5\ \text{A}$ flows through a wire of area $2.5\times10^{-6}\ \text{m}^2$. The current density is",
  r"$2\times10^6\ \text{A/m}^2$", [r"$1.25\times10^{-5}\ \text{A/m}^2$", r"$5\times10^{6}\ \text{A/m}^2$", r"$2\times10^{5}\ \text{A/m}^2$"],
  [r"$J=\dfrac IA=\dfrac{5}{2.5\times10^{-6}}=2\times10^6\ \text{A/m}^2$"]),
], tip=r"Drift speed is tiny (~$10^{-4}$ m/s), yet bulbs light instantly because the field travels at nearly the speed of light.")

topic(T, "ohm-resistivity", "Ohm’s Law, Resistance & Resistivity",
r"""<p><b>Ohm’s law:</b> at constant temperature $V=IR$. Devices like diodes and thermistors do <b>not</b> obey it (non-ohmic).</p>
<ul><li>$R=\dfrac{\rho L}{A}$. Resistivity $\rho$ depends only on the material and temperature, not on size.</li>
<li>A wire stretched to $n$ times its length (same volume): $R'=n^2R$.</li>
<li>Temperature: $R_T=R_0(1+\alpha\,\Delta T)$. Metals: $\alpha>0$. Semiconductors and NTC thermistors: resistance falls with temperature.</li>
<li><b>Superconductors</b> have zero resistance below a critical temperature.</li></ul>""",
[["Ohm’s law", r"V=IR"], ["Resistance", r"R=\dfrac{\rho L}{A}"], ["Stretched wire", r"R'=n^2R"], ["Temperature", r"R_T=R_0(1+\alpha\,\Delta T)"]],
[
 ("MHT-CET 2026 · 20 May (M)", r"Which statement about a thermistor is <b>wrong</b>?",
  r"Its resistance does not depend on temperature", [r"It is a heat-sensitive resistor", r"The resistance of an NTC thermistor falls as temperature rises", r"It can be used to measure temperature"],
  [r"A thermistor is built precisely so that its resistance changes strongly with temperature"]),
 ("MHT-CET 2026 · 13 Apr (M)", r"For a semiconductor, as temperature increases the resistivity",
  r"decreases", [r"increases linearly", r"stays constant", r"first increases, then decreases"],
  [r"More charge carriers are freed at higher temperature"]),
 ("Practice (CET pattern)", r"A wire of resistance $R$ is stretched uniformly to twice its length. Its new resistance is",
  r"$4R$", [r"$2R$", r"$\dfrac R2$", r"$R$"],
  [r"Volume constant: $A$ halves while $L$ doubles", r"$R\propto\dfrac LA$ rises $2\times2=4$ times"]),
 ("Practice (CET pattern)", r"The resistivity of a wire depends on",
  r"its material and temperature", [r"its length", r"its area of cross-section", r"its length and area"],
  [r"$\rho$ is a property of the material; $R$ depends on the dimensions"]),
 ("Practice (CET pattern)", r"A coil has resistance $10\ \Omega$ at $0^\circ\text{C}$ and temperature coefficient $0.004\ /^\circ\text{C}$. Its resistance at $100^\circ\text{C}$ is",
  r"$14\ \Omega$", [r"$10.4\ \Omega$", r"$4\ \Omega$", r"$40\ \Omega$"],
  [r"$R=10(1+0.004\times100)=14\ \Omega$"]),
 ("Practice (CET pattern)", r"Which device does <b>not</b> obey Ohm’s law?",
  r"p-n junction diode", [r"copper wire at constant temperature", r"nichrome heating coil at constant temperature", r"carbon resistor at constant temperature"],
  [r"A diode’s $V$–$I$ graph is not a straight line, and it conducts in one direction only"]),
 ("Practice (CET pattern)", r"Below its critical temperature a superconductor has",
  r"zero resistance", [r"infinite resistance", r"negative resistance", r"the same resistance as copper"],
  [r"Superconductivity: resistance drops suddenly to zero below $T_c$"]),
], tip=r"Stretching to $n$ times the length multiplies resistance by $n^2$.")

topic(T, "colour-code", "Colour Code of Carbon Resistors",
r"""<p>Bands 1 and 2 are digits, band 3 is the multiplier ($\times10^n$), band 4 is the tolerance.</p>
<p><b>Black 0, Brown 1, Red 2, Orange 3, Yellow 4, Green 5, Blue 6, Violet 7, Grey 8, White 9.</b> Tolerance: Gold $5\%$, Silver $10\%$, none $20\%$.</p>
<p>Memory aid: <i>B B ROY of Great Britain had a Very Good Wife.</i> In series, absolute tolerances add.</p>""",
[["Value", r"R=(\text{digit}_1\,\text{digit}_2)\times10^{\,\text{band}_3}"], ["Series tolerance", r"\Delta R=\Delta R_1+\Delta R_2"]],
[
 ("Practice (CET pattern)", r"A carbon resistor has bands brown, black, red, gold. Its value is",
  r"$1\ \text{k}\Omega\pm5\%$", [r"$10\ \Omega\pm5\%$", r"$100\ \Omega\pm10\%$", r"$12\ \text{k}\Omega\pm5\%$"],
  [r"Brown $1$, black $0$, red $\times10^2$: $10\times100=1000\ \Omega$; gold $=\pm5\%$"]),
 ("Practice (CET pattern)", r"A carbon resistor has bands yellow, violet, orange, silver. Its value is",
  r"$47\ \text{k}\Omega\pm10\%$", [r"$4.7\ \text{k}\Omega\pm10\%$", r"$470\ \Omega\pm5\%$", r"$47\ \text{k}\Omega\pm5\%$"],
  [r"Yellow $4$, violet $7$, orange $\times10^3$: $47\ \text{k}\Omega$; silver $=\pm10\%$"]),
 ("MHT-CET 2026 · 15 May (M)", r"A $6\ \Omega$ resistor with $10\%$ tolerance is joined in series with a $12\ \Omega$ resistor with $5\%$ tolerance. The tolerance of the combination is about",
  r"$6.7\%$", [r"$15\%$", r"$7.5\%$", r"$5\%$"],
  [r"$\Delta R=0.6+0.6=1.2\ \Omega$ on a total of $18\ \Omega$", r"$\dfrac{1.2}{18}\times100\approx6.7\%$"]),
], tip=r"Third band = number of zeros. Gold 5%, silver 10%.")

topic(T, "combinations-power", "Combination of Resistors, Cells & Electric Power",
r"""<ul><li>Series: $R=R_1+R_2+\dots$ (same current). Parallel: $\dfrac1R=\dfrac1{R_1}+\dfrac1{R_2}+\dots$ (same voltage).</li>
<li>A cell of emf $E$ and internal resistance $r$ with external $R$: $I=\dfrac{E}{R+r}$; terminal voltage $V=E-Ir$.</li>
<li>Power $P=VI=I^2R=\dfrac{V^2}{R}$. $1\ \text{kWh}=3.6\times10^6\ \text{J}$.</li>
<li>Bulbs in series: the one with <b>lower</b> wattage rating (higher $R$) glows brighter.</li></ul>""",
[["Series / parallel", r"R_s=\sum R_i,\quad \dfrac{1}{R_p}=\sum\dfrac{1}{R_i}"], ["Cell", r"I=\dfrac{E}{R+r},\quad V=E-Ir"], ["Power", r"P=VI=I^2R=\dfrac{V^2}{R}"]],
[
 ("Practice (CET pattern)", r"Three $6\ \Omega$ resistors can give a maximum and a minimum resistance of",
  r"$18\ \Omega$ and $2\ \Omega$", [r"$18\ \Omega$ and $6\ \Omega$", r"$12\ \Omega$ and $2\ \Omega$", r"$9\ \Omega$ and $3\ \Omega$"],
  [r"All in series: $18\ \Omega$", r"All in parallel: $\dfrac63=2\ \Omega$"]),
 ("MHT-CET 2024 · 2 May (E)", r"A coil carrying $3\ \text{A}$ consumes $108\ \text{W}$. Its resistance is",
  r"$12\ \Omega$", [r"$36\ \Omega$", r"$4\ \Omega$", r"$324\ \Omega$"],
  [r"$R=\dfrac{P}{I^2}=\dfrac{108}{9}=12\ \Omega$"]),
 ("MHT-CET 2024 · 11 May (E)", r"A $6\ \text{V}$ battery of negligible internal resistance is connected across a uniform wire $3\ \text{m}$ long. The potential difference between two points $50\ \text{cm}$ apart on the wire is",
  r"$1\ \text{V}$", [r"$2\ \text{V}$", r"$3\ \text{V}$", r"$0.5\ \text{V}$"],
  [r"Potential gradient $=\dfrac{6}{3}=2\ \text{V/m}$", r"$V=2\times0.5=1\ \text{V}$"]),
 ("MHT-CET 2026 · 15 May (E)", r"Three cells, each of emf $2\ \text{V}$ and internal resistance $0.5\ \Omega$, are in series with an external resistance of $4.5\ \Omega$. The current is",
  r"$1\ \text{A}$", [r"$0.5\ \text{A}$", r"$1.33\ \text{A}$", r"$2\ \text{A}$"],
  [r"$I=\dfrac{3\times2}{4.5+3\times0.5}=\dfrac66=1\ \text{A}$"]),
 ("MHT-CET 2025 · 19 Apr (E)", r"Two cells of equal emf, with internal resistances $r_1>r_2$, are in series with an external resistance $R$. The potential difference across the first cell is zero when $R$ equals",
  r"$r_1-r_2$", [r"$r_1+r_2$", r"$\dfrac{r_1r_2}{r_1+r_2}$", r"$\sqrt{r_1r_2}$"],
  [r"$I=\dfrac{2E}{R+r_1+r_2}$ and $E-Ir_1=0$", r"$R+r_1+r_2=2r_1\Rightarrow R=r_1-r_2$"]),
 ("Practice (CET pattern)", r"A $100\ \text{W}$ and a $60\ \text{W}$ bulb (both rated $220\ \text{V}$) are joined in series across $220\ \text{V}$. Then",
  r"the $60\ \text{W}$ bulb glows brighter", [r"the $100\ \text{W}$ bulb glows brighter", r"both glow equally", r"neither glows"],
  [r"$R=\dfrac{V^2}{P}$: the $60\ \text{W}$ bulb has the larger resistance", r"Same current in series ⇒ $P=I^2R$ is larger for it"]),
 ("Practice (CET pattern)", r"$1$ kilowatt-hour equals",
  r"$3.6\times10^6\ \text{J}$", [r"$3.6\times10^3\ \text{J}$", r"$1000\ \text{J}$", r"$3.6\times10^5\ \text{J}$"],
  [r"$1000\ \text{W}\times3600\ \text{s}=3.6\times10^6\ \text{J}$"]),
], tip=r"Series bulbs: lower wattage = higher resistance = brighter.")

write(T, "hsc-11-physics-ch11-electric-current-through-conductors", "Electric Current Through Conductors")
