/* MindSkyra – Christmas theme (temporary)
   ─────────────────────────────────────────
   TO TURN IT OFF:  change  ON = true  to  ON = false.
   It also switches itself off after LAST_DAY (India time).
   To remove it fully, delete the three lines marked CHRISTMAS in index.html. */
(function(){
  var ON = true;
  var LAST_DAY = '2026-12-30';

  if (!ON || Date.now() > Date.parse(LAST_DAY + 'T23:59:59+05:30')) return;
  var root = document.documentElement, self = document.currentScript, hero = self && self.parentNode;
  if (!hero || !hero.classList.contains('hero')) return;
  root.classList.add('xmas');

  function add(parent, cls, html, before){
    var e = document.createElement('div'); e.className = cls; e.innerHTML = html || '';
    parent.insertBefore(e, before || null); return e;
  }
  function deco(parent, cls, html){ var e = add(parent, cls, html); e.setAttribute('aria-hidden','true'); return e; }

  /* forest, garland with fairy lights, pine branch */
  deco(hero, 'xm-land');
  var phone = innerWidth <= 760, step = phone ? 143 : 180, drop = phone ? 62 : 78, bulbs = '';
  var cols = ['#ffd166','#ff5a5f','#7fe3a1','#7cc4ff'];
  for (var x = step/8, i = 0; x < Math.max(innerWidth, screen.width) + step; x += step/4, i++){
    var u = (x % step)/step, y = drop * (.2 + .42 * 4*u*(1-u)) + 6;
    bulbs += '<i style="left:' + Math.round(x) + 'px;top:' + Math.round(y) + 'px;--c:' + cols[i%4] + ';--d:-' + (i*.7%2.6).toFixed(1) + 's"></i>';
  }
  deco(hero, 'xm-garland', bulbs);
  deco(hero, 'xm-branch', '<span class="xm-ball" style="left:13%;top:27%"></span><span class="xm-ball g" style="left:36%;top:60%"></span>');

  /* snowfall: runs only while the section is on screen */
  function snow(box){
    var c = document.createElement('canvas'); c.className = 'xm-snow'; c.setAttribute('aria-hidden','true'); box.appendChild(c);
    var g = c.getContext('2d'), w, h, f = [], raf = 0, last = 0, seen = true;
    var still = matchMedia('(prefers-reduced-motion:reduce)').matches;
    function size(){
      var d = Math.min(devicePixelRatio || 1, 2), nw = box.clientWidth, nh = box.clientHeight;
      if (nw === w && nh === h) return;
      w = nw; h = nh; c.width = w*d; c.height = h*d; g.setTransform(d,0,0,d,0,0);
      var n = Math.min(150, Math.round(w*h/5200)); f = [];
      for (var i = 0; i < n; i++){ var z = Math.random(); f.push({x:Math.random()*w, y:Math.random()*h, r:.8+z*z*3, v:16+z*38, s:Math.random()*6.3, a:.45+z*.45}); }
      draw(0);
    }
    function draw(dt){
      g.clearRect(0,0,w,h); g.fillStyle = '#fff';
      for (var i = 0; i < f.length; i++){ var p = f[i];
        p.s += dt; p.y += p.v*dt; p.x += Math.sin(p.s)*12*dt;
        if (p.y > h+5){ p.y = -5; p.x = Math.random()*w; }
        g.globalAlpha = p.a; g.beginPath(); g.arc(p.x,p.y,p.r,0,6.3); g.fill();
      }
    }
    function tick(t){ draw(Math.min((t-last)/1000, .05)); last = t; raf = requestAnimationFrame(tick); }
    function run(){ cancelAnimationFrame(raf); raf = 0; if (seen && !document.hidden && !still){ last = performance.now(); raf = requestAnimationFrame(tick); } }
    size(); run();
    if (window.ResizeObserver) new ResizeObserver(size).observe(box); else addEventListener('resize', size);
    if (window.IntersectionObserver) new IntersectionObserver(function(e){ seen = e[e.length-1].isIntersecting; run(); }).observe(box);
    document.addEventListener('visibilitychange', run);
  }

  var DEER = '<svg viewBox="0 0 320 300">'
   + '<g fill="none" stroke="#8a5a2b" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M150 92C138 62 118 50 112 22M136 62C120 60 104 54 96 40M124 44C126 32 130 24 138 16"/><path d="M192 90C200 60 222 50 230 22M206 62C222 62 238 54 246 42M220 44C216 32 212 24 206 16"/></g>'
   + '<path d="M66 300C52 220 86 186 150 186C222 186 244 232 236 300Z" fill="#a9682f"/><path d="M128 300C122 250 140 214 174 214C206 214 218 254 212 300Z" fill="#e9c79a"/>'
   + '<path d="M118 116C92 100 74 104 66 116C78 136 100 140 122 134Z" fill="#a9682f"/><path d="M110 119C96 110 84 111 78 117C88 128 100 130 112 128Z" fill="#f0b9a0"/>'
   + '<path d="M222 116C248 100 266 104 274 116C262 136 240 140 218 134Z" fill="#a9682f"/><path d="M230 119C244 110 256 111 262 117C252 128 240 130 228 128Z" fill="#f0b9a0"/>'
   + '<path d="M170 76C212 76 230 104 226 138C222 176 200 196 170 196C140 196 118 176 114 138C110 104 128 76 170 76Z" fill="#bb7738"/>'
   + '<ellipse cx="170" cy="164" rx="37" ry="29" fill="#f1d5ad"/><ellipse cx="170" cy="150" rx="12" ry="8.5" fill="#3a2117"/><ellipse cx="166" cy="147" rx="4" ry="2.4" fill="#8d6b5c"/>'
   + '<g fill="none" stroke="#3a2117" stroke-width="4.5" stroke-linecap="round"><path d="M134 128Q143 116 152 128M188 128Q197 116 206 128"/><path d="M154 169Q170 184 186 169"/></g>'
   + '<g fill="#f08a7c" opacity=".6"><circle cx="128" cy="150" r="9"/><circle cx="212" cy="150" r="9"/></g>'
   + '<path d="M112 188C140 212 202 212 230 188L236 212C202 238 140 238 106 212Z" fill="#c8172b"/><path d="M196 220L226 212L244 276L212 284Z" fill="#a80f22"/><path d="M198 238L231 229M203 256L236 247" stroke="#ffd166" stroke-width="5"/>'
   + '<g><rect x="12" y="232" width="78" height="62" rx="5" fill="#d01c31"/><rect x="6" y="220" width="90" height="19" rx="5" fill="#e5323f"/><path d="M44 220H58V294H44Z" fill="#ffd166"/><path d="M51 220C30 188 14 208 51 220C88 208 72 188 51 220Z" fill="none" stroke="#ffd166" stroke-width="7" stroke-linejoin="round"/></g></svg>';

  document.addEventListener('DOMContentLoaded', function(){
    var h1 = hero.querySelector('h1');
    if (h1) add(h1.parentNode, 'xm-hi', '🎄 Merry Christmas!', h1);
    var next = document.getElementById('about');
    if (next){
      var s = document.createElement('section'); s.className = 'xm-wish'; s.setAttribute('aria-label','Christmas wishes');
      s.innerHTML = '<div class="xm-land" aria-hidden="true"></div><div class="wrap xm-in"><div><h2>Wishing you a<span>Merry Christmas</span></h2><p>Warm wishes to all our students and parents, from everyone at MindSkyra Institute.</p></div><div class="xm-card" aria-hidden="true"><b>Merry<br>Christmas</b>' + DEER + '</div></div>';
      next.parentNode.insertBefore(s, next); snow(s);
    }
    snow(hero);
  });
})();
