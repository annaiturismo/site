# -*- coding: utf-8 -*-
# Gera as páginas de resorts all inclusive por estado (resorts-<estado>.html)
# e as páginas antigas de resorts como redirecionamento para a página nova.
# Uso: python3 _gerador/gerar_resorts.py   (rodar na raiz do site)
import html, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from resorts_dados import ESTADOS

E = html.escape
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = open(os.path.join(RAIZ, 'destinos.html'), encoding='utf-8').read()
TOPO = base[base.index('<body>'):base.index('<main>') + 6]
RODAPE = base[base.index('</main>'):base.index('<script>')]
MESES = ['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez']
TEMPO = {'A': ('alta', 'Alta'), 'M': ('media', 'Média'), 'B': ('baixa', 'Baixa')}
WPP = 'https://wa.me/5555999207070?text='

# Páginas antigas -> página nova (mantém os links já compartilhados funcionando)
ANTIGAS = {
    'resorts-praia-do-forte': 'resorts-bahia.html#litoral-norte',
    'cana-brava': 'resorts-bahia.html#cana-brava',
    'resorts-porto-de-galinhas': 'resorts-pernambuco.html',
    'resorts-natal': 'resorts-rio-grande-do-norte.html',
    'resorts-vila-gale': 'resorts-alagoas.html#vila-gale-alagoas',
}

def fotos(h):
    pasta = os.path.join(RAIZ, 'img', 'resorts', h['slug'])
    if not os.path.isdir(pasta):
        return []
    return sorted(f for f in os.listdir(pasta) if f.endswith('.jpg'))

def card(e, h):
    fs = fotos(h)
    nome = E(h['nome'])
    selo = '<span class="hotel-estilo">Mais vendido pela Annaí</span>' if h.get('fav') else ''
    if fs:
        p = 'img/resorts/%s/' % h['slug']
        principal = '<a class="gal-item" href="%s%s"><img src="%smini/%s" alt="%s" loading="lazy"></a>' % (p, fs[0], p, fs[0], nome)
        cont = '<span class="fotos-n">%d fotos</span>' % len(fs) if len(fs) > 1 else ''
        minis = ''.join('<a class="gal-item" href="%s%s"><img src="%smini/%s" alt="%s" loading="lazy"></a>' % (p, f, p, f, nome) for f in fs[1:])
        minis = '<div class="resort-minis">%s</div>' % minis if minis else ''
    else:
        principal, cont, minis = '<span class="sem-foto">%s</span>' % nome, '', ''
    msg = 'Olá! Vi no site os resorts %s e gostaria de um orçamento no *%s* (%s).' % (e['nome_curto'], h['nome'], h['local'])
    return '''
      <article class="hotel-sel resort" id="%s" data-gal>
        <div class="hotel-foto">%s%s%s</div>%s
        <div class="hotel-txt">
          <small>%s</small>
          <h3>%s</h3>
          <p>%s</p>
          <ul class="hotel-itens">%s</ul>
          <a class="btn btn-ouro" href="%s%s" target="_blank" rel="noopener">Quero um orçamento</a>
        </div>
      </article>''' % (h['slug'], principal, selo, cont, minis, E(h['local']), nome, E(h['txt']),
                       ''.join('<li>%s</li>' % E(i) for i in h['itens']), WPP, urllib.parse.quote(msg))

