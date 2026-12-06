# Onda 2: aplicativo para clínica veterinária (a agenda é da onda 1, em seg_veterinaria.py).
MAE = ('sistema-para-clinica-veterinaria', 'Sistema para clínica veterinária')
WA = 'Olá! Tenho uma clínica veterinária e quero implantar o Aurora Premium hoje.'
I = '/img/'
AGENDA = None
APP = {
    'slug': 'aplicativo-para-clinica-veterinaria',
    'mae': MAE, 'wa': WA,
    'crumb': 'Aplicativo',
    'play_no_fim': True,
    'title': 'Aplicativo para Clínica Veterinária | Aurora Premium',
    'desc': 'Aplicativo para clínica veterinária no Android e iPhone: agenda de consultas e vacinas, ficha dos pets e caixa no celular. Teste 14 dias grátis.',
    'hero': {
        'h1': 'Aplicativo para clínica veterinária: agenda, tutores e pets no celular',
        'lead': 'Este aplicativo para clínica veterinária é para o veterinário que quer ver as consultas do dia, o tutor e o histórico do pet no celular, entre um atendimento e outro. Baixe o Aurora Premium no Google Play ou na App Store e entre com o e-mail da conta da clínica.',
        'sub': 'É o mesmo sistema da recepção: a consulta marcada no balcão aparece no celular do veterinário na hora. O aplicativo está no Google Play, para Android, e na App Store, para iPhone.',
        'rodape': 'Ainda sem conta? São 14 dias grátis, sem cartão.',
        'img': (I + 'aplicativo-para-clinica-veterinaria-agenda-dos-veterinarios-no-celular-aurora-premium.webp', ''), 'retrato': True,
    },
    'secoes': [
        {
            'id': 'veterinario', 'menu': 'Para o veterinário',
            'h2': 'App para clínica veterinária: o plantão na palma da mão',
            'lead': 'No intervalo entre uma castração e uma consulta, o veterinário abre o celular e sabe o que vem a seguir.',
            'itens': [
                ('A própria coluna da agenda,', 'com consulta, retorno, exame, cirurgia e vacina de cada horário.'),
                ('O tutor e o pet', 'de cada atendimento, com o histórico já registrado.'),
                ('Prontuário e carteira de vacinação', 'do pet, com a data do próximo reforço.'),
                ('Aviso de agendamento novo,', 'se as notificações estiverem ativas no Android.'),
            ],
        },
        {
            'id': 'dono', 'menu': 'Para o dono',
            'h2': 'O que o dono da clínica acompanha no celular',
            'lead': 'Quem administra a clínica vê a agenda de todos os veterinários, o caixa e o que está para entrar e sair, sem esperar o fechamento do mês.',
            'itens': [
                ('Projeção do caixa', 'com o que a clínica tem a receber e a pagar nos próximos dias.'),
                ('Comissão de cada veterinário', 'calculada a cada atendimento concluído.'),
                ('Vacinas para vencer:', 'o alerta aparece no painel para a equipe chamar o tutor.'),
            ],
            'img': (I + 'aplicativo-para-clinica-veterinaria-projecao-de-caixa-no-celular-aurora-premium.webp', ''), 'retrato': True, 'rev': True,
        },
        {
            'id': 'diferenca', 'menu': 'App e computador',
            'h2': 'Aplicativo e sistema da recepção: os mesmos dados',
            'lead': 'A recepção trabalha no computador, com a grade completa, o cadastro de tutores e pets e o financeiro. O veterinário usa o celular para o dia dele. Não há cópia nem sincronização manual: é a mesma conta, e o atendimento concluído no celular já entra no caixa e no prontuário.',
            'links': [('/agenda-veterinaria/', 'Veja a agenda veterinária online'), ('/lembrete-de-agendamento-whatsapp/', 'Como o tutor recebe o lembrete da consulta')],
        },
        {
            'id': 'baixar', 'menu': 'Como baixar',
            'h2': 'Como instalar o aplicativo da clínica veterinária',
            'lead': 'Sem mudar nada no que a recepção já usa:',
            'passos': [
                ('Abra a App Store no iPhone ou o Google Play no Android', 'e procure por Aurora Premium, ou toque no selo desta página.'),
                ('Instale o Aurora Premium Agendamento CRM,', 'publicado pela Roque Business Evolution.'),
                ('Entre com o e-mail da conta da clínica;', 'quem ainda não tem conta cria uma pelo site, com 14 dias grátis.'),
                ('Cadastre os veterinários', 'e escolha o que cada perfil pode ver.'),
            ],
        },
        {
            'id': 'iphone', 'menu': 'iPhone',
            'h2': 'E quem usa iPhone na clínica?',
            'lead': 'Usa normalmente: o aplicativo do Aurora Premium está na App Store. No iPhone, a conta da clínica é criada pelo site e o veterinário só entra com o e-mail. O tutor não depende do aplicativo: ele marca a consulta pelo link da clínica e recebe o lembrete no WhatsApp.',
        },
    ],
    'trio': {
        'id': 'mais-da-clinica',
        'h2': 'O aplicativo faz parte do sistema da clínica',
        'lead': 'O que aparece no celular nasce na agenda e no prontuário.',
        'cards': [
            ('Agenda veterinária', 'Consultas, cirurgias e vacinas por veterinário, com lembrete ao tutor.', '/agenda-veterinaria/', 'Ver a agenda veterinária online'),
            ('Sistema para clínica veterinária', 'Prontuário do pet, vacinas, estoque e financeiro.', '/sistema-para-clinica-veterinaria/', 'Ver o sistema para clínica veterinária'),
            ('Planos', 'O aplicativo vem em todos os planos, a partir de R$ 39,90 por mês.', '/planos/', 'Ver os planos'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre o aplicativo para clínica veterinária',
    'faq': [
        ('O aplicativo para clínica veterinária tem custo extra?', 'Não. Ele vem em todos os planos do Aurora Premium, a partir de R$ 39,90 por mês, com 14 dias de teste grátis.'),
        ('O veterinário consegue ver o histórico do pet no celular?', 'Sim. O prontuário do pet, com consultas, exames, vacinas e anexos, é o mesmo do sistema da recepção.'),
        ('Tem aplicativo da clínica veterinária para iPhone?', 'Sim. O aplicativo está na App Store, para iPhone, e no Google Play, para Android. No iPhone, a conta da clínica é criada pelo site.'),
        ('O tutor precisa baixar o aplicativo?', 'Não. O aplicativo é da equipe. O tutor marca pelo link da clínica no navegador e recebe o lembrete da consulta no WhatsApp.'),
        ('O veterinário vê o financeiro da clínica?', 'Só se você liberar. As permissões são por perfil, e cada pessoa da equipe vê o que for permitido para ela.'),
        ('O aplicativo avisa quando entra uma consulta nova?', 'Sim, no Android, com as notificações ativadas no aparelho. Elas podem ser desligadas nas configurações do celular.'),
    ],
    'final': {
        'h2': 'Leve a agenda da clínica no bolso de cada veterinário',
        'lead': 'Crie a conta da clínica com 14 dias grátis, baixe o aplicativo na App Store ou no Google Play e cadastre a equipe.',
    },
    'ld_tipo': 'MobileApplication',
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Aplicativo para clínica veterinária',
    'ld_desc': 'Aplicativo para clínica veterinária no Android e no iPhone: agenda de consultas, cirurgias e vacinas por veterinário, tutor e histórico do pet, projeção de caixa e comissão no celular, com permissões por perfil.',
    'ld_os': 'Android, iOS',
    'ld_features': ['Agenda por veterinário no celular', 'Tutor e histórico do pet', 'Prontuário e carteira de vacinação', 'Projeção de caixa', 'Permissões por perfil', 'Aviso de agendamento novo no Android'],
    'og': ('Aplicativo para|clínica veterinária', 'Agenda, tutores e pets no celular, no Android e no iPhone', 'aplicativo-para-clinica-veterinaria-agenda-dos-veterinarios-no-celular-aurora-premium.webp', 'celular',
           'Arte de compartilhamento com a agenda dos veterinários no aplicativo para celular e o título “Aplicativo para clínica veterinária”'),
}
