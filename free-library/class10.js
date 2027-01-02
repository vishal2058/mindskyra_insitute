/* /10th/: subject list, PDFs from the admin panel, search, full-screen reader */
(function(){
  /* PDFs come live from the same Firebase database the admin panel manages */
  var PROJECT = 'pdf-learning-portal', KEY = 'AIzaSyDxDxI0dGvINdGDkQ0JlzpRAIFm38_PByQ';
  var BASE = 'https://firestore.googleapis.com/v1/projects/' + PROJECT + '/databases/(default)/documents/';
  var CLASS = '10', CACHE = 'msk10_pdfs3', TTL = 3600e3;
  var SUBJ = [
    { k: 'science-1', n: 'Science 1' }, { k: 'science-2', n: 'Science 2' }, { k: 'maths-1', n: 'Maths 1 (Algebra)' }, { k: 'maths-2', n: 'Maths 2 (Geometry)' },
    { k: 'english', n: 'English' }, { k: 'marathi', n: 'Marathi' }, { k: 'hindi', n: 'Hindi' }, { k: 'sst', n: 'Social Science' }
  ];
  var ARROW = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  /* Notes pages already on this site */
  var LOCAL = [{ id: 'local-gravitation', title: 'Gravitation – Notes, DPP & Important Questions', subject: 'science-1', page: '/free-library/ssc-class-10/science-1-gravitation.html' }];

  var $ = function (id) { return document.getElementById(id); };
  var esc = function (v) { return String(v == null ? '' : v).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var EXTRA = { science: 'Science (general)', math: 'Maths (general)' };
  var info = function (k) { for (var i = 0; i < SUBJ.length; i++) if (SUBJ[i].k === k) return SUBJ[i]; return { k: k, n: EXTRA[k] || k.replace(/[-_]+/g, ' ').replace(/\b\w/g, function (m) { return m.toUpperCase(); }) }; };
  /* The admin panel saves only "science" or "math". Put each PDF under part 1 or part 2: first by words in its title, then by chapter name. */
  var SYL = JSON.parse($('syll').textContent), flat = function (t) { return t.toLowerCase().replace(/&/g, ' and ').replace(/[^a-z0-9]+/g, ' ').replace(/\b(of|the|and|in|to|part|class|10)\b/g, ' ').replace(/s\b/g, '').replace(/\s+/g, ' ').trim(); };
  function place(p) {
    if (/^lang/.test(p.subject)) { var l = p.title.match(/english|marathi|hindi/i); if (l) p.subject = l[0].toLowerCase(); return p; }
    var k = /^math/.test(p.subject) ? 'maths' : /^sci/.test(p.subject) ? 'science' : ''; if (!k || /-[12]$/.test(p.subject)) return p;
    var t = p.title, part = '', m = t.match(k === 'science' ? /science(?:\s*(?:and|&)\s*technology)?[\s\-–:]*(?:part)?[\s\-–:]*(1|2|ii|i)\b/i : /math(?:s|ematics)?[\s\-–:]*(?:part)?[\s\-–:]*(1|2|ii|i)\b/i);
    if (!m && !/organisms/i.test(t)) m = t.match(/\bpart[\s\-–:]*(1|2|ii|i)\b/i);   /* works when "science" is misspelled */
    if (m) part = /^(2|ii)$/i.test(m[1]) ? '2' : '1';
    else if (k === 'maths' && /algebra/i.test(t)) part = '1'; else if (k === 'maths' && /geometry/i.test(t) && !/co-?\s?ordinate/i.test(t)) part = '2';
    if (!part) { var f = ' ' + flat(t) + ' ', best = 0; Object.keys(SYL).forEach(function (s) { if (s.indexOf(k) !== 0) return; SYL[s].forEach(function (c) { var w = flat(c); if (f.indexOf(' ' + w + ' ') > -1 && w.length > best) { best = w.length; part = s.charAt(k.length + 1); } }); }); }
    p.subject = part ? k + '-' + part : k === 'maths' ? 'math' : 'science'; return p;
  }
  var pdfs = [];

  /* Firestore REST value → plain JS */
  function val(v) {
    if (!v) return null;
    if ('stringValue' in v) return v.stringValue;
    if ('integerValue' in v) return String(v.integerValue);
    if ('doubleValue' in v) return String(v.doubleValue);
    if ('mapValue' in v) { var o = {}, f = v.mapValue.fields || {}; for (var k in f) o[k] = val(f[k]); return o; }
    if ('arrayValue' in v) return (v.arrayValue.values || []).map(val);
    return null;
  }
  function norm(x) { return { id: String(x.id || ''), title: String(x.title || 'Untitled'), subject: String(x.subject || 'other').toLowerCase().trim(), cls: String(x.class || x.cls || '10').trim(), url: String(x.url || '') }; }
  function load() {
    return fetch(BASE + 'catalog/pdfs?key=' + KEY).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
      if (d && d.fields && d.fields.list) return val(d.fields.list).map(norm);
      return fetch(BASE + 'pdfs?pageSize=300&key=' + KEY).then(function (r) { if (!r.ok) throw new Error('load'); return r.json(); }).then(function (j) {
        return (j.documents || []).map(function (doc) { var o = val({ mapValue: { fields: doc.fields || {} } }); o.id = doc.name.split('/').pop(); return norm(o); });
      });
    }).then(function (list) {
      list = list.filter(function (p) { return p.url && p.cls === CLASS; }).map(place);
      try { localStorage.setItem(CACHE, JSON.stringify({ at: Date.now(), list: list })); } catch (e) {}
      return list;
    });
  }
  function sorted(list) { return list.slice().sort(function (a, b) { return a.title.localeCompare(b.title, undefined, { numeric: true, sensitivity: 'base' }); }); }

  var now = '', picked = false;   /* the subject that is open, and if the student chose it */
  function keys() { var k = SUBJ.map(function (s) { return s.k; }); pdfs.forEach(function (p) { if (k.indexOf(p.subject) < 0) k.push(p.subject); }); return k; }
  function of(k) { return sorted(pdfs.concat(LOCAL).filter(function (p) { return p.subject === k; })); }
  function render() {
    var K = keys(), h = location.hash.slice(1), old = { science: 'science-1', math: 'maths-1' };
    if (!picked) { if (K.indexOf(h) > -1) now = h; else if (old[h]) now = old[h]; else now = K.filter(function (k) { return of(k).length; })[0] || K[0]; }
    $('tabs').innerHTML = K.map(function (k) { var n = of(k).length; return '<button type="button" class="tab" data-k="' + esc(k) + '" aria-pressed="' + (k === now) + '"><b>' + esc(info(k).n) + '</b><small>' + (n ? n + (n === 1 ? ' item' : ' items') : failed ? 'Not loaded' : loaded ? 'Coming soon' : 'Loading') + '</small></button>'; }).join('');
    var L = of(now);
    $('body').innerHTML = '<h2>' + esc(info(now).n) + '</h2>' + (L.length ? '<div class="rows">' + L.map(function (p, i) {
      var inner = '<span class="n">' + (i + 1) + '</span><span><b>' + esc(p.title) + '</b><small>' + (p.page ? 'Notes, DPP and important questions' : 'PDF, opens full screen') + '</small></span>' + ARROW;
      return p.page ? '<a class="row" href="' + esc(p.page) + '">' + inner + '</a>' : '<button type="button" class="row" data-id="' + esc(p.id) + '">' + inner + '</button>';
    }).join('') + '</div>' : '<p>' + (failed ? 'The list could not load. Check your internet and open this page again.' : loaded ? 'Notes for this subject are being prepared.' : 'Loading the list.') + '</p>');
  }
  var failed = false, loaded = false;
  $('tabs').addEventListener('click', function (e) { var b = e.target.closest('[data-k]'); if (!b) return; now = b.dataset.k; picked = true; history.replaceState(null, '', '#' + now); render(); var t = $('tabs').querySelector('[data-k="' + now + '"]'); if (t) t.focus({ preventScroll: true });
    var y = $('body').getBoundingClientRect().top; if (y > innerHeight * .55) $('body').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); });

  /* search */
  var inp = $('lxSearch'), box = $('lxResults');
  function search() {
    var q = inp.value.toLowerCase().trim(); if (q.length < 2) { box.hidden = true; box.innerHTML = ''; return; }
    var w = q.split(/\s+/), hits = pdfs.concat(LOCAL).filter(function (p) { var h = (p.title + ' ' + info(p.subject).n).toLowerCase(); return w.every(function (x) { return h.indexOf(x) > -1; }); }).slice(0, 8);
    box.hidden = false;
    box.innerHTML = hits.length ? hits.map(function (p) { return '<a href="' + (p.page ? esc(p.page) : '#read-' + esc(p.id)) + '" data-id="' + (p.page ? '' : esc(p.id)) + '"><b>' + esc(p.title) + '</b><span>Class 10 · ' + esc(info(p.subject).n) + '</span></a>'; }).join('') : '<p>No chapter found yet. Try another word — new notes are added regularly.</p>';
  }
  inp.addEventListener('input', search); inp.addEventListener('focus', search);
  document.addEventListener('click', function (e) { if (!e.target.closest('.find')) box.hidden = true; });
  inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') { var a = box.querySelector('a'); if (a) a.click(); } });

  /* reader */
  var rd = $('rd'), cur = null, lastFocus = null, isMobile = matchMedia('(pointer:coarse)').matches;
  function driveId(u) { var m = u.match(/\/d\/([\w-]{20,})/) || u.match(/[?&]id=([\w-]{20,})/); return m && m[1]; }
  function viewUrl(u) { var d = driveId(u); if (d) return 'https://drive.google.com/file/d/' + d + '/preview'; return isMobile ? 'https://docs.google.com/gview?embedded=1&url=' + encodeURIComponent(u) : u + '#view=FitH'; }
  function siblings(p) { return sorted(pdfs.filter(function (x) { return x.subject === p.subject; })); }
  function open(id, push) {
    var p = pdfs.filter(function (x) { return x.id === id; })[0]; if (!p) return;
    cur = p; if (rd.hidden) lastFocus = document.activeElement;
    $('rdT').textContent = p.title; $('rdS').textContent = 'Class 10 · ' + info(p.subject).n;
    var sib = siblings(p), i = sib.indexOf(p);
    $('rdPrev').disabled = i < 1; $('rdNext').disabled = i < 0 || i >= sib.length - 1;
    $('rdPrev').onclick = function () { open(sib[i - 1].id); }; $('rdNext').onclick = function () { open(sib[i + 1].id); };
    var old = $('rdSt').querySelector('iframe'); if (old) old.remove();
    $('rdLd').classList.remove('done');
    var f = document.createElement('iframe'); f.title = p.title; f.allow = 'fullscreen'; f.setAttribute('allowfullscreen', '');
    f.addEventListener('load', function () { $('rdLd').classList.add('done'); }, { once: true });
    setTimeout(function () { $('rdLd').classList.add('done'); }, 15000);
    f.src = viewUrl(p.url); $('rdSt').insertBefore(f, $('rdSt').firstChild);
    rd.hidden = false; document.documentElement.style.overflow = 'hidden'; $('rdClose').focus();
    var h = '#read-' + p.id; if (location.hash !== h) history[push === false ? 'replaceState' : 'pushState'](null, '', h);
  }
  function close(fromHistory) {
    if (rd.hidden) return;
    exitFs(); rd.hidden = true; document.documentElement.style.overflow = '';
    var f = $('rdSt').querySelector('iframe'); if (f) f.remove();
    if (!fromHistory && /^#read-/.test(location.hash)) history.back();
    if (lastFocus) lastFocus.focus();
  }
  function exitFs() { rd.classList.remove('focus'); if (document.fullscreenElement) document.exitFullscreen().catch(function () {}); else if (document.webkitFullscreenElement) document.webkitExitFullscreen(); }
  function toggleFs() {
    if (rd.classList.contains('focus') || document.fullscreenElement) return exitFs();
    rd.classList.add('focus');
    try { if (rd.requestFullscreen) rd.requestFullscreen().catch(function () {}); else if (rd.webkitRequestFullscreen) rd.webkitRequestFullscreen(); } catch (e) {}
  }
  $('rdFs').onclick = toggleFs; $('rdExit').onclick = toggleFs; $('rdClose').onclick = function () { close(); };
  document.addEventListener('fullscreenchange', function () { if (!document.fullscreenElement) rd.classList.remove('focus'); });
  document.addEventListener('keydown', function (e) {
    if (rd.hidden) return;
    if (e.key === 'Escape') { if (rd.classList.contains('focus')) exitFs(); else close(); }
    if (e.key === 'f' || e.key === 'F') toggleFs();
  });
  document.addEventListener('click', function (e) { var b = e.target.closest('[data-id]'); if (b && b.getAttribute('data-id')) { e.preventDefault(); box.hidden = true; open(b.getAttribute('data-id')); } });
  window.addEventListener('popstate', function () { var m = location.hash.match(/^#read-(.+)$/); if (m) open(m[1], false); else close(true); });

  /* start: cached list first (instant), then fresh list */
  function start(list) { pdfs = list; loaded = true; render(); var m = location.hash.match(/^#read-(.+)$/); if (m) { if (rd.hidden) open(m[1], false); } }
  var cached = null; try { var c = JSON.parse(localStorage.getItem(CACHE)); if (c && c.list) { cached = c; start(c.list); } } catch (e) {}
  if (!cached || Date.now() - cached.at > TTL) load().then(start).catch(function () { if (!cached) { pdfs = []; failed = true; render(); } });
})();
