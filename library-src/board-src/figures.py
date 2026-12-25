"""Line diagrams for the board question pages (inline SVG, follows light / dark theme)."""
def svg(w, h, title, body): return (f'<figure class="bq-fig"><svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}" style="max-width:{w}px"><title>{title}</title>'
    '<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="currentColor"/></marker></defs>'
    f'{body}</svg><figcaption>{title}</figcaption></figure>')
def L(x1,y1,x2,y2,c='',a=0): return f'<path class="s {c}" d="M{x1} {y1}L{x2} {y2}"'+(' marker-end="url(#ar)"' if a else '')+'/>'
def P(d,c='',a=0): return f'<path class="s {c}" d="{d}"'+(' marker-end="url(#ar)"' if a else '')+'/>'
def T(x,y,t,an='middle',c=''): return f'<text x="{x}" y="{y}" text-anchor="{an}" class="{c}">{t}</text>'
def C(x,y,r,c=''): return f'<circle class="s {c}" cx="{x}" cy="{y}" r="{r}"/>'
def dot(x,y): return f'<circle cx="{x}" cy="{y}" r="3.5" fill="currentColor"/>'
def R(x,y,w,h,c=''): return f'<rect class="s {c}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
def res(x,y,w=50,v=0):   # zig-zag resistor starting at x,y
    n=6; s=w/n; pts=[]
    for i in range(n): 
        k=(i+.5)*s; o=-7 if i%2==0 else 7
        pts.append((x+o,y+k) if v else (x+k,y+o))
    e=(x,y+w) if v else (x+w,y)
    return P(f'M{x} {y}'+''.join(f'L{a:.1f} {b:.1f}' for a,b in pts+[e]))
def coil(x,y,n=5,s=14,side=1): return P(f'M{x} {y}'+''.join(f'a7 7 0 0 {1 if side>0 else 0} 0 {s}' for _ in range(n)))
def diode(x,y,d='r'):
    if d=='r': return f'<path class="s f" d="M{x} {y-10}V{y+10}L{x+18} {y}z"/>'+L(x+18,y-10,x+18,y+10)
    return f'<path class="s f" d="M{x-10} {y+18}H{x+10}L{x} {y}z"/>'+L(x-10,y,x+10,y)
def cell(x,y): return L(x,y-14,x,y+14)+P(f'M{x+8} {y-7}V{y+7}','b')
def G(x,y,t='G'): return C(x,y,14,'w')+T(x,y+5,t)

F={}
F['parallel']=svg(380,210,'Parallel axes through O and C, distance h apart',
  P('M60 120C50 50 150 30 220 45S330 90 310 140 200 195 130 185 65 165 60 120z')+dot(110,140)+dot(220,140)+L(110,140,290,140,'d')+L(110,140,265,75)+L(220,140,265,75)+L(265,75,265,140,'d')+dot(265,75)
  +T(104,160,'O')+T(220,160,'C')+T(265,160,'N')+T(256,66,'D (dm)','end')+T(165,157,'h')+P('M257 140V132H265'))
F['film']=svg(380,190,'Soap film on a frame with a sliding wire',
  L(60,40,320,40)+L(60,150,320,150)+L(60,40,60,150)+'<rect x="60" y="40" width="150" height="110" class="t"/>'+L(210,30,210,160,'b')+L(250,30,250,160,'d')+L(210,95,165,95,'',1)+L(250,95,300,95,'',1)
  +T(158,89,'2TL')+T(312,99,'F′','start')+T(230,178,'dx')+T(50,36,'A')+T(210,24,'B')+T(200,178,'C')+T(50,164,'D')+T(222,70,'L','start'))
F['ferry']=svg(380,260,"Ferry's perfectly black body",
  C(180,130,100)+C(180,130,86)+'<rect x="72" y="118" width="28" height="24" class="bg"/>'+L(81,117,96,120)+L(81,143,96,140)+'<path class="s f" d="M265 108L228 130 265 152"/>'
  +P('M20 130H226L150 55L215 205L120 185L245 75','c',0)+T(40,120,'Radiation')+T(62,160,'O')+T(236,126,'P','end')
  +L(262,60,300,40)+T(304,42,'Double','start')+T(304,57,'walls','start')+L(273,140,302,140)+T(304,137,'Vacuum','start')+L(250,180,300,205)+T(304,207,'Lampblack','start')+T(304,222,'coating','start'))
