# -*- coding: utf-8 -*-
# Viagens selecionadas: saídas especiais com voo bloqueado saindo de Porto Alegre.
# Sem preço no site (os valores vão no PDF, pelo WhatsApp).
# 'destinos' = páginas de destino onde aparece o aviso da viagem.
# 'ate' = data (aaaa-mm-dd) da ida; depois dela a viagem sai do site ao gerar de novo.
VIAGENS = [
 {
  'slug': 'salvador-morro-de-sao-paulo',
  'titulo': 'Salvador e Morro de São Paulo',
  'periodo': '19 a 25 de fevereiro de 2027',
  'duracao': '7 dias · 6 noites',
  'cia': 'GOL',
  'ate': '2027-02-19',
  'foto': 'img/galeria/morro-de-sao-paulo/01.jpg',
  'texto': 'Duas Bahias numa mesma viagem: o Pelourinho e o pôr do sol de Salvador e quatro noites em Morro de São Paulo, '
           'vila sem carros de praias calmas e águas transparentes.',
  'destaques': ['Chegada a Salvador às 10h35, aproveitando o primeiro dia',
                '1 noite em Salvador na chegada, 4 noites no Morro e 1 noite em Salvador antes do voo, sem correria',
                'Travessia Salvador / Morro / Salvador e city tour incluídos',
                'Transfers, hotéis com café da manhã e seguro viagem'],
  'destinos': ['salvador', 'morro-de-sao-paulo'],
 },
 {
  'slug': 'recife-porto-de-galinhas',
  'titulo': 'Recife e Porto de Galinhas',
  'periodo': '20 a 26 de fevereiro de 2027',
  'duracao': '7 dias · 6 noites',
  'cia': 'GOL',
  'ate': '2027-02-20',
  'foto': 'img/galeria/porto-de-galinhas/01.jpg',
  'texto': 'Três noites em Porto de Galinhas, com as piscinas naturais e o centrinho charmoso, e três noites em Recife, '
           'com a orla de Boa Viagem, o Recife Antigo e um passeio por Olinda.',
  'destaques': ['Chegada a Recife às 14h05 e volta no fim da tarde',
                '3 noites em Porto de Galinhas e 3 em Recife, com café da manhã',
                'Passeio por Olinda e pelo Recife Antigo incluído',
                'Transfers nas duas cidades e seguro viagem'],
  'destinos': ['porto-de-galinhas', 'recife-olinda'],
 },
 {
  'slug': 'fernando-de-noronha',
  'titulo': 'Fernando de Noronha',
  'periodo': '04 a 10 de março de 2027',
  'duracao': '7 dias · 6 noites',
  'cia': 'Azul',
  'ate': '2027-03-04',
  'foto': 'img/galeria/fernando-de-noronha/02.jpg',
  'texto': 'Seis noites inteiras na ilha para conhecer com calma a Baía do Sancho, a Baía dos Porcos e o mergulho '
           'com tartarugas. Você chega a Noronha no mesmo dia em que sai de Porto Alegre.',
  'destaques': ['Conexão curta em Recife: na ilha às 15h do primeiro dia',
                '6 noites em pousada com café da manhã, à sua escolha',
                'Transfers de chegada e saída',
                'Seguro viagem incluído'],
  'destinos': ['fernando-de-noronha'],
 },
 {
  'slug': 'jalapao',
  'titulo': 'Jalapão',
  'periodo': '08 a 15 de maio de 2027',
  'duracao': '8 dias · 7 noites',
  'cia': 'Azul',
  'ate': '2027-05-08',
  'foto': 'img/galeria/jalapao/01.jpg',
  'texto': 'Uma expedição de 4x4 com guia especializado pelos fervedouros de água cristalina, as dunas douradas, '
           'a Cachoeira da Formiga e a Lagoa do Japonês, com pousadas e refeições incluídas no Jalapão.',
  'destaques': ['Chegada a Palmas às 10h20 e volta no início da noite',
                'Veículo 4x4 com guia condutor especializado em off-road',
                'Pousadas no Jalapão com café da manhã, almoço e jantar',
                'Entradas nos atrativos, transfers e seguro viagem'],
  'destinos': ['jalapao'],
 },
]
