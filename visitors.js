/* MindSkyra – tells the admin dashboard how many people are on the website now.
   Sends only a random id and the page address: no name, phone or location.
   One small save every 2 minutes while the page is open and visible, at most 30 per page. */
(function () {
  if (window.__mskVisit || navigator.webdriver && !window.__mskTest) return;
  window.__mskVisit = true;
  if (!/(^|\.)mindskyra\.com$/.test(location.hostname) && !window.__mskTest) return;   // live site only
  if (/bot|crawl|spider|lighthouse/i.test(navigator.userAgent)) return;

  var DB = 'projects/mind-skyra-institute/databases/(default)/documents';
  var URL = 'https://firestore.googleapis.com/v1/' + DB + ':commit?key=AIzaSyB5TTCXCD74IUeLmM7bynlgCUvcmcM6rTw';
  var id = '', left = 30, last = 0, timer;
  try { id = localStorage.getItem('msk-visitor') || ''; } catch (e) {}
  if (!/^[a-z0-9]{20}$/.test(id)) {
    id = '';
    var r = crypto.getRandomValues(new Uint8Array(20));
    for (var i = 0; i < 20; i++) id += 'abcdefghijklmnopqrstuvwxyz0123456789'[r[i] % 36];
    try { localStorage.setItem('msk-visitor', id); } catch (e) {}
  }
  function stop() { left = 0; clearInterval(timer); }
  function ping() {
    if (left <= 0 || document.hidden || Date.now() - last < 110000) return;
    left--; last = Date.now();
    fetch(URL, { method: 'POST', body: JSON.stringify({ writes: [{
      update: { name: DB + '/webVisitors/' + id, fields: { page: { stringValue: location.pathname.slice(0, 200) } } },
      updateTransforms: [{ fieldPath: 'seen', setToServerValue: 'REQUEST_TIME' }]
    }] }) }).then(function (res) { if (!res.ok) stop(); }).catch(function () {});
  }
  timer = setInterval(ping, 120000);
  document.addEventListener('visibilitychange', ping);
  ping();
})();
