# -*- coding: utf-8 -*-
# Gera selecao.html (vitrine da Seleção Annaí) e uma página por hotel (selecao-<slug>.html)
# a partir de selecao_dados.py.
# Uso: python3 _gerador/gerar_selecao.py   (rodar na raiz do site)
import html, os, re, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__))
from selecao_dados import REGIOES, HOTEIS

E = html.escape
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = open(os.path.join(RAIZ, 'index.html'), encoding='utf-8').read()
TOPO = base[base.index('<body>'):base.index('<main>') + 6]
TOPO = TOPO.replace(' class="ativo"', '').replace('<a href="selecao.html">', '<a href="selecao.html" class="ativo">')
RODAPE = base[base.index('</main>'):base.index('</body>')]
WPP = 'https://wa.me/5555999207070?text='
FONTES = '''<link rel="icon" href="img/selo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800&amp;family=Nunito+Sans:ital,wght@0,400;0,700;0,800;1,400&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="estilo.css">'''


def fotos(h):
    pasta = os.path.join(RAIZ, 'img', 'selecao', h['slug'])
    if os.path.isdir(pasta):
        locais = sorted(f for f in os.listdir(pasta) if f.lower().endswith('.jpg'))
        if locais:
            return locais
    # Sem fotos locais: usa os links das fotos do hotel (ex.: orçamento do Infotravel), como nas páginas de resorts
    return list(h.get('fotos_url') or [])


def src(h, f, mini=False):
    if f.startswith('http'):
        return f
    return 'img/selecao/%s/%s%s' % (h['slug'], 'mini/' if mini else '', f)


def pagina_hotel(h):
    return 'selecao-%s.html' % h['slug']


def youtube_id(url):
    m = re.search(r'(?:v=|youtu\.be/|shorts/|embed/)([A-Za-z0-9_-]{11})', url or '')
    return m.group(1) if m else ''


def card(h):
    fs = fotos(h)
    img = ('<img src="%s" alt="%s" loading="lazy">' % (src(h, fs[0], True), E(h['nome']))) if fs else \
          '<span class="sem-foto">%s</span>' % E(h['nome'])
    itens = ''.join('<li>%s</li>' % E(i) for i in h['itens'])
    extra = ''
    if fs:
        extra += '<span>📷 %d fotos</span>' % len(fs)
    if youtube_id(h.get('video')):
        extra += '<span>▶ vídeo</span>'
    return '''
      <article class="hotel-sel" id="%s">
        <a class="hotel-foto" href="%s">%s<span class="hotel-estilo">%s</span>%s</a>
        <div class="hotel-txt">
          <small>%s</small>
          <h3><a href="%s">%s</a></h3>
          <p>%s</p>
          <ul class="hotel-itens">%s</ul>
          <a class="btn btn-ouro" href="%s">Conhecer o hotel</a>
        </div>
      </article>''' % (h['slug'], pagina_hotel(h), img, E(h['estilo']),
                       ('<span class="hotel-midia">%s</span>' % extra) if extra else '',
                       E(h['local']), pagina_hotel(h), E(h['nome']), E(h['texto']), itens, pagina_hotel(h))


def vitrine():
    blocos = chips = ''
    for slug, nome in REGIOES:
        hs = [h for h in HOTEIS if h['regiao'] == slug]
        if not hs:
            continue
        chips += '<a href="#%s">%s</a>' % (slug, E(nome))
        blocos += '''
  <div class="sel-regiao" id="%s">
    <h2>%s</h2>
    <div class="hoteis-sel">%s
    </div>
  </div>''' % (slug, E(nome), ''.join(card(h) for h in hs))
    msg_geral = quote('Olá! Vi a Seleção Annaí no site e gostaria de uma indicação de hospedagem especial.')
    return '''<!DOCTYPE html>
<html lang="pt-BR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Seleção Annaí | Hotéis boutique e de alto padrão | Annaí Turismo</title>
<meta name="description" content="Seleção Annaí: hotéis boutique, pousadas de charme e resorts exclusivos escolhidos a dedo pela Annaí Turismo, para quem procura uma experiência única.">
''' + FONTES + '''
</head>''' + TOPO + '''

<section class="sel-capa"><div class="wrap">
  <span class="sel-tag">SELEÇÃO ANNAÍ</span>
  <h1>Hospedagens escolhidas <em>a dedo</em>.</h1>
  <p>Hotéis boutique, pousadas de charme e resorts exclusivos para quem valoriza requinte, privacidade e bom gosto. Lugares onde a hospedagem é parte da viagem, e não só o lugar onde se dorme.</p>
  <div class="sel-chips">''' + chips + '''</div>
</div></section>

<section class="sel-intro"><div class="wrap sel-pilares">
  <div><b>Poucos quartos</b><p>Hotéis pequenos, com atendimento pelo nome e sem multidão na piscina.</p></div>
  <div><b>Experiência única</b><p>Arquitetura, gastronomia e cenários que ficam na memória.</p></div>
  <div><b>Curadoria Annaí</b><p>Só entram hotéis que indicamos com tranquilidade para os nossos clientes.</p></div>
</div></section>

<section class="sel-lista"><div class="wrap">''' + blocos + '''
</div></section>

<section class="cta"><div class="wrap">
  <h2>Procura algo ainda mais especial?</h2>
  <p>Lua de mel, aniversário de casamento ou aquela viagem que você vem adiando. Conte o que você imagina e a nossa equipe monta a viagem completa, com voos saindo de Porto Alegre.</p>
  <a class="btn btn-azul" href="''' + WPP + msg_geral + '''" target="_blank" rel="noopener">Falar com a Annaí</a>
</div></section>

''' + RODAPE + '</body></html>\n'


