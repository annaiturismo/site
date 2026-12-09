// Busca de destinos do site (usa busca-indice.js).
(function(){
  function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9 ]/g,' ').replace(/\s+/g,' ').trim()}
  var IDX=(window.BUSCA_INDICE||[]).map(function(i,k){return {i:i,n:norm(i.n),s:norm(i.s),t:norm(i.t),o:k}});
  function procura(q){
    var p=norm(q).split(' ').filter(Boolean); if(!p.length) return [];
    var r=[];
    IDX.forEach(function(x){
      var tudo=x.n+' '+x.s+' '+x.t, ok=true, sc=0;
      p.forEach(function(w){
        if(tudo.indexOf(w)<0){ok=false;return}
        if((' '+x.n).indexOf(' '+w)>=0) sc+=100; else if(x.n.indexOf(w)>=0) sc+=60; else if(x.s.indexOf(w)>=0) sc+=30; else sc+=10;
      });
      if(ok) r.push({x:x,sc:sc+(/\.html$/.test(x.i.u)&&x.i.s.indexOf('Resort')<0&&x.i.s.indexOf('Seleção')<0?5:0)-x.o/1000});
    });
    r.sort(function(a,b){return b.sc-a.sc});
    return r.slice(0,8).map(function(z){return z.x.i});
  }
  function esc(s){return s.replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  document.querySelectorAll('.busca').forEach(function(box){
    var inp=box.querySelector('input'), lst=box.querySelector('.busca-res'), sel=-1, atual=[];
    function mostra(){
      var q=inp.value.trim(); atual=procura(q); sel=-1;
      if(!q){lst.hidden=true;lst.innerHTML='';return}
      var h=atual.map(function(i,k){return '<a class="busca-item" href="'+i.u+'" data-k="'+k+'"><b>'+esc(i.n)+'</b><small>'+esc(i.s)+'</small></a>'}).join('');
      var wpp='https://wa.me/5555999207070?text='+encodeURIComponent('Olá! Vi o site da Annaí e quero viajar para '+q+'. Podem me ajudar?');
      h+='<a class="busca-wpp" href="'+wpp+'" target="_blank" rel="noopener">'+(atual.length?'Não achou? ':'Ainda não temos uma página sobre "'+esc(q)+'". ')+'<b>Fale com a gente pelo WhatsApp</b></a>';
      lst.innerHTML=h; lst.hidden=false;
    }
    function marca(){lst.querySelectorAll('.busca-item').forEach(function(a,k){a.classList.toggle('ativo',k===sel)})}
    inp.addEventListener('input',mostra);
    inp.addEventListener('focus',function(){if(inp.value.trim())mostra()});
    inp.addEventListener('keydown',function(e){
      if(e.key==='ArrowDown'){sel=Math.min(sel+1,atual.length-1);marca();e.preventDefault()}
      else if(e.key==='ArrowUp'){sel=Math.max(sel-1,0);marca();e.preventDefault()}
      else if(e.key==='Enter'){e.preventDefault(); if(atual.length) location.href=atual[Math.max(sel,0)].u; else {var w=lst.querySelector('.busca-wpp'); if(w) window.open(w.href,'_blank')}}
      else if(e.key==='Escape'){lst.hidden=true}
    });
    document.addEventListener('click',function(e){if(!box.contains(e.target)) lst.hidden=true});
    var f=box.querySelector('form'); if(f) f.addEventListener('submit',function(e){e.preventDefault()});
  });
})();
