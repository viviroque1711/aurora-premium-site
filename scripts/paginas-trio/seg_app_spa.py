# Onda 3: aplicativo para spa (critério atendido em 26/12/2026: "aplicativo de spa" e
# "aplicativo de gerenciamento de spa" com impressões Web na página-mãe nos últimos 28 dias).
# Imagens: as artes de spa já aprovadas na página-mãe. Fotos reais do app de spa no celular entram depois.
MAE = ('sistema-para-spa', 'Sistema para spa')
WA = 'Olá! Tenho um spa e quero implantar o Aurora Premium hoje.'
I = '/img/'
AGENDA = None
APP = {
    'slug': 'aplicativo-para-spa',
    'mae': MAE, 'wa': WA,
    'crumb': 'Aplicativo',
    'play_no_fim': True,
    'title': 'Aplicativo para Spa: Agenda e Gestão no Celular | Aurora Premium',
    'desc': 'Aplicativo para spa no Android e iPhone: agenda por sala e terapeuta, pacotes de sessões, comissões e caixa do day spa no celular. 14 dias grátis.',
    'hero': {
        'h1': 'Aplicativo para spa: agenda por sala, terapeutas e caixa no celular',
        'lead': 'O aplicativo para spa do Aurora Premium põe no celular a agenda de cada sala e de cada terapeuta, os pacotes das clientes e o caixa do dia. Baixe na App Store ou no Google Play e entre com o e-mail da conta do spa.',
        'sub': 'O app e o computador da recepção usam a mesma conta: o ritual de day spa marcado no balcão aparece na hora no celular da massoterapeuta.',
        'rodape': 'Ainda não tem conta? São 14 dias grátis, sem cartão.',
        'img': (I + 'sistema-para-spa-visao-geral-aurora-premium.webp', ''),
    },
    'secoes': [
        {
            'id': 'terapeuta', 'menu': 'Para a terapeuta',
            'h2': 'App para massoterapeuta: a próxima sala e a próxima cliente',
            'lead': 'Entre uma massagem com pedras quentes e um banho de ofurô, a terapeuta abre o celular e já sabe para onde vai.',
            'itens': [
                ('Os atendimentos do dia', 'com a sala, a cabine ou o ofurô de cada um.'),
                ('O ritual de day spa em sequência,', 'com o horário de cada etapa.'),
                ('O histórico da cliente:', 'serviços anteriores, terapeuta preferida e produtos comprados.'),
                ('A tela "Minhas comissões",', 'com o que ela já tem a receber no mês.'),
            ],
        },
        {
            'id': 'gestao', 'menu': 'Para quem administra',
            'h2': 'Aplicativo de gerenciamento de spa para quem cuida do negócio',
            'lead': 'Quem administra o spa acompanha pelo celular a ocupação das salas, a receita do dia e o desempenho da equipe, sem ficar presa à recepção.',
            'itens': [
                ('Agendamentos, receita e clientes ativos', 'na visão geral.'),
                ('Fluxo de caixa', 'com o previsto e o realizado.'),
                ('Taxa de ocupação', 'de cada terapeuta e de cada sala.'),
                ('Pacotes perto do fim,', 'para oferecer a renovação na hora certa.'),
            ],
        },
        {
            'id': 'lembrete', 'menu': 'Lembrete',
            'h2': 'A cliente do spa confirma pelo WhatsApp, sem baixar nada',
            'lead': 'Quem baixa o app é a equipe. A cliente agenda pelo site do spa e recebe a confirmação no WhatsApp; o lembrete sai 24 horas e cerca de 3 horas antes, com o link para ver o horário e confirmar a presença, e a resposta aparece no aplicativo.',
            'img': (I + 'sistema-para-spa-lembrete-whatsapp-aurora-premium.webp', ''), 'retrato': True, 'rev': True,
            'links': [('/lembrete-de-agendamento-whatsapp/', 'Como funciona o lembrete de agendamento')],
        },
        {
            'id': 'computador', 'menu': 'Celular e recepção',
            'h2': 'O que fica no aplicativo e o que fica no computador do spa',
            'lead': 'No computador da recepção ficam a grade completa de salas, o cadastro de serviços e pacotes, o estoque de cosméticos e os relatórios para o contador. No celular ficam o dia de cada terapeuta e os números que a gestão precisa ver. Quando o atendimento é concluído no celular, a sessão sai do pacote, o óleo sai do estoque e o valor entra no caixa.',
            'links': [('/sistema-para-spa/', 'Veja o sistema para spa completo'), ('/sistema-para-rede-de-spas/', 'Tem mais de uma unidade? Sistema para rede de spas'), ('/planos/', 'O aplicativo vem em todos os planos')],
        },
        {
            'id': 'baixar', 'menu': 'Como baixar',
            'h2': 'Como instalar o aplicativo do spa',
            'lead': 'São quatro passos:',
            'passos': [
                ('Procure Aurora Premium', 'na App Store ou no Google Play.'),
                ('Instale o Aurora Premium Agendamento CRM,', 'publicado pela Roque Business Evolution.'),
                ('Entre com o e-mail da conta do spa;', 'se ainda não tem conta, crie no site com 14 dias grátis.'),
                ('Cadastre as terapeutas e as salas', 'e escolha o que cada perfil pode ver.'),
            ],
        },
    ],
    'trio': {
        'id': 'mais-do-spa',
        'h2': 'O aplicativo faz parte do sistema para spa',
        'lead': 'Salas, terapeutas, pacotes e caixa são os mesmos no celular e no computador.',
        'cards': [
            ('Sistema para spa', 'Agenda por sala e terapeuta, day spa, pacotes, estoque e financeiro.', '/sistema-para-spa/', 'Ver o sistema para spa'),
            ('Lembrete pelo WhatsApp', 'Confirmação de presença pela mensagem, incluída em todos os planos.', '/lembrete-de-agendamento-whatsapp/', 'Ver o lembrete de agendamento'),
            ('Agenda para spa', 'Como a cliente marca a massagem ou o day spa pelo site, com a sala e a terapeuta livres.', '/agenda-para-spa/', 'Ver a agenda para spa'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre o aplicativo para spa',
    'faq': [
        ('Qual é o melhor aplicativo para spa?', 'É o que mostra no celular a agenda por sala e por terapeuta, controla o saldo dos pacotes e confirma os horários pelo WhatsApp. O Aurora Premium faz isso no Android e no iPhone, com 14 dias de teste grátis.'),
        ('O aplicativo para spa é cobrado à parte?', 'Não. Ele vem em todos os planos do Aurora Premium, que começam em R$ 39,90 por mês.'),
        ('Tem aplicativo para spa no iPhone?', 'Sim. O Aurora Premium está na App Store e no Google Play. No iPhone, a conta do spa é criada pelo site e a equipe entra no app com o e-mail.'),
        ('A cliente do spa precisa instalar o aplicativo?', 'Não. Ela agenda pelo site do spa no navegador e recebe a confirmação e o lembrete no WhatsApp.'),
        ('A terapeuta vê a agenda das colegas?', 'Depende do perfil. Nas permissões, você define se cada profissional vê só a própria agenda ou a do spa inteiro.'),
        ('O aplicativo serve para day spa?', 'Serve. O ritual de day spa aparece com as etapas em sequência, cada uma na sua sala e com a sua terapeuta.'),
    ],
    'final': {
        'h2': 'Leve a agenda do spa no bolso',
        'lead': 'Crie a conta com 14 dias grátis, instale o aplicativo e cadastre as salas e as terapeutas do spa.',
    },
    'ld_tipo': 'MobileApplication',
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Aplicativo para spa',
    'ld_desc': 'Aplicativo para spa e day spa no Android e no iPhone: agenda por sala e por terapeuta, rituais de day spa, histórico da cliente, saldo de pacotes, comissões, ocupação e caixa no celular, com permissões por perfil.',
    'ld_os': 'Android, iOS',
    'ld_features': ['Agenda por sala e terapeuta no celular', 'Ritual de day spa em sequência', 'Saldo de pacotes de sessões', 'Tela Minhas comissões', 'Visão geral com receita e fluxo de caixa', 'Permissões por perfil'],
    'og': ('Aplicativo para|spa', 'Agenda por sala, terapeutas e caixa no celular', 'sistema-para-spa-visao-geral-aurora-premium.webp', '',
           'Arte de compartilhamento com a visão geral do spa no notebook e no celular e o título “Aplicativo para spa”'),
}