F['isotherm']=svg(340,240,'p–V diagram of an isothermal expansion',
  '<path class="t" d="M100 80C115 125 160 155 260 168V200H100z"/>'+L(50,200,310,200,'',1)+L(50,200,50,25,'',1)+P('M78 40C95 125 150 158 290 172','c')+dot(100,103)+dot(260,168)+L(100,103,100,200,'d')+L(260,168,260,200,'d')
  +T(100,218,'V<tspan dy="4" font-size="10">i</tspan>')+T(260,218,'V<tspan dy="4" font-size="10">f</tspan>')+T(305,218,'V')+T(38,34,'p')+T(118,96,'A (p<tspan dy="4" font-size="10">i</tspan><tspan dy="-4">, V</tspan><tspan dy="4" font-size="10">i</tspan><tspan dy="-4">)</tspan>','start')+T(255,156,'B')+T(180,188,'W')).replace('M100 80C115 125 160 155','M100 103C125 138 175 160')
def pv(x,t,sg,f): 
    a='M%d 70C%d 130 %d 150 %d 160'%(x+50,x+65,x+110,x+170)
    return f'<path class="t" d="{a}V190H{x+50}z"/>'+L(x+20,190,x+195,190,'',1)+L(x+20,190,x+20,40,'',1)+P(a,'c')+dot(x+50,70)+dot(x+170,160)+L(x+50,70,x+50,190,'d')+L(x+170,160,x+170,190,'d')+T(x+10,48,'p')+T(x+192,207,'V')+T(x+105,26,t,c='h')+T(x+95,178,sg)+f
F['pvwork']=svg(460,220,'Positive work (expansion) and negative work (compression)',
  pv(0,'Expansion','W &gt; 0',P('M75 112L98 134','c',1)+T(50,207,'V<tspan dy="4" font-size="10">i</tspan>')+T(168,207,'V<tspan dy="4" font-size="10">f</tspan>'))
  +pv(240,'Compression','W &lt; 0',P('M350 143L322 122','c',1)+T(290,207,'V<tspan dy="4" font-size="10">f</tspan>')+T(408,207,'V<tspan dy="4" font-size="10">i</tspan>')))
F['shmenergy']=svg(380,240,'Energy against displacement in SHM',
  L(30,200,355,200,'',1)+L(190,200,190,20,'',1)+L(60,60,320,60,'b')+P('M60 60Q190 340 320 60','c')+P('M60 200Q190 -80 320 200','c2')+L(60,200,60,60,'d')+L(320,200,320,60,'d')
  +T(60,218,'−A')+T(190,218,'O')+T(320,218,'+A')+T(352,218,'x')+T(178,28,'E')+T(290,52,'Total E')+T(226,88,'KE',c='kc2')+T(268,190,'PE',c='kc') )
F['spherical']=svg(340,264,'Growth of a spherical wavefront',
  '<g transform="translate(0,12)">'+dot(60,120)+T(48,125,'S')+P('M130 32A112 112 0 0 1 130 208','b')+P('M168 -4A163 163 0 0 1 168 244','c')
  +''.join(dot(x,y)+C(x,y,51,'d') for x,y in((151,55),(172,120),(151,185)))+L(60,120,232,120,'',1)+T(122,26,'A','end')+T(122,222,'B','end')+T(200,8,'A′','start')+T(200,242,'B′','start')+T(160,60,'P','start')+T(164,112,'Q','end')+T(160,190,'R','start')+T(200,112,'ct')+'</g>')
F['biprism']=svg(440,240,"Fresnel's biprism: virtual sources and interference region",
  '<path class="t" d="M170 120L400 82V158z"/>'+'<path class="s f" d="M150 50L170 120 150 190z"/>'+dot(50,120)+dot(50,95)+dot(50,145)+L(50,120,153,65)+L(50,120,153,175)+L(50,120,168,120,'d')
  +L(50,95,165,113,'d')+L(50,145,165,127,'d')+L(170,120,400,158,'c')+L(170,120,400,82,'c')+L(153,65,400,20,'c')+L(153,175,400,220,'c')+L(50,95,153,65,'d')+L(50,145,153,175,'d')+L(400,10,400,230,'b')
  +T(38,124,'S')+T(36,99,'S₁')+T(36,152,'S₂')+T(155,212,'Biprism')+T(335,124,'Interference')+T(392,14,'Screen','end')+L(26,86,26,156,'d')+T(14,126,'d'))
