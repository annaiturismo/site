// Saídas promocionais (bloqueios aéreos saindo de Porto Alegre), lidas de saidas.json.
(function(){
  var box=document.getElementById('saidas'); if(!box) return;
  var slug=box.getAttribute('data-dest'), nome=box.getAttribute('data-nome');
  var DIAS=['dom','seg','ter','qua','qui','sex','sáb'];
  var MESES=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'];
  function dt(s){var p=s.split('-');return new Date(+p[0],+p[1]-1,+p[2])}
  function dm(d){return ('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)}
  fetch('saidas.json',{cache:'no-cache'}).then(function(r){return r.json()}).then(function(j){
    var hoje=new Date(); hoje.setHours(0,0,0,0);
    var lista=((j.destinos||{})[slug]||[]).filter(function(s){return dt(s.ida)>hoje});
    if(!lista.length) return;
    var html='', mesAtual=-1, n=0;
    lista.forEach(function(s){
      var a=dt(s.ida), b=dt(s.volta), noites=Math.round((b-a)/864e5);
      var chave=a.getFullYear()*12+a.getMonth();
      if(chave!==mesAtual){ if(mesAtual!==-1) html+='</div>'; html+='<h4 class="saida-mes'+(n>=8?' extra':'')+'">'+MESES[a.getMonth()]+' '+a.getFullYear()+'</h4><div class="saida-lista">'; mesAtual=chave; }
      var t='Olá! Vi no site a saída promocional para *'+nome+'*: ida '+dm(a)+' e volta '+dm(b)+', saindo de Porto Alegre. Ainda tem disponibilidade?';
      html+='<a class="saida'+(n>=8?' extra':'')+'" target="_blank" rel="noopener" href="https://wa.me/5555999207070?text='+encodeURIComponent(t)+'">'+
        '<span class="sd-ida"><small>Ida</small>'+DIAS[a.getDay()]+', '+dm(a)+'</span>'+
        '<span class="sd-vol"><small>Volta</small>'+DIAS[b.getDay()]+', '+dm(b)+'</span>'+
        '<span class="sd-noites">'+noites+' noite'+(noites>1?'s':'')+(s.obs?'<em>'+s.obs+'</em>':'')+'</span>'+
        '<span class="sd-wpp">Consultar</span></a>';
      n++;
    });
    html+='</div>';
    var mais = n>8 ? '<button type="button" class="btn btn-azul saida-mais">Ver todas as '+n+' datas</button>' : '';
    box.querySelector('.saidas-conteudo').innerHTML=html+mais;
    var at=box.querySelector('.saidas-atual'); if(at&&j.atualizado) at.textContent='Atualizado em '+j.atualizado+'.';
    var bt=box.querySelector('.saida-mais'); if(bt) bt.addEventListener('click',function(){box.classList.add('todas');bt.remove()});
    box.hidden=false;
  }).catch(function(){});
})();
