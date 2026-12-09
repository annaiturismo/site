# -*- coding: utf-8 -*-
# Gera busca-indice.js: índice da busca de destinos do site (destinos, resorts, Seleção Annaí, Disney).
# Uso: python3 _gerador/busca.py   (rodar sempre que criar ou mudar páginas)
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from destinos_dados import DESTINOS
from resorts_dados import ESTADOS
from selecao_dados import HOTEIS
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# termos extras que o cliente pode digitar (cidades vizinhas, países, apelidos)
EXTRA = {
    'maceio': 'Pajuçara Ponta Verde Gunga Alagoas', 'maragogi': 'Alagoas São Miguel dos Milagres Japaratinga',
    'porto-de-galinhas': 'Ipojuca Muro Alto Carneiros Recife', 'recife-olinda': 'Boa Viagem',
    'joao-pessoa': 'Paraíba Picãozinho', 'natal': 'Pipa Genipabu Maracajaú', 'salvador': 'Pelourinho',
    'porto-seguro': 'Caraíva', 'fortaleza': 'Cumbuco Beach Park Canoa Quebrada', 'jericoacoara': 'Jeri',
    'fernando-de-noronha': 'Noronha', 'punta-cana': 'República Dominicana', 'cancun': 'México Riviera Maya Playa del Carmen Tulum',
    'san-andres': 'Colômbia', 'curacao': 'Caribe holandês', 'aruba': 'Caribe holandês', 'gramado': 'Canela Serra Gaúcha',
    'foz-do-iguacu': 'Cataratas Paraná Iguaçu', 'santiago': 'Chile Valle Nevado neve', 'bariloche': 'Argentina neve',
    'ushuaia': 'Argentina Patagônia fim do mundo', 'mendoza': 'Argentina vinhos', 'minas-historicas': 'Ouro Preto Tiradentes Belo Horizonte Inhotim',
    'rio-imperial': 'Petrópolis Paraty Conservatória', 'buenos-aires': 'Argentina', 'peru': 'Machu Picchu Cusco Lima',
    'jalapao': 'Tocantins Palmas', 'chapada-diamantina': 'Lençóis Bahia', 'bonito': 'Mato Grosso do Sul',
    'amazonia': 'Manaus', 'lencois-maranhenses': 'Maranhão São Luís Barreirinhas', 'rio-de-janeiro': 'Rio Copacabana Ipanema Cristo',
    'ilheus': 'Itacaré Olivença Cana Brava', 'vitoria-vila-velha': 'Espírito Santo Guarapari Vitória Vila Velha Pedra Azul',
    'aquiraz': 'Ceará Porto das Dunas', 'trancoso': 'Bahia', 'arraial-dajuda': "Arraial d'Ajuda Bahia", 'morro-de-sao-paulo': 'Bahia Boipeba',
    'aracaju': 'Sergipe Xingó', 'sao-paulo': 'SP',
}
itens = []
for d in DESTINOS:
    termos = ' '.join([d['tag'], d.get('frase', ''), EXTRA.get(d['slug'], '')] + [p[0] for p in d['passeios']] + [r[0] for r in d['regioes']])
    itens.append({'n': d['nome'], 'u': d['slug'] + '.html', 's': d['tag'].replace(' · ', ' · '), 't': termos})
for e in ESTADOS:
    itens.append({'n': 'Resorts all inclusive %s' % e['nome_curto'], 'u': e['slug'] + '.html', 's': 'Resorts · ' + e['estado'],
                  't': 'resort all inclusive tudo incluído ' + e['estado'] + ' ' + ' '.join(r[1] for r in e['regioes'])})
    for h in e['hoteis']:
        itens.append({'n': h['nome'], 'u': '%s.html' % e['slug'], 's': 'Resort all inclusive · ' + e['estado'], 't': 'resort all inclusive ' + e['estado']})
for h in HOTEIS:
    itens.append({'n': h['nome'], 'u': 'selecao.html', 's': 'Seleção Annaí · ' + h.get('local', ''), 't': 'hotel boutique alto padrão luxo ' + h.get('local', '')})
itens.append({'n': 'Disney e Orlando', 'u': 'disney.html', 's': 'Grupo Disney · Estados Unidos', 't': 'Disney Orlando Flórida Estados Unidos EUA parques Mickey grupo'})
itens.append({'n': 'Seleção Annaí', 'u': 'selecao.html', 's': 'Hotéis boutique e de alto padrão', 't': 'hotel boutique luxo alto padrão lua de mel'})
open(os.path.join(RAIZ, 'busca-indice.js'), 'w', encoding='utf-8').write('var BUSCA_INDICE=' + json.dumps(itens, ensure_ascii=False) + ';\n')
print(len(itens), 'itens no índice')