F['reflection']=svg(400,220,'Reflection of a plane wavefront at a mirror',
  L(30,170,370,170,'b')+''.join(L(x,170,x-8,180) for x in range(40,371,16))+L(100,170,148,87,'c')+L(290,170,242,87,'c2')+L(148,87,290,170,'',1)+L(242,87,100,170)+L(14,120,96,167,'',1)+L(290,170,372,122,'',1)+L(242,87,290,40,'',1).replace('M242 87L290 40','M242 87L295 56')
  +L(105,48,148,87,'d')+T(97,200,'A')+T(292,200,'C')+T(148,78,'B')+T(236,78,'D')+T(35,196,'M')+T(368,196,'N')+T(128,162,'i')+T(262,162,'r')+P('M112 150A24 24 0 0 1 124 170')+P('M266 170A24 24 0 0 1 278 150')).replace('M105 48L148 87','M90 53L148 87')
F['ydse']=svg(420,240,"Geometry of Young's double slit experiment",
  L(90,20,90,85,'b')+L(90,95,90,145,'b')+L(90,155,90,220,'b')+L(360,15,360,225,'b')+L(90,120,360,120,'d')+L(90,90,360,60,'c')+L(90,150,360,60,'c')+dot(360,60)+dot(360,120)
  +T(76,94,'S₁')+T(76,155,'S₂')+T(374,65,'P')+T(374,125,'O′')+T(80,125,'O','end')+L(56,92,56,148,'d')+T(44,124,'d')+T(225,214,'D')+L(210,210,96,210,'',1)+L(240,210,354,210,'',1)+T(392,96,'y')+T(400,20,'Screen'))
def comb(x,y,d): return P(f'M{x} {y-12}V{y+12}')+''.join(L(x,y+k,x+d*10,y+k) for k in(-10,-4,2,8))
F['vandegraaff']=svg(460,382,'Van de Graaff generator',
  '<g transform="translate(36,24)">'+'<path class="s b" d="M160 142A78 78 0 1 1 240 142"/>'+C(200,80,12,'w')+C(200,310,12,'w')+L(188,80,188,310)+L(212,80,212,310)+comb(172,100,1)+P('M172 100H140')+comb(160,290,1).replace('','')+P('M160 290H120V318')+L(120,318,120,325)
  +R(92,318,56,24)+T(120,335,'H.T.')+L(170,142,170,345)+L(230,142,230,345)+L(110,345,300,345,'b')+T(200,20,'')+L(270,60,310,45)+T(314,48,'Metal dome','start')+L(212,82,310,85)+T(314,89,'Upper pulley P₂','start')+L(168,108,92,160)+T(88,164,'Upper comb C₂','end')+L(212,200,310,190)+T(314,194,'Moving belt','start')+L(230,240,310,240)+T(314,244,'Insulating column','start')+L(212,310,310,300)+T(314,304,'Lower pulley P₁','start')+L(158,282,90,262)+T(86,264,'Lower comb C₁','end')
  +''.join(T(x,y,'+') for x,y in((112,60),(124,36),(150,14+2),(250,16),(278,40),(286,85),(276,115),(112,95),(180,150),(180,180),(180,210),(180,240),(180,270)))+'</g>')
F['wheatstone']=svg(340,300,'Wheatstone network',
  L(60,130,170,40)+L(170,40,280,130)+L(60,130,170,220)+L(170,220,280,130)+''.join(f'<rect x="{x-22}" y="{y-9}" width="44" height="18" class="s w" transform="rotate({a} {x} {y})"/>'+T(x,y+5,t) for x,y,a,t in((115,85,-39,'P'),(225,85,39,'Q'),(115,175,39,'S'),(225,175,-39,'R')))
  +L(170,40,170,116)+L(170,144,170,220)+G(170,130)+dot(60,130)+dot(280,130)+dot(170,40)+dot(170,220)+P('M60 130V270H150')+cell(154,270)+P('M162 270H280V130')+T(48,126,'A')+T(170,30,'B')+T(292,126,'C')+T(170,240,'D')+T(158,298,'E'))