def pagina(e):
    est = E(e['estado'])
    titulo = 'Resorts all inclusive %s' % e['nome_curto']
    h = ['''<!DOCTYPE html>
<html lang="pt-BR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s | Annaí Turismo</title>
<meta name="description" content="%s Saída de Porto Alegre, com orçamento pela equipe da Annaí Turismo.">
<link rel="icon" href="img/selo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800&amp;family=Nunito+Sans:ital,wght@0,400;0,700;0,800;1,400&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="estilo.css">
</head>''' % (E(titulo), E(e['frase']))]
    h.append(TOPO)
    h.append('''
<div class="capa-dest" style="--foto:url('%s')"><div class="wrap">
  <a class="voltar" href="destinos.html#resorts">← Guia de destinos</a>
  <span class="etiqueta">Resorts all inclusive · %s</span>
  <h1>Resorts %s</h1>
  <p>%s</p>
  <div class="acoes-capa">
    <a class="btn btn-ouro" href="#resorts-lista">Ver os resorts</a>
    <a class="btn btn-linha" href="#orcamento">Quero um orçamento</a>
  </div>
</div></div>
''' % (e['capa'], est, E(e['nome_curto']), E(e['frase'])))
    regs = ''.join('''
    <div class="regiao-c"><h3>%s</h3><p>%s</p><p class="aero">✈️ <b>Aeroporto mais próximo:</b> %s</p></div>''' % (E(n), E(t), E(a)) for _, n, t, a in e['regioes'])
    h.append('''
<section><div class="wrap">
  <div class="titulo"><small>Onde ficam</small><h2>%s</h2><p>Saindo de Porto Alegre, o voo vai até o aeroporto indicado e o traslado leva você até o resort.</p></div>
  <div class="regioes r%d">%s
  </div>
</div></section>
''' % ('As regiões dos resorts' if len(e['regioes']) > 1 else 'A região dos resorts', min(len(e['regioes']), 3), regs))
    blocos = ''
    for rid, n, _, _ in e['regioes']:
        hs = [x for x in e['hoteis'] if x['regiao'] == rid]
        if not hs:
            continue
        sub = '<h3 class="resort-reg" id="%s">%s</h3>' % (rid, E(n)) if len(e['regioes']) > 1 else '<span id="%s"></span>' % rid
        blocos += '''
  %s
  <div class="hoteis-sel">%s
  </div>''' % (sub, ''.join(card(e, x) for x in hs))
    h.append('''
<section id="resorts-lista" style="background:#fff"><div class="wrap">
  <div class="titulo"><small>All inclusive</small><h2>Resorts que a Annaí trabalha %s</h2><p>Toque nas fotos para ampliar. Fotos e informações fornecidas pelos próprios hotéis.</p></div>%s
</div></section>
''' % (E(e['nome_curto']), blocos))
    meses = ''.join('\n    <div class="mes %s"><b>%s</b><span>%s</span></div>' % (TEMPO[c][0], MESES[i], TEMPO[c][1]) for i, c in enumerate(e['temp']))
    h.append('''
<section id="quando"><div class="wrap">
  <div class="titulo"><small>Quando ir</small><h2>Planeje sua viagem</h2></div>
  <div class="infos">
    <div><span>☀️</span><b>Melhor época</b><p>%s</p></div>
    <div><span>🗓️</span><b>Quanto tempo</b><p>5 a 7 noites</p></div>
    <div><span>✈️</span><b>Saindo de Porto Alegre</b><p>Voo até o aeroporto da região e traslado até o resort</p></div>
  </div>
  <div class="meses">%s
  </div>
  <div class="legenda"><span><i class="q alta"></i>Alta temporada</span><span><i class="q media"></i>Média temporada</span><span><i class="q baixa"></i>Baixa temporada</span></div>
</div></section>
''' % (E(e['sol']), meses))
    opts = ''.join('<option>%s</option>' % E(x['nome']) for x in e['hoteis'])
    h.append('''
<section id="orcamento" style="background:#fff"><div class="wrap" style="max-width:720px">
  <div class="caixa">
    <h3>Quero um orçamento de resort %s</h3>
    <p class="nota" style="margin:0 0 18px">Preencha e envie pelo WhatsApp. A equipe da Annaí monta as opções de voo saindo de Porto Alegre, traslado e resort para você.</p>
    <form id="form-dest">
      <div class="campo"><label for="nome">Seu nome</label><input id="nome" required placeholder="Nome do responsável"></div>
      <div class="campo"><label for="resort">Resort</label><select id="resort"><option>Me ajudem a escolher</option>%s</select></div>
      <div class="linha">
        <div class="campo"><label for="cidade">Cidade</label><input id="cidade" placeholder="Ex.: Santiago"></div>
        <div class="campo"><label for="mes">Mês da viagem</label><select id="mes"><option>Ainda não sei</option><option>Janeiro</option><option>Fevereiro</option><option>Março</option><option>Abril</option><option>Maio</option><option>Junho</option><option>Julho</option><option>Agosto</option><option>Setembro</option><option>Outubro</option><option>Novembro</option><option>Dezembro</option></select></div>
      </div>
      <div class="linha">
        <div class="campo"><label for="adultos">Adultos</label><input id="adultos" type="number" min="1" value="2"></div>
        <div class="campo"><label for="criancas">Crianças (idades)</label><input id="criancas" placeholder="Ex.: 5 e 9 anos"></div>
      </div>
      <div class="campo"><label for="obs">Alguma dúvida?</label><textarea id="obs" rows="3"></textarea></div>
      <a id="enviar" class="btn btn-ouro" style="width:100%%;justify-content:center" href="https://wa.me/5555999207070" target="_blank" rel="noopener">Enviar pelo WhatsApp</a>
      <p class="nota">Ao tocar no botão, o WhatsApp abre com a mensagem pronta para a Annaí.</p>
    </form>
  </div>
</div></section>
''' % (E(e['nome_curto']), opts))
    h.append('\n' + RODAPE)
    h.append('''<script>
(function(){
  var ESTADO=%s;
  var b=document.getElementById('enviar');
  function v(id){return (document.getElementById(id).value||'').trim()}
  function monta(){
    var t='Olá! Vi os resorts '+ESTADO+' no site e quero um orçamento.\\n'+
      'Nome: '+(v('nome')||'-')+'\\nResort: '+v('resort')+'\\nCidade: '+(v('cidade')||'-')+'\\nMês: '+v('mes')+
      '\\nAdultos: '+v('adultos')+(v('criancas')?'\\nCrianças: '+v('criancas'):'')+(v('obs')?'\\nDúvida: '+v('obs'):'');
    b.href='https://wa.me/5555999207070?text='+encodeURIComponent(t);
  }
  var f=document.getElementById('form-dest');
  f.addEventListener('input',monta);f.addEventListener('change',monta);f.addEventListener('submit',function(e){e.preventDefault()});monta();
})();
</script>
<script src="galeria.js" defer></script>
</body></html>
''' % ('"%s"' % e['nome_curto']))
    return ''.join(h)

def redireciona(destino):
    return '''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>Resorts | Annaí Turismo</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="%s">
<meta http-equiv="refresh" content="0; url=%s">
<script>location.replace(%s)</script>
</head><body><p>Esta página mudou de endereço: <a href="%s">ver os resorts</a>.</p></body></html>
''' % (destino.split('#')[0], destino, '"%s"' % destino, destino)

for e in ESTADOS:
    open(os.path.join(RAIZ, e['slug'] + '.html'), 'w', encoding='utf-8').write(pagina(e))
for velho, novo in ANTIGAS.items():
    open(os.path.join(RAIZ, velho + '.html'), 'w', encoding='utf-8').write(redireciona(novo))
print(len(ESTADOS), 'páginas de resorts e', len(ANTIGAS), 'redirecionamentos')
