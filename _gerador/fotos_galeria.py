# -*- coding: utf-8 -*-
# Prepara fotos para a galeria de um destino.
# Uso (na raiz do site): python3 _gerador/fotos_galeria.py maceio foto1.jpg foto2.png ...
# Cria img/galeria/<slug>/01.jpg, 02.jpg... (1600 px) e as miniaturas em mini/ (700 px).
# As fotos que já existem na pasta são mantidas; as novas entram em seguida.
# Use 5 ou 9 fotos: a 1ª fica grande e as outras fecham as linhas da grade.
import os, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug, fotos = sys.argv[1], sys.argv[2:]
pasta = os.path.join(RAIZ, 'img', 'galeria', slug)
mini = os.path.join(pasta, 'mini')
os.makedirs(mini, exist_ok=True)
n = len([f for f in os.listdir(pasta) if f.endswith('.jpg')])
for f in fotos:
    n += 1
    nome = '%02d.jpg' % n
    subprocess.check_call(['convert', f, '-auto-orient', '-resize', '1600x1600>', '-strip',
                           '-quality', '80', '-interlace', 'Plane', os.path.join(pasta, nome)])
    subprocess.check_call(['convert', f, '-auto-orient', '-resize', '700x700^', '-strip',
                           '-quality', '75', '-interlace', 'Plane', os.path.join(mini, nome)])
    print(nome, '<-', f)
