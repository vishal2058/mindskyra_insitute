/* MindSkyra Free Library — instant-check PYQ practice. Progress stays in this browser only. */
(function () {
  var root = document.querySelector('[data-practice]');
  if (!root) return;
  var KEY = 'msk-pyq-' + root.getAttribute('data-practice');
  var cards = [].slice.call(document.querySelectorAll('.qc'));
  var total = cards.length;
  var saved = {};
  try { saved = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { saved = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch (e) {} }

  var GOOD = ['Correct! Nicely done.', 'Right answer ✓ Keep going.', 'Spot on! 🎯', 'Perfect — you’ve got this.', 'Correct! Your concept is clear.'];
  var SOFT = ['Not this time — and that’s okay.', 'Close! Many students pick this one.', 'Good attempt. Read the quick explanation 👇', 'No worries — this is how we learn.'];
  function pick(a, n) { return a[n % a.length]; }

  function show(card, chosen, quiet) {
    var a = +card.dataset.a, btns = card.querySelectorAll('.opt');
    btns.forEach(function (b, i) {
      b.disabled = true;
      b.classList.toggle('right', i === a);
      b.classList.toggle('wrong', i === chosen && i !== a);
      b.setAttribute('aria-pressed', i === chosen ? 'true' : 'false');
    });
    var ok = chosen === a;
    card.classList.add('done'); card.classList.toggle('ok', ok); card.classList.toggle('bad', !ok);
    var n = +card.dataset.n;
    card.querySelector('.msg').textContent = ok ? pick(GOOD, n) : pick(SOFT, n);
    var ca = card.querySelector('.ca');
    if (ca) ca.innerHTML = ok ? '' : '<span class="cal">Correct answer</span><span class="cab">' + 'ABCD'[a] + '</span><span class="cat">' + btns[a].querySelector('.ot').innerHTML + '</span>';
    if (!quiet && !ok) card.querySelector('.fb').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }
  function clear(card) {
    card.classList.remove('done', 'ok', 'bad');
    card.querySelectorAll('.opt').forEach(function (b) { b.disabled = false; b.classList.remove('right', 'wrong'); b.setAttribute('aria-pressed', 'false'); });
  }

  function update() {
    var att = 0, cor = 0;
    cards.forEach(function (c) { var id = c.id; if (id in saved) { att++; if (saved[id] === +c.dataset.a) cor++; } });
    document.getElementById('pAtt').textContent = att;
    document.getElementById('pCor').textContent = cor;
    document.getElementById('pAcc').textContent = att ? Math.round(cor * 100 / att) + '%' : '—';
    document.getElementById('pG').style.width = (cor * 100 / total) + '%';
    document.getElementById('pR').style.width = ((att - cor) * 100 / total) + '%';
    var anyBad = false, rows = '';
    document.querySelectorAll('.topic').forEach(function (t) {
      var qs = t.querySelectorAll('.qc'), a = 0, c = 0, bad = 0;
      qs.forEach(function (q) { if (q.id in saved) { a++; if (saved[q.id] === +q.dataset.a) c++; else bad++; } });
      if (bad) anyBad = true;
      t.classList.toggle('nobad', !bad);
      var ts = t.querySelector('.tscore');
      if (a === qs.length) {
        ts.classList.add('show');
        ts.textContent = (c === qs.length ? '🏆 Perfect! ' : c >= qs.length * 0.6 ? '👏 Well done! ' : '🌱 Good start! ') + 'You scored ' + c + ' / ' + qs.length + ' in this topic.' + (bad ? ' Use “Only my mistakes” to revise the ' + bad + ' you missed.' : '');
      } else ts.classList.remove('show');
      var link = document.querySelector('.toc a[href="#' + t.id + '"] small');
      if (link) { link.textContent = c + '/' + qs.length; link.classList.toggle('full', a === qs.length); }
      rows += '<a href="#' + t.id + '"><span>' + t.dataset.title + '</span><b>' + c + '/' + qs.length + '</b></a>';
    });
    var r = document.getElementById('resRows'); if (r) r.innerHTML = rows;
    var big = document.getElementById('resBig'); if (big) big.textContent = cor + ' / ' + total;
    var rm = document.getElementById('resMsg');
    if (rm) rm.textContent = att === 0 ? 'Start with any topic — your score appears here as you go.'
      : att < total ? 'You have attempted ' + att + ' of ' + total + ' questions. Keep going — every question you try makes the next one easier.'
      : cor >= total * 0.8 ? 'Excellent! You are CET-ready for this chapter. Revise the ones you missed once more.'
      : 'All done! Now use “Only my mistakes” and re-read those explanations — that is where marks are gained.';
    var em = document.querySelector('.empty-m'); if (em) em.classList.toggle('show', !anyBad);
  }

  var toastT;
  function toast(t) { var el = document.getElementById('toast'); el.textContent = t; el.classList.add('show'); clearTimeout(toastT); toastT = setTimeout(function () { el.classList.remove('show'); }, 2200); }

  cards.forEach(function (c) {
    if (c.id in saved) show(c, saved[c.id], true);
    c.querySelectorAll('.opt').forEach(function (b, i) {
      b.addEventListener('click', function () {
        if (c.classList.contains('done')) return;
        saved[c.id] = i; save(); show(c, i); update();
        var att = Object.keys(saved).length;
        if (att === 10 || att === 25 || att === 50) toast('🎉 ' + att + ' questions done — great consistency!');
        if (att === total) toast('🏁 Chapter complete! Check your result below.');
      });
    });
    c.querySelector('.again').addEventListener('click', function () { delete saved[c.id]; save(); clear(c); update(); });
  });

  var mb = document.getElementById('mOnly');
  mb.addEventListener('click', function () {
    var on = document.body.classList.toggle('mistakes');
    mb.setAttribute('aria-pressed', on ? 'true' : 'false');
    if (on) { var first = document.querySelector('.qc.bad'); (first || document.querySelector('.empty-m')).scrollIntoView({ behavior: 'smooth', block: 'center' }); }
  });
  document.getElementById('pReset').addEventListener('click', function () {
    if (!Object.keys(saved).length) return toast('Nothing to reset yet — try a question!');
    saved = {}; save(); cards.forEach(clear); update(); toast('Fresh start! Your answers are cleared.');
  });
  window.addEventListener('beforeprint', function () { cards.forEach(function (c) { c.querySelectorAll('.opt')[+c.dataset.a].classList.add('ans'); }); });
  update();
})();
