# -*- coding: utf-8 -*-
# Gera selecao.html (Seleção Annaí) a partir de selecao_dados.py.
# Uso: python3 _gerador/gerar_selecao.py   (rodar na raiz do site)
import html, os, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__))
from selecao_dados import REGIOES, HOTEIS

E = html.escape
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = open(os.path.join(RAIZ, 'index.html'), encoding='utf-8').read()
TOPO = base[base.index('<body>'):base.index('<main>') + 6]
TOPO = TOPO.replace(' class="ativo"', '').replace('<a href="selecao.html">', '<a href="selecao.html" class="ativo">')
RODAPE = base[base.index('</main>'):]
WPP = 'https://wa.me/5555999207070?text='

def card(h):
    msg = 'Olá! Vi a Seleção Annaí no site e gostaria de uma cotação no *%s* (%s).' % (h['nome'], h['local'])
    foto = 'img/selecao/%s.jpg' % h['slug']
    tem_foto = os.path.exists(os.path.join(RAIZ, foto))
    img = ('<img src="%s" alt="%s" loading="lazy">' % (foto, E(h['nome']))) if tem_foto else \
          '<span class="sem-foto">%s</span>' % E(h['nome'])
    itens = ''.join('<li>%s</li>' % E(i) for i in h['itens'])
    return '''
      <article class="hotel-sel" id="%s">
        <div class="hotel-foto">%s<span class="hotel-estilo">%s</span></div>
        <div class="hotel-txt">
          <small>%s</small>
          <h3>%s</h3>
          <p>%s</p>
          <ul class="hotel-itens">%s</ul>
          <a class="btn btn-ouro" href="%s%s" target="_blank" rel="noopener">Quero uma cotação</a>
        </div>
      </article>''' % (h['slug'], img, E(h['estilo']), E(h['local']), E(h['nome']), E(h['texto']), itens, WPP, quote(msg))

def pagina():
    blocos = ''
    chips = ''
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
<link rel="icon" href="img/selo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800&amp;family=Nunito+Sans:ital,wght@0,400;0,700;0,800;1,400&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="estilo.css">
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

''' + RODAPE

open(os.path.join(RAIZ, 'selecao.html'), 'w', encoding='utf-8').write(pagina())
print('selecao.html gerada com', len(HOTEIS), 'hotéis')