def hotel(h):
    nome = E(h['nome'])
    fs = fotos(h)
    vid = youtube_id(h.get('video'))
    capa = ' style="--foto:url(\'%s\')"' % src(h, fs[0]) if fs else ''
    botoes = '<a class="btn btn-ouro" href="#orcamento">Quero uma cotação</a>'
    if fs:
        botoes += '\n    <a class="btn btn-linha" href="#fotos">Ver fotos</a>'
    if vid:
        botoes += '\n    <a class="btn btn-linha" href="#video">▶ Ver vídeo</a>'
    out = ['''<!DOCTYPE html>
<html lang="pt-BR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s, %s | Seleção Annaí Turismo</title>
<meta name="description" content="%s Pacote com voo saindo de Porto Alegre e atendimento da Annaí Turismo.">
%s
</head>''' % (nome, E(h['local']), E(h['frase']), FONTES), TOPO]
    out.append('''
<div class="capa-dest capa-hotel"%s><div class="wrap">
  <a class="voltar" href="selecao.html#%s">← Seleção Annaí</a>
  <span class="etiqueta">Seleção Annaí · %s</span>
  <h1>%s</h1>
  <p class="local-capa">📍 %s</p>
  <p>%s</p>
  <div class="acoes-capa">
    %s
  </div>
</div></div>
''' % (capa, h['slug'], E(h['estilo']), nome, E(h['local']), E(h['frase']), botoes))
    out.append('''
<section><div class="wrap dois porque">
  <div>
    <div class="titulo" style="text-align:left;margin:0 0 20px"><small>O hotel</small><h2>Por que escolhemos o %s</h2></div>
    %s
  </div>
  <div class="caixa">
    <h3>Para quem é</h3>
    <ul class="lista">
      %s
    </ul>
  </div>
</div></section>
''' % (E(h['curto']), '\n    '.join('<p>%s</p>' % E(p) for p in h['sobre']),
       '\n      '.join('<li><b>%s:</b> %s</li>' % (E(a), E(b)) for a, b in h['para'])))
    fundo_branco = True
    if fs:
        itens = ''.join('''
    <a class="gal-item" href="%s"><img src="%s" alt="Foto do %s" loading="lazy"></a>''' % (src(h, f), src(h, f, True), E(h['curto'])) for f in fs)
        out.append('''
<section id="fotos" class="galeria-sec" style="background:#fff"><div class="wrap">
  <div class="titulo"><small>Fotos</small><h2>Conheça o %s</h2><p>Toque nas fotos para ampliar.</p></div>
  <div class="galeria">%s
  </div>
</div></section>
''' % (E(h['curto']), itens))
        fundo_branco = False
    if vid:
        out.append('''
<section id="video"%s><div class="wrap" style="max-width:900px">
  <div class="titulo"><small>Vídeo</small><h2>Veja o %s por dentro</h2></div>
  <div class="video-box"><iframe src="https://www.youtube-nocookie.com/embed/%s?rel=0" title="Vídeo do %s" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>
  <p class="nota" style="text-align:center;margin-top:12px">O vídeo não abriu? <a href="https://www.youtube.com/watch?v=%s" target="_blank" rel="noopener">Assista no YouTube</a>.</p>
</div></section>
''' % ('' if not fundo_branco else ' style="background:#fff"', E(h['curto']), vid, nome, vid))
        fundo_branco = not fundo_branco
    dest = ''.join('<div class="sel-dest"><h3>%s</h3><p>%s</p></div>' % (E(a), E(b)) for a, b in h['destaques'])
    guia = ('<a class="btn btn-azul" href="%s">%s →</a>' % (h['destino'][0], E(h['destino'][1]))) if h['destino'][0] else ''
    out.append('''
<section%s><div class="wrap">
  <div class="titulo"><small>Destaques</small><h2>O que torna o %s especial</h2></div>
  <div class="sel-dests">%s</div>
  <div class="chegar">
    <div><span>✈️</span><b>Como chegar saindo de Porto Alegre</b><p>%s</p></div>
    %s
  </div>
</div></section>
''' % (' style="background:#fff"' if fundo_branco else '', E(h['curto']), dest, E(h['voo']), guia))
    out.append('''
<section id="orcamento"><div class="wrap" style="max-width:720px">
  <div class="caixa">
    <h3>Quero uma cotação no %s</h3>
    <p class="nota" style="margin:0 0 18px">Preencha e envie pelo WhatsApp. A equipe da Annaí monta a viagem completa, com voo saindo de Porto Alegre, traslados e a hospedagem.</p>
    <form id="form-dest">
      <div class="campo"><label for="nome">Seu nome</label><input id="nome" required placeholder="Nome do responsável"></div>
      <div class="linha">
        <div class="campo"><label for="cidade">Cidade</label><input id="cidade" placeholder="Ex.: Santiago"></div>
        <div class="campo"><label for="mes">Mês da viagem</label><select id="mes"><option>Ainda não sei</option><option>Janeiro</option><option>Fevereiro</option><option>Março</option><option>Abril</option><option>Maio</option><option>Junho</option><option>Julho</option><option>Agosto</option><option>Setembro</option><option>Outubro</option><option>Novembro</option><option>Dezembro</option></select></div>
      </div>
      <div class="linha">
        <div class="campo"><label for="noites">Quantas noites</label><input id="noites" type="number" min="1" value="5"></div>
        <div class="campo"><label for="ocasiao">Ocasião</label><select id="ocasiao"><option>Férias</option><option>Lua de mel</option><option>Aniversário de casamento</option><option>Aniversário</option><option>Outra</option></select></div>
      </div>
      <div class="linha">
        <div class="campo"><label for="adultos">Adultos</label><input id="adultos" type="number" min="1" value="2"></div>
        <div class="campo"><label for="criancas">Crianças (idades)</label><input id="criancas" placeholder="Ex.: 5 e 9 anos"></div>
      </div>
      <div class="campo"><label for="obs">Alguma preferência ou dúvida?</label><textarea id="obs" rows="3" placeholder="Ex.: bangalô com piscina, jantar especial..."></textarea></div>
      <a id="enviar" class="btn btn-ouro" style="width:100%%;justify-content:center" href="https://wa.me/5555999207070" target="_blank" rel="noopener">Enviar pelo WhatsApp</a>
      <p class="nota">Ao tocar no botão, o WhatsApp abre com a mensagem pronta para a Annaí.</p>
    </form>
  </div>
</div></section>
''' % E(h['curto']))
    outros = [o for o in HOTEIS if o['regiao'] == h['regiao'] and o is not h]
    outros += [o for o in HOTEIS if o not in outros and o is not h]
    out.append('''
<section style="background:#fff"><div class="wrap">
  <div class="titulo"><small>Seleção Annaí</small><h2>Outras hospedagens especiais</h2></div>
  <div class="hoteis-sel">%s
  </div>
  <div class="centro"><a class="btn btn-azul" href="selecao.html">Ver toda a Seleção</a></div>
</div></section>
''' % ''.join(card(o) for o in outros[:3]))
    out.append('\n' + RODAPE)
    out.append('''<script>
(function(){
  var HOTEL=%s;
  var b=document.getElementById('enviar');
  function v(id){return (document.getElementById(id).value||'').trim()}
  function monta(){
    var t='Olá! Vi o *'+HOTEL+'* na Seleção Annaí e quero uma cotação.\\n'+
      'Nome: '+(v('nome')||'-')+'\\nCidade: '+(v('cidade')||'-')+'\\nMês: '+v('mes')+'\\nNoites: '+v('noites')+
      '\\nOcasião: '+v('ocasiao')+'\\nAdultos: '+v('adultos')+(v('criancas')?'\\nCrianças: '+v('criancas'):'')+
      (v('obs')?'\\nPreferências: '+v('obs'):'');
    b.href='https://wa.me/5555999207070?text='+encodeURIComponent(t);
  }
  var f=document.getElementById('form-dest');
  f.addEventListener('input',monta);f.addEventListener('change',monta);f.addEventListener('submit',function(e){e.preventDefault()});monta();
})();
</script>
<script src="galeria.js" defer></script>
</body></html>
''' % ('"%s"' % h['nome'].replace('"', '')))
    return ''.join(out)


open(os.path.join(RAIZ, 'selecao.html'), 'w', encoding='utf-8').write(vitrine())
for h in HOTEIS:
    open(os.path.join(RAIZ, pagina_hotel(h)), 'w', encoding='utf-8').write(hotel(h))
print('selecao.html e', len(HOTEIS), 'páginas de hotel geradas')
