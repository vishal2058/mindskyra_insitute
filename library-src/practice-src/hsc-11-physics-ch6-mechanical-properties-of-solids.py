#!/usr/bin/env python3
"""HSC Class 11 Physics Ch 6 – Mechanical Properties of Solids (elasticity) (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _common import topic, write
T = []

topic(T, "stress-strain", "Stress, Strain & Hooke’s Law",
r"""<p><b>Stress</b> $=\dfrac{F}{A}$ (N/m²) — restoring force per unit area. <b>Strain</b> $=\dfrac{\Delta L}{L}$ (no unit).</p>
<p><b>Hooke’s law:</b> within the elastic limit, stress $\propto$ strain. The constant $\dfrac{\text{stress}}{\text{strain}}$ is the <b>modulus of elasticity</b>.</p>
<ul><li>Longitudinal → Young’s modulus $Y$; volume → bulk modulus $K$; shape → modulus of rigidity $\eta$.</li>
<li>A body that regains its shape more completely is <b>more elastic</b> — steel is more elastic than rubber. A perfectly rigid body has infinite $Y$.</li>
<li>Breaking force $\propto$ area: $F_{\text{break}}=\sigma_{\text{break}}\times A$.</li></ul>""",
[["Stress", r"\sigma=\dfrac FA"], ["Strain", r"\varepsilon=\dfrac{\Delta L}{L}"], ["Hooke’s law", r"\dfrac{\text{stress}}{\text{strain}}=\text{constant}"]],
[
 ("MHT-CET 2007", r"Within the elastic limit, the ratio of stress to strain is called",
  r"modulus of elasticity", [r"Poisson’s ratio", r"breaking stress", r"elastic fatigue"],
  [r"Hooke’s law: stress $\propto$ strain; the constant of proportionality is the modulus"]),
 ("MHT-CET 2020 · 16 Oct (E)", r"Two wires of the same material have radii $r$ and $2r$ and carry the same load. The ratio of their stresses is",
  r"$4:1$", [r"$1:4$", r"$2:1$", r"$1:2$"],
  [r"Stress $=\dfrac{F}{\pi r^2}\propto\dfrac1{r^2}$: $\dfrac{(2r)^2}{r^2}=4$"]),
 ("MHT-CET 2020 · 13 Oct (E)", r"A wire breaks under a load $F$. Another wire of the same material with double the radius breaks under",
  r"$4F$", [r"$2F$", r"$F$", r"$\dfrac F2$"],
  [r"Breaking stress is a property of the material: $F\propto A\propto r^2$"]),
 ("Practice (CET pattern)", r"Which is more elastic?",
  r"steel", [r"rubber", r"clay", r"wax"],
  [r"Steel needs a much larger stress for the same strain — a larger modulus means more elastic"]),
 ("Practice (CET pattern)", r"The Young’s modulus of a perfectly rigid body is",
  r"infinite", [r"zero", r"$1$", r"equal to its bulk modulus"],
  [r"No strain for any stress: $Y=\dfrac{\text{stress}}{0}\to\infty$"]),
], tip=r"Stress depends on area; breaking stress depends only on the material.")

topic(T, "youngs-modulus", "Young’s Modulus & Extension of Wires",
r"""<p>$Y=\dfrac{FL}{A\,\Delta L}$, so the extension is $\Delta L=\dfrac{FL}{AY}=\dfrac{FL}{\pi r^2Y}$.</p>
<ul><li>Same material and load: $\Delta L\propto\dfrac{L}{r^2}$.</li>
<li>Same volume: $A=\dfrac VL$, so $\Delta L\propto L^2$.</li>
<li>Elongation of a rod under its own weight: $\Delta L=\dfrac{\rho gL^2}{2Y}$.</li>
<li>Searle’s method measures $Y$ of a wire in the lab.</li></ul>""",
[["Young’s modulus", r"Y=\dfrac{FL}{A\,\Delta L}"], ["Extension", r"\Delta L=\dfrac{FL}{\pi r^2Y}"], ["Own weight", r"\Delta L=\dfrac{\rho gL^2}{2Y}"]],
[
 ("MHT-CET 2020 · 12 Oct (M)", r"For wires of the same material under the same load, the extension is proportional to",
  r"$\dfrac{L}{r^2}$", [r"$\dfrac{r^2}{L}$", r"$Lr^2$", r"$\dfrac{L^2}{r}$"],
  [r"$\Delta L=\dfrac{FL}{\pi r^2Y}$"]),
 ("MHT-CET 2020 · 20 Oct (M)", r"Two wires of the same material have lengths in the ratio $1:2$ and radii in the ratio $2:1$. Under the same force, the ratio of their extensions is",
  r"$1:8$", [r"$8:1$", r"$1:4$", r"$2:1$"],
  [r"$\dfrac{\Delta L_1}{\Delta L_2}=\dfrac{L_1}{L_2}\cdot\dfrac{r_2^2}{r_1^2}=\dfrac12\times\dfrac14=\dfrac18$"]),
 ("MHT-CET 2019 · 3 May (M)", r"A wire stretches by $\Delta L$ under a load. Another wire of the same material with double the length and double the radius, under the same load, stretches by",
  r"$\dfrac{\Delta L}{2}$", [r"$2\Delta L$", r"$\Delta L$", r"$\dfrac{\Delta L}{4}$"],
  [r"$\Delta L\propto\dfrac{L}{r^2}=\dfrac{2}{4}=\dfrac12$"]),
 ("MHT-CET 2020 · 16 Oct (M)", r"Two rods of the same material and equal volume have lengths in the ratio $1:2$. Under equal forces, their extensions are in the ratio",
  r"$1:4$", [r"$1:2$", r"$2:1$", r"$4:1$"],
  [r"Same volume: $A=\dfrac VL$, so $\Delta L=\dfrac{FL^2}{VY}\propto L^2$"]),
 ("MHT-CET 2018", r"A metal bar of length $1\ \text{m}$ and area $10^{-4}\ \text{m}^2$ ($Y=10^{11}\ \text{N/m}^2$) is compressed by a force of $10^4\ \text{N}$. Its length decreases by",
  r"$1\ \text{mm}$", [r"$0.1\ \text{mm}$", r"$10\ \text{mm}$", r"$0.01\ \text{mm}$"],
  [r"$\Delta L=\dfrac{FL}{AY}=\dfrac{10^4\times1}{10^{-4}\times10^{11}}=10^{-3}\ \text{m}$"]),
 ("MHT-CET 2009", r"An aluminium wire ($Y=7\times10^{10}\ \text{N/m}^2$) of diameter $1\ \text{mm}$ stretches by some amount under a load. A copper wire ($Y=11\times10^{10}\ \text{N/m}^2$) of the same length gives the same elongation under the same load if its diameter is about",
  r"$0.8\ \text{mm}$", [r"$1.25\ \text{mm}$", r"$0.64\ \text{mm}$", r"$1.6\ \text{mm}$"],
  [r"Same $\Delta L$: $d^2Y=$ constant", r"$d_{\text{Cu}}=1\times\sqrt{\dfrac{7}{11}}\approx0.8\ \text{mm}$"]),
 ("MHT-CET 2009", r"A string has length $L_1$ under tension $T_1$ and length $L_2$ under tension $T_2$. Its natural length is",
  r"$\dfrac{L_1T_2-L_2T_1}{T_2-T_1}$", [r"$\dfrac{L_1T_1-L_2T_2}{T_1-T_2}$", r"$\dfrac{L_1+L_2}{2}$", r"$\dfrac{L_1T_2+L_2T_1}{T_1+T_2}$"],
  [r"Extension $\propto$ tension: $L_1=L+kT_1$, $L_2=L+kT_2$", r"Eliminate $k$: $L=\dfrac{L_1T_2-L_2T_1}{T_2-T_1}$"]),
 ("MHT-CET 2011", r"Load–extension graphs are drawn for four wires of the same material and length but different thickness. The thinnest wire has the line with",
  r"the greatest extension for a given load", [r"the smallest extension for a given load", r"zero slope", r"the same slope as the others"],
  [r"$\Delta L\propto\dfrac{1}{r^2}$, so the thinnest wire stretches most"]),
 ("MHT-CET 2020 · 19 Oct (M)", r"A uniform rod of density $\rho$ and length $L$ hangs from one end. Its elongation due to its own weight is",
  r"$\dfrac{\rho gL^2}{2Y}$", [r"$\dfrac{\rho gL^2}{Y}$", r"$\dfrac{\rho gL}{2Y}$", r"$\dfrac{2\rho gL^2}{Y}$"],
  [r"The weight acts effectively at the middle: tension grows from 0 at the bottom to $\rho gAL$ at the top", r"Average gives $\Delta L=\dfrac{(\rho gAL)L}{2AY}$"]),
 ("MHT-CET 2020 · 12 Oct (E)", r"In Searle’s experiment, a load of $2\ \text{kg}$ stretches a wire of area $10^{-6}\ \text{m}^2$ ($Y=2\times10^{11}\ \text{N/m}^2$) by $0.2\ \text{mm}$. The original length of the wire is ($g=10\ \text{m/s}^2$)",
  r"$2\ \text{m}$", [r"$1\ \text{m}$", r"$4\ \text{m}$", r"$0.5\ \text{m}$"],
  [r"$L=\dfrac{YA\,\Delta L}{F}=\dfrac{2\times10^{11}\times10^{-6}\times2\times10^{-4}}{20}=2\ \text{m}$"]),
 ("MHT-CET 2020 · 15 Oct (E)", r"A lift of mass $1000\ \text{kg}$ can accelerate upward at $2\ \text{m/s}^2$. If its rope may safely carry a stress of $1.5\times10^8\ \text{N/m}^2$, the minimum rope diameter is about ($g=10\ \text{m/s}^2$)",
  r"$1\ \text{cm}$", [r"$0.5\ \text{cm}$", r"$2\ \text{cm}$", r"$0.1\ \text{cm}$"],
  [r"Tension $=m(g+a)=1000\times12=1.2\times10^4\ \text{N}$", r"$A=\dfrac{1.2\times10^4}{1.5\times10^8}=8\times10^{-5}\ \text{m}^2$", r"$d=\sqrt{\dfrac{4A}{\pi}}\approx1.0\times10^{-2}\ \text{m}$"]),
], tip=r"For the same material and load, extension $\propto L/r^2$; for the same volume, extension $\propto L^2$.")

topic(T, "bulk-shear", "Bulk Modulus, Rigidity & Poisson’s Ratio",
r"""<ul><li>Bulk modulus $K=\dfrac{-P}{\Delta V/V}$; compressibility $=\dfrac1K$. Under pressure, density rises: $\dfrac{\Delta\rho}{\rho}=\dfrac PK$.</li>
<li>Modulus of rigidity $\eta=\dfrac{F/A}{\theta}$ (shear strain $\theta$).</li>
<li>Poisson’s ratio $\sigma=\dfrac{\text{lateral strain}}{\text{longitudinal strain}}$; theoretically $-1<\sigma<0.5$.</li>
<li>Relations: $Y=2\eta(1+\sigma)=3K(1-2\sigma)$.</li></ul>""",
[["Bulk modulus", r"K=\dfrac{P}{\Delta V/V}"], ["Density change", r"\dfrac{\Delta\rho}{\rho}=\dfrac PK"], ["Rigidity", r"\eta=\dfrac{F/A}{\theta}"], ["Relations", r"Y=2\eta(1+\sigma)=3K(1-2\sigma)"]],
[
 ("MHT-CET 2020 · 19 Oct (E)", r"$100\ \text{mL}$ of water ($K=2\times10^9\ \text{N/m}^2$) is subjected to a pressure of $10^7\ \text{N/m}^2$. Its volume decreases by",
  r"$0.5\ \text{mL}$", [r"$5\ \text{mL}$", r"$0.05\ \text{mL}$", r"$2\ \text{mL}$"],
  [r"$\Delta V=\dfrac{VP}{K}=\dfrac{100\times10^7}{2\times10^9}=0.5\ \text{mL}$"]),
 ("MHT-CET 2010", r"The pressure needed to reduce the volume of a liquid ($K=2\times10^9\ \text{N/m}^2$) by $1\%$ is",
  r"$2\times10^7\ \text{N/m}^2$", [r"$2\times10^9\ \text{N/m}^2$", r"$2\times10^5\ \text{N/m}^2$", r"$2\times10^{11}\ \text{N/m}^2$"],
  [r"$P=K\dfrac{\Delta V}{V}=2\times10^9\times0.01$"]),
 ("MHT-CET 2020 · 15 Oct (M)", r"A rubber ball ($K=9.8\times10^8\ \text{N/m}^2$) is taken down into the sea until its volume decreases by $0.1\%$. The depth is ($\rho=1000\ \text{kg/m}^3$, $g=9.8\ \text{m/s}^2$)",
  r"$100\ \text{m}$", [r"$10\ \text{m}$", r"$1000\ \text{m}$", r"$1\ \text{m}$"],
  [r"$P=K\times0.001=9.8\times10^5\ \text{Pa}$", r"$h=\dfrac{P}{\rho g}=\dfrac{9.8\times10^5}{9800}=100\ \text{m}$"]),
 ("MHT-CET 2020 · 16 Oct (M)", r"A metal ($K=10^{11}\ \text{N/m}^2$) is put under an extra pressure of $10^8\ \text{N/m}^2$. Its density increases by",
  r"$0.1\%$", [r"$1\%$", r"$0.01\%$", r"$10\%$"],
  [r"$\dfrac{\Delta\rho}{\rho}=\dfrac PK=10^{-3}=0.1\%$"]),
 ("MHT-CET 2019 · 3 May (M)", r"Which value of Poisson’s ratio is <b>not</b> possible?",
  r"$0.8$", [r"$0.3$", r"$0.45$", r"$0.1$"],
  [r"Theory limits it to $-1<\sigma<0.5$"]),
 ("MHT-CET 2009", r"For a material, Young’s modulus is $2.4$ times its modulus of rigidity. Its Poisson’s ratio is",
  r"$0.2$", [r"$0.4$", r"$0.1$", r"$1.2$"],
  [r"$Y=2\eta(1+\sigma)\Rightarrow2.4=2(1+\sigma)\Rightarrow\sigma=0.2$"]),
 ("MHT-CET 2010", r"Which relation between the elastic constants is correct?",
  r"$Y=3K(1-2\sigma)$", [r"$Y=3K(1+2\sigma)$", r"$Y=2\eta(1-\sigma)$", r"$K=3Y(1-2\sigma)$"],
  [r"Standard relations: $Y=3K(1-2\sigma)=2\eta(1+\sigma)$"]),
 ("Practice (CET pattern)", r"A cube of side $10\ \text{cm}$ has its top face pushed sideways by $0.01\ \text{cm}$ relative to the bottom by a tangential force. The shear strain is",
  r"$10^{-3}$", [r"$10^{-2}$", r"$10^{-4}$", r"$0.1$"],
  [r"$\theta=\dfrac{\text{displacement}}{\text{height}}=\dfrac{0.01}{10}=10^{-3}$"]),
], tip=r"Remember the range of Poisson’s ratio: between $-1$ and $0.5$.")

topic(T, "energy-thermal", "Elastic Energy & Thermal Stress",
r"""<ul><li>Work done in stretching $=$ energy stored $=\tfrac12F\,\Delta L$.</li>
<li>Energy per unit volume $u=\tfrac12\,\text{stress}\times\text{strain}=\dfrac{\text{stress}^2}{2Y}$.</li>
<li>For a given load, $W=\dfrac{F^2L}{2AY}\propto\dfrac{L}{r^2}$.</li>
<li><b>Thermal stress:</b> a rod held between rigid supports and heated (or a wire cooled) develops stress $Y\alpha\Delta T$ and force $YA\alpha\Delta T$.</li></ul>""",
[["Work done", r"W=\tfrac12F\,\Delta L"], ["Energy density", r"u=\tfrac12\,\sigma\varepsilon=\dfrac{\sigma^2}{2Y}"], ["Thermal stress", r"\sigma=Y\alpha\,\Delta T,\quad F=YA\alpha\,\Delta T"]],
[
 ("MHT-CET 2020 · 12 Oct (E)", r"The elastic potential energy stored per unit volume of a stretched wire is",
  r"$\tfrac12\times\text{stress}\times\text{strain}$", [r"$\text{stress}\times\text{strain}$", r"$\dfrac{\text{stress}}{\text{strain}}$", r"$2\times\text{stress}\times\text{strain}$"],
  [r"Energy $=\tfrac12F\Delta L$; divide by $AL$"]),
 ("MHT-CET 2020 · 20 Oct (E)", r"A wire ($Y=2\times10^{11}\ \text{N/m}^2$) is under a stress of $2\times10^8\ \text{N/m}^2$. The energy density stored is",
  r"$10^5\ \text{J/m}^3$", [r"$2\times10^5\ \text{J/m}^3$", r"$10^{3}\ \text{J/m}^3$", r"$4\times10^{5}\ \text{J/m}^3$"],
  [r"$u=\dfrac{\sigma^2}{2Y}=\dfrac{4\times10^{16}}{4\times10^{11}}=10^5\ \text{J/m}^3$"]),
 ("MHT-CET 2020 · 19 Oct (E)", r"A wire of length $1\ \text{m}$, area $10^{-6}\ \text{m}^2$ and $Y=2\times10^{11}\ \text{N/m}^2$ is stretched by $1\ \text{mm}$. The work done is",
  r"$0.1\ \text{J}$", [r"$0.2\ \text{J}$", r"$1\ \text{J}$", r"$0.01\ \text{J}$"],
  [r"$F=\dfrac{YA\Delta L}{L}=200\ \text{N}$", r"$W=\tfrac12\times200\times10^{-3}=0.1\ \text{J}$"]),
 ("MHT-CET 2019 · 2 May (M)", r"Under the same load, a wire of the same material but half the length and double the radius stores energy (compared with the original)",
  r"$\dfrac18$ times", [r"$\dfrac14$ times", r"$8$ times", r"$\dfrac12$ times"],
  [r"$W=\dfrac{F^2L}{2AY}\propto\dfrac{L}{r^2}=\dfrac{1/2}{4}=\dfrac18$"]),
 ("MHT-CET 2020 · 15 Oct (M)", r"A steel wire ($Y=2\times10^{11}\ \text{N/m}^2$, $A=10^{-6}\ \text{m}^2$, $\alpha=1.2\times10^{-5}\ /^\circ\text{C}$) is held taut between rigid supports and cooled by $20^\circ\text{C}$. The increase in tension is",
  r"$48\ \text{N}$", [r"$24\ \text{N}$", r"$96\ \text{N}$", r"$4.8\ \text{N}$"],
  [r"$F=YA\alpha\Delta T=2\times10^{11}\times10^{-6}\times1.2\times10^{-5}\times20=48\ \text{N}$"]),
 ("MHT-CET 2020 · 13 Oct (E)", r"A rod ($Y=10^{11}\ \text{N/m}^2$, $\alpha=10^{-5}\ /^\circ\text{C}$) is heated through $100^\circ\text{C}$. The stress needed to stop it from expanding is",
  r"$10^8\ \text{N/m}^2$", [r"$10^6\ \text{N/m}^2$", r"$10^{10}\ \text{N/m}^2$", r"$10^7\ \text{N/m}^2$"],
  [r"$\sigma=Y\alpha\Delta T=10^{11}\times10^{-5}\times100=10^8\ \text{N/m}^2$"]),
], tip=r"Thermal stress $=Y\alpha\Delta T$ — it does not depend on the length of the rod.")

write(T, "hsc-11-physics-ch6-mechanical-properties-of-solids", "Mechanical Properties of Solids")
