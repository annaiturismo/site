# -*- coding: utf-8 -*-
# Hotéis da Seleção Annaí. Para incluir um hotel, copie um bloco e ajuste.
# Foto: img/selecao/<slug>.jpg (1200 x 800 px, proporção 3:2). Sem foto, o card mostra um fundo azul com o nome.
# Depois de editar: python3 _gerador/gerar_selecao.py

REGIOES = [
    ('alagoas', 'Alagoas'),
    ('ceara', 'Ceará'),
    ('pernambuco', 'Pernambuco'),
    ('rio-grande-do-norte', 'Rio Grande do Norte'),
    ('bahia', 'Bahia'),
]

HOTEIS = [
    {
        'slug': 'kenoa', 'regiao': 'alagoas',
        'nome': 'Kenoa Exclusive Beach Spa & Resort',
        'local': 'Barra de São Miguel, AL',
        'estilo': 'Pé na areia',
        'texto': 'Poucas suítes, todas com hidromassagem privativa, à beira de um mar calmo de lagoas e piscinas naturais. Spa completo e serviço pessoal, com ares de casa de praia de família.',
        'itens': ['Spa', 'Suítes com hidro', 'Romântico'],
    },
    {
        'slug': 'gungaporanga', 'regiao': 'alagoas',
        'nome': 'Gungaporanga Hotel',
        'local': 'Barra de São Miguel, AL',
        'estilo': 'Vista e natureza',
        'texto': 'Bangalôs construídos com materiais sustentáveis e decorados com artesanato alagoano, no alto da falésia, com uma das vistas mais bonitas do litoral sul de Alagoas.',
        'itens': ['Bangalôs', 'Vista panorâmica', 'Casais'],
    },
    {
        'slug': 'flor-de-lis', 'regiao': 'alagoas',
        'nome': 'Flor de Lis Exclusive Hotel',
        'local': 'Garça Torta, Maceió, AL',
        'estilo': 'Boutique',
        'texto': 'Hotel boutique de apenas 14 acomodações, a poucos passos da praia de Garça Torta, no litoral norte de Maceió. Atendimento atencioso, enxoval de algodão egípcio e o bistrô da casa.',
        'itens': ['14 acomodações', 'Bistrô', 'Perto de Maceió'],
    },
    {
        'slug': 'carmel-taiba', 'regiao': 'ceara',
        'nome': 'Carmel Taíba Exclusive Resort',
        'local': 'Taíba, São Gonçalo do Amarante, CE',
        'estilo': 'Design e exclusividade',
        'texto': 'O resort mais exclusivo da rede Carmel, com arquitetura e paisagismo assinados, piscina de cartão-postal e vilas com jacuzzi privativa, numa praia ainda pouco explorada a oeste de Fortaleza.',
        'itens': ['Vilas privativas', 'Gastronomia', 'Design'],
    },
    {
        'slug': 'carmel-charme', 'regiao': 'ceara',
        'nome': 'Carmel Charme Resort',
        'local': 'Praia do Barro Preto, Aquiraz, CE',
        'estilo': 'Charme e sossego',
        'texto': 'Resort pé na areia com 35 acomodações entre bangalôs, lofts e suítes, cercado por jardins tropicais. Privacidade e tranquilidade a pouco mais de 30 km de Fortaleza.',
        'itens': ['Bangalôs', 'Spa', 'Casais e famílias'],
    },
    {
        'slug': 'essenza', 'regiao': 'ceara',
        'nome': 'Essenza Hotel',
        'local': 'Jericoacoara, CE',
        'estilo': 'Pé na areia',
        'texto': 'De frente para o mar de Jericoacoara, com piscina de borda infinita, spa e bistrô. Fica a poucos passos da vila e da Duna do Pôr do Sol, para curtir Jeri com conforto de hotel cinco estrelas.',
        'itens': ['Borda infinita', 'Spa', 'Pôr do sol'],
    },
    {
        'slug': 'nannai', 'regiao': 'pernambuco',
        'nome': 'Nannai Muro Alto',
        'local': 'Muro Alto, Porto de Galinhas, PE',
        'estilo': 'Bangalôs com piscina',
        'texto': 'Famoso pelos bangalôs com piscina privativa, à beira da piscina natural de Muro Alto. Um clássico do alto padrão em Pernambuco para casais e famílias.',
        'itens': ['Piscina privativa', 'Spa', 'Casais e famílias'],
    },
    {
        'slug': 'toca-da-coruja', 'regiao': 'rio-grande-do-norte',
        'nome': 'Toca da Coruja',
        'local': 'Praia da Pipa, RN',
        'estilo': 'Natureza e charme',
        'texto': 'Bangalôs espalhados em meio à mata atlântica, a poucos minutos do centrinho de Pipa. Uma das pousadas mais charmosas do Nordeste, com gastronomia elogiada e serviço impecável.',
        'itens': ['Bangalôs na mata', 'Gastronomia', 'Romântico'],
    },
    {
        'slug': 'txai', 'regiao': 'bahia',
        'nome': 'Txai Resort Itacaré',
        'local': 'Itacaré, BA',
        'estilo': 'Natureza e bem-estar',
        'texto': 'Entre o coqueiral, a mata atlântica e uma praia quase particular, com bangalôs amplos e spa. Para quem quer desacelerar no sul da Bahia com conforto e privacidade.',
        'itens': ['Spa', 'Praia tranquila', 'Bem-estar'],
    },
]
