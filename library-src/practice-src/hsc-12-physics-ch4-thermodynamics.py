#!/usr/bin/env python3
"""HSC Class 12 Physics Ch 4 – Thermodynamics (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _common import topic, write
T = []

topic(T, "first-law", "First Law, Internal Energy & Work",
r"""<p><b>First law</b> (conservation of energy): $Q=\Delta U+W$. Sign convention: heat <b>supplied</b> to the system and work done <b>by</b> the system are positive.</p>
<ul><li>Internal energy is a <b>state function</b> — $\Delta U$ depends only on the end states. Heat and work depend on the <b>path</b>.</li>
<li><b>Free expansion</b> into vacuum: $Q=0$, $W=0$, so $\Delta U=0$ and an ideal gas’s temperature does not change.</li>
<li><b>Zeroth law</b> defines temperature: two bodies each in equilibrium with a third are in equilibrium with each other.</li></ul>""",
[["First law", r"Q=\Delta U+W"], ["Work by a gas", r"W=\int P\,dV"], ["Ideal gas ΔU", r"\Delta U=nC_v\Delta T"], ["Cycle", r"\Delta U=0\Rightarrow Q=W"]],
[
 ("Practice (CET pattern)", r"A system absorbs $500\ \text{J}$ of heat and does $200\ \text{J}$ of work. The change in its internal energy is",
  r"$300\ \text{J}$", [r"$700\ \text{J}$", r"$-300\ \text{J}$", r"$200\ \text{J}$"],
  [r"$\Delta U=Q-W=500-200=300\ \text{J}$"]),
 ("MHT-CET 2026 · 20 May (M)", r"Which statement about the free expansion of an ideal gas is <b>wrong</b>?",
  r"Its temperature falls", [r"No work is done", r"No heat is exchanged", r"Its internal energy does not change"],
  [r"$Q=0$ and $W=0$, so $\Delta U=0$", r"For an ideal gas $U$ depends only on $T$, so $T$ stays the same"]),
 ("MHT-CET 2026 · 14 May (M)", r"$1\ \text{g}$ of water at $100^\circ\text{C}$ becomes $1671\ \text{cm}^3$ of steam at $1\ \text{atm}$ ($L=2256\ \text{J/g}$, $1\ \text{atm}=1.013\times10^5\ \text{Pa}$; volume of water negligible). The increase in internal energy is about",
  r"$2087\ \text{J}$", [r"$2256\ \text{J}$", r"$2425\ \text{J}$", r"$169\ \text{J}$"],
  [r"$W=P\Delta V=1.013\times10^5\times1.671\times10^{-3}\approx169\ \text{J}$", r"$\Delta U=2256-169=2087\ \text{J}$"]),
 ("MHT-CET 2026 · 12 May (M)", r"The work done by a gas in going from one state to another depends on",
  r"the path (process) followed", [r"only the initial and final states", r"only the initial temperature", r"nothing — it is always zero"],
  [r"Work is the area under the P–V curve, which differs for different paths"]),
 ("Practice (CET pattern)", r"In a cyclic process, the change in internal energy of the system is",
  r"zero", [r"equal to the heat supplied", r"equal to the work done", r"always negative"],
  [r"The system returns to its initial state, and $U$ is a state function"]),
 ("Practice (CET pattern)", r"The concept of temperature follows from the",
  r"zeroth law of thermodynamics", [r"first law", r"second law", r"third law"],
  [r"Thermal equilibrium with a common third body defines equal temperature"]),
 ("MHT-CET 2026 · 15 May (M)", r"In a process, an ideal gas does $150\ \text{J}$ of work while its internal energy increases by $100\ \text{J}$. The heat supplied is",
  r"$250\ \text{J}$", [r"$50\ \text{J}$", r"$-50\ \text{J}$", r"$150\ \text{J}$"],
  [r"$Q=\Delta U+W=100+150=250\ \text{J}$"]),
], tip=r"Write $Q=\Delta U+W$ first, then fill in what the process makes zero.")

topic(T, "processes", "Isothermal, Isobaric & Isochoric Processes",
r"""<ul><li><b>Isothermal</b> ($T$ const): $\Delta U=0$, $Q=W=nRT\ln\dfrac{V_2}{V_1}$; $PV$ = constant.</li>
<li><b>Isobaric</b> ($P$ const): $W=P\Delta V=nR\Delta T$; $V\propto T$.</li>
<li><b>Isochoric</b> ($V$ const): $W=0$, $Q=\Delta U$; a vertical line on a P–V diagram.</li></ul>""",
[["Isothermal work", r"W=nRT\ln\dfrac{V_2}{V_1}=2.303\,nRT\log\dfrac{V_2}{V_1}"], ["Isobaric work", r"W=P(V_2-V_1)=nR\Delta T"], ["Isochoric", r"W=0,\quad Q=nC_v\Delta T"]],
[
 ("MHT-CET 2026 · 19 Apr (M)", r"In which process is no work done by the gas?",
  r"isochoric", [r"isothermal", r"isobaric", r"adiabatic"],
  [r"Volume does not change, so $W=\int P\,dV=0$"]),
 ("MHT-CET 2026 · 18 Apr (M)", r"An ideal gas at $27^\circ\text{C}$ is heated at constant pressure to $327^\circ\text{C}$. Its volume becomes",
  r"double", [r"12 times", r"half", r"unchanged"],
  [r"$V\propto T$: $\dfrac{600}{300}=2$"]),
 ("MHT-CET 2026 · 14 May (E)", r"The volume of a gas is reduced isothermally by $4\%$. Its pressure increases by about",
  r"$4.2\%$", [r"$4\%$", r"$8\%$", r"$2\%$"],
  [r"$P\propto\dfrac1V$: $\dfrac{1}{0.96}=1.0417$", r"Increase $\approx4.2\%$"]),
 ("Practice (CET pattern)", r"$2$ moles of an ideal gas expand isothermally at $300\ \text{K}$ to double their volume. The work done is about ($R=8.31$, $\ln2=0.693$)",
  r"$3455\ \text{J}$", [r"$4986\ \text{J}$", r"$1728\ \text{J}$", r"$6910\ \text{J}$"],
  [r"$W=nRT\ln2=2\times8.31\times300\times0.693$", r"$W\approx3455\ \text{J}$"]),
 ("MHT-CET 2026 · 18 Apr (M)", r"On a P–V diagram, an isochoric process is represented by",
  r"a line parallel to the P-axis", [r"a line parallel to the V-axis", r"a rectangular hyperbola", r"a line through the origin"],
  [r"Volume is constant, so only pressure changes"]),
 ("Practice (CET pattern)", r"When an ideal gas expands isothermally, the heat it absorbs",
  r"is entirely converted into work", [r"entirely raises its internal energy", r"is zero", r"is partly work and partly internal energy"],
  [r"Isothermal: $\Delta U=0$, so $Q=W$"]),
 ("Practice (CET pattern)", r"A monatomic gas is heated at constant pressure. The fraction of heat used to raise its internal energy is",
  r"$\dfrac35$", [r"$\dfrac25$", r"$\dfrac57$", r"$1$"],
  [r"$\dfrac{\Delta U}{Q}=\dfrac{C_v}{C_p}=\dfrac{3/2}{5/2}=\dfrac35$"]),
], tip=r"Isothermal → ΔU = 0. Isochoric → W = 0. Adiabatic → Q = 0.")

topic(T, "adiabatic", "Adiabatic Process",
r"""<p>No heat is exchanged ($Q=0$), so $W=-\Delta U$: a gas cools when it expands adiabatically and heats up when compressed suddenly.</p>
<ul><li>$PV^\gamma$, $TV^{\gamma-1}$ and $P^{1-\gamma}T^\gamma$ are constant, i.e. $P\propto T^{\gamma/(\gamma-1)}$.</li>
<li>The adiabatic curve is <b>steeper</b> than the isothermal one (slope ratio $\gamma$).</li></ul>""",
[["Adiabatic relations", r"PV^\gamma=\text{const},\quad TV^{\gamma-1}=\text{const}"], ["P–T form", r"P\propto T^{\frac{\gamma}{\gamma-1}}"],
 ["Work done", r"W=\dfrac{P_1V_1-P_2V_2}{\gamma-1}=\dfrac{nR(T_1-T_2)}{\gamma-1}"]],
[
 ("MHT-CET 2026 · 13 May (E)", r"In an adiabatic process, the pressure of a gas is proportional to the cube of its absolute temperature. Its $\gamma$ is",
  r"$\dfrac32$", [r"$\dfrac53$", r"$\dfrac43$", r"$\dfrac75$"],
  [r"$P\propto T^{\gamma/(\gamma-1)}$, so $\dfrac{\gamma}{\gamma-1}=3$", r"$\gamma=3\gamma-3\Rightarrow\gamma=\dfrac32$"]),
 ("MHT-CET 2026 · 12 May (E)", r"For a monatomic gas in an adiabatic process, $P\propto T^x$. The value of $x$ is",
  r"$\dfrac52$", [r"$\dfrac53$", r"$\dfrac35$", r"$\dfrac32$"],
  [r"$x=\dfrac{\gamma}{\gamma-1}=\dfrac{5/3}{2/3}=\dfrac52$"]),
 ("MHT-CET 2026 · 20 Apr (M)", r"For a diatomic gas in an adiabatic process, $TV^x$ is constant. The value of $x$ is",
  r"$0.4$", [r"$1.4$", r"$0.67$", r"$2.5$"],
  [r"$x=\gamma-1=1.4-1=0.4$"]),
 ("MHT-CET 2026 · 20 Apr (M)", r"A rigid diatomic gas is compressed adiabatically to $\dfrac1{32}$ of its volume. Its absolute temperature becomes",
  r"4 times", [r"32 times", r"2 times", r"128 times"],
  [r"$T\propto V^{-(\gamma-1)}=32^{0.4}$", r"$32^{0.4}=2^{2}=4$"]),
 ("MHT-CET 2026 · 15 Apr (M)", r"A monatomic gas is suddenly compressed to $\dfrac18$ of its volume. Its pressure becomes",
  r"32 times", [r"8 times", r"4 times", r"64 times"],
  [r"Sudden → adiabatic: $P\propto V^{-\gamma}$", r"$8^{5/3}=2^5=32$"]),
 ("MHT-CET 2026 · 19 Apr (E)", r"A monatomic gas expands adiabatically until the rms speed of its molecules is halved. Its volume becomes",
  r"8 times", [r"4 times", r"2 times", r"16 times"],
  [r"$v_{\text{rms}}$ halved → $T$ becomes $\dfrac14$", r"$TV^{2/3}$ const: $V$ ×$4^{3/2}=8$"]),
 ("MHT-CET 2026 · 15 May (E)", r"Which is true for an adiabatic process?",
  r"No heat enters or leaves the system", [r"Temperature stays constant", r"Pressure stays constant", r"Internal energy stays constant"],
  [r"Adiabatic means $Q=0$; then $W=-\Delta U$"]),
 ("MHT-CET 2026 · 14 May (E)", r"On a P–V diagram, compared with an isothermal curve through the same point, the adiabatic curve is",
  r"steeper", [r"less steep", r"identical", r"a horizontal line"],
  [r"Slope (adiabatic) $=\gamma\times$ slope (isothermal), and $\gamma>1$"]),
], tip=r"Sudden compression or expansion = adiabatic. Use $PV^\gamma$ for pressure, $TV^{\gamma-1}$ for temperature.")

topic(T, "cycles", "Cyclic Processes & P–V Diagrams",
r"""<p>In a cycle the net work equals the <b>area enclosed</b> by the loop on a P–V diagram. Clockwise loop → net work done <b>by</b> the gas (positive); anticlockwise → work done <b>on</b> it.</p>""",
[["Net work in a cycle", r"W=\text{area enclosed}"], ["Rectangular loop", r"W=\Delta P\times\Delta V"], ["Cycle", r"Q_{\text{net}}=W_{\text{net}}"]],
[
 ("Practice (CET pattern)", r"A gas goes round a rectangular clockwise cycle on a P–V diagram between $1\times10^5$ and $2\times10^5\ \text{Pa}$, and $1$ and $3$ litres. The net work done by the gas is",
  r"$200\ \text{J}$", [r"$400\ \text{J}$", r"$600\ \text{J}$", r"$100\ \text{J}$"],
  [r"$W=\Delta P\times\Delta V=10^5\times2\times10^{-3}=200\ \text{J}$"]),
 ("MHT-CET 2026 · 15 Apr (E)", r"In a cyclic process represented by an anticlockwise loop on a P–V diagram, net work is",
  r"done on the gas, equal to the area enclosed", [r"done by the gas, equal to the area enclosed", r"zero", r"equal to the change in internal energy"],
  [r"Anticlockwise loop → compression dominates → negative work by the gas"]),
 ("Practice (CET pattern)", r"In one cycle a gas absorbs $1200\ \text{J}$ and rejects $800\ \text{J}$ of heat. The net work done by it is",
  r"$400\ \text{J}$", [r"$2000\ \text{J}$", r"$1200\ \text{J}$", r"zero"],
  [r"$\Delta U=0$ for a cycle, so $W=Q_{\text{net}}=1200-800=400\ \text{J}$"]),
], tip=r"Cycle work = area of the loop. Direction tells you the sign.")

topic(T, "heat-engines", "Heat Engines, Carnot Engine & Refrigerator",
r"""<p>A heat engine takes $Q_1$ from a hot source, does work $W$ and rejects $Q_2$ to a cold sink: $\eta=\dfrac{W}{Q_1}=1-\dfrac{Q_2}{Q_1}$.</p>
<ul><li><b>Carnot engine</b> (reversible): $\eta=1-\dfrac{T_2}{T_1}$ — the maximum possible between those temperatures. No engine can be 100% efficient (second law).</li>
<li><b>Refrigerator:</b> coefficient of performance $K=\dfrac{Q_2}{W}=\dfrac{T_2}{T_1-T_2}$.</li></ul>""",
[["Efficiency", r"\eta=\dfrac{W}{Q_1}=1-\dfrac{Q_2}{Q_1}"], ["Carnot engine", r"\eta=1-\dfrac{T_2}{T_1}"], ["Refrigerator", r"K=\dfrac{Q_2}{W}=\dfrac{T_2}{T_1-T_2}"],
 ["Carnot ratio", r"\dfrac{Q_2}{Q_1}=\dfrac{T_2}{T_1}"]],
[
 ("MHT-CET 2026 · 20 Apr (E)", r"A Carnot engine works between $527^\circ\text{C}$ and $127^\circ\text{C}$. Its efficiency is",
  r"$50\%$", [r"$76\%$", r"$24\%$", r"$25\%$"],
  [r"$T_1=800\ \text{K}$, $T_2=400\ \text{K}$", r"$\eta=1-\dfrac{400}{800}=0.5$"]),
 ("MHT-CET 2026 · 17 Apr (M)", r"A Carnot engine with source at $500\ \text{K}$ has efficiency $40\%$. To raise its efficiency to $60\%$ with the same sink, the source temperature must be",
  r"$750\ \text{K}$", [r"$600\ \text{K}$", r"$1000\ \text{K}$", r"$833\ \text{K}$"],
  [r"Sink: $T_2=0.6\times500=300\ \text{K}$", r"$1-\dfrac{300}{T_1'}=0.6\Rightarrow T_1'=750\ \text{K}$"]),
 ("MHT-CET 2026 · 17 Apr (E)", r"Lowering the sink temperature of a Carnot engine by $100\ \text{K}$ raises its efficiency from $\dfrac16$ to $\dfrac13$. The source and sink temperatures are",
  r"$600\ \text{K}$ and $500\ \text{K}$", [r"$500\ \text{K}$ and $400\ \text{K}$", r"$600\ \text{K}$ and $400\ \text{K}$", r"$300\ \text{K}$ and $250\ \text{K}$"],
  [r"$\dfrac{T_2}{T_1}=\dfrac56$ and $\dfrac{T_2-100}{T_1}=\dfrac23$", r"Subtract: $\dfrac{100}{T_1}=\dfrac16\Rightarrow T_1=600\ \text{K},\ T_2=500\ \text{K}$"]),
 ("MHT-CET 2026 · 19 May (E)", r"A Carnot engine of efficiency $30\%$ takes in heat at $1000\ \text{W}$. Its output power is",
  r"$300\ \text{W}$", [r"$700\ \text{W}$", r"$1000\ \text{W}$", r"$30\ \text{W}$"],
  [r"$P_{\text{out}}=\eta P_{\text{in}}=0.3\times1000=300\ \text{W}$"]),
 ("MHT-CET 2026 · 12 May (E)", r"A Carnot engine of efficiency $25\%$ absorbs $1000\ \text{cal}$ from the source. The heat converted into work is",
  r"$250\ \text{cal}$", [r"$750\ \text{cal}$", r"$1000\ \text{cal}$", r"$25\ \text{cal}$"],
  [r"$W=\eta Q_1=0.25\times1000=250\ \text{cal}$"]),
 ("Practice (CET pattern)", r"A refrigerator keeps its inside at $0^\circ\text{C}$ in a room at $27^\circ\text{C}$. Its ideal coefficient of performance is about",
  r"$10.1$", [r"$0.1$", r"$1.1$", r"$11.1$"],
  [r"$K=\dfrac{T_2}{T_1-T_2}=\dfrac{273}{300-273}=\dfrac{273}{27}\approx10.1$"]),
 ("Practice (CET pattern)", r"A heat engine cannot convert all the heat it absorbs into work. This follows from the",
  r"second law of thermodynamics", [r"first law of thermodynamics", r"zeroth law", r"law of conservation of momentum"],
  [r"Kelvin–Planck statement: some heat must always be rejected to a sink"]),
 ("MHT-CET 2026 · 16 Apr (E)", r"A Carnot engine has efficiency $20\%$ with its sink at $400\ \text{K}$. To make the efficiency $40\%$ with the same sink, the source temperature must be raised by",
  r"$166.7\ \text{K}$", [r"$100\ \text{K}$", r"$500\ \text{K}$", r"$200\ \text{K}$"],
  [r"$1-\dfrac{400}{T_1}=0.2\Rightarrow T_1=500\ \text{K}$", r"$1-\dfrac{400}{T_1'}=0.4\Rightarrow T_1'=666.7\ \text{K}$; rise $=166.7\ \text{K}$"]),
], tip=r"Carnot efficiency uses kelvin temperatures only. Add 273 first!")

MORE = {
 "first-law": [
  ("MHT-CET 2026 · 16 Apr (E)", r"A container of monatomic ideal gas (molar mass $M$) moving with speed $v$ is suddenly stopped. Assuming all the kinetic energy goes into the gas, its temperature rises by",
   r"$\dfrac{Mv^2}{3R}$", [r"$\dfrac{Mv^2}{2R}$", r"$\dfrac{2Mv^2}{3R}$", r"$\dfrac{Mv^2}{5R}$"],
   [r"Per mole: $\tfrac12Mv^2=\tfrac32R\,\Delta T$", r"$\Delta T=\dfrac{Mv^2}{3R}$"]),
 ],
 "processes": [
  ("MHT-CET 2026 · 19 Apr (E)", r"A monatomic ideal gas expands at constant pressure. The ratio of the increase in internal energy to the work done is",
   r"$\dfrac32$", [r"$\dfrac23$", r"$\dfrac52$", r"$1$"],
   [r"$\Delta U=\tfrac32nR\Delta T$ and $W=nR\Delta T$"]),
 ],
 "adiabatic": [
  ("MHT-CET 2026 · 16 Apr (M)", r"A monatomic gas at $300\ \text{K}$ is compressed adiabatically to $\dfrac18$ of its volume. Its final temperature is",
   r"$1200\ \text{K}$", [r"$2400\ \text{K}$", r"$600\ \text{K}$", r"$9600\ \text{K}$"],
   [r"$T\propto V^{-(\gamma-1)}=8^{2/3}=4$", r"$T=4\times300=1200\ \text{K}$"]),
  ("MHT-CET 2026 · 17 Apr (E)", r"A gas with $\gamma=1.5$ is compressed adiabatically to one-fourth of its volume. Its absolute temperature becomes",
   r"2 times", [r"4 times", r"8 times", r"$\sqrt2$ times"],
   [r"$T\propto V^{-(\gamma-1)}=4^{0.5}=2$"]),
 ],
}
for t in T:
    t["qs"] += MORE.get(t["id"], [])

write(T, "hsc-12-physics-ch4-thermodynamics", "Thermodynamics")
