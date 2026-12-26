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
F['ydse']=svg(430,240,"Geometry of Young's double slit experiment",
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

# ───────── Chemistry ─────────
import re as _re
from math import cos, sin, pi
_SUP = {'⁺': '+', '⁻': '−'}
def sub(t):
    """H2SO4 -> H<sub>2</sub>SO<sub>4</sub> as SVG tspans; digits after a letter or ')' go down."""
    out = ''; 
    for m in _re.finditer(r'(?<=[A-Za-z\)])(\d+)|(.)', t):
        if m[1]: out += f'<tspan dy="4" font-size="10">{m[1]}</tspan><tspan dy="-4">\u200b</tspan>'
        else: out += m[2].replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    return out
def tw(t): return sum(4 if c in 'il.,()=–' else 6.2 if c.isdigit() else 9.2 if c.isupper() else 7.2 for c in t)
def ringpts(cx, cy, r=26): return [(cx + r*sin(k*pi/3), cy - r*cos(k*pi/3)) for k in range(6)]
def ring(cx, cy, spec):
    kind, subs = spec[0], dict(s.split('=', 1) for s in spec[1:].split(',') if s); p = ringpts(cx, cy)
    b = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + 'z'; s = P(b)
    def dbl(i, j): 
        (x1, y1), (x2, y2) = p[i], p[j]; f = lambda x, y: (cx + (x-cx)*.78, cy + (y-cy)*.78); a, c = f(x1, y1), f(x2, y2); m = .1
        return L(round(a[0]+(c[0]-a[0])*m, 1), round(a[1]+(c[1]-a[1])*m, 1), round(c[0]-(c[0]-a[0])*m, 1), round(c[1]-(c[1]-a[1])*m, 1))
    if kind == 'r': s += dbl(0, 1) + dbl(2, 3) + dbl(4, 5)
    if kind == 'e': s += dbl(1, 2)
    if kind == 'q':
        s += dbl(1, 2) + dbl(4, 5)
        for k, d in ((0, -1), (3, 1)): s += L(cx-2.5, p[k][1], cx-2.5, p[k][1]+d*14) + L(cx+2.5, p[k][1], cx+2.5, p[k][1]+d*14) + T(cx, p[k][1]+d*20+(5 if d > 0 else 0)+(4 if d > 0 else 0), 'O')
    for k, lab in subs.items():
        k = int(k)-1; x, y = p[k]; ux, uy = (x-cx)/26, (y-cy)/26; s += L(round(x, 1), round(y, 1), round(x+ux*13, 1), round(y+uy*13, 1)); X, Y = x+ux*17, y+uy*17
        an = 'middle' if k in (0, 3) else 'start' if k in (1, 2) else 'end'
        if k in (4, 5):   # written back to front on the left side
            lab = {'NO2': 'O2N', 'OH': 'HO', 'Br': 'Br'}.get(lab, lab)
        off = -len(_re.split(r'(?=[A-Z–])', lab)) * 0
        if k == 0 and len(lab) > 3: s += T(cx-5, Y-1, sub(lab), 'start')
        elif k == 3 and len(lab) > 3: s += T(cx-5, Y+11, sub(lab), 'start')
        else: s += T(round(X, 1), round(Y + (11 if k == 3 else -1 if k == 0 else 5), 1), sub(lab), an)
    return s
def ringw(spec):
    subs = dict(s.split('=', 1) for s in spec[1:].split(',') if s); l = r = 26
    for k, lab in subs.items():
        w = tw(lab)
        if k in '23': r = max(r, 40 + w)
        elif k in '56': l = max(l, 40 + w)
        else: 
            if len(lab) > 3: r = max(r, w + (22 if len(lab) > 9 else 0))
            else: l = max(l, w/2); r = max(r, w/2)
    return l, r
def rx(a):
    x, s, cy = 6, '', 66
    for it in [i.strip() for i in a.split(';')]:
        if it.startswith('>'):
            t, b = (it[1:].split('|') + [''])[:2]; w = max(tw(t.strip()), tw(b.strip()), 34) + 16
            s += L(x+4, cy, x+w-4, cy, '', 1) + T(x+w/2, cy-8, sub(t.strip()), c='sm') + T(x+w/2, cy+18, sub(b.strip()), c='sm'); x += w + 8
        elif _re.match(r'^[rceq](\d=|$)', it): l, r = ringw(it); s += ring(x+l, cy, it); x += l + r + 10
        elif it == '+': s += T(x+6, cy+5, '+'); x += 20
        else: w = tw(it)*(1.14 if len(it) > 14 else 1) + 14; s += T(x+4, cy+5, sub(it), 'start'); x += w + 6
    w = round(x + 4); h = 134 if '4=' in a or 'q' in a.split(';') else 106
    return f'<div class="bq-rx"><svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Structural equation"><defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="currentColor"/></marker></defs>{s}</svg></div>'
def small(w, h, s, name): return f'<div class="bq-rx"><svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{name}">{s}</svg></div>'
def _bond(x1, y1, x2, y2, d):
    if not d: return L(x1, y1, x2, y2)
    dx, dy = (0, 2.5) if y1 == y2 else (2.5, 0); return L(x1-dx, y1-dy, x2-dx, y2-dy) + L(x1+dx, y1+dy, x2+dx, y2+dy)
def _centre(cx, cy, X, le, ri, to, bo):
    s = T(cx, cy+5, X)
    if le: s += _bond(cx-12, cy, cx-34, cy, 0) + T(cx-38, cy+5, le, 'end')
    if ri: d = ri.startswith('='); s += _bond(cx+12, cy, cx+34, cy, d) + T(cx+38, cy+5, ri.lstrip('='), 'start')
    if to: s += _bond(cx, cy-12, cx, cy-32, to.endswith('=')) + T(cx, cy-37, to.rstrip('='))
    if bo: s += _bond(cx, cy+12, cx, cy+32, bo.endswith('=')) + T(cx, cy+47, bo.rstrip('='))
    return s
def acid(a):
    X, le, ri, to, bo = a.split('|'); return small(210, 124, _centre(95, 60, X, le, ri, to, bo), 'Structure of the acid')
def acid2(a):
    X, le, mid, ri = a.split('|')
    return small(300, 124, _centre(80, 60, X, le, '', 'O=', 'O=') + _centre(210, 60, X, '', ri, 'O=', 'O=') + L(92, 60, 122, 60) + T(145, 65, mid) + L(168, 60, 198, 60), 'Structure of peroxydisulphuric acid')
def orb(a):
    x, s = 8, ''; note = ''
    for part in a.split(';'):
        if part.startswith('#'): note = part[1:]; continue
        name, bx = part.split('='); bx = bx.split(','); w = 26*len(bx)
        for i, b in enumerate(bx):
            s += f'<rect class="s{" t" if b == "x" else ""}" x="{x+26*i}" y="26" width="26" height="30"/>' + T(x+26*i+13, 47, {'ud': '↑↓', 'u': '↑', 'x': '↑↓', 'o': ''}[b], c='kc' if b == 'x' else '')
        s += T(x+w/2, 18, name); x += w + 14
    W = max(x, round(tw(note)*.92) + 16); return small(W, 82, s + T(8, 75, note, 'start', 'kc sm'), 'Orbital diagram')
def fis(a):
    p = a.split('|'); rg = p[0] == 'ring'; rows = p[1:-1]; h = 34; x = 90; n = len(rows); y0 = 34 if not rg else 24
    s = ('' if rg else T(x, 18, sub(p[0]))) + T(x+(0), y0 + h*n + 14, sub(p[-1]))
    ys = [y0 + h*i + 10 for i in range(n)]
    s += L(x, ys[0] - (22 if not rg else 0), x, y0 + h*n)
    for y, r in zip(ys, rows):
        l, q = r.split(','); s += L(x-26, y, x+26, y) + T(x-30, y+5, l, 'end') + (T(x+30, y+5, q, 'start') if q else '')
    if rg: s += P(f'M{x} {ys[0]}V{ys[0]-14}H{x+84}V{(ys[0]+ys[-1])/2-10}M{x+84} {(ys[0]+ys[-1])/2+10}V{ys[-1]}H{x+26}') + T(x+84, (ys[0]+ys[-1])/2+5, 'O')
    return small(210, y0 + h*n + 26, s, 'Fischer projection')
CALL = {'rx': rx, 'acid': acid, 'acid2': acid2, 'orb': orb, 'fis': fis}

F['she'] = svg(400, 300, 'Standard hydrogen electrode',
  '<path class="t" d="M90 180H270V270H90z"/>' + P('M90 130V270H270V130') + P('M160 40V232H200V40M160 90H110') + L(180, 30, 180, 205) + R(168, 205, 24, 20, 'f b') + L(180, 30, 230, 30) + P('M70 90H108', '', 1)
  + ''.join(C(x, y, 3) for x, y in ((150, 222), (143, 206), (152, 192), (210, 224), (217, 208), (209, 194)))
  + T(66, 86, 'H₂ gas', 'end') + T(66, 102, '1 atm', 'end') + T(236, 34, 'Copper wire', 'start') + L(200, 70, 286, 70) + T(290, 74, 'Glass jacket', 'start') + L(192, 215, 286, 200) + T(290, 196, 'Platinum plate', 'start') + T(290, 211, 'coated with', 'start') + T(290, 226, 'platinum black', 'start') + L(250, 250, 286, 255) + T(290, 259, '1 M H⁺ solution', 'start')).replace('x="66"', 'x="68"')
F['lead'] = svg(460, 256, 'Lead accumulator (lead storage cell)',
  '<path class="t" d="M70 110H290V230H70z"/>' + P('M70 70V230H290V70') + ''.join(R(x, 90, 14, 120, 'f') for x in (100, 180, 246)) + ''.join(f'<rect x="{x}" y="90" width="14" height="120" fill="currentColor" opacity=".75"/>' for x in (136, 214)) + P('M107 90V56H253V90M187 90V56') + P('M143 90V36H221V90')
  + L(143, 36, 100, 36) + L(253, 56, 300, 56) + T(94, 41, 'Anode (−)', 'end') + T(304, 60, 'Cathode (+)', 'start') + L(260, 130, 306, 120) + T(310, 124, 'Lead plates packed', 'start') + T(310, 139, 'with PbO₂', 'start') + L(221, 195, 306, 175) + T(310, 179, 'Lead plates packed', 'start') + T(310, 194, 'with spongy lead', 'start') + L(275, 222, 306, 224) + T(310, 228, '38% H₂SO₄', 'start'))
F['fuel'] = svg(420, 280, 'H₂–O₂ fuel cell',
  '<path class="t" d="M150 80H270V230H150z"/>' + P('M110 60H310V230H110z') + ''.join(f'<rect x="{x}" y="70" width="16" height="160" class="s f"/>' for x in (140, 264)) + L(148, 70, 148, 30) + L(272, 70, 272, 30) + L(148, 30, 190, 30) + L(230, 30, 272, 30) + R(190, 20, 40, 20, 'w') + T(210, 34, 'Load', c='sm') + L(154, 22, 182, 22, '', 1)
  + L(50, 100, 134, 100, '', 1) + T(46, 104, 'H₂', 'end') + L(370, 100, 286, 100, '', 1) + T(374, 104, 'O₂', 'start') + L(134, 210, 60, 210, '', 1) + T(56, 206, 'H₂O', 'end') + T(56, 221, '(steam)', 'end', 'sm') + T(210, 140, 'Hot aqueous') + T(210, 156, 'KOH') + L(240, 185, 180, 185, '', 1) + T(210, 202, 'OH⁻')
  + T(120, 256, 'Anode: porous carbon', c='sm') + T(300, 256, 'Cathode: porous carbon', c='sm') + T(120, 270, 'with Pt', c='sm') + T(300, 270, 'with Pt', c='sm') + T(133, 54, '−') + T(288, 54, '+'))
def _oct(cx, labs, t):
    pos = {'t': (0, -62), 'b': (0, 62), 'ul': (-52, -22), 'ur': (52, -22), 'dl': (-52, 26), 'dr': (52, 26)}; s = P(f'M{cx-52} -22L{cx+52} -22 {cx+52} 26 {cx-52} 26z', 'd').replace('M', 'M')
    for k, (dx, dy) in pos.items():
        cl = labs[k] == 'Cl'; s += L(cx + dx*.2, dy*.2, cx + dx*.86, dy*.86, 'c2' if cl else '') + T(cx + dx*1.05, dy + (-4 if dy < 0 else 14), labs[k], 'middle' if dx == 0 else ('end' if dx < 0 else 'start'), 'kc2 h' if cl else '')
    return s + '<circle cx="%d" cy="0" r="13" class="s bg"/>' % cx + T(cx, 5, 'Co') + T(cx, 100, t, c='h')
F['cistrans'] = svg(420, 200, 'cis and trans isomers of [Co(NH₃)₄Cl₂]⁺', '<g transform="translate(0,84)">' + _oct(105, dict(t='Cl', b='NH₃', ul='NH₃', ur='Cl', dl='NH₃', dr='NH₃'), 'cis') + _oct(315, dict(t='Cl', b='Cl', ul='NH₃', ur='NH₃', dl='NH₃', dr='NH₃'), 'trans') + '</g>')
def _tet(cx, m):
    s = T(cx, 85, 'C*') + L(cx, 70, cx, 44) + T(cx, 38, 'H')
    s += f'<path fill="currentColor" d="M{cx-m*8} 90L{cx-m*36} 108 {cx-m*30} 115z"/>' + ''.join(L(cx + m*(9+4.5*i), 90 + 3*i - (1+i*.7), cx + m*(7+4.5*i), 90 + 3*i + (1+i*.7)) for i in range(7)) + L(cx, 92, cx, 122)
    return s + T(cx - m*40, 124, 'CH₃', 'end' if m > 0 else 'start') + T(cx + m*44, 120, 'Cl', 'start' if m > 0 else 'end') + T(cx, 138, 'C₂H₅')
F['chiral'] = svg(400, 160, 'Enantiomers of 2-chlorobutane (C* is the chiral carbon)', _tet(100, 1) + _tet(300, -1) + L(200, 20, 200, 145, 'd') + T(200, 14, 'mirror', c='sm'))
F['sn2'] = svg(460, 130, 'SN2 mechanism: back-side attack and inversion',
  T(18, 65, 'HO⁻') + L(38, 60, 62, 60, 'c', 1) + T(92, 65, 'C') + L(100, 60, 122, 60) + T(134, 65, 'Br') + L(90, 50, 84, 28) + L(86, 66, 68, 84) + L(92, 70, 92, 92) + T(82, 22, 'H') + T(60, 96, 'H') + T(94, 108, 'H') + L(150, 60, 178, 60, '', 1)
  + T(202, 65, 'HO') + L(214, 60, 232, 60, 'd') + T(242, 65, 'C') + L(252, 60, 270, 60, 'd') + T(282, 65, 'Br') + L(242, 50, 242, 28) + L(238, 68, 228, 86) + L(247, 68, 257, 86) + T(242, 22, 'H') + T(224, 100, 'H') + T(262, 100, 'H') + T(194, 24, 'δ−', c='sm') + T(292, 24, 'δ−', c='sm') + T(242, 124, 'transition state', c='sm') + L(300, 60, 328, 60, '', 1)
  + T(348, 65, 'HO') + L(360, 60, 380, 60) + T(388, 65, 'C') + L(391, 50, 397, 28) + L(394, 66, 412, 84) + L(388, 70, 388, 92) + T(399, 22, 'H') + T(420, 96, 'H') + T(386, 108, 'H') + T(424, 65, '+ Br⁻', 'start'))
F['isoprene'] = svg(300, 130, 'cis-Isoprene unit in natural rubber',
  T(120, 80, 'C') + T(180, 80, 'C') + L(130, 73, 170, 73) + L(130, 78, 170, 78) + L(114, 68, 92, 48) + T(80, 44, 'CH₃') + L(186, 68, 208, 48) + T(216, 44, 'H') + L(114, 84, 92, 104) + T(76, 116, 'CH₂') + L(186, 84, 208, 104) + T(222, 116, 'CH₂') + L(60, 112, 34, 112) + L(238, 112, 264, 112) + T(24, 116, '–') + T(280, 122, 'n') + P('M44 30H36V124H44M258 30H266V124H258'))
_c = [(150 + 44*sin(2*pi*k/7), 70 - 44*cos(2*pi*k/7)) for k in range(7)]
F['capro'] = svg(300, 150, 'ε-Caprolactam', P('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in _c) + 'z') + f'<circle cx="{_c[0][0]:.1f}" cy="{_c[0][1]:.1f}" r="13" class="bg"/>' + T(150, 31, 'NH') + L(round(_c[1][0], 1)-1, round(_c[1][1], 1)-2, round(_c[1][0], 1)+17, round(_c[1][1], 1)-16) + L(round(_c[1][0], 1)+2, round(_c[1][1], 1)+2, round(_c[1][0], 1)+20, round(_c[1][1], 1)-12) + T(212, 32, 'O') + T(150, 140, 'C₆H₁₁NO', c='sm'))


# ───────── Mathematics ─────────
class _B:
    def __init__(s, v): s.v = bool(v)
    def __invert__(s): return _B(not s.v)
    def __and__(s, o): return _B(s.v and o.v)
    def __or__(s, o): return _B(s.v or o.v)
    def __rshift__(s, o): return _B((not s.v) or o.v)
    def __xor__(s, o): return _B(s.v == o.v)
def tt(a):
    """truth table:  tt:pq;~p;p>>q   (>> implies, ^ iff)"""
    from itertools import product
    vs, *ex = a.split(';'); show = lambda e: e.replace('>>', ' → ').replace('^', ' ↔ ').replace('&', ' ∧ ').replace('|', ' ∨ ').replace('~', '∼')
    rows = ''
    for c in product([True, False], repeat=len(vs)):
        env = {v: _B(x) for v, x in zip(vs, c)}; vals = list(c) + [eval(e, {}, env).v for e in ex]
        rows += '<tr>' + ''.join('<td>' + ('T' if x else 'F') + '</td>' for x in vals) + '</tr>'
    return '<div class="bq-tw"><table class="tt"><thead><tr>' + ''.join(f'<th>{show(e)}</th>' for e in list(vs) + ex) + f'</tr></thead><tbody>{rows}</tbody></table></div>'
def lpp(a):
    """graph of a linear programming problem:  a,b,c,l|g ; ... # corner points # axis length"""
    cons, corners, M = a.split('#'); M = float(M); cons = [(float(p), float(q), float(r), k) for p, q, r, k in (c.split(',') for c in cons.split(';'))]
    W = 230; X = lambda x: 40 + x/M*W; Y = lambda y: 20 + W - y/M*W
    poly = [(0, 0), (M, 0), (M, M), (0, M)]
    for p, q, r, k in cons:
        f = lambda P_: (r - p*P_[0] - q*P_[1]) * (1 if k == 'l' else -1); out = []
        for i, A in enumerate(poly):
            B_ = poly[i-1]; fa, fb = f(A), f(B_)
            if (fa >= 0) != (fb >= 0): s = fb/(fb-fa); out.append((B_[0]+s*(A[0]-B_[0]), B_[1]+s*(A[1]-B_[1])))
            if fa >= 0: out.append(A)
        poly = out
    s = '<path class="t" d="M' + 'L'.join(f'{X(x):.1f} {Y(y):.1f}' for x, y in poly) + 'z"/>' + L(40, 20+W, 40+W+14, 20+W, '', 1) + L(40, 20+W, 40, 8, '', 1)
    for p, q, r, k in cons:
        pts = []
        if q: pts += [(x, (r-p*x)/q) for x in (0, M) if 0 <= (r-p*x)/q <= M]
        if p: pts += [((r-q*y)/p, y) for y in (0, M) if 0 <= (r-q*y)/p <= M]
        pts = sorted(set((round(x, 6), round(y, 6)) for x, y in pts))
        if len(pts) > 1: s += L(round(X(pts[0][0]), 1), round(Y(pts[0][1]), 1), round(X(pts[-1][0]), 1), round(Y(pts[-1][1]), 1), 'c')
    for c in corners.split(';'):
        lf = c.startswith('<'); x, y = map(float, c.lstrip('<').split(',')); g = lambda v: f'{v:g}'
        lab = f'({g(x)}, {g(y)})'; s += dot(round(X(x), 1), round(Y(y), 1)) + (T(round(X(x), 1), 20+W+17, lab, c='sm') if y == 0 else T(round(X(x)-9, 1), round(Y(y)+5, 1), lab, 'end', 'sm') if lf else T(round(X(x)+8, 1), round(Y(y)-6, 1), lab, 'start', 'sm'))
    return small(330, 20+W+26, s + T(40+W+22, 24+W, 'X') + T(28, 14, 'Y'), 'Graph of the feasible region')
CALL.update(tt=tt, lpp=lpp)

def ckt(a):
    """switching circuit:  branches in parallel, switches in series:  S₁′,S₂;S₁,S₃′"""
    br = [b.split(',') for b in a.split(';')]; n = max(map(len, br)); w = 70 + 92*n; x0, x1 = 34, 34 + 24 + 92*n; H = 50*len(br); s = ''
    for i, b in enumerate(br):
        y = 34 + 50*i; step = (x1 - x0)/len(b); x = x0
        for k, sw in enumerate(b):
            c = x0 + step*(k + .5); s += L(round(x, 1), y, round(c-16, 1), y) + dot(round(c-16, 1), y) + L(round(c-16, 1), y, round(c+13, 1), y-13) + dot(round(c+16, 1), y) + T(round(c, 1), y-17, sw); x = c + 16
        s += L(round(x, 1), y, x1, y)
    s += L(x0, 34, x0, 34 + 50*(len(br)-1)) + L(x1, 34, x1, 34 + 50*(len(br)-1)); m = 34 + 25*(len(br)-1); b = 34 + H + 6
    s += L(x0, m, 14, m) + L(14, m, 14, b) + L(x1, m, x1+20, m) + L(x1+20, m, x1+20, b); c = (14 + x1 + 20)/2; lx, bx = round(c-34, 1), round(c+34, 1)
    s += L(14, b, lx-10, b) + f'<circle class="l" cx="{lx}" cy="{b}" r="10" style="fill:none;stroke:currentColor;stroke-width:1.6"/>' + L(lx-7, b-7, lx+7, b+7) + L(lx-7, b+7, lx+7, b-7) + T(lx, b+27, 'Lamp L', c='sm') + L(lx+10, b, bx-4, b) + L(bx-4, b-11, bx-4, b+11) + L(bx+4, b-6, bx+4, b+6, 'b') + T(bx, b+27, 'Battery', c='sm') + L(bx+4, b, x1+20, b)
    return small(round(x1 + 34), round(b + 36), s, 'Switching circuit')
def area(a):
    """shaded region:  xmin,xmax,ymin,ymax # top ; bottom ; extra curves (x* = vertical line) # from,to"""
    import math
    R_, cs, lim = a.split('#'); x0, x1, y0, y1 = map(float, R_.split(',')); p, q = (float(eval(v)) for v in lim.split(',')); u = min(230/(x1-x0), 210/(y1-y0)); W, H = u*(x1-x0), u*(y1-y0)
    X = lambda x: 14 + u*(x-x0); Y = lambda y: 14 + H - u*(y-y0); env = dict(sqrt=lambda v: math.sqrt(max(v, 0)), sin=math.sin, x=0)
    f = lambda e, x: eval(e.split('@')[0], {}, {**env, 'x': x}); cs = cs.split(';'); N = 80; pts = [p + (q-p)*i/N for i in range(N+1)]
    d = [(X(x), Y(f(cs[0], x))) for x in pts] + [(X(x), Y(f(cs[1], x))) for x in reversed(pts)]
    s = '<path class="t" d="M' + 'L'.join(f'{i:.1f} {j:.1f}' for i, j in d) + 'z"/>' + L(round(X(x0), 1), round(Y(0), 1), round(X(x1)+6, 1), round(Y(0), 1), '', 1) + L(round(X(0), 1), round(Y(y0), 1), round(X(0), 1), round(Y(y1)-4, 1), '', 1)
    for e in cs:
        if e == '0': continue
        if e.startswith('x*='): v = float(e[3:]); s += L(round(X(v), 1), round(Y(y0), 1), round(X(v), 1), round(Y(y1), 1), 'c'); continue
        dom = None
        if '@' in e: e, dom = e.split('@'); dom = tuple(map(float, dom.split(':')))
        l, r = dom or (x0, x1); seg = []; run = []
        for i in range(161):
            x = l + (r-l)*i/160; y = f(e, x)
            if y0 <= y <= y1: run.append((X(x), Y(y)))
            elif run: seg.append(run); run = []
        for g in seg + [run]:
            if len(g) > 1: s += '<path style="fill:none;stroke:currentColor;stroke-width:2" d="M' + 'L'.join(f'{i:.1f} {j:.1f}' for i, j in g) + '"/>'
    return small(round(W + 44), round(H + 34), s + T(round(X(x1)+16, 1), round(Y(0)+5, 1), 'X') + T(round(X(0)-10, 1), 16, 'Y') + T(round(X(0)-8, 1), round(Y(0)+15, 1), 'O', c='sm'), 'Sketch of the shaded region')
CALL.update(ckt=ckt, area=area)


# ───────── Physics: expected papers 6 to 10 ─────────
def _cv(pts, c=''): return P('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), c)
def _sig(x0, top, base, xs, w): return [(x0, base)] + [(x, base - (base-top)*(1-2.718281828**(-(x-x0)/w))) for x in range(int(x0)+2, xs, 4)]
F['pcfreq'] = svg(420, 270, 'Photocurrent against potential for three frequencies (same intensity)',
    L(30, 220, 405, 220, '', 1) + L(200, 235, 200, 20, '', 1) + ''.join(_cv(_sig(x, 80, 220, 385, w), 'c') + T(x, 238, n, c='sm') + dot(x, 220) for x, w, n in ((70, 48, '−V₃'), (110, 38, '−V₂'), (150, 28, '−V₁')))
    + T(108, 122, 'ν₃', c='sm') + T(128, 160, 'ν₂', c='sm') + T(182, 176, 'ν₁', c='sm') + T(300, 68, 'Saturation current', c='sm') + T(300, 108, 'ν₃ > ν₂ > ν₁', c='sm') + T(210, 26, 'Photocurrent', 'start', 'sm') + T(400, 258, 'Accelerating potential', 'end', 'sm') + T(40, 258, 'Retarding', 'start', 'sm'))
F['outchar'] = svg(420, 280, 'Output characteristics in common emitter mode',
    ''.join(_cv([(50, 230)] + [(50+k, 230 - (h + k*.03)*(1-2.718281828**(-k/14))) for k in range(3, 300, 4)], 'c') + T(356, 226-h, n, 'start', 'sm') for h, n in ((36, '20 μA'), (72, '40 μA'), (108, '60 μA'), (144, '80 μA')))
    + L(50, 224, 350, 222, 'd') + T(356, 218, 'I_B = 0'.replace('_B', '<tspan dy="4" font-size="10">B</tspan>').replace(' = 0', '<tspan dy="-4"> = 0</tspan>'), 'start', 'sm') + L(50, 230, 385, 230, '', 1) + L(50, 230, 50, 30, '', 1) + L(96, 60, 96, 230, 'd') + T(92, 52, 'Saturation', c='sm') + T(220, 52, 'Active region', c='sm') + T(220, 252, 'Cut-off region (below I = 0 line)'.replace(' (below I = 0 line)', ''), c='sm') + T(385, 252, 'V (CE), volt', 'end', 'sm') + T(14, 24, 'I (C), mA', 'start', 'sm'))
F['divider'] = svg(420, 250, 'Potentiometer as a voltage divider',
    cell(200, 40) + L(40, 40, 200, 40) + L(208, 40, 380, 40) + L(40, 40, 40, 120) + L(380, 40, 380, 120) + P('M40 120H380', 'b') + dot(40, 120) + dot(380, 120) + T(28, 124, 'A') + T(394, 124, 'B') + L(240, 176, 240, 124, 'c', 1) + T(254, 146, 'Jockey C', 'start', 'sm') + L(40, 120, 40, 200) + L(240, 176, 240, 200)
    + dot(40, 200) + dot(240, 200) + T(140, 205, 'Output V') + L(108, 200, 52, 200, 'd') + L(172, 200, 228, 200, 'd') + T(204, 22, 'V₀') + T(140, 110, 'l') + T(310, 110, 'Wire AB, length L', c='sm') + T(140, 236, 'V = (l / L) × V₀'))
F['conical'] = svg(340, 280, 'Conical pendulum: forces on the bob',
    L(110, 24, 230, 24, 'b') + L(170, 24, 170, 210, 'd') + L(170, 24, 262, 210, 'c') + '<ellipse class="s d" cx="170" cy="210" rx="92" ry="22"/>' + C(262, 210, 9, 't') + L(262, 219, 262, 264, '', 1) + T(274, 262, 'mg', 'start') + L(258, 202, 226, 137, '', 1) + T(238, 134, 'T₀', 'start') + P('M170 64A40 40 0 0 1 187.7 59.9') + T(184, 84, 'θ') + T(160, 118, 'h', 'end') + T(212, 206, 'r') + T(212, 84, 'L', 'start') + T(158, 20, 'S', 'end') + dot(170, 24))
F['banking'] = svg(420, 260, 'Forces on a vehicle on a banked road (maximum speed: friction acts down the slope)',
    P('M40 220H380L380 84z', 't') + P('M96 220A56 56 0 0 0 92 199') + T(112, 212, 'θ') + '<g transform="translate(225 146) rotate(-21.8)"><rect class="s w" x="-34" y="-30" width="68" height="24"/><circle class="s w" cx="-20" cy="-5" r="6"/><circle class="s w" cx="20" cy="-5" r="6"/></g>'
    + L(216, 126, 182, 41, 'c', 1) + T(172, 40, 'N', 'end') + L(216, 126, 216, 206, '', 1) + T(224, 200, 'mg', 'start') + L(190, 142, 120, 170, 'c', 1) + T(112, 160, 'fₛ', 'end') + T(300, 246, 'Horizontal', c='sm') + T(60, 60, 'Centre of the', 'start', 'sm') + T(60, 76, 'circle is this way', 'start', 'sm') + L(100, 92, 50, 92, '', 1))
def _pv(pts): return [(x, y) for x, y in pts]
def _carnot():
    g = 1.4; X = lambda v: 50 + v*62; Y = lambda p: 240 - p*33; iso = lambda K, a, b: [(X(a+(b-a)*i/30), Y(K/(a+(b-a)*i/30))) for i in range(31)]; adi = lambda K, a, b: [(X(a+(b-a)*i/30), Y(K/(a+(b-a)*i/30)**g)) for i in range(31)]
    VA, VB, KH = .95, 2.0, 5.9; TH, TC = KH, KH/1.45; f = (TH/TC)**(1/(g-1)); VC, VD = VB*f, VA*f
    ab = iso(TH, VA, VB); bc = adi(TH*VB**(g-1), VB, VC); cd = iso(TC, VC, VD); da = adi(TH*VA**(g-1), VD, VA); al = ab + bc + cd + da
    lab = ''.join(dot(round(x, 1), round(y, 1)) + T(round(x+dx, 1), round(y+dy, 1), n) for (x, y), n, dx, dy in ((ab[0], 'A', -12, -2), (bc[0], 'B', 12, -4), (cd[0], 'C', 12, -4), (da[0], 'D', -10, 16)))
    return '<path class="t" d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in al) + 'z"/>' + _cv(ab, 'c') + _cv(bc) + _cv(cd, 'c') + _cv(da) + lab + T(round(ab[15][0]+12, 1), round(ab[15][1]-10, 1), 'T (hot), heat in', 'start', 'sm') + T(round(cd[12][0], 1), round(cd[12][1]+24, 1), 'T (cold), heat out', 'middle', 'sm')
F['carnot'] = svg(400, 270, 'p–V diagram of a Carnot cycle', _carnot() + L(50, 240, 385, 240, '', 1) + L(50, 240, 50, 16, '', 1) + T(38, 24, 'p') + T(384, 258, 'V'))
def _bb(T_, X, Y):
    from math import exp
    return [(X(l), Y(1e3/(l**5*(exp(14.388e3/(l*1e3*T_/1e3))-1)))) for l in [.25 + .03*i for i in range(110)]]
def _bbc():
    from math import exp
    f = lambda l, T_: 1/(l**5*(exp(14388/(l*T_))-1)); m = f(2898/2000, 2000); X = lambda l: 46 + l*92; Y = lambda v: 226 - v/m*180; s = ''
    for T_, n in ((2000, 'T₃'), (1750, 'T₂'), (1500, 'T₁')):
        pk = 2898/T_; s += _cv([(X(.3+.03*i), Y(f(.3+.03*i, T_))) for i in range(112)], 'c') + T(round(X(pk)+4, 1), round(Y(f(pk, T_))-6, 1), n, 'start') + dot(round(X(pk), 1), round(Y(f(pk, T_)), 1))
    s += P('M' + 'L'.join(f'{X(2898/T_):.1f} {Y(f(2898/T_, T_)):.1f}' for T_ in (2000, 1900, 1800, 1700, 1600, 1500, 1300)), 'd')
    return s
F['bbcurve'] = svg(420, 270, 'Energy distribution in black body radiation at three temperatures', _bbc() + L(46, 226, 405, 226, '', 1) + L(46, 226, 46, 16, '', 1) + T(400, 250, 'Wavelength λ', 'end', 'sm') + T(56, 22, 'Emissive power', 'start', 'sm') + T(300, 70, 'T₃ > T₂ > T₁'))
F['ceamp'] = svg(460, 270, 'n-p-n transistor amplifier in common emitter mode',
    C(220, 120, 24, 'w') + L(210, 104, 210, 136, 'b') + L(210, 112, 232, 98) + L(210, 128, 232, 142, '', 1) + T(186, 112, 'B', c='sm') + T(242, 96, 'C', 'start', 'sm') + T(242, 152, 'E', 'start', 'sm') + L(232, 98, 232, 60) + L(232, 60, 330, 60) + L(232, 142, 232, 220) + L(60, 220, 420, 220) + dot(232, 220)
    + L(120, 120, 210, 120) + res(120, 120, 0) * 0 + C(70, 150, 13, 'w') + P('M62 150q4 -9 8 0t8 0') + T(48, 154, 'vᵢ', 'end') + L(70, 137, 70, 120) + L(70, 120, 120, 120) + L(70, 163, 70, 186) + L(60, 186, 80, 186) + L(65, 194, 75, 194, 'b') + L(70, 194, 70, 220) + T(88, 194, 'V (BB)', 'start', 'sm')
    + res(330, 60, 50) + L(380, 60, 410, 60) + T(355, 42, 'R (L)', c='sm') + L(410, 60, 410, 128) + L(400, 128, 420, 128) + L(405, 136, 415, 136, 'b') + L(410, 136, 410, 220) + T(424, 136, 'V (CC)', 'start', 'sm') + dot(290, 60) + L(290, 60, 290, 96) + dot(290, 96) + T(290, 144, 'Output', c='sm') + T(290, 160, 'v₀', c='sm') + L(290, 180, 290, 220) + dot(290, 180) + dot(290, 220))

# ───────── Chemistry: expected papers 6 to 10 ─────────
F['ea'] = svg(440, 280, 'Potential energy barrier, with and without a catalyst',
    P('M60 170H100C160 170 160 50 215 50S280 215 330 215H385', 'c') + P('M100 170C165 170 165 108 215 108S282 215 330 215', 'd') + L(50, 240, 410, 240, '', 1) + L(50, 240, 50, 20, '', 1) + T(410, 262, 'Progress of reaction', 'end', 'sm') + T(58, 24, 'Potential energy', 'start', 'sm')
    + T(82, 190, 'Reactants', c='sm') + T(360, 206, 'Products', c='sm') + L(100, 170, 290, 170, 'd') + T(215, 38, 'Activated complex', c='sm') + L(215, 168, 215, 116, '', 1) + T(222, 142, 'with catalyst', 'start', 'sm') + L(132, 168, 132, 52, '', 1) + L(125, 50, 205, 50, 'd') + T(126, 96, 'Eₐ without', 'end', 'sm') + T(126, 111, 'catalyst', 'end', 'sm'))
F['cfo'] = svg(460, 250, 'Splitting of d orbitals in an octahedral field',
    ''.join(L(24+22*i, 190, 42+22*i, 190, 'b') for i in range(5)) + ''.join(L(160+22*i, 130, 178+22*i, 130, 'b') for i in range(5)) + ''.join(L(316+24*i, 60, 336+24*i, 60, 'b') for i in range(2)) + ''.join(L(304+24*i, 172, 324+24*i, 172, 'b') for i in range(3))
    + L(134, 190, 158, 130, 'd') + L(270, 130, 314, 60, 'd') + L(270, 130, 302, 172, 'd') + L(272, 130, 392, 130, 'd') + T(78, 210, 'Free metal ion', c='sm') + T(78, 226, '(equal energy)', c='sm') + T(214, 154, 'Average energy', c='sm') + T(214, 170, 'in ligand field', c='sm') + T(338, 44, 'e_g'.replace('_g', '<tspan dy="4" font-size="10">g</tspan>')) + T(339, 194, 't<tspan dy="4" font-size="10">2g</tspan>')
    + L(400, 168, 400, 64, '', 1) + L(400, 64, 400, 168, '', 1) + T(410, 118, 'Δ<tspan dy="4" font-size="10">o</tspan>', 'start') + T(352, 88, '+0.6 Δ<tspan dy="4" font-size="10">o</tspan>', 'middle', 'sm') + T(350, 154, '−0.4 Δ<tspan dy="4" font-size="10">o</tspan>', 'middle', 'sm') + L(12, 230, 12, 24, '', 1) + T(20, 26, 'Energy', 'start', 'sm'))
F['drycell'] = svg(420, 270, 'Dry cell (Leclanché cell)',
    P('M110 60V240H230V60', 'b') + '<path class="t" d="M124 70H216V228H124z"/>' + '<path class="s w" d="M146 84H194V214H146z"/>' + R(160, 36, 20, 164, 'f') + R(154, 24, 32, 12, 'w') + L(110, 60, 158, 60) + L(182, 60, 230, 60)
    + ''.join(L(x, y, 262, z) + T(266, z+4, t, 'start', 'sm') for x, y, z, t in ((186, 30, 30, 'Metal cap (+)'), (180, 70, 66, 'Graphite rod (cathode)'), (188, 120, 108, 'Paste of MnO₂ and carbon'), (208, 160, 150, 'Moist paste of NH₄Cl, ZnCl₂'), (230, 205, 200, 'Zinc container (anode, −)'))) + T(170, 60, '', c='sm'))
F['daniell'] = svg(460, 290, 'Daniell cell',
    ''.join(f'<path class="t" d="M{x} 170H{x+120}V250H{x}z"/>' + P(f'M{x} 120V250H{x+120}V120') for x in (60, 280)) + R(90, 90, 16, 130, 'f') + R(354, 90, 16, 130, 'f') + P('M150 215V100H310V215M166 215V116H294V215') + T(230, 90, 'Salt bridge', c='sm') + L(98, 90, 98, 40) + L(362, 90, 362, 40) + L(98, 40, 214, 40) + L(246, 40, 362, 40) + C(230, 40, 16, 'w') + T(230, 45, 'V')
    + L(130, 28, 190, 28, '', 1) + T(160, 20, 'e⁻', c='sm') + T(84, 112, 'Zn', 'end') + T(378, 112, 'Cu', 'start') + T(84, 74, '−', 'end') + T(378, 74, '+', 'start') + T(120, 268, 'ZnSO₄ (1 M), anode', c='sm') + T(340, 268, 'CuSO₄ (1 M), cathode', c='sm'))
def _sq(cx, a, t): return ''.join(L(round(cx+dx*.2, 1), round(80+dy*.2, 1), round(cx+dx*.8, 1), round(80+dy*.8, 1)) + T(cx+dx, 80+dy+5, l, 'end' if dx < 0 else 'start') for (dx, dy), l in zip(((-44, -40), (44, -40), (-44, 40), (44, 40)), a)) + T(cx, 85, 'Pt') + T(cx, 158, t, c='h')
F['ptiso'] = svg(400, 170, 'cis and trans isomers of [Pt(NH₃)₂Cl₂]', _sq(105, ('H₃N', 'Cl', 'H₃N', 'Cl'), 'cis') + _sq(295, ('H₃N', 'Cl', 'Cl', 'NH₃'), 'trans'))