F['meterbridge']=svg(420,270,'Meter bridge',
  P('M40 180V50H90M330 50H380V180','b')+L(170,50,250,50,'b')+L(40,180,380,180)+R(100,40,60,20,'w')+R(260,40,60,20,'w')+L(90,50,100,50)+L(160,50,170,50)+L(250,50,260,50)+L(320,50,330,50)+T(130,55,'X')+T(290,55,'R')+L(210,50,210,96)+G(210,110)+L(210,124,185,176,'',1)
  +dot(210,50)+T(210,40,'B')+T(28,184,'A')+T(392,184,'C')+T(185,198,'D')+T(110,198,'l<tspan dy="4" font-size="10">X</tspan>')+T(285,198,'l<tspan dy="4" font-size="10">R</tspan>')+P('M40 180V240H190')+cell(194,240)+P('M202 240H250')+dot(250,240)+L(250,240,270,230)+dot(274,240)+P('M274 240H380V180')+T(198,266,'E')+T(262,262,'K'))
F['potentiometer']=svg(440,310,'Internal resistance of a cell by potentiometer',
  L(60,110,390,110)+T(48,114,'A')+T(402,114,'B')+P('M60 110V40H160')+cell(164,40)+P('M172 40H215')+dot(215,40)+L(215,40,234,30)+dot(238,40)+L(238,40,280,40)+res(280,40,44)+P('M324 40H390V110')+T(168,20,'E')+T(226,60,'K₁')+T(302,24,'Rh')
  +P('M60 110V180H130')+cell(134,180)+P('M142 180H226')+G(240,180)+P('M254 180H290V118','',1)+T(300,134,'Jockey','start')+T(138,160,'E₁, r')+P('M90 180V250H110')+res(110,250,46)+P('M156 250H172')+dot(172,250)+L(172,250,190,240)+dot(194,250)+P('M194 250H210V180')+dot(90,180)+dot(210,180)+T(133,274,'R')+T(184,274,'K₂'))
F['mcg']=svg(430,300,'Suspended coil moving coil galvanometer',
  '<path class="s f" d="M50 120H120Q142 175 120 230H50zM350 120H280Q258 175 280 230H350z"/>'+T(82,182,'N',c='h')+T(318,182,'S',c='h')+R(162,125,76,100)+R(168,131,64,88)+C(200,175,24,'w')+T(200,180,'Core')+L(200,20,200,125)+C(200,70,8,'w')+P('M200 225q-10 6 0 12t0 12t0 12t0 12')+P('M200 273H240')+L(170,20,230,20,'b')
  +L(230,20,270,20)+T(274,24,'Torsion head T','start')+L(200,45,270,45)+T(274,49,'Phosphor bronze wire F','start')+L(208,70,270,74)+T(274,78,'Plane mirror M','start')+L(238,215,270,262)+T(274,266,'Coil C','start')+L(204,250,150,280)+T(146,284,'Spring S','end')+T(84,254,'Pole pieces'))
def dom(x,ar,t): 
    s=R(x,30,120,110)+P(f'M{x} 85L{x+60} 75 {x+120} 90M{x+60} 30V75L{x+50} 140')
    return s+''.join(P(f'M{x+a} {b}l{c} {d}','c',1) for a,b,c,d in ar)+T(x+60,162,t)
F['domains']=svg(420,180,'Domains without and with an external field',
  dom(20,((15,50,26,8),(105,75,-22,-26),(40,125,-18,-24),(78,112,28,10)),'No field: random')
  +dom(155,((14,58,32,0),(76,58,32,0),(14,112,26,0),(68,125,20,-22)),'Weak field')+dom(290,((14,58,32,0),(76,58,32,0),(12,112,30,0),(76,112,32,0)),'Saturation'))
F['hysteresis']=svg(360,280,'Hysteresis loop (B–H curve)',
  L(20,140,345,140,'',1)+L(180,265,180,15,'',1)+P('M180 140C200 130 230 60 310 45','d')+P('M310 45C240 48 200 60 180 82C140 120 135 200 50 235C120 232 160 220 180 198C220 160 225 80 310 45','c')
  +T(318,42,'a','start')+T(168,80,'b')+T(136,156,'c')+T(42,250,'d')+T(194,214,'e')+T(228,156,'f')+T(166,156,'O')+T(340,158,'H')+T(168,24,'B')+dot(180,82)+dot(145,140))
