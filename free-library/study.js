/* Free Study Resources: day / night, the three section tabs, chapter search */
function toggleTheme(){var d=document.documentElement,t=d.getAttribute('data-theme')==='dark'?'light':'dark';d.setAttribute('data-theme',t);try{localStorage.setItem('msk-theme',t)}catch(e){}}
(function(){
  var D=document,tabs=[].slice.call(D.querySelectorAll('.tabs [role=tab]')),ids=tabs.map(function(t){return t.getAttribute('aria-controls')});
  function show(id){tabs.forEach(function(t){var on=t.getAttribute('aria-controls')===id;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;D.getElementById(t.getAttribute('aria-controls')).classList.toggle('on',on)})}
  if(tabs.length){
    var fromHash=function(){var h=location.hash.slice(1);show(ids.indexOf(h)>-1?h:ids[0])};
    D.documentElement.classList.add('js');fromHash();addEventListener('hashchange',fromHash);
    tabs.forEach(function(t,i){
      t.addEventListener('click',function(e){e.preventDefault();history.replaceState(null,'','#'+ids[i]);show(ids[i])});
      t.addEventListener('keydown',function(e){var s=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(e.key===' '){e.preventDefault();t.click()}if(s){var n=tabs[(i+s+tabs.length)%tabs.length];n.focus();n.click()}});
    });
  }
  /* chapter search on the first page (the Class 12 and Class 10 pages have their own, with PDFs) */
  var data=D.getElementById('findIdx'),inp=D.getElementById('lxSearch'),box=D.getElementById('lxResults');
  if(!data||!inp)return;var L=JSON.parse(data.textContent);
  function go(){var q=inp.value.toLowerCase().trim();box.textContent='';if(q.length<2){box.hidden=true;return}
    var w=q.split(/\s+/),hit=L.filter(function(c){var h=(c[0]+' '+c[2]).toLowerCase();return w.every(function(x){return h.indexOf(x)>-1})}).slice(0,8);
    hit.forEach(function(c){var a=D.createElement('a'),b=D.createElement('b'),s=D.createElement('span');a.href=c[1];b.textContent=c[0];s.textContent=c[2];a.append(b,s);box.append(a)});
    if(!hit.length){var p=D.createElement('p');p.textContent='No chapter found. Try another word.';box.append(p)}box.hidden=false}
  inp.addEventListener('input',go);inp.addEventListener('focus',go);
  D.addEventListener('click',function(e){if(!e.target.closest('.find'))box.hidden=true});
  inp.addEventListener('keydown',function(e){if(e.key==='Enter'){var a=box.querySelector('a');if(a)a.click()}if(e.key==='Escape')box.hidden=true});
})();
