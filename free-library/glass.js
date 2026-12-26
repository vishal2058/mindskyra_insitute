/* Board Hacks pages: theme, question filters, show / hide answers, sharing */
function toggleTheme(){var d=document.documentElement,t=d.getAttribute('data-theme')==='dark'?'light':'dark';d.setAttribute('data-theme',t);try{localStorage.setItem('msk-theme',t)}catch(e){}}
(function(){
  var D=document,$$=function(s,r){return [].slice.call((r||D).querySelectorAll(s))};

  /* filters */
  var qs=$$('.q'),bs=$$('.bar [data-f]'),tg=D.getElementById('tg'),cnt=D.getElementById('cnt');
  function shown(){return qs.filter(function(q){return !q.classList.contains('none')})}
  function lab(){if(!tg)return;var v=shown(),o=v.some(function(q){return q.open});tg.textContent=o?'Hide answers':'Show answers';cnt.textContent=v.length+(v.length===1?' question':' questions')}
  function filt(f,jump){
    bs.forEach(function(b){var on=b.dataset.f===f;b.setAttribute('aria-pressed',on);if(on&&jump){var w=b.parentNode;w.scrollTo({left:b.offsetLeft-w.offsetLeft-18,behavior:'smooth'})}});
    qs.forEach(function(q){q.classList.toggle('none',!(f==='all'||q.dataset.k===f||(f==='exp'&&q.dataset.x)))});
    $$('.qsec').forEach(function(s){s.classList.toggle('none',!s.querySelector('.q:not(.none)'))});lab();
    if(jump){var t=D.getElementById('list'),y=t.getBoundingClientRect().top+scrollY-D.querySelector('.bar').offsetHeight-66;if(scrollY>y)scrollTo({top:y,behavior:'instant'})}
  }
  bs.forEach(function(b){b.onclick=function(){filt(b.dataset.f,true)}});
  if(tg)tg.onclick=function(){var o=tg.textContent.indexOf('Show')===0;shown().forEach(function(q){q.open=o});lab()};
  qs.forEach(function(q){q.addEventListener('toggle',lab)});
  function go(){var h=location.hash.slice(1);if(!h||!bs.length)return;if(h==='expected'){filt('exp');D.getElementById('list').scrollIntoView();return}
    var q=D.getElementById(h);if(q&&q.classList.contains('q')){if(q.classList.contains('none'))filt('all');q.open=true;q.scrollIntoView({behavior:'instant'})}}
  addEventListener('hashchange',go);go();addEventListener('load',go);if(tg)lab();
  addEventListener('beforeprint',function(){qs.forEach(function(q){q.open=true})});

  /* sharing */
  var bar=D.querySelector('.acts'),sheet,tm;
  function toast(t){var x=D.querySelector('.toast')||D.body.appendChild(D.createElement('div'));x.className='toast';x.setAttribute('role','status');x.textContent=t;clearTimeout(tm);tm=setTimeout(function(){x.remove()},3600)}
  function copy(u){
    if(navigator.clipboard&&isSecureContext)return navigator.clipboard.writeText(u).then(function(){return true},function(){return old(u)});
    return Promise.resolve(old(u))}
  function old(u){var t=D.createElement('textarea');t.value=u;t.style.cssText='position:fixed;opacity:0';(sheet&&sheet.open?sheet:D.body).appendChild(t);t.select();var ok=false;try{ok=D.execCommand('copy')}catch(e){}t.remove();return ok}
  function openSheet(h){if(!sheet){sheet=D.createElement('dialog');sheet.className='sheet';D.body.appendChild(sheet);sheet.addEventListener('click',function(e){if(e.target===sheet||e.target.closest('.xx'))sheet.close()})}
    sheet.innerHTML='<button class="xx" type="button" aria-label="Close">×</button>'+h;if(!sheet.open)sheet.showModal()}
  function wa(s){return 'https://wa.me/?text='+encodeURIComponent(s.t+'\n'+s.u)}
  function copied(s){copy(s.u).then(function(ok){if(ok)toast('Link copied');else openSheet('<h2>Copy this link</h2><p></p>'),sheet.querySelector('p').textContent=s.u})}
  /* Instagram has no web share link. Phones: hand the ready story image to the share menu. Elsewhere: save image + copied link. */
  function insta(s){
    var ck=copy(s.u);
    fetch(s.i).then(function(r){if(!r.ok)throw 0;return r.blob()}).then(function(b){
      var f=new File([b],s.i.split('/').pop(),{type:'image/jpeg'});
      if(navigator.canShare&&navigator.canShare({files:[f]})&&matchMedia('(pointer:coarse)').matches){toast('Link copied. Choose Instagram, then paste the link.');return navigator.share({files:[f]})}
      throw 0}).catch(function(e){if(e&&e.name==='AbortError')return;ck.then(function(ok){
        openSheet('<h2>Share on Instagram</h2><p>'+(ok?'The page link is copied. ':'')+'Save this picture, add it to your story or post, then paste the link as a sticker.</p><img src="'+s.i+'" alt="Story picture for this page" width="150" height="267"><div class="acts" style="grid-template-columns:1fr 1fr"><a class="act g" href="'+s.i+'" download>Save picture</a><a class="act g" href="https://www.instagram.com/" target="_blank" rel="noopener">Open Instagram</a></div>')})})}
  function data(q){var s={u:bar.dataset.u,t:bar.dataset.t,i:bar.dataset.i};if(q){s.u+='#'+q.id;s.t=q.querySelector('.no').dataset.t}return s}
  D.addEventListener('click',function(e){
    var b=e.target.closest('[data-s]');if(!b||!bar)return;var q=b.closest('.q')||(sheet&&sheet.contains(b)?sheet._q:null),s=data(q),k=b.dataset.s;
    if(k==='wa')return; e.preventDefault();
    if(k==='ig')insta(s);if(k==='cp')copied(s);
    if(k==='q'){var ic=function(n){return bar.querySelector('[data-s='+n+']').innerHTML};
      openSheet('<h2>Share this question</h2><p></p><div class="acts" style="grid-template-columns:repeat(3,minmax(0,1fr))"><a class="act g" target="_blank" rel="noopener" data-s="wa">'+ic('wa')+'</a><button class="act g" type="button" data-s="ig">'+ic('ig')+'</button><button class="act g" type="button" data-s="cp">'+ic('cp')+'</button></div>');
      sheet._q=q;sheet.querySelector('p').textContent=s.t;sheet.querySelector('[data-s=wa]').href=wa(s)}
  });
})();