F['transformer']=svg(400,230,'Transformer',
  '<path class="s f" fill-rule="evenodd" d="M120 30H280V200H120zM150 60H250V170H150z"/>'+''.join(P(f'M112 {y}Q135 {y-7} 158 {y}') for y in range(74,164,12))+''.join(P(f'M242 {y}Q265 {y-7} 288 {y}') for y in range(68,170,7))
  +P('M112 74H60V98M60 132V158H112')+G(60,115,'~')+P('M288 68H335V90M335 140V166H288')+res(335,90,50,1)+T(60,190,'Primary N<tspan dy="4" font-size="10">p</tspan>')+T(342,190,'Secondary N<tspan dy="4" font-size="10">s</tspan>')+T(200,22,'Laminated soft iron core')+T(358,119,'R','start'))
F['phasor']=svg(400,270,'Series LCR circuit and its phasor diagram',
  P('M20 60H34')+''.join(P(f'M{34+i*10} 60a5 6 0 0 1 10 0') for i in range(5))+L(84,60,104,60)+L(104,46,104,74)+L(112,46,112,74)+L(112,60,126,60)+res(126,60,44)+P('M170 60H184V160H116M88 160H20V60')+G(102,160,'~')+T(58,42,'L')+T(108,36,'C')+T(148,42,'R')+T(102,196,'e = e₀ sin ωt')
  +L(230,150,370,150,'',1)+L(230,150,230,30,'',1)+L(230,150,230,215,'',1)+L(230,150,320,150,'c')+L(230,95,320,95,'d')+L(320,150,320,95,'d')+L(230,150,318,96,'c2',1)+T(222,28,'e<tspan dy="4" font-size="10">L</tspan>','end')+T(222,226,'e<tspan dy="4" font-size="10">C</tspan>','end')+T(320,170,'e<tspan dy="4" font-size="10">R</tspan>')+T(376,170,'i₀')+T(328,92,'e₀','start')+T(226,99,'e<tspan dy="4" font-size="10">L</tspan><tspan dy="-4">−e</tspan><tspan dy="4" font-size="10">C</tspan>','end')+T(262,145,'φ'))
F['photo']=svg(400,300,'Experiment to study the photoelectric effect',
  '<rect x="90" y="50" width="220" height="80" rx="38" class="s"/>'+P('M130 68Q118 90 130 112','b')+L(280,68,280,112,'b')+L(230,8,140,80,'c',1)+L(250,16,150,92,'c',1)+T(262,14,'Light','start')+T(142,126,'E')+T(268,126,'C')+L(124,90,50,90)+L(280,90,350,90)+L(160,90,250,90,'d',1)+T(205,108,'electrons')+L(50,90,50,250)+L(350,90,350,146)+G(350,160,'μA')+L(350,174,350,250)
  +L(50,210,186,210)+G(200,210,'V')+L(214,210,350,210)+P('M50 250H140')+cell(144,250)+cell(162,250)+P('M170 250H220')+R(220,240,56,20)+T(248,255,'Comm.')+L(276,250,350,250)+dot(50,210)+dot(350,210)+T(158,282,'Variable battery')+T(120,44,'Evacuated tube'))
F['ledsym']=svg(240,120,'Circuit symbol of an LED',
  L(20,75,95,75)+f'<path class="s f" d="M95 52V98L135 75z"/>'+L(135,52,135,98)+L(135,75,215,75)+L(118,46,140,18,'',1)+L(134,48,156,20,'',1)+T(24,66,'Anode +','start')+T(216,66,'Cathode −','end'))
def sine(x,y,w,a,n): 
    q=w/(2*n); return P(f'M{x} {y}'+''.join(f'q{q/2} {(-2*a if i%2==0 else 2*a)} {q} 0' for i in range(2*n)),'c')
def hw(x,y,w,a,n,full):
    q=w/(2*n); return P(f'M{x} {y}'+''.join((f'q{q/2} {-2*a} {q} 0' if (i%2==0 or full) else f'h{q}') for i in range(2*n)),'c2')
