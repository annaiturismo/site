# -*- coding: utf-8 -*-
# Prepara as fotos de um hotel da Seleção Annaí.
# Uso (na raiz do site): python3 _gerador/fotos_selecao.py kenoa capa.jpg quarto.jpg banheiro.jpg gastronomia.jpg experiencia.jpg
# Cria img/selecao/<slug>/01.jpg ... 05.jpg (1600 x 1067, recorte 3:2) e as miniaturas em mini/ (720 x 480).
# Substitui as fotos que já existiam para esse hotel. A 1ª foto é a capa.
import os, shutil, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug, fotos = sys.argv[1], sys.argv[2:]
pasta = os.path.join(RAIZ, 'img', 'selecao', slug)
shutil.rmtree(pasta, ignore_errors=True)
mini = os.path.join(pasta, 'mini')
os.makedirs(mini)
for n, f in enumerate(fotos, 1):
    nome = '%02d.jpg' % n
    for destino, tam, q in ((os.path.join(pasta, nome), '1600x1067', '80'), (os.path.join(mini, nome), '720x480', '75')):
        subprocess.check_call(['convert', f, '-auto-orient', '-resize', tam + '^', '-gravity', 'center',
                               '-extent', tam, '-strip', '-quality', q, '-interlace', 'Plane', destino])
    print(nome, '<-', f)
