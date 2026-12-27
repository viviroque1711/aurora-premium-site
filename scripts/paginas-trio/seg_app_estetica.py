# Onda 2: aplicativo para clínica de estética (a agenda de estética é da onda 3).
MAE = ('sistema-para-clinica-de-estetica', 'Sistema para clínica de estética')
WA = 'Olá! Tenho uma clínica de estética e quero implantar o Aurora Premium hoje.'
I = '/img/'
AGENDA = None
APP = {
    'slug': 'aplicativo-para-clinica-de-estetica',
    'mae': MAE, 'wa': WA,
    'crumb': 'Aplicativo',
    'play_no_fim': True,
    'title': 'Aplicativo para Clínica de Estética | Aurora Premium',
    'desc': 'Aplicativo para clínica de estética no Android e iPhone: agenda de procedimentos, ficha das clientes e caixa no celular. Teste 14 dias grátis.',
    'hero': {
        'h1': 'Aplicativo para clínica de estética: agenda, clientes e fotos no celular',
        'lead': 'Este aplicativo para clínica de estética é para a esteticista consultar os procedimentos do dia, a ficha e as fotos de antes e depois da cliente pelo celular. Baixe o Aurora Premium na App Store ou no Google Play e entre com o e-mail da conta da clínica.',
        'sub': 'É o mesmo sistema da recepção: a sessão marcada no computador aparece no celular da profissional. Ele está na App Store, para iPhone, e no Google Play, para Android.',
        'rodape': 'Ainda não tem conta? São 14 dias grátis, sem cartão.',
        'img': (I + 'aplicativo-para-clinica-de-estetica-agenda-e-calendario-no-celular-aurora-premium.webp', ''), 'retrato': True,
    },
    'secoes': [
        {
            'id': 'esteticista', 'menu': 'Para a esteticista',
            'h2': 'App para esteticista: a sessão de hoje antes de a cliente chegar',
            'lead': 'Entre uma limpeza de pele e uma drenagem, a esteticista confere no celular o que vem a seguir.',
            'itens': [
                ('Os procedimentos do dia', 'na própria coluna da agenda.'),
                ('Ficha de anamnese da cliente,', 'com os cuidados registrados.'),
                ('Prontuário com fotos de antes e depois,', 'guardadas em área privada.'),
                ('Saldo do pacote:', 'quantas sessões a cliente já fez e quantas faltam.'),
            ],
        },
        {
            'id': 'dona', 'menu': 'Para a dona',
            'h2': 'O que a dona da clínica acompanha no celular',
            'lead': 'A visão do dia mostra quantos atendimentos há hoje e amanhã, os alertas, a receita e os serviços ativos, sem abrir o computador da recepção.',
            'itens': [
                ('Agenda de todas as profissionais', 'e salas.'),
                ('Receita do dia e comissões', 'calculadas a cada atendimento concluído.'),
                ('Clientes que passaram do prazo de voltar,', 'para chamar no momento certo.'),
            ],
            'img': (I + 'aplicativo-para-clinica-de-estetica-visao-do-dia-no-celular-aurora-premium.webp', ''), 'retrato': True, 'rev': True,
        },
        {
            'id': 'diferenca', 'menu': 'Celular e recepção',
            'h2': 'O que fica no aplicativo e o que fica no computador',
            'lead': 'Na recepção ficam a grade completa por profissional e sala, o cadastro de procedimentos e pacotes, o estoque e os relatórios. No celular ficam o dia da profissional, a ficha e as fotos da cliente. É a mesma conta, então a sessão concluída no celular já desconta do pacote e entra no caixa.',
            'links': [('/sistema-para-clinica-de-estetica/', 'Veja o sistema para clínica de estética'), ('/agenda-para-clinica-de-estetica/', 'Agenda para clínica de estética, com salas e sessões do pacote'), ('/lembrete-de-agendamento-whatsapp/', 'Lembrete das sessões pelo WhatsApp')],
        },
        {
            'id': 'baixar', 'menu': 'Como baixar',
            'h2': 'Como baixar o aplicativo da clínica de estética',
            'lead': 'Leva poucos minutos:',
            'passos': [
                ('Abra a App Store ou o Google Play', 'no celular e procure por Aurora Premium.'),
                ('Instale o Aurora Premium Agendamento CRM,', 'da Roque Business Evolution.'),
                ('Entre com o e-mail da conta da clínica;', 'quem não tem conta cria uma no site, com 14 dias grátis.'),
                ('Cadastre as profissionais', 'e defina o que cada perfil pode ver, como fotos e financeiro.'),
            ],
        },
        {
            'id': 'iphone', 'menu': 'iPhone',
            'h2': 'Esteticista com iPhone pode usar?',
            'lead': 'Pode. O Aurora Premium está na App Store; no iPhone, a conta da clínica é aberta pelo site e a esteticista entra no aplicativo com o e-mail. As clientes continuam marcando pelo link da clínica e recebendo o lembrete no WhatsApp, em qualquer celular.',
        },
    ],
    'trio': {
        'id': 'mais-da-clinica',
        'h2': 'O aplicativo faz parte do sistema da clínica de estética',
        'lead': 'Agenda, pacotes, anamnese e fotos são os mesmos no celular e no computador.',
        'cards': [
            ('Sistema para clínica de estética', 'Agenda por profissional e sala, pacotes, anamnese e prontuário com fotos.', '/sistema-para-clinica-de-estetica/', 'Ver o sistema para clínica de estética'),
            ('Lembrete pelo WhatsApp', 'A cliente confirma a presença pela mensagem.', '/lembrete-de-agendamento-whatsapp/', 'Ver o lembrete de agendamento'),
            ('Planos', 'O aplicativo vem em todos os planos, a partir de R$ 39,90 por mês.', '/planos/', 'Ver os planos'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre o aplicativo para clínica de estética',
    'faq': [
        ('O aplicativo para clínica de estética tem custo adicional?', 'Não. Ele vem em todos os planos do Aurora Premium, a partir de R$ 39,90 por mês, com 14 dias de teste grátis.'),
        ('As fotos de antes e depois aparecem no celular?', 'Sim. O prontuário com as fotos é o mesmo do sistema, guardado em área privada e visível para quem tiver permissão.'),
        ('Tem aplicativo para clínica de estética no iPhone?', 'Sim. Está na App Store, para iPhone, e no Google Play, para Android. No iPhone, a conta é criada pelo site.'),
        ('A cliente precisa baixar o aplicativo?', 'Não. Ela marca pelo link da clínica no navegador e recebe o lembrete da sessão no WhatsApp.'),
        ('Dá para ver o saldo do pacote no celular?', 'Sim. O pacote mostra quantas sessões a cliente já fez e quantas faltam, e a falta não consome sessão.'),
        ('Cada esteticista vê só a própria agenda?', 'Depende do perfil. As permissões definem se a profissional vê só a agenda dela ou também a das colegas.'),
    ],
    'final': {
        'h2': 'Leve a agenda e as fichas da clínica no celular',
        'lead': 'Crie a conta com 14 dias grátis, instale o aplicativo e cadastre as profissionais da clínica.',
    },
    'ld_tipo': 'MobileApplication',
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Aplicativo para clínica de estética',
    'ld_desc': 'Aplicativo para clínica de estética no Android e no iPhone: agenda de procedimentos, ficha de anamnese, prontuário com fotos de antes e depois, saldo de pacotes, receita e comissões no celular, com permissões por perfil.',
    'ld_os': 'Android, iOS',
    'ld_features': ['Agenda de procedimentos no celular', 'Ficha de anamnese', 'Prontuário com fotos de antes e depois', 'Saldo do pacote de sessões', 'Visão do dia com receita e alertas', 'Permissões por perfil'],
    'og': ('Aplicativo para|clínica de estética', 'Agenda, clientes e fotos no Android e no iPhone', 'aplicativo-para-clinica-de-estetica-agenda-e-calendario-no-celular-aurora-premium.webp', 'celular',
           'Arte de compartilhamento com a agenda da clínica de estética no aplicativo para celular e o título “Aplicativo para clínica de estética”'),
}