def waves(y,full): return (L(40,y,400,y,'',1)+sine(45,y,320,20,3)+T(36,y-22,'Input','start')+T(408,y+4,'t','start')+L(40,y+80,400,y+80,'',1)+hw(45,y+80,320,20,3,full)+T(36,y+46,'Output','start')+T(408,y+84,'t','start'))
F['halfwave']=svg(430,330,'Half-wave rectifier: circuit and waveforms',
  coil(120,50,6)+coil(160,50,6,side=-1)+L(136,48,136,136)+L(144,48,144,136)+P('M120 50H60V78M60 106V134H120')+G(60,92,'~')+P('M160 50H220')+diode(220,50)+P('M238 50H330V66')+res(330,66,54,1)+P('M330 120V134H160')+T(229,34,'D')+T(350,97,'R<tspan dy="4" font-size="10">L</tspan>','start')+T(168,42,'A')+T(168,152,'B')+T(310,64,'+')+T(310,128,'−')+waves(220,0))
F['fullwave']=svg(430,385,'Full-wave rectifier: circuit and waveforms',
  coil(110,50,9)+coil(150,50,9,side=-1)+L(126,48,126,178)+L(134,48,134,178)+P('M110 50H50V99M50 127V176H110')+G(50,113,'~')+P('M150 50H210')+diode(210,50)+P('M228 50H380V113')+P('M150 176H210')+diode(210,176)+P('M228 176H380V113')+P('M157 113H240')+res(240,113,60)+P('M300 113H380')+dot(380,113)+T(219,34,'D₁')+T(219,204,'D₂')+T(270,98,'R<tspan dy="4" font-size="10">L</tspan>')+T(158,42,'A')+T(158,196,'B')+T(168,107,'C')+T(306,103,'+')+T(234,103,'−')+waves(278,1))
F['zener']=svg(420,210,'Zener diode as a voltage regulator',
  P('M40 50H90')+res(90,50,56)+P('M146 50H340V80')+res(340,80,54,1)+P('M340 134V170H40')+L(230,50,230,96)+'<path class="s f" d="M218 116H242L230 96z"/>'+P('M214 100L218 96H242L246 92')+L(230,116,230,170)+dot(230,50)+dot(230,170)+C(36,50,4)+C(36,170,4)+T(118,34,'R<tspan dy="4" font-size="10">S</tspan>')+T(362,111,'R<tspan dy="4" font-size="10">L</tspan>','start')+T(252,111,'V<tspan dy="4" font-size="10">Z</tspan>','start')+T(36,34,'+')+T(36,194,'−')+T(36,114,'V<tspan dy="4" font-size="10">in</tspan>')+L(180,40,205,40,'',1)+T(192,32,'I')+L(220,62,220,84,'',1)+T(208,78,'I<tspan dy="4" font-size="10">Z</tspan>')+L(280,40,305,40,'',1)+T(292,32,'I<tspan dy="4" font-size="10">L</tspan>'))
F['cb']=svg(420,230,'n-p-n transistor in common base configuration',
  R(110,50,80,60,'f')+R(190,50,30,60)+R(220,50,80,60,'f')+T(150,86,'n',c='h')+T(205,86,'p',c='h')+T(260,86,'n',c='h')+T(150,40,'E')+T(205,40,'B')+T(260,40,'C')+P('M110 80H50V180H112')+cell(120,180).replace('M120 166L120 194','M128 166L128 194').replace('M128 173V187','M120 173V187')+P('M128 180H280')+cell(288,180).replace('M288 166L288 194','M296 166L296 194').replace('M296 173V187','M288 173V187')+P('M296 180H360V80H300')+L(280,180,288,180)+L(205,110,205,180)+dot(205,180)
  +T(124,214,'V<tspan dy="4" font-size="10">EB</tspan>')+T(292,214,'V<tspan dy="4" font-size="10">CB</tspan>')+T(110,162,'−')+T(140,162,'+')+T(278,162,'−')+T(308,162,'+')+L(104,72,66,72,'',1)+T(84,62,'I<tspan dy="4" font-size="10">E</tspan>')+L(352,72,312,72,'',1)+T(334,62,'I<tspan dy="4" font-size="10">C</tspan>')+L(215,160,215,126,'',1)+T(230,146,'I<tspan dy="4" font-size="10">B</tspan>','start'))
