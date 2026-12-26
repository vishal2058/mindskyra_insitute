/* /12th/ dashboard: chapter search, PDFs from the admin panel, full-screen reader */
(function(){
  /* PDFs come live from the same Firebase database the admin panel manages */
  var PROJECT = 'pdf-learning-portal', KEY = 'AIzaSyDxDxI0dGvINdGDkQ0JlzpRAIFm38_PByQ';
  var BASE = 'https://firestore.googleapis.com/v1/projects/' + PROJECT + '/databases/(default)/documents/';
  var CLASS = '12', CACHE = 'msk12_pdfs', TTL = 3600e3;
  var SUBJ = { physics: 'Physics', chemistry: 'Chemistry', math: 'Maths', biology: 'Biology', english: 'English' };
  var LOCAL = JSON.parse(document.getElementById('idx').textContent).map(function (c) { return { title: c[0], page: c[1], subject: c[2], meta: c[3] }; });
  var $ = function (id) { return document.getElementById(id); };
  var esc = function (v) { return String(v == null ? '' : v).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var info = function (k) { return { n: SUBJ[k] || k.replace(/[-_]+/g, ' ').replace(/\b\w/g, function (m) { return m.toUpperCase(); }) }; };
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
  function norm(x) { return { id: String(x.id || ''), title: String(x.title || 'Untitled'), subject: String(x.subject || 'other').toLowerCase().trim().replace(/^math.*/, 'math').replace(/^phy.*/, 'physics').replace(/^chem.*/, 'chemistry').replace(/^bio.*/, 'biology'), cls: (String(x.class || x.cls || '').match(/\d+/) || [''])[0], url: String(x.url || '') }; }
  function load() {
    return fetch(BASE + 'catalog/pdfs?key=' + KEY).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
      if (d && d.fields && d.fields.list) return val(d.fields.list).map(norm);
      return fetch(BASE + 'pdfs?pageSize=300&key=' + KEY).then(function (r) { if (!r.ok) throw new Error('load'); return r.json(); }).then(function (j) {
        return (j.documents || []).map(function (doc) { var o = val({ mapValue: { fields: doc.fields || {} } }); o.id = doc.name.split('/').pop(); return norm(o); });
      });
    }).then(function (list) {
      list = list.filter(function (p) { return p.url && p.cls === CLASS; });
      try { localStorage.setItem(CACHE, JSON.stringify({ at: Date.now(), list: list })); } catch (e) {}
      return list;
    });
  }
  function sorted(list) { return list.slice().sort(function (a, b) { return (a.o || 999) - (b.o || 999) || a.title.localeCompare(b.title, undefined, { numeric: true, sensitivity: 'base' }); }); }

  /* PDFs added in the admin panel appear under the chapters, grouped by subject */
  function render() {
    var keys = Object.keys(SUBJ); pdfs.forEach(function (p) { if (keys.indexOf(p.subject) < 0) keys.push(p.subject); });
    $('pdfs').innerHTML = keys.map(function (k) {
      var items = sorted(pdfs.filter(function (p) { return p.subject === k; })); if (!items.length) return '';
      return '<section class="sec" id="' + esc(k) + '-pdf"><h2>' + esc(info(k).n) + ' PDF notes</h2><p>Tap to read full screen.</p><ol class="chs c3">' + items.map(function (p) {
        return '<li><button type="button" class="g" data-id="' + esc(p.id) + '"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zM14 3v5h5M9 13h6M9 17h4"/></svg></span><span><b>' + esc(p.title) + '</b><small>PDF notes</small></span></button></li>'; }).join('') + '</ol></section>';
    }).join('');
  }

  /* search */
  var inp = $('lxSearch'), box = $('lxResults');
  function search() {
    var q = inp.value.toLowerCase().trim(); if (q.length < 2) { box.hidden = true; box.innerHTML = ''; return; }
    var w = q.split(/\s+/), hits = pdfs.concat(LOCAL).filter(function (p) { var h = (p.title + ' ' + info(p.subject).n).toLowerCase(); return w.every(function (x) { return h.indexOf(x) > -1; }); }).slice(0, 8);
    box.hidden = false;
    box.innerHTML = hits.length ? hits.map(function (p) { return '<a href="' + (p.page ? esc(p.page) : '#read-' + esc(p.id)) + '" data-id="' + (p.page ? '' : esc(p.id)) + '"><b>' + esc(p.title) + '</b><span>' + esc(info(p.subject).n) + (p.meta ? ', ' + esc(p.meta) : '') + '</span></a>'; }).join('') : '<p>No chapter found. Try another word.</p>';
  }
  inp.addEventListener('input', search); inp.addEventListener('focus', function () { search(); if (innerWidth < 900) inp.parentNode.scrollIntoView({ block: 'start' }); });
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
    $('rdT').textContent = p.title; $('rdS').textContent = 'Class 12 ' + info(p.subject).n;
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
  function start(list) { pdfs = list; render(); var m = location.hash.match(/^#read-(.+)$/); if (m) { if (rd.hidden) open(m[1], false); } else if (!jumped && location.hash.length > 1) { var el = $(location.hash.slice(1)); if (el) { jumped = true; el.scrollIntoView(); } } }
  var jumped = false;
  var cached = null; try { var c = JSON.parse(localStorage.getItem(CACHE)); if (c && c.list) { cached = c; start(c.list); } } catch (e) {}
  if (!cached) start([]);
  if (!cached || Date.now() - cached.at > TTL) load().then(start).catch(function () {  });
})();
