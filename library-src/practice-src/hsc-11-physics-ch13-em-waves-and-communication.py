#!/usr/bin/env python3
"""HSC Class 11 Physics Ch 13 – Electromagnetic Waves and Communication System (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _common import topic, write
T = []

topic(T, "em-waves", "Electromagnetic Waves & the EM Spectrum",
r"""<p>An accelerated charge produces <b>electromagnetic waves</b>: oscillating $\vec E$ and $\vec B$ fields, perpendicular to each other and to the direction of travel (transverse). They need no medium.</p>
<ul><li>Speed in vacuum $c=\dfrac{1}{\sqrt{\mu_0\varepsilon_0}}=3\times10^8\ \text{m/s}$; in a medium $v=\dfrac{1}{\sqrt{\mu\varepsilon}}$. Also $E_0=cB_0$.</li>
<li>Maxwell predicted them; <b>Hertz</b> first produced and detected them experimentally.</li>
<li>Spectrum (increasing frequency): radio → microwave → infrared → visible → ultraviolet → X-rays → γ-rays.</li>
<li>The <b>ozone layer absorbs ultraviolet</b>. The human body (about 310 K) radiates mainly <b>infrared</b>.</li>
<li>Sound waves and β-rays are <b>not</b> electromagnetic waves.</li></ul>""",
[["Speed in vacuum", r"c=\dfrac{1}{\sqrt{\mu_0\varepsilon_0}}"], ["Speed in a medium", r"v=\dfrac{1}{\sqrt{\mu\varepsilon}}"], ["Wave relation", r"c=f\lambda"], ["Field amplitudes", r"E_0=cB_0"]],
[
 ("MHT-CET 2012", r"The existence of electromagnetic waves was experimentally confirmed by",
  r"Hertz", [r"Maxwell", r"Marconi", r"Faraday"],
  [r"Maxwell predicted them in theory; Hertz produced and detected them in 1887"]),
 ("MHT-CET 2012", r"In free space, electromagnetic waves travel with a speed of",
  r"$3\times10^8\ \text{m/s}$", [r"$3\times10^6\ \text{m/s}$", r"$340\ \text{m/s}$", r"$3\times10^{10}\ \text{m/s}$"],
  [r"$c=\dfrac{1}{\sqrt{\mu_0\varepsilon_0}}=3\times10^8\ \text{m/s}$"]),
 ("MHT-CET 2012", r"The frequency of radio waves of wavelength $15\ \text{m}$ is",
  r"$20\ \text{MHz}$", [r"$2\ \text{MHz}$", r"$45\ \text{MHz}$", r"$200\ \text{MHz}$"],
  [r"$f=\dfrac c\lambda=\dfrac{3\times10^8}{15}=2\times10^7\ \text{Hz}$"]),
 ("MHT-CET 2012", r"According to electromagnetic theory, light consists of",
  r"oscillating electric and magnetic fields", [r"particles of matter", r"longitudinal pressure waves", r"only an oscillating electric field"],
  [r"Light is an electromagnetic wave: $\vec E$ and $\vec B$ oscillating at right angles"]),
 ("MHT-CET 2012", r"Electromagnetic waves of wavelength from about $4000\ \text{Å}$ to $7000\ \text{Å}$ are",
  r"visible light", [r"X-rays", r"radio waves", r"microwaves"],
  [r"$400$–$700\ \text{nm}$ is the visible band"]),
 ("MHT-CET 2012", r"Which of these is <b>not</b> an electromagnetic wave?",
  r"sound waves", [r"X-rays", r"γ-rays", r"infrared rays"],
  [r"Sound is a mechanical (longitudinal) wave and needs a medium"]),
 ("MHT-CET 2010", r"The ozone layer in the atmosphere absorbs mainly",
  r"ultraviolet radiation", [r"infrared radiation", r"visible light", r"radio waves"],
  [r"Ozone shields life on Earth from harmful UV rays"]),
 ("MHT-CET 2008", r"The speed of electromagnetic waves in a medium of permeability $\mu$ and permittivity $\varepsilon$ is",
  r"$\dfrac{1}{\sqrt{\mu\varepsilon}}$", [r"$\sqrt{\mu\varepsilon}$", r"$\dfrac{\mu}{\varepsilon}$", r"$\sqrt{\dfrac{\mu}{\varepsilon}}$"],
  [r"Replace $\mu_0,\varepsilon_0$ by $\mu,\varepsilon$ in $c=\dfrac1{\sqrt{\mu_0\varepsilon_0}}$"]),
 ("MHT-CET 2007", r"The radiation emitted by the human body lies mainly in the",
  r"infrared region", [r"ultraviolet region", r"visible region", r"X-ray region"],
  [r"At about $310\ \text{K}$, Wien’s law gives $\lambda_{\max}\approx9\ \mu\text{m}$ — infrared"]),
 ("MHT-CET 2023 · 13 May (M)", r"Which statement about electromagnetic waves is <b>wrong</b>?",
  r"They need a material medium to travel", [r"They are transverse", r"$\vec E$ and $\vec B$ are perpendicular to each other", r"They carry energy and momentum"],
  [r"EM waves travel through vacuum — that is how sunlight reaches us"]),
 ("Practice (CET pattern)", r"An EM wave has electric-field amplitude $30\ \text{V/m}$ in vacuum. Its magnetic-field amplitude is",
  r"$10^{-7}\ \text{T}$", [r"$9\times10^{9}\ \text{T}$", r"$10^{-5}\ \text{T}$", r"$3\times10^{-7}\ \text{T}$"],
  [r"$B_0=\dfrac{E_0}{c}=\dfrac{30}{3\times10^8}=10^{-7}\ \text{T}$"]),
], tip=r"EM waves need no medium. Order of the spectrum by frequency: Radio, Micro, IR, Visible, UV, X, γ.")

topic(T, "propagation", "Propagation of Radio Waves & the Atmosphere",
r"""<ul><li><b>Ground wave</b> (up to a few MHz): travels along the Earth’s surface.</li>
<li><b>Sky wave</b> (about 3–30 MHz): reflected by the <b>ionosphere</b>, which contains ions and free electrons. Above a critical frequency waves pass through.</li>
<li><b>Space wave / line of sight</b> (above ~40 MHz, TV, satellite): range $d=\sqrt{2Rh}$ for antenna height $h$.</li>
<li>The <b>troposphere</b> (lowest layer) contains water vapour and clouds. The D layer absorbs medium-frequency waves in daytime and almost vanishes at night.</li></ul>""",
[["Line-of-sight range", r"d=\sqrt{2Rh}"], ["Two antennas", r"d=\sqrt{2Rh_T}+\sqrt{2Rh_R}"]],
[
 ("MHT-CET 2020 · 15 Oct (E)", r"If the height of a TV transmitting antenna is doubled, its line-of-sight range becomes",
  r"$\sqrt2$ times", [r"2 times", r"4 times", r"half"],
  [r"$d=\sqrt{2Rh}\propto\sqrt h$"]),
 ("MHT-CET 2020 · 14 Oct (E)", r"The layer of the atmosphere that contains water vapour is the",
  r"troposphere", [r"ionosphere", r"stratosphere", r"mesosphere"],
  [r"Weather — clouds, rain and water vapour — happens in the lowest layer"]),
 ("MHT-CET 2020 · 12 Oct (M)", r"The ionosphere mainly contains",
  r"ions and free electrons", [r"neutral water molecules", r"ozone only", r"dust particles"],
  [r"Solar UV and X-rays ionise the upper atmosphere"]),
 ("MHT-CET 2009", r"The waves that are reflected back to the Earth by the ionosphere are",
  r"sky waves", [r"ground waves", r"space waves", r"microwaves"],
  [r"Sky waves (about 3–30 MHz) bounce off the ionosphere"]),
 ("Practice (CET pattern)", r"A TV tower is $80\ \text{m}$ tall. Taking the Earth’s radius as $6.4\times10^6\ \text{m}$, its range is about",
  r"$32\ \text{km}$", [r"$16\ \text{km}$", r"$64\ \text{km}$", r"$3.2\ \text{km}$"],
  [r"$d=\sqrt{2\times6.4\times10^6\times80}=\sqrt{1.024\times10^9}=3.2\times10^4\ \text{m}$"]),
], tip=r"Line-of-sight range grows as $\sqrt h$, so doubling the height gives only $\sqrt2$ times the range.")

topic(T, "communication", "Communication System & Modulation",
r"""<p>Basic blocks: <b>transmitter</b> → <b>channel</b> (medium) → <b>receiver</b>. A <b>repeater</b> (receiver + amplifier + transmitter) extends the range.</p>
<ul><li><b>Modulation</b>: superimposing a low-frequency message on a high-frequency carrier, so that antennas can be small and signals from different stations do not mix.</li>
<li><b>AM:</b> carrier amplitude varies; modulation index $m=\dfrac{A_m}{A_c}$, kept $\le1$ to avoid distortion. Side bands at $f_c\pm f_m$.</li>
<li><b>FM:</b> carrier frequency varies; amplitude constant, so it is less affected by noise.</li>
<li>A <b>modem</b> modulates and demodulates; optical fibres give huge bandwidth with low loss.</li></ul>""",
[["Modulation index", r"m=\dfrac{A_m}{A_c}"], ["Side bands", r"f_{\text{USB}}=f_c+f_m,\quad f_{\text{LSB}}=f_c-f_m"], ["Bandwidth (AM)", r"2f_m"]],
[
 ("MHT-CET 2017", r"Superimposing a low-frequency signal on a high-frequency wave is called",
  r"modulation", [r"demodulation", r"amplification", r"rectification"],
  [r"The carrier ‘carries’ the message"]),
 ("MHT-CET 2020 · 20 Oct (M)", r"Modulation is needed mainly because",
  r"low-frequency signals need impractically long antennas and would mix with one another", [r"carrier waves cannot travel in air", r"it increases the speed of the signal", r"it removes all noise"],
  [r"Antenna length must be comparable to the wavelength — for audio that is many kilometres"]),
 ("MHT-CET 2020 · 19 Oct (E)", r"A carrier wave of peak voltage $16\ \text{V}$ is amplitude modulated with index $0.5$. The peak voltage of the modulating signal is",
  r"$8\ \text{V}$", [r"$32\ \text{V}$", r"$4\ \text{V}$", r"$16\ \text{V}$"],
  [r"$A_m=mA_c=0.5\times16=8\ \text{V}$"]),
 ("MHT-CET 2020 · 13 Oct (M)", r"A $3\ \text{kHz}$ signal amplitude-modulates a $1\ \text{MHz}$ carrier. The side-band frequencies are",
  r"$1003\ \text{kHz}$ and $997\ \text{kHz}$", [r"$1003\ \text{kHz}$ and $1000\ \text{kHz}$", r"$1006\ \text{kHz}$ and $994\ \text{kHz}$", r"$1\ \text{MHz}$ and $3\ \text{kHz}$"],
  [r"$f_c\pm f_m=1000\pm3\ \text{kHz}$"]),
 ("MHT-CET 2019 · 3 May (M)", r"In amplitude modulation the ratio of message amplitude to carrier amplitude is kept at or below one to",
  r"avoid distortion", [r"increase bandwidth", r"increase the carrier frequency", r"reduce antenna size"],
  [r"With $m>1$ the envelope folds over (over-modulation) and the message is distorted"]),
 ("MHT-CET 2019 · 2 May (E)", r"In a frequency-modulated wave,",
  r"the amplitude stays constant while the frequency varies", [r"the frequency stays constant while the amplitude varies", r"both amplitude and frequency stay constant", r"the phase stays constant and the amplitude varies"],
  [r"FM changes carrier frequency with the message; amplitude noise can be clipped off"]),
 ("MHT-CET 2020 · 16 Oct (E)", r"A device used to extend the range of a communication system is a",
  r"repeater", [r"transducer", r"modem", r"rectifier"],
  [r"A repeater receives, amplifies and re-transmits the signal"]),
 ("MHT-CET 2020 · 19 Oct (M)", r"A modem is used to",
  r"modulate and demodulate signals", [r"only amplify signals", r"only rectify signals", r"store data"],
  [r"MOdulator + DEModulator"]),
 ("MHT-CET 2008", r"An advantage of optical-fibre communication is",
  r"very large bandwidth with low signal loss", [r"it needs no light source", r"it works only over short distances", r"it is affected by electrical interference"],
  [r"Light has very high frequency, giving huge bandwidth; glass fibres are immune to electrical noise"]),
 ("MHT-CET 2011", r"In radio communication the channel is the",
  r"free space between transmitter and receiver", [r"microphone", r"loudspeaker", r"modulator"],
  [r"The channel is the medium through which the signal travels"]),
], tip=r"AM side bands: $f_c\pm f_m$; keep $m\le1$. FM has constant amplitude.")

write(T, "hsc-11-physics-ch13-em-waves-and-communication", "Electromagnetic Waves and Communication System")
