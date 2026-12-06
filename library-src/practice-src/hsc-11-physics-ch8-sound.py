#!/usr/bin/env python3
"""HSC Class 11 Physics Ch 8 – Sound (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _common import topic, write
T = []

topic(T, "sound-waves", "Sound Waves: Nature & Basic Terms",
r"""<p>Sound is a <b>longitudinal mechanical wave</b> — it needs a medium and travels as compressions and rarefactions. It cannot travel through vacuum.</p>
<ul><li>$v=f\lambda$. Human hearing: about $20\ \text{Hz}$ to $20\ \text{kHz}$; below is <b>infrasonic</b>, above is <b>ultrasonic</b>.</li>
<li>Speed order: solids &gt; liquids &gt; gases.</li></ul>""",
[["Wave relation", r"v=f\lambda"], ["Audible range", r"20\ \text{Hz}\ \text{to}\ 20\ \text{kHz}"], ["Echo condition", r"d_{\min}=\dfrac{v\times0.1\ \text{s}}{2}\approx17\ \text{m}"]],
[
 ("Practice (CET pattern)", r"Sound waves in air are",
  r"longitudinal", [r"transverse", r"electromagnetic", r"both transverse and longitudinal"],
  [r"Air particles vibrate along the direction of travel, forming compressions and rarefactions"]),
 ("Practice (CET pattern)", r"A sound wave of frequency $170\ \text{Hz}$ travels at $340\ \text{m/s}$. Its wavelength is",
  r"$2\ \text{m}$", [r"$0.5\ \text{m}$", r"$170\ \text{m}$", r"$5.78\ \text{m}$"],
  [r"$\lambda=\dfrac vf=\dfrac{340}{170}=2\ \text{m}$"]),
 ("Practice (CET pattern)", r"To hear a distinct echo (persistence of hearing $0.1\ \text{s}$, $v=340\ \text{m/s}$), the reflecting surface must be at least",
  r"$17\ \text{m}$ away", [r"$34\ \text{m}$ away", r"$8.5\ \text{m}$ away", r"$3.4\ \text{m}$ away"],
  [r"Sound must travel $2d$ in at least $0.1\ \text{s}$", r"$d=\dfrac{340\times0.1}{2}=17\ \text{m}$"]),
 ("Practice (CET pattern)", r"Sound cannot travel through",
  r"vacuum", [r"steel", r"water", r"air"],
  [r"It is a mechanical wave and needs a material medium"]),
 ("MHT-CET 2026 · 13 Apr (M)", r"Waves travel at $10\ \text{m/s}$ and their crests are $40\ \text{m}$ apart. The frequency is",
  r"$0.25\ \text{Hz}$", [r"$4\ \text{Hz}$", r"$400\ \text{Hz}$", r"$0.4\ \text{Hz}$"],
  [r"$f=\dfrac v\lambda=\dfrac{10}{40}=0.25\ \text{Hz}$"]),
], tip=r"Sound needs a medium; light does not. That is why we see lightning before we hear thunder.")

topic(T, "speed-of-sound", "Speed of Sound: Newton’s Formula & Laplace’s Correction",
r"""<p>Newton assumed isothermal compressions: $v=\sqrt{P/\rho}$ ≈ $280\ \text{m/s}$ in air — too low. <b>Laplace</b> pointed out that compressions are rapid, i.e. <b>adiabatic</b>: $v=\sqrt{\gamma P/\rho}$ ≈ $332\ \text{m/s}$ at 0 °C.</p>
<ul><li>$v\propto\sqrt T$ (kelvin); about $+0.6\ \text{m/s}$ per °C.</li><li>Pressure has <b>no effect</b> at constant temperature ($P/\rho$ stays constant).</li>
<li>Humidity increases the speed (moist air is less dense).</li></ul>""",
[["Newton’s formula", r"v=\sqrt{\dfrac P\rho}"], ["Laplace’s correction", r"v=\sqrt{\dfrac{\gamma P}{\rho}}=\sqrt{\dfrac{\gamma RT}{M}}"], ["Temperature", r"\dfrac{v_1}{v_2}=\sqrt{\dfrac{T_1}{T_2}}"],
 ["Near room temperature", r"v_t\approx v_0+0.61\,t"]],
[
 ("Practice (CET pattern)", r"Laplace corrected Newton’s formula for the speed of sound by assuming that the compressions and rarefactions are",
  r"adiabatic", [r"isothermal", r"isobaric", r"isochoric"],
  [r"They happen too fast for heat to flow, so $PV^\gamma$ is constant", r"This multiplies Newton’s value by $\sqrt\gamma$"]),
 ("Practice (CET pattern)", r"The temperature at which the speed of sound in air is double its value at $0^\circ\text{C}$ is",
  r"$819^\circ\text{C}$", [r"$546^\circ\text{C}$", r"$273^\circ\text{C}$", r"$1092^\circ\text{C}$"],
  [r"$v\propto\sqrt T$: double speed needs $T=4\times273=1092\ \text{K}$", r"$1092-273=819^\circ\text{C}$"]),
 ("MHT-CET 2026 · 11 Apr (M)", r"When the humidity of air increases, the speed of sound",
  r"increases", [r"decreases", r"is unchanged", r"first increases then decreases"],
  [r"Water vapour is lighter than air, so density falls and $v=\sqrt{\gamma P/\rho}$ rises"]),
 ("Practice (CET pattern)", r"At constant temperature, if the pressure of air is doubled, the speed of sound",
  r"remains the same", [r"doubles", r"increases by $\sqrt2$", r"halves"],
  [r"$P$ and $\rho$ change together, so $P/\rho$ is constant"]),
 ("MHT-CET 2026 · 20 Apr (E)", r"Two monatomic gases at the same temperature have molar masses $M_1$ and $M_2$. The ratio of the speeds of sound in them is",
  r"$\sqrt{\dfrac{M_2}{M_1}}$", [r"$\sqrt{\dfrac{M_1}{M_2}}$", r"$\dfrac{M_2}{M_1}$", r"$1$"],
  [r"Same $\gamma$ and $T$: $v\propto\dfrac{1}{\sqrt M}$"]),
 ("MHT-CET 2026 · 17 Apr (M)", r"Air in a closed rigid box is heated from $27^\circ\text{C}$ to $927^\circ\text{C}$. The speed of sound in it becomes",
  r"2 times", [r"4 times", r"$\sqrt2$ times", r"unchanged"],
  [r"$\sqrt{\dfrac{1200}{300}}=2$"]),
 ("Practice (CET pattern)", r"Newton’s formula gives the speed of sound in air at STP as about",
  r"$280\ \text{m/s}$", [r"$332\ \text{m/s}$", r"$1500\ \text{m/s}$", r"$3\times10^8\ \text{m/s}$"],
  [r"$v=\sqrt{\dfrac{1.013\times10^5}{1.293}}\approx280\ \text{m/s}$ — about 16% too low"]),
], tip=r"Speed of sound depends on temperature and humidity — but not on pressure at fixed temperature.")

topic(T, "intensity-loudness", "Intensity, Loudness & Decibel",
r"""<p>Intensity is energy per second per unit area: $I\propto A^2f^2$. From a point source it spreads over a sphere: $I\propto\dfrac{1}{r^2}$, so amplitude $\propto\dfrac1r$.</p>
<p>Loudness in decibels: $\beta=10\log_{10}\dfrac{I}{I_0}$, $I_0=10^{-12}\ \text{W/m}^2$. Every ×10 in intensity adds $10\ \text{dB}$.</p>""",
[["Intensity", r"I=\dfrac{P}{4\pi r^2}\propto A^2f^2"], ["Sound level", r"\beta=10\log_{10}\dfrac{I}{I_0}\ \text{dB}"], ["Change in level", r"\Delta\beta=10\log_{10}\dfrac{I_2}{I_1}"]],
[
 ("MHT-CET 2026 · 19 May (M)", r"For sound from a point source, the amplitude at distance $r$ is proportional to",
  r"$\dfrac1r$", [r"$\dfrac{1}{r^2}$", r"$r$", r"$\dfrac{1}{\sqrt r}$"],
  [r"$I\propto\dfrac{1}{r^2}$ and $I\propto A^2$, so $A\propto\dfrac1r$"]),
 ("Practice (CET pattern)", r"The intensity of a sound increases 100 times. Its loudness increases by",
  r"$20\ \text{dB}$", [r"$100\ \text{dB}$", r"$10\ \text{dB}$", r"$2\ \text{dB}$"],
  [r"$10\log_{10}100=20\ \text{dB}$"]),
 ("Practice (CET pattern)", r"The distance from a point source of sound is doubled. The intensity becomes",
  r"one-fourth", [r"half", r"double", r"unchanged"],
  [r"$I\propto\dfrac1{r^2}$"]),
 ("MHT-CET 2026 · 13 Apr (M)", r"Two sources of frequencies $n$ and $\dfrac n4$ emit sound of equal energy. If the first has amplitude $A$, the second has amplitude",
  r"$4A$", [r"$\dfrac A4$", r"$2A$", r"$16A$"],
  [r"$I\propto A^2f^2$; equal energy means $Af$ is the same", r"$A'=A\times4$"]),
 ("Practice (CET pattern)", r"The sound level at a point is $60\ \text{dB}$. The intensity there is ($I_0=10^{-12}\ \text{W/m}^2$)",
  r"$10^{-6}\ \text{W/m}^2$", [r"$10^{-5}\ \text{W/m}^2$", r"$60\times10^{-12}\ \text{W/m}^2$", r"$10^{-4}\ \text{W/m}^2$"],
  [r"$10\log\dfrac{I}{10^{-12}}=60\Rightarrow\dfrac{I}{10^{-12}}=10^6$"]),
], tip=r"×10 intensity = +10 dB. ×2 distance = ¼ intensity = ½ amplitude.")

topic(T, "doppler", "Doppler Effect",
r"""<p>When a source and an observer move relative to each other, the observed frequency changes:</p>
<p>$f'=f\,\dfrac{v\pm v_o}{v\mp v_s}$ — use <b>+</b> in the numerator if the observer moves towards the source, and <b>−</b> in the denominator if the source moves towards the observer.</p>
<p>There is no Doppler shift if the motion is perpendicular to the line joining them, or if the medium alone moves.</p>""",
[["General formula", r"f'=f\,\dfrac{v\pm v_o}{v\mp v_s}"], ["Source approaching", r"f'=f\dfrac{v}{v-v_s}"], ["Observer approaching", r"f'=f\dfrac{v+v_o}{v}"],
 ["Approach / recede ratio", r"\dfrac{f_a}{f_r}=\dfrac{v+v_s}{v-v_s}"]],
[
 ("MHT-CET 2026 · 12 May (M)", r"A source of $680\ \text{Hz}$ approaches a stationary observer at $20\ \text{m/s}$ ($v=340\ \text{m/s}$). The frequency heard is",
  r"$722.5\ \text{Hz}$", [r"$640\ \text{Hz}$", r"$720\ \text{Hz}$", r"$700\ \text{Hz}$"],
  [r"$f'=680\times\dfrac{340}{340-20}=680\times\dfrac{340}{320}=722.5\ \text{Hz}$"]),
 ("MHT-CET 2025 · 27 Apr (E)", r"A car horn sounds as the car passes a stationary observer. The frequencies heard while it approaches and recedes are in the ratio $6:5$ ($v=330\ \text{m/s}$). The car’s speed is",
  r"$30\ \text{m/s}$", [r"$33\ \text{m/s}$", r"$55\ \text{m/s}$", r"$60\ \text{m/s}$"],
  [r"$\dfrac{v+v_s}{v-v_s}=\dfrac65\Rightarrow5v+5v_s=6v-6v_s$", r"$11v_s=v\Rightarrow v_s=30\ \text{m/s}$"]),
 ("MHT-CET 2026 · 16 Apr (M)", r"An observer moves at speed $v_o$ towards and then away from a stationary source of frequency $f$. The difference between the two frequencies heard is",
  r"$\dfrac{2fv_o}{v}$", [r"$\dfrac{fv_o}{v}$", r"zero", r"$\dfrac{2fv}{v_o}$"],
  [r"Towards: $f\dfrac{v+v_o}{v}$; away: $f\dfrac{v-v_o}{v}$", r"Difference $=\dfrac{2fv_o}{v}$"]),
 ("Practice (CET pattern)", r"A source and an observer move in the same direction along a line at the same speed $\dfrac v{10}$, with the observer ahead. The frequency heard is",
  r"equal to $f$", [r"$1.1f$", r"$0.9f$", r"$1.22f$"],
  [r"$f'=f\,\dfrac{v-v/10}{v-v/10}=f$", r"Moving together at the same speed, there is no relative motion"]),
 ("MHT-CET 2025 · 25 Apr (E)", r"A source moves away from a stationary observer. The observer hears half the real frequency when the source’s speed equals",
  r"the speed of sound", [r"half the speed of sound", r"twice the speed of sound", r"one-tenth the speed of sound"],
  [r"$\dfrac{v}{v+v_s}=\dfrac12\Rightarrow v_s=v$"]),
 ("Practice (CET pattern)", r"A source moves in a circle around an observer at its centre. The observer hears",
  r"no change in frequency", [r"a higher frequency", r"a lower frequency", r"a frequency that keeps rising"],
  [r"The source’s velocity is always perpendicular to the line joining them", r"No component towards or away → no Doppler shift"]),
], tip=r"Moving <b>towards</b> → higher pitch. Source on the bottom, observer on the top of the fraction.")

topic(T, "reflection-echo", "Reflection of Sound, Echo & SONAR",
r"""<p>Sound reflects like light. An <b>echo</b> is a reflected sound heard separately; it needs a round-trip time of at least $0.1\ \text{s}$.</p>
<p><b>SONAR</b> uses ultrasonic pulses: depth $=\dfrac{vt}{2}$, where $t$ is the round-trip time.</p>""",
[["Echo distance", r"d=\dfrac{vt}{2}"], ["Two cliffs (echoes at t₁, t₂)", r"D=\dfrac{v(t_1+t_2)}{2}"]],
[
 ("Practice (CET pattern)", r"An echo from a building is heard $1.5\ \text{s}$ after a clap ($v=340\ \text{m/s}$). The building is",
  r"$255\ \text{m}$ away", [r"$510\ \text{m}$ away", r"$227\ \text{m}$ away", r"$170\ \text{m}$ away"],
  [r"$d=\dfrac{vt}2=\dfrac{340\times1.5}{2}=255\ \text{m}$"]),
 ("Practice (CET pattern)", r"A ship’s SONAR pulse returns after $2\ \text{s}$. If sound travels at $1500\ \text{m/s}$ in sea water, the depth is",
  r"$1500\ \text{m}$", [r"$3000\ \text{m}$", r"$750\ \text{m}$", r"$6000\ \text{m}$"],
  [r"$d=\dfrac{1500\times2}{2}=1500\ \text{m}$"]),
 ("MHT-CET 2026 · 19 May (E)", r"A person between two parallel cliffs fires a gun and hears echoes after $1\ \text{s}$ and $2\ \text{s}$ ($v=340\ \text{m/s}$). The distance between the cliffs is",
  r"$510\ \text{m}$", [r"$1020\ \text{m}$", r"$340\ \text{m}$", r"$680\ \text{m}$"],
  [r"Distances: $\dfrac{340\times1}2=170\ \text{m}$ and $\dfrac{340\times2}2=340\ \text{m}$", r"Total $=510\ \text{m}$"]),
], tip=r"Always halve the echo time — sound goes there and back.")

write(T, "hsc-11-physics-ch8-sound", "Sound")
