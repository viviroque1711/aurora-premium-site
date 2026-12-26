# Onda 2: aplicativo para dentista (a página-mãe já é a agenda odontológica).
MAE = ('agenda-para-clinica-odontologica', 'Sistema para clínica odontológica')
WA = 'Olá! Tenho uma clínica odontológica e quero implantar o Aurora Premium hoje.'
I = '/img/'
AGENDA = None
APP = {
    'slug': 'aplicativo-para-dentista',
    'mae': MAE, 'wa': WA,
    'crumb': 'Aplicativo para dentista',
    'play_no_fim': True,
    'title': 'Aplicativo para Dentista: Agenda Odontológica | Aurora Premium',
    'desc': 'Aplicativo para dentista no Android e iPhone: agenda odontológica, pacientes, retornos e confirmação de consulta no WhatsApp.',
    'hero': {
        'h1': 'Aplicativo para dentista: agenda odontológica e pacientes no celular',
        'lead': 'Este aplicativo para dentista mostra no celular as consultas do dia, os pacientes e quem precisa voltar, para o dentista e para quem administra a clínica. Baixe o Aurora Premium na App Store ou no Google Play e entre com o e-mail da conta.',
        'sub': 'É o mesmo sistema da recepção: a consulta marcada no computador aparece no celular do dentista. O aplicativo funciona no iPhone, pela App Store, e no Android, pelo Google Play.',
        'rodape': 'Sem conta? São 14 dias grátis, sem cartão.',
        'img': (I + 'aplicativo-para-dentista-agenda-dos-dentistas-no-celular-aurora-premium.webp', ''), 'retrato': True,
    },
    'secoes': [
        {
            'id': 'dentista', 'menu': 'Para o dentista',
            'h2': 'App para dentista: a agenda da cadeira no celular',
            'lead': 'Antes de chamar o próximo paciente, o dentista olha o celular e já sabe o procedimento e o histórico.',
            'itens': [
                ('A própria agenda,', 'com avaliação, limpeza, restauração, canal ou manutenção de aparelho.'),
                ('Paciente confirmado ou não', 'pelo lembrete do WhatsApp.'),
                ('Prontuário odontológico', 'com anamnese, radiografias e plano de tratamento.'),
                ('Aviso de consulta nova,', 'com as notificações ligadas no Android.'),
            ],
        },
        {
            'id': 'clinica', 'menu': 'Para a clínica',
            'h2': 'Aplicativo para clínica odontológica: pacientes e retornos à mão',
            'lead': 'Quem administra a clínica vê a lista de pacientes, os retornos e os tratamentos em aberto no celular, para chamar cada um na hora certa.',
            'itens': [
                ('Lista de pacientes', 'com busca por nome, e-mail ou telefone.'),
                ('Retornos e tratamentos em aberto', 'separados para contato.'),
                ('Agenda de todos os dentistas', 'e comissão de cada um.'),
            ],
            'img': (I + 'aplicativo-para-dentista-lista-de-pacientes-no-celular-aurora-premium.webp', ''), 'retrato': True, 'rev': True,
        },
        {
            'id': 'diferenca', 'menu': 'App e consultório',
            'h2': 'O que muda entre o aplicativo e o sistema do consultório',
            'lead': 'No computador da recepção ficam a agenda por dentista e cadeira, o odontograma, os convênios e o financeiro. No celular ficam o dia de cada dentista, os pacientes e os retornos. É a mesma conta: a consulta concluída no celular entra no histórico do paciente e no caixa.',
            'links': [('/agenda-para-clinica-odontologica/', 'Veja a agenda odontológica e o sistema para clínica'), ('/lembrete-de-agendamento-whatsapp/', 'Como funciona a confirmação de consulta pelo WhatsApp')],
        },
        {
            'id': 'baixar', 'menu': 'Como baixar',
            'h2': 'Como instalar o aplicativo para dentista',
            'lead': 'Sem mudar nada no consultório:',
            'passos': [
                ('Abra a App Store ou o Google Play', 'e procure por Aurora Premium, ou use o selo desta página.'),
                ('Instale o Aurora Premium Agendamento CRM,', 'publicado pela Roque Business Evolution.'),
                ('Entre com o e-mail da conta;', 'sem conta, abra uma no site com 14 dias grátis.'),
                ('Cadastre os dentistas', 'e escolha o que cada perfil vê.'),
            ],
        },
        {
            'id': 'iphone', 'menu': 'iPhone',
            'h2': 'Dentista com iPhone consegue usar?',
            'lead': 'Consegue. O aplicativo do Aurora Premium está na App Store; a conta da clínica é aberta pelo site e o dentista entra no iPhone com o e-mail. O paciente não precisa de aplicativo nenhum: ele marca pelo link e confirma a consulta no WhatsApp.',
        },
    ],
    'trio': {
        'id': 'mais-da-clinica',
        'h2': 'O aplicativo faz parte do sistema da clínica odontológica',
        'lead': 'Agenda, pacientes e prontuário são os mesmos no celular e no computador.',
        'cards': [
            ('Agenda odontológica', 'Agenda por dentista e cadeira, odontograma, prontuário e convênios.', '/agenda-para-clinica-odontologica/', 'Ver o sistema para clínica odontológica'),
            ('Lembrete pelo WhatsApp', 'O paciente confirma a presença pela mensagem.', '/lembrete-de-agendamento-whatsapp/', 'Ver o lembrete de agendamento'),
            ('Planos', 'O aplicativo vem em todos os planos, a partir de R$ 39,90 por mês.', '/planos/', 'Ver os planos'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre o aplicativo para dentista',
    'faq': [
        ('O aplicativo para dentista é pago à parte?', 'Não. Ele vem em todos os planos do Aurora Premium, a partir de R$ 39,90 por mês, com 14 dias de teste grátis.'),
        ('O dentista vê o prontuário do paciente no celular?', 'Sim, conforme a permissão do perfil. Anamnese, radiografias e plano de tratamento são os mesmos do sistema.'),
        ('Tem aplicativo para dentista no iPhone?', 'Tem. O aplicativo está na App Store, para iPhone, e no Google Play, para Android. No iPhone, a conta é aberta pelo site.'),
        ('O paciente precisa baixar o aplicativo?', 'Não. O paciente marca pelo link da clínica e recebe a confirmação da consulta no WhatsApp.'),
        ('Dá para ver quem precisa voltar?', 'Sim. A lista de retornos e tratamentos em aberto mostra quem chamar e quando.'),
        ('Funciona para consultório com um só dentista?', 'Sim. O plano para quem atende sozinho começa em R$ 39,90 por mês, com agenda, lembrete pelo WhatsApp e pacientes no celular.'),
    ],
    'final': {
        'h2': 'Coloque a agenda odontológica no seu celular hoje',
        'lead': 'Abra a conta com 14 dias grátis, baixe o aplicativo e cadastre os dentistas da clínica.',
    },
    'ld_tipo': 'MobileApplication',
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Aplicativo para dentista',
    'ld_desc': 'Aplicativo para dentista e clínica odontológica no Android e no iPhone: agenda por dentista, pacientes, retornos, prontuário odontológico e confirmação de consulta pelo WhatsApp no celular, com permissões por perfil.',
    'ld_os': 'Android, iOS',
    'ld_features': ['Agenda odontológica no celular', 'Lista de pacientes com busca', 'Retornos e tratamentos em aberto', 'Prontuário odontológico', 'Confirmação de consulta pelo WhatsApp', 'Permissões por perfil'],
    'og': ('Aplicativo para|dentista', 'Agenda odontológica e pacientes no Android e no iPhone', 'aplicativo-para-dentista-agenda-dos-dentistas-no-celular-aurora-premium.webp', 'celular',
           'Arte de compartilhamento com a agenda dos dentistas no aplicativo para celular e o título “Aplicativo para dentista”'),
}
