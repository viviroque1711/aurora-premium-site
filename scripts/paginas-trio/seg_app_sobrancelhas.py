# Onda 2: aplicativo para designer de sobrancelhas (a página-mãe já é a agenda).
MAE = ('agenda-para-designer-de-sobrancelhas', 'Sistema para designer de sobrancelhas')
WA = 'Olá! Sou designer de sobrancelhas e quero implantar o Aurora Premium hoje.'
I = '/img/'
AGENDA = None
APP = {
    'slug': 'aplicativo-para-designer-de-sobrancelhas',
    'mae': MAE, 'wa': WA,
    'crumb': 'Aplicativo',
    'play_no_fim': True,
    'title': 'Aplicativo para Designer de Sobrancelhas | Aurora Premium',
    'desc': 'Aplicativo para designer de sobrancelhas no Android e iPhone: agenda, clientes, retornos de henna e brow lamination e caixa no celular.',
    'hero': {
        'h1': 'Aplicativo para designer de sobrancelhas: agenda e clientes no celular',
        'lead': 'Este aplicativo para designer de sobrancelhas é para a profissional que atende sozinha ou no estúdio e quer a agenda, as clientes e os retornos no celular. Baixe o Aurora Premium no Google Play ou na App Store e entre com o e-mail da sua conta.',
        'sub': 'É o mesmo sistema do computador: o horário marcado na recepção aparece no celular da designer. Dá para usar no Android e no iPhone.',
        'rodape': 'Ainda sem conta? Teste 14 dias grátis, sem cartão.',
        'img': (I + 'aplicativo-para-designer-de-sobrancelhas-agenda-do-dia-no-celular-aurora-premium.webp', ''), 'retrato': True,
    },
    'secoes': [
        {
            'id': 'designer', 'menu': 'Para a designer',
            'h2': 'App para designer de sobrancelhas: o dia entre um design e outro',
            'lead': 'Com a pinça na mão, a designer só precisa de uma olhada no celular para saber quem vem a seguir.',
            'itens': [
                ('Design, henna, brow lamination e micropigmentação', 'na agenda, cada um com o seu tempo.'),
                ('Ficha de anamnese', 'com alergia à henna e outros cuidados da cliente.'),
                ('Fotos de antes e depois', 'no prontuário, em área privada.'),
                ('Aviso de horário novo,', 'com as notificações ligadas no Android.'),
            ],
        },
        {
            'id': 'retorno', 'menu': 'Retornos',
            'h2': 'Retorno da henna e da brow lamination no tempo certo',
            'lead': 'O pacote de sessões guarda o intervalo de cada cliente e marca a próxima sessão quando a anterior é concluída, contando da visita real. No celular, a dona do estúdio também vê quem passou de 30 e de 60 dias sem voltar, com a designer que atendeu.',
            'img': (I + 'aplicativo-para-designer-de-sobrancelhas-painel-no-celular-aurora-premium.webp', ''), 'retrato': True, 'rev': True,
        },
        {
            'id': 'diferenca', 'menu': 'App e computador',
            'h2': 'Aplicativo ou computador: o que usar em cada momento',
            'lead': 'Os dados são os mesmos. No computador ficam a grade completa, o cadastro de serviços, a comissão da equipe e os relatórios. No celular ficam o dia da designer, a ficha e as fotos da cliente. Quem atende sozinha pode fazer quase tudo pelo aplicativo.',
            'links': [('/agenda-para-designer-de-sobrancelhas/', 'Veja a agenda para designer de sobrancelhas'), ('/lembrete-de-agendamento-whatsapp/', 'O lembrete que a cliente recebe no WhatsApp')],
        },
        {
            'id': 'baixar', 'menu': 'Como baixar',
            'h2': 'Como instalar o aplicativo para designer de sobrancelhas',
            'lead': 'Em poucos minutos:',
            'passos': [
                ('No iPhone, abra a App Store; no Android, o Google Play', 'e procure por Aurora Premium, ou toque no selo desta página.'),
                ('Instale o Aurora Premium Agendamento CRM', 'da Roque Business Evolution.'),
                ('Entre com o e-mail da conta;', 'quem ainda não tem conta cria uma pelo site, com 14 dias grátis.'),
                ('No estúdio com equipe,', 'cadastre as designers e escolha o que cada perfil vê.'),
            ],
        },
        {
            'id': 'iphone', 'menu': 'iPhone',
            'h2': 'Designer com iPhone pode usar?',
            'lead': 'Pode, sim. O aplicativo do Aurora Premium está na App Store: a designer cria a conta pelo site e entra no iPhone com o e-mail. As clientes não precisam de aplicativo: elas marcam pelo link do estúdio e recebem o lembrete no WhatsApp.',
        },
    ],
    'trio': {
        'id': 'mais-do-estudio',
        'h2': 'O aplicativo faz parte do sistema do estúdio',
        'lead': 'Agenda, fichas, fotos e retornos são os mesmos no celular e no computador.',
        'cards': [
            ('Agenda para designer de sobrancelhas', 'Agenda por profissional, lembrete pelo WhatsApp e retorno no intervalo de cada cliente.', '/agenda-para-designer-de-sobrancelhas/', 'Ver a agenda para designer de sobrancelhas'),
            ('Lembrete pelo WhatsApp', 'A cliente confirma a presença pela mensagem.', '/lembrete-de-agendamento-whatsapp/', 'Ver o lembrete de agendamento'),
            ('Planos', 'O aplicativo vem em todos os planos, a partir de R$ 39,90 por mês.', '/planos/', 'Ver os planos'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre o aplicativo para designer de sobrancelhas',
    'faq': [
        ('O aplicativo para designer de sobrancelhas é pago?', 'Ele vem em todos os planos do Aurora Premium, a partir de R$ 39,90 por mês, e dá para testar 14 dias grátis, sem cartão.'),
        ('Tem aplicativo para designer de sobrancelhas no iPhone?', 'Tem. O aplicativo está na App Store, para iPhone, e no Google Play, para Android. No iPhone, a conta é criada pelo site.'),
        ('A ficha de anamnese aparece no celular?', 'Sim. A ficha com alergias e cuidados da cliente é a mesma do sistema, assim como as fotos de antes e depois.'),
        ('A cliente precisa baixar o aplicativo?', 'Não. Ela marca pelo link do estúdio no navegador e recebe o lembrete no WhatsApp.'),
        ('Como o aplicativo ajuda no retorno da henna?', 'O pacote de sessões marca a próxima sessão no intervalo combinado, e a lista de retenção mostra quem passou do prazo.'),
        ('Serve para designer que atende sozinha?', 'Sim. O plano para quem trabalha sozinha começa em R$ 39,90 por mês, com agenda, lembrete pelo WhatsApp e clientes no celular.'),
    ],
    'final': {
        'h2': 'Leve as suas clientes e a sua agenda no celular',
        'lead': 'Crie a conta com 14 dias grátis, baixe o aplicativo e mande o link de agendamento para as clientes.',
    },
    'ld_tipo': 'MobileApplication',
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Aplicativo para designer de sobrancelhas',
    'ld_desc': 'Aplicativo para designer de sobrancelhas no Android e no iPhone: agenda de design, henna, brow lamination e micropigmentação, ficha de anamnese, fotos de antes e depois, retornos e caixa no celular.',
    'ld_os': 'Android, iOS',
    'ld_features': ['Agenda da designer no celular', 'Ficha de anamnese', 'Fotos de antes e depois', 'Retorno no intervalo de cada cliente', 'Clientes sem retorno há 30 e 60 dias', 'Aviso de horário novo no Android'],
    'og': ('Aplicativo para|designer de sobrancelhas', 'Agenda e clientes no Android e no iPhone', 'aplicativo-para-designer-de-sobrancelhas-agenda-do-dia-no-celular-aurora-premium.webp', 'celular',
           'Arte de compartilhamento com a agenda do estúdio de sobrancelhas no aplicativo para celular e o título “Aplicativo para designer de sobrancelhas”'),
}
