/* Galeria de fotos das páginas de destino: abre a foto em tela cheia,
   com setas, teclado e arrastar no celular. */
(function(){
  var todos = [].slice.call(document.querySelectorAll('.gal-item'));
  if (!todos.length) return;
  var itens = todos;
  // Em páginas com vários hotéis, cada card ([data-gal]) tem a sua própria sequência de fotos.
  function grupo(a){ var g = a.closest('[data-gal]'); return g ? [].slice.call(g.querySelectorAll('.gal-item')) : todos; }
  var atual = 0, x0 = null;
  var lb = document.createElement('div');
  lb.className = 'lightbox';
  lb.innerHTML = '<button class="lb-fechar" aria-label="Fechar">&times;</button>' +
    '<button class="lb-ant" aria-label="Foto anterior">&#8249;</button>' +
    '<img alt="">' +
    '<button class="lb-prox" aria-label="Próxima foto">&#8250;</button>' +
    '<span class="lb-cont"></span>';
  document.body.appendChild(lb);
  var img = lb.querySelector('img'), cont = lb.querySelector('.lb-cont');

  function mostra(i){
    atual = (i + itens.length) % itens.length;
    img.src = itens[atual].href;
    img.alt = itens[atual].querySelector('img').alt;
    cont.textContent = (atual + 1) + ' / ' + itens.length;
  }
  function abre(i){ lb.classList.toggle('um', itens.length < 2); mostra(i); lb.classList.add('aberto'); document.body.style.overflow = 'hidden'; }
  function fecha(){ lb.classList.remove('aberto'); document.body.style.overflow = ''; }

  todos.forEach(function(a){
    a.addEventListener('click', function(e){ e.preventDefault(); itens = grupo(a); abre(itens.indexOf(a)); });
  });
  lb.querySelector('.lb-fechar').onclick = fecha;
  lb.querySelector('.lb-ant').onclick = function(e){ e.stopPropagation(); mostra(atual - 1); };
  lb.querySelector('.lb-prox').onclick = function(e){ e.stopPropagation(); mostra(atual + 1); };
  lb.addEventListener('click', function(e){ if (e.target === lb) fecha(); });
  document.addEventListener('keydown', function(e){
    if (!lb.classList.contains('aberto')) return;
    if (e.key === 'Escape') fecha();
    if (e.key === 'ArrowLeft') mostra(atual - 1);
    if (e.key === 'ArrowRight') mostra(atual + 1);
  });
  lb.addEventListener('touchstart', function(e){ x0 = e.touches[0].clientX; }, {passive:true});
  lb.addEventListener('touchend', function(e){
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) mostra(atual + (dx < 0 ? 1 : -1));
    x0 = null;
  });
})();
