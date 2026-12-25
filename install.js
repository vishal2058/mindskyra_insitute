/* MindSkyra – "Install app" button + service worker registration (shared by all public pages) */
(function () {
  var v = document.createElement('script'); v.src = '/visitors.js'; v.async = true; document.head.appendChild(v);
  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function () { navigator.serviceWorker.register('/sw.js').catch(function () {}); });
  }
  var standalone = window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true;
  if (standalone) return;                                   // already running as the app

  var ua = navigator.userAgent;
  var isIOS = /iphone|ipad|ipod/i.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var deferred = null, KEY = 'msk-install-dismissed';
  function dismissedRecently() { try { return Date.now() - (+localStorage.getItem(KEY) || 0) < 7 * 864e5; } catch (e) { return false; } }

  var css = '.msk-inst{position:fixed;left:16px;bottom:24px;z-index:330;display:none;align-items:center;gap:10px;max-width:calc(100% - 120px);' +
    'padding:8px 8px 8px 10px;border-radius:999px;background:#0f1235;color:#fff;font:600 14px/1.2 "Plus Jakarta Sans",system-ui,sans-serif;' +
    'box-shadow:0 12px 30px rgba(15,18,53,.35);border:1px solid rgba(255,255,255,.12);animation:mskIn .4s ease}' +
    '.msk-inst img{width:30px;height:30px;border-radius:50%;background:#fff;padding:2px;flex:none}' +
    '.msk-inst button{font:inherit;border:0;cursor:pointer}' +
    '.msk-inst .go{background:linear-gradient(135deg,#7c3aed,#6d28d9);color:#fff;padding:9px 14px;border-radius:999px;white-space:nowrap}' +
    '.msk-inst .x{background:transparent;color:#a5a8c8;font-size:18px;padding:0 6px;line-height:1}' +
    '.msk-inst .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
    '@media(max-width:860px){.msk-inst{bottom:84px}}' +
    '@keyframes mskIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}' +
    '.msk-ios{position:fixed;inset:0;z-index:1000;background:rgba(5,6,30,.55);display:none;align-items:flex-end;justify-content:center;padding:16px}' +
    '.msk-ios div{background:#fff;color:#1f2350;border-radius:20px;padding:22px;max-width:380px;width:100%;font:15px/1.5 "Plus Jakarta Sans",system-ui,sans-serif;text-align:center}' +
    '.msk-ios b{display:block;font-size:18px;margin-bottom:6px;color:#0f1235}.msk-ios ol{text-align:left;margin:10px 0 14px 20px}' +
    '.msk-ios button{border:0;background:#6d28d9;color:#fff;font-weight:700;padding:11px 20px;border-radius:12px;cursor:pointer}';

  function build() {
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    var bar = document.createElement('div'); bar.className = 'msk-inst'; bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', 'Install the MindSkyra app');
    bar.innerHTML = '<img src="/assets/logo-mark-160.png" alt=""><span class="t">MindSkyra app · works offline</span>' +
      '<button class="go" type="button">Install</button><button class="x" type="button" aria-label="Not now">×</button>';
    document.body.appendChild(bar);
    var tip = document.createElement('div'); tip.className = 'msk-ios';
    tip.innerHTML = '<div><b>Install MindSkyra on your iPhone</b>Open this page in <b style="display:inline;font-size:inherit">Safari</b>, then:<ol><li>Tap the <b style="display:inline;font-size:inherit">Share</b> button (square with an arrow)</li><li>Choose <b style="display:inline;font-size:inherit">Add to Home Screen</b></li><li>Tap <b style="display:inline;font-size:inherit">Add</b></li></ol><button type="button">Got it</button></div>';
    document.body.appendChild(tip);
    tip.addEventListener('click', function (e) { if (e.target === tip || e.target.tagName === 'BUTTON') tip.style.display = 'none'; });
    bar.querySelector('.x').onclick = function () { bar.style.display = 'none'; try { localStorage.setItem(KEY, Date.now()); } catch (e) {} };
    bar.querySelector('.go').onclick = install;
    return bar;
  }
  var bar;
  function show() {
    if (!bar) bar = build();
    bar.style.display = 'flex';
    document.querySelectorAll('[data-install]').forEach(function (b) { b.hidden = false; });
  }
  function install() {
    if (deferred) {
      deferred.prompt();
      deferred.userChoice.then(function () { deferred = null; if (bar) bar.style.display = 'none'; });
    } else if (isIOS) {
      if (!bar) bar = build();
      document.querySelector('.msk-ios').style.display = 'flex';
    } else {
      alert('To install: open the browser menu (⋮) and tap “Install app” or “Add to Home screen”.');
    }
  }
  window.mskInstall = install;   // for any extra "Install app" buttons: onclick="mskInstall()"

  window.addEventListener('beforeinstallprompt', function (e) {
    e.preventDefault(); deferred = e;
    if (!dismissedRecently()) show(); else document.querySelectorAll('[data-install]').forEach(function (b) { b.hidden = false; });
  });
  window.addEventListener('appinstalled', function () {
    deferred = null; if (bar) bar.style.display = 'none';
    document.querySelectorAll('[data-install]').forEach(function (b) { b.hidden = true; });
  });
  if (isIOS && !dismissedRecently()) {
    document.addEventListener('DOMContentLoaded', function () { setTimeout(show, 2500); });
  }
})();
