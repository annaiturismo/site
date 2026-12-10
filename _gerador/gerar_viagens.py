# -*- coding: utf-8 -*-
# Gera viagens-selecionadas.html a partir de viagens_dados.py.
# Uso: python3 _gerador/gerar_viagens.py   (rodar na raiz do site)
# Depois rode também: python3 _gerador/gerar.py --publicar  (aviso nas páginas de destino)
import datetime, html, os, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__))
from viagens_dados import VIAGENS

E = html.escape
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = open(os.path.join(RAIZ, 'index.html'), encoding='utf-8').read()
TOPO = base[base.index('<body>'):base.index('<main>') + 6].replace(' class="ativo"', '')
RODAPE = base[base.index('</main>'):base.index('</body>')]
WPP = 'https://wa.me/5555999207070?text='
FONTES = '''<link rel="icon" href="img/selo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800&amp;family=Nunito+Sans:ital,wght@0,400;0,700;0,800;1,400&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="estilo.css">'''


def ativas():
    hoje = datetime.date.today().isoformat()
    return [v for v in VIAGENS if v['ate'] > hoje]


def msg(v):
    return WPP + quote('Olá! Vi no site a viagem selecionada *%s* (%s), saindo de Porto Alegre. '
                       'Quero receber o roteiro completo com os valores.' % (v['titulo'], v['periodo']))


def card(v):
    itens = ''.join('<li>%s</li>' % E(i) for i in v['destaques'])
    return '''
    <article class="viagem-sel" id="%s">
      <div class="vs-foto" style="--foto:url('%s')"><span>Saída de Porto Alegre · voos %s</span></div>
      <div class="vs-txt">
        <small>%s · %s</small>
        <h3>%s</h3>
        <p>%s</p>
        <ul class="lista">%s</ul>
        <a class="btn btn-ouro" href="%s" target="_blank" rel="noopener">Receber roteiro e valores</a>
      </div>
    </article>''' % (v['slug'], v['foto'], E(v['cia']), E(v['periodo']), E(v['duracao']), E(v['titulo']),
                     E(v['texto']), itens, msg(v))


def pagina():
    vs = ativas()
    lista = ''.join(card(v) for v in vs) or '<p style="text-align:center">Novas saídas em breve. Fale com a Annaí.</p>'
    return '''<!DOCTYPE html>
<html lang="pt-BR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Viagens selecionadas saindo de Porto Alegre | Annaí Turismo</title>
<meta name="description" content="Saídas especiais da Annaí Turismo com lugares reservados em voos de bons horários saindo de Porto Alegre, hotéis selecionados, transfers e seguro viagem.">
''' + FONTES + '''
</head>''' + TOPO + '''

<section class="sel-capa"><div class="wrap">
  <span class="sel-tag">VIAGENS SELECIONADAS</span>
  <h1>Saídas especiais de Porto Alegre, <em>com tudo organizado</em>.</h1>
  <p>Viagens que a Annaí escolheu e montou com lugares reservados em voos de bons horários, hotéis selecionados, transfers e seguro viagem. Você só escolhe a data e aproveita.</p>
</div></section>

<section class="sel-intro"><div class="wrap sel-pilares">
  <div><b>Lugares reservados</b><p>Assentos já separados no voo, numa época em que é difícil achar voo bom.</p></div>
  <div><b>Bons horários</b><p>Voos escolhidos para você chegar cedo e voltar sem correria.</p></div>
  <div><b>Sem surpresas</b><p>No roteiro completo mostramos o que está incluso e o que fica à parte.</p></div>
</div></section>

<section class="vs-lista"><div class="wrap">''' + lista + '''
</div></section>

<section class="cta"><div class="wrap">
  <h2>Os lugares são limitados</h2>
  <p>Peça o roteiro completo com voos, hotéis e valores pelo WhatsApp. A equipe da Annaí confirma a disponibilidade para você.</p>
  <a class="btn btn-azul" href="''' + WPP + quote('Olá! Vi as viagens selecionadas no site e quero saber mais.') + '''" target="_blank" rel="noopener">Falar com a Annaí</a>
</div></section>

''' + RODAPE + '</body></html>\n'


def aviso_destino(slug):
    """Bloco para as páginas de destino (usado por gerar.py)."""
    vs = [v for v in ativas() if slug in v['destinos']]
    if not vs:
        return ''
    v = vs[0]
    return '''
<section class="vs-aviso"><div class="wrap">
  <a class="vs-banner" href="viagens-selecionadas.html#%s">
    <span class="vs-img" style="--foto:url('%s')"></span>
    <span class="vs-b-txt"><small>Viagem selecionada Annaí</small><b>%s</b><span>%s · %s · saída de Porto Alegre com lugares reservados</span></span>
    <span class="btn btn-ouro">Ver a viagem</span>
  </a>
</div></section>
''' % (v['slug'], v['foto'], E(v['titulo']), E(v['periodo']), E(v['duracao']))


def bloco_home():
    vs = ativas()
    if not vs:
        return ''
    cards = ''.join('''
    <a href="viagens-selecionadas.html#%s"><div class="f" style="--foto:url('%s')"></div><div class="t"><small>%s</small><b>%s</b><span>%s · saída de Porto Alegre</span></div></a>''' % (
        v['slug'], v['foto'], E(v['periodo']), E(v['titulo']), E(v['duracao'])) for v in vs)
    return '''
<section style="padding-bottom:0"><div class="wrap">
  <div class="titulo"><small>Viagens selecionadas</small><h2>Saídas especiais de Porto Alegre</h2><p>Lugares reservados em voos de bons horários, hotéis selecionados e tudo organizado.</p></div>
  <div class="vs-home">%s
  </div>
  <p style="text-align:center;margin-top:26px"><a class="btn btn-azul" href="viagens-selecionadas.html">Ver as viagens selecionadas</a></p>
</div></section>
''' % cards


if __name__ == '__main__':
    import re
    open(os.path.join(RAIZ, 'viagens-selecionadas.html'), 'w', encoding='utf-8').write(pagina())
    ip = os.path.join(RAIZ, 'index.html')
    idx = open(ip, encoding='utf-8').read()
    idx = re.sub(r'<!--viagens-->.*?<!--/viagens-->', lambda m: '<!--viagens-->' + bloco_home() + '<!--/viagens-->', idx, flags=re.S)
    open(ip, 'w', encoding='utf-8').write(idx)
    print('viagens-selecionadas.html', len(ativas()), 'viagens')
