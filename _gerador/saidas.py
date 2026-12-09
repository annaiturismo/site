# -*- coding: utf-8 -*-
# Gera saidas.json (datas promocionais dos bloqueios aéreos da Cativa saindo de POA).
# Uso: python3 _gerador/saidas.py <arquivo-exportado-da-cativa.txt> <dd/mm/aaaa da atualização>
# Cada linha do arquivo: DESTINO;IDA dd/mm/aa;VOLTA dd/mm/aa;CIA;VAGAS;AEROPORTO_DA_VOLTA
# Regra da agência: só entram datas com vagas; o site NÃO mostra o número de vagas.
import json, os, sys
from collections import defaultdict
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# aeroporto de chegada -> páginas de destino do site
AEROPORTOS = {
    'MCZ': ['maceio', 'maragogi'],
    'IOS': ['ilheus'],
    'VIX': ['vitoria-vila-velha'],
    'REC': ['porto-de-galinhas', 'recife-olinda'],
    'JPA': ['joao-pessoa'],
    'NAT': ['natal'],
    'AJU': ['aracaju'],
    'SSA': ['salvador', 'morro-de-sao-paulo'],
    'BPS': ['porto-seguro', 'arraial-dajuda', 'trancoso'],
    'FOR': ['fortaleza'],
    'FEN': ['fernando-de-noronha'],
    'GIG': ['rio-de-janeiro'], 'SDU': ['rio-de-janeiro'],
    'IGU': ['foz-do-iguacu'],
    'GRU': ['sao-paulo'], 'CGH': ['sao-paulo'],
    'CNF': ['minas-historicas'],
    'PMW': ['jalapao'],
    'SLZ': ['lencois-maranhenses'],
    'BYO': ['bonito'],
    'MAO': ['amazonia'],
    'PUJ': ['punta-cana'],
    'CUN': ['cancun'],
    'AUA': ['aruba'],
    'CUR': ['curacao'],
    'ADZ': ['san-andres'],
    'SCL': ['santiago'],
    'BRC': ['bariloche'],
    'USH': ['ushuaia'],
    'MDZ': ['mendoza'],
    'EZE': ['buenos-aires'], 'AEP': ['buenos-aires'],
    'LIM': ['peru'], 'CUZ': ['peru'],
}
CIDADE = {'MCZ': 'Maceió', 'REC': 'Recife', 'SSA': 'Salvador', 'BPS': 'Porto Seguro', 'GIG': 'Rio de Janeiro',
          'SDU': 'Rio de Janeiro', 'JPA': 'João Pessoa', 'NAT': 'Natal', 'AJU': 'Aracaju', 'FOR': 'Fortaleza',
          'GRU': 'São Paulo', 'CGH': 'São Paulo', 'IOS': 'Ilhéus', 'VIX': 'Vitória'}

def iso(d):
    dd, mm, aa = d.split('/')
    return '20%s-%s-%s' % (aa, mm, dd)

def main(arq, atualizado):
    vagas = defaultdict(int)
    for l in open(arq, encoding='utf-8'):
        p = l.strip().split(';')
        if len(p) < 6 or p[0] == '?':
            continue
        dest, ida, volta, _cia, disp, ret = p[:6]
        vagas[(dest, ida, volta, ret)] += int(disp or 0)
    por = defaultdict(set)
    for (dest, ida, volta, ret), v in vagas.items():
        if v <= 0:
            continue
        obs = ''
        if ret != dest:
            obs = 'Volta por %s' % CIDADE.get(ret, ret)
        for slug in AEROPORTOS.get(dest, []):
            por[slug].add((iso(ida), iso(volta), obs))
    out = {'atualizado': atualizado,
           'destinos': {s: [dict(ida=a, volta=b, **({'obs': o} if o else {})) for a, b, o in sorted(v)] for s, v in sorted(por.items())}}
    json.dump(out, open(os.path.join(RAIZ, 'saidas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    for s, v in sorted(por.items()):
        print('%-22s %d datas' % (s, len(v)))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
