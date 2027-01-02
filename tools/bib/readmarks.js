/* The read marks (tools/bib/readmarks.py, STYLE 2-5; notes/proposals/read-flags.md). One file for every page that shows
   calendar entries or links that count them, written beside them as build/read/readmarks-<hash>.js, after idb-keyval
   (window.idbKeyval). The marks are kept in IndexedDB where the browser allows it; every call is guarded, and with
   storage blocked the page works the same, the marks lasting until it is closed. */
(function(){
  'use strict';
  var DWELL=2000, PAST=1000, SHARE=0.6, TALL=0.5;     // on the screen 2 s (six tenths of it, or half the screen); past after 1 s
  var MARKS=new Map(), PAGE=new Map(), FILE=null, FH=null, kv=window.idbKeyval, db=null, kept=false;
  var held=new Set(), pending=new Map(), dropped=new Set(), asked=false, flushT=0, bc=null;
  var holders=[], byId=new Map(), lisById=new Map(), main=document.getElementById('doc')||document.body;
  var panel=null, sum=null, note=null, total=null;
  var me=document.querySelector('script[src*="readmarks-"]'), DIR=me?me.getAttribute('src'):'read/';
  DIR=DIR.slice(0,DIR.lastIndexOf('/')+1);
  var ROOT=DIR.replace(/read\/$/,'');   // the site's root, where the permalinks' resolver is (permalink.py)

  function eid(li){                     // the entry's id: a Names page's 'key~id', a thread's or a place's 't-id'
    var i=li.id||'', k=i.lastIndexOf('~');
    if(k>=0) return i.slice(k+1);
    return i.indexOf('t-')===0?i.slice(2):i;
  }
  function hashOf(id){ return PAGE.has(id)?PAGE.get(id):(FH&&FH.get(id))||''; }
  function unread(id){ var h=hashOf(id); return !!h&&MARKS.get(id)!==h; }
  function changed(id){ var m=MARKS.get(id); return m!==undefined&&m!==hashOf(id); }
  function plain(a){ return a.replace(/^[a-z0-9]+--/,''); }   // the reader's anchors: 'cal--196104'

  // ---------------------------------------------------------------- what counts where (STYLE 4)
  function Holder(el,at){ this.el=el; this.at=at; this.ids=new Set(); this.lis=new Map(); this.via=new Map(); this.n=-1; this.ch=-1; this.span=null; }
  function level(el){
    if(el.tagName==='DIV') return +(el.getAttribute('data-h')||4);
    return +el.tagName.charAt(1)-(el.classList.contains('yh')?0.5:0);
  }
  function fileRange(a){
    if(!FILE||!FILE.c) return null;
    var r=FILE.c[plain(a)]; if(!r) return null;
    var out=[]; for(var i=r[0];i<r[0]+r[1];i++) out.push(FILE.e[i][0]);
    return out;
  }
  function fileGroup(g){
    if(!FILE||!FILE.g||!FILE.g[g]) return null;
    return FILE.g[g].map(function(i){ return FILE.e[i][0]; });
  }
  function setup(){
    var old=new Map(); holders.forEach(function(h){ old.set(h.el,h); });
    holders=[]; byId=new Map(); lisById=new Map(); PAGE=new Map();
    var lis=main.querySelectorAll('li[data-rv]'), own=lis.length>0, byEl=new Map();
    var items=main.querySelectorAll('h1,h2,h3,h4,h5,h6,div.day,li[data-rv]'+(own?'':',a[data-rg]'));
    var stack=[];
    function holder(el,at){ var h=old.get(el)||new Holder(el,at); h.ids=new Set(); h.lis=new Map(); h.via=new Map(); h.n=-1; holders.push(h); byEl.set(el,h); return h; }
    for(var i=0;i<items.length;i++){
      var el=items[i];
      if(el.closest('.rd,#pv')) continue;
      if(el.tagName==='LI'){
        var id=eid(el); PAGE.set(id,el.getAttribute('data-rv'));
        if(!lisById.has(id)) lisById.set(id,[]); lisById.get(id).push(el);
        stack.forEach(function(h){ h.ids.add(id); if(!h.lis.has(id)) h.lis.set(id,el); });
        continue;
      }
      if(el.tagName==='A'){              // an index's link: its group, to the headings above it (no entries here)
        var g=fileGroup(el.getAttribute('data-rg'));
        if(g) stack.forEach(function(h){ g.forEach(function(x){ h.ids.add(x); if(!h.via.has(x)) h.via.set(x,el); }); });
        continue;
      }
      var lv=level(el);
      while(stack.length&&stack[stack.length-1].lv>=lv) stack.pop();
      var at=el.tagName==='DIV'?el.querySelector(':scope>.dh .dn'):el;
      var h=holder(el,at); h.lv=lv; stack.push(h);
    }
    holders.forEach(function(h){            // a calendar heading the file knows: the file's too (a year across its parts)
      var r=h.el.id&&fileRange(h.el.id);
      if(r) r.forEach(function(x){ h.ids.add(x); });
    });
    // the links that count: an index's (data-rg), the calendar's contents (.tocc, by data-id), not its grid of years and months (the owner, Dec. 8, 2026: alternative A)
    [].forEach.call(main.querySelectorAll('a[data-rg],.tocc a[data-id]:not(table.tocg:not(.dayg) a)'),function(a){
      if(a.closest('.rd,#pv')) return;
      var h=old.get(a)||new Holder(a,a), ids=null, rg=a.getAttribute('data-rg'), di=a.getAttribute('data-id');
      h.n=-1;
      h.lis=new Map();
      if(rg) ids=fileGroup(rg);
      else {
        var t=document.getElementById(di), th=t&&byEl.get(t);
        ids=th?Array.from(th.ids):fileRange(di);
        if(th) h.lis=th.lis;
      }
      if(!ids) return;
      h.ids=new Set(ids); h.link=true; h.rg=rg; holders.push(h);
    });
    total=null;                          // the panel's count: the page's entries; an index's, the calendar's
    if(own){ total=new Holder(null,null); PAGE.forEach(function(_,id){ total.ids.add(id); total.lis.set(id,lisById.get(id)[0]); }); }
    else if(FILE){ total=new Holder(null,null); FILE.e.forEach(function(x){ if(x[1]) total.ids.add(x[0]); }); }
    if(total) holders.push(total);
    holders.forEach(function(h){ h.ids.forEach(function(id){ if(!byId.has(id)) byId.set(id,[]); byId.get(id).push(h); }); });
    holders.forEach(count);
    PAGE.forEach(function(_,id){ mark(id); });
    paintAll();
    observeAll();
  }
  function count(h){
    var n=0,c=0;
    h.ids.forEach(function(id){ if(unread(id)){ n++; if(changed(id)) c++; } });
    h.n=n; h.ch=c; h.dirty=true;
  }

  // ---------------------------------------------------------------- where a count goes (STYLE 4)
  function first(h){                   // the first unread entry the count counts, in its order; one the visibility
    var it=h.ids.values(), r, hid=null, li;                    // panel hides only where no other is left
    while(!(r=it.next()).done) if(unread(r.value)){
      li=h.lis.get(r.value);
      if(!li||!li.classList.contains('vh')) return r.value;
      hid=hid||r.value;
    }
    return hid;
  }
  function target(h){                  // its place: on this page; else on the page its link goes to (a person's, a
    var id=first(h); if(!id) return '';                        // thread's, a place's); else its permalink (e.html)
    var li=h.lis.get(id);
    if(li) return '#'+li.id;
    var a=h.rg?h.el:h.via.get(id), rg=a&&a.getAttribute('data-rg');     // (an index's heading: by the link under it)
    if(rg){
      var k=rg.indexOf(':'), fam=rg.slice(0,k), base=(a.getAttribute('href')||'').split('#')[0];
      return base+'#'+(fam==='nm'?rg.slice(k+1)+'~'+id:'t-'+id);
    }
    return ROOT+'e.html#'+id;
  }

  // ---------------------------------------------------------------- painting
  var raf=0;
  function later(){ if(!raf) raf=requestAnimationFrame(function(){ raf=0; paint(); }); }
  function paintAll(){ holders.forEach(function(h){ h.dirty=true; }); paint(); }
  function label(h){
    return h.n.toLocaleString('en-US')+' unread'+(h.ch?', '+h.ch.toLocaleString('en-US')+' changed since read':'');
  }
  function paint(){
    holders.forEach(function(h){
      if(!h.dirty||!h.at) return; h.dirty=false;
      if(h.n>0){
        if(!h.span){
          if(!h.link&&h.at.tagName&&/^H[1-6]$/.test(h.at.tagName)&&!h.at.hasAttribute('data-short'))
            h.at.setAttribute('data-short',h.at.textContent.trim());   // the outline and the wheel keep the heading's words
          h.span=document.createElement('a'); h.span.className='rc';
          if(h.link) h.at.insertAdjacentElement('afterend',h.span); else h.at.appendChild(h.span);
        }
        h.span.textContent=h.n.toLocaleString('en-US'); h.span.title=label(h);
        var go=target(h); if(h.span.getAttribute('href')!==go) h.span.setAttribute('href',go);
        h.span.setAttribute('aria-label',label(h)); h.span.hidden=false;
      } else if(h.span) h.span.hidden=true;
    });
    summary();
  }
  function mark(id){                     // "Changed since read" over each of the entry's li on the page; its permalink
    (lisById.get(id)||[]).forEach(function(li){  // mark full while unread, empty once read (the owner, Dec. 8, 2026)
      var u=unread(id);
      [].forEach.call(li.querySelectorAll('a.pl'),function(a){ var g=u?'\u25a0':'\u25a1'; if(a.textContent!==g) a.textContent=g; });
      var c=changed(id), l=li.querySelector(':scope>.rcl');
      if(c&&!l){ l=document.createElement('span'); l.className='rcl'; l.textContent='Changed since read'; li.appendChild(l); }
      else if(!c&&l) l.remove();
    });
  }
  function fmt(n){ return n.toLocaleString('en-US'); }
  function summary(){
    if(!sum) return;
    if(!total){ sum.textContent=''; return; }
    var own=PAGE.size>0;
    var go=total.n?target(total).replace(/&/g,'&amp;').replace(/"/g,'&quot;'):'';
    sum.innerHTML=(own?'Unread here: ':'Unread in the calendar: ')+(go?'<a href="'+go+'"><b>'+fmt(total.n)+'</b></a>':'<b>'+fmt(total.n)+'</b>')+' of '+fmt(total.ids.size)+
      ' entries'+(total.ch?'; <b>'+fmt(total.ch)+'</b> changed since read':'')+'.';
  }

  // ---------------------------------------------------------------- reading (STYLE 4)
  function change(id,fn){                // a mark set or cleared: each count that holds the entry moves by the difference
    var u=unread(id), c=changed(id);
    fn();
    var du=(unread(id)?1:0)-(u?1:0), dc=(changed(id)?1:0)-(c?1:0);
    if(du||dc) (byId.get(id)||[]).forEach(function(h){ h.n+=du; h.ch+=dc; h.dirty=true; });
    mark(id); later();
  }
  function read(li){
    var id=eid(li), h=PAGE.get(id);
    if(!h||held.has(id)||MARKS.get(id)===h||document.visibilityState==='hidden') return;
    change(id,function(){ MARKS.set(id,h); });
    pending.set(id,h); dropped.delete(id);
    (lisById.get(id)||[]).forEach(function(x){ if(io) io.unobserve(x); });
    save();
  }
  function unmark(id){
    held.add(id);
    change(id,function(){ MARKS.delete(id); });
    dropped.add(id); pending.delete(id);
    save();
  }
  var io=null, state=new WeakMap(), good=new Set(), hdr=0;
  function st(li){ var s=state.get(li); if(!s){ s={seen:0,on:false,at:0,t:0}; state.set(li,s); } return s; }
  function arm(li,s){ if(!s.t) s.t=setTimeout(function(){ s.t=0; good.delete(li); read(li); },DWELL); }
  function observeAll(){
    if(!('IntersectionObserver' in window)) return;
    if(!io){
      var hd=document.getElementById('hdr'); hdr=hd?hd.offsetHeight:0;
      io=new IntersectionObserver(function(list){
        var now=performance.now();
        list.forEach(function(en){
          var li=en.target, s=st(li), vh=en.rootBounds?en.rootBounds.height:window.innerHeight;
          if(s.on) s.seen+=now-s.at;
          s.on=en.isIntersecting; s.at=now;
          var ok=en.isIntersecting&&(en.intersectionRatio>=SHARE||en.intersectionRect.height>=vh*TALL);
          if(ok){ good.add(li); arm(li,s); }
          else { good.delete(li); if(s.t){ clearTimeout(s.t); s.t=0; } }
          var top=en.rootBounds?en.rootBounds.top:hdr;
          if(!en.isIntersecting&&s.seen>=PAST&&en.boundingClientRect.bottom<=top+1) read(li);
        });
      },{rootMargin:'-'+hdr+'px 0px 0px 0px',threshold:[0,.1,.25,.5,.6,.75,1]});
      document.addEventListener('visibilitychange',function(){
        if(document.visibilityState==='hidden'){ good.forEach(function(li){ var s=st(li); if(s.t){ clearTimeout(s.t); s.t=0; } }); flush(); }
        else good.forEach(function(li){ arm(li,st(li)); });
      });
    }
    PAGE.forEach(function(h,id){
      if(MARKS.get(id)===h||held.has(id)) return;
      (lisById.get(id)||[]).forEach(function(li){ io.observe(li); });
    });
  }

  // ---------------------------------------------------------------- storage (STYLE 4)
  function save(){ if(!flushT) flushT=setTimeout(flush,1000); }
  function persist(){
    if(asked) return; asked=true;
    try{
      var s=navigator.storage;
      if(s&&s.persist&&s.persisted) s.persisted().then(function(p){ return p||s.persist(); }).catch(function(){});
    }catch(e){}
  }
  function flush(){
    clearTimeout(flushT); flushT=0;
    if(!pending.size&&!dropped.size) return;
    var put=Array.from(pending.entries()), del=Array.from(dropped);
    pending.clear(); dropped.clear();
    try{ if(bc) bc.postMessage({put:put,del:del}); }catch(e){}
    if(!db) return;
    persist();
    try{
      if(put.length) kv.setMany(put,db).catch(lost);
      if(del.length) kv.delMany(del,db).catch(lost);
    }catch(e){ lost(); }
  }
  function lost(){ kept=false; db=null; tell('This browser is not keeping the marks: they last until the page is closed.'); }
  function tell(t){ if(note){ note.textContent=t; note.hidden=!t; } }
  window.addEventListener('pagehide',flush);
  try{
    bc=new BroadcastChannel('bib-read');
    bc.onmessage=function(m){             // marks made in another tab
      var d=m.data||{};
      (d.put||[]).forEach(function(x){ MARKS.set(x[0],x[1]); });
      (d.del||[]).forEach(function(id){ MARKS.delete(id); });
      holders.forEach(count); PAGE.forEach(function(_,id){ mark(id); }); paintAll(); observeAll();
    };
  }catch(e){ bc=null; }

  // ---------------------------------------------------------------- the panel (STYLE 5)
  function build(){
    panel=document.createElement('div');
    panel.className='vis rd'; panel.id='readmarks'; panel.setAttribute('role','region'); panel.setAttribute('aria-labelledby','readmarks-h');
    panel.innerHTML='<div class="vhd"><h3 id="readmarks-h" data-short="Read">Read</h3></div>'+
      '<div class="vfoot"><p class="vsum" aria-live="polite"></p>'+
      '<button type="button" class="vreset" data-rd="export">Export</button>'+
      '<button type="button" class="vreset" data-rd="import">Import</button></div>'+
      '<p class="vnote" hidden></p><input type="file" accept=".json,application/json" hidden>';
    sum=panel.querySelector('.vsum'); note=panel.querySelector('.vnote');
    var vis=document.getElementById('vis');
    if(vis) vis.insertAdjacentElement('afterend',panel);
    else {
      var h1=main.querySelector('h1'), at=h1;
      while(at&&at.nextElementSibling&&/^(P|DIV)$/.test(at.nextElementSibling.tagName)&&!at.nextElementSibling.matches('.day,.vis')) at=at.nextElementSibling;
      if(at) at.insertAdjacentElement('afterend',panel); else main.insertBefore(panel,main.firstChild);
    }
    var file=panel.querySelector('input[type=file]');
    panel.addEventListener('click',function(ev){
      var b=ev.target.closest('button[data-rd]'); if(!b) return;
      if(b.getAttribute('data-rd')==='export') exportMarks(); else file.click();
    });
    file.addEventListener('change',function(){ var f=file.files&&file.files[0]; if(f) importMarks(f); file.value=''; });
  }
  function exportMarks(){
    flush(); persist();
    var o={}; MARKS.forEach(function(h,id){ o[id]=h; });
    var day=new Date().toISOString().slice(0,10);
    var blob=new Blob([JSON.stringify({kind:'read marks',site:'the 1968 series',version:1,exported:new Date().toISOString(),marks:o})],{type:'application/json'});
    var a=document.createElement('a'); a.href=URL.createObjectURL(blob); a.download='read-marks-'+day+'.json';
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function(){ URL.revokeObjectURL(a.href); },1000);
    tell('Exported '+fmt(MARKS.size)+' marks.');
  }
  function importMarks(f){
    var r=new FileReader();
    r.onload=function(){
      var d=null; try{ d=JSON.parse(r.result); }catch(e){}
      var m=d&&d.marks;
      if(!m||typeof m!=='object'){ tell('That file holds no read marks.'); return; }
      var n=0;
      Object.keys(m).forEach(function(id){
        var h=m[id];
        if(typeof h!=='string'||!/^[0-9a-f]{8}$/.test(h)||id.length>200) return;
        var cur=MARKS.get(id);
        if(cur===undefined||(cur!==h&&hashOf(id)===h)){ MARKS.set(id,h); pending.set(id,h); n++; }
      });
      flush(); held.clear();
      holders.forEach(count); PAGE.forEach(function(_,id){ mark(id); }); paintAll(); observeAll();
      tell('Imported '+fmt(n)+' marks.');
    };
    r.readAsText(f);
  }

  // ---------------------------------------------------------------- "Mark unread" (STYLE 4)
  var btn=document.createElement('button'), cur=null;
  btn.type='button'; btn.className='rmu'; btn.textContent='Mark unread';
  function show(li){
    if(!li||li===cur&&btn.parentNode===li) return;
    var id=eid(li);
    if(!PAGE.has(id)||MARKS.get(id)!==PAGE.get(id)){ hide(); return; }
    cur=li; li.appendChild(btn);
  }
  function hide(){ if(btn.parentNode) btn.remove(); cur=null; }
  btn.addEventListener('click',function(ev){ ev.preventDefault(); ev.stopPropagation(); if(cur){ var id=eid(cur); hide(); unmark(id); } });
  function entryOf(t){ return t&&t.closest?t.closest('li[data-rv]'):null; }
  main.addEventListener('mouseover',function(ev){ var li=entryOf(ev.target); if(li) show(li); else if(cur&&!cur.contains(document.activeElement)) hide(); });
  main.addEventListener('focusin',function(ev){ var li=entryOf(ev.target); if(li) show(li); });
  main.addEventListener('click',function(ev){
    if(ev.target===btn) return;
    var li=entryOf(ev.target);
    if(li){ if(!ev.target.closest('a,button')) show(li); } else hide();
  });

  // ---------------------------------------------------------------- entries that arrive later (the reader's months)
  var again=0;
  try{
    new MutationObserver(function(ms){
      for(var i=0;i<ms.length;i++) for(var j=0;j<ms[i].addedNodes.length;j++){
        var n=ms[i].addedNodes[j];
        if(n.nodeType===1&&(n.matches('li[data-rv]')||n.querySelector('li[data-rv]'))){ clearTimeout(again); again=setTimeout(setup,150); return; }
      }
    }).observe(main,{childList:true,subtree:true});
  }catch(e){}

  // ---------------------------------------------------------------- start: the marks, then the file
  function loadFile(){
    var dir=DIR;
    try{
      fetch(dir+'now.json',{cache:'no-cache'}).then(function(r){ if(!r.ok) throw r; return r.json(); })
      .then(function(n){ return fetch(dir+n.marks).then(function(r){ if(!r.ok) throw r; return r.json(); }); })
      .then(function(d){
        if(!d||!d.e) return;
        FILE=d; FH=new Map(); d.e.forEach(function(x){ FH.set(x[0],x[1]); });
        setup();
      }).catch(function(){});
    }catch(e){}
  }
  function start(){
    build(); setup(); loadFile();
  }
  try{
    if(kv&&window.indexedDB){
      db=kv.createStore('bib-read','marks');
      kv.entries(db).then(function(es){
        es.forEach(function(x){ if(typeof x[0]==='string'&&typeof x[1]==='string') MARKS.set(x[0],x[1]); });
        kept=true; start();
      }).catch(function(){ db=null; start(); lost(); });
    } else { start(); lost(); }
  }catch(e){ db=null; start(); lost(); }
})();
