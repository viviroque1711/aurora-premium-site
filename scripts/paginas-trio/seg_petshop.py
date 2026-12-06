# Pet shop: só a agenda de banho e tosa nesta onda (o aplicativo é da onda 2).
MAE = ('sistema-para-pet-shop', 'Sistema para pet shop')
WA = 'Olá! Tenho um pet shop e quero implantar o Aurora Premium hoje.'
I = '/img/'
import os as _os
GRADE = open(_os.path.join(_os.path.dirname(__file__), 'grade_petshop.html')).read()

AGENDA = {
    'slug': 'agenda-para-banho-e-tosa',
    'mae': MAE, 'wa': WA,
    'crumb': 'Agenda de banho e tosa',
    'title': 'Agenda para Banho e Tosa e Pet Shop Online | Aurora Premium',
    'desc': 'Agenda para banho e tosa: o tutor agenda pelo link, recebe lembrete no WhatsApp e você organiza tosadores, táxi dog e day care. Teste 14 dias grátis.',
    'hero': {
        'h1': 'Agenda para banho e tosa com agendamento online e lembrete no WhatsApp',
        'lead': 'Esta agenda para banho e tosa é para o pet shop que quer o tutor marcando sozinho e banhistas, tosadores, day care e táxi dog no mesmo quadro. Para começar, cadastre os serviços com duração e preço, coloque a equipe na agenda e divulgue o link; são 14 dias grátis, sem cartão.',
        'sub': 'Nada de pet esperando no balcão porque dois banhos foram marcados no mesmo horário: o link só mostra o que está livre, e o tutor confirma pelo WhatsApp.',
        'rodape': 'Usa caderno ou outro sistema? A Central de Migração traz tutores, pets e histórico.',
        'img': (I + 'agenda-para-banho-e-tosa-sistema-para-pet-shop-aurora-premium.webp', ''),
    },
    'secoes': [
        {
            'id': 'agendamento-online', 'menu': 'Agendamento online',
            'h2': 'Agendamento online no pet shop: o tutor marca o banho pelo link',
            'lead': 'O link do pet shop vai no Instagram, no status do WhatsApp e num QR code no balcão. O tutor escolhe o serviço, o profissional e o horário livre, de dia ou de noite, sem baixar nada, e o banho já aparece na coluna do banhista.',
            'img': (I + 'sistema-para-pet-shop-site-com-agendamento-aurora-premium.webp', ''),
        },
        {
            'id': 'equipe', 'menu': 'Banhistas e tosadores',
            'h2': 'Agenda banho e tosa com banhistas, tosadores e serviços extras lado a lado',
            'lead': 'Na recepção, cada banhista e tosador tem a sua coluna, por dia, semana ou mês, e hotelzinho, day care e táxi dog entram como serviços na mesma agenda, cada um com duração e preço.',
            'itens': [
                ('Encaixe com um clique', 'no horário livre, sem colocar dois pets no mesmo espaço.'),
                ('Banho toda semana:', 'o horário recorrente fica reservado sozinho.'),
                ('Pacote de banhos com saldo:', 'falta ou cancelamento não consome sessão.'),
                ('Busca e entrega:', 'o táxi dog aparece na agenda como qualquer outro serviço.'),
            ],
            'depois': GRADE,
        },
        {
            'id': 'lembrete', 'menu': 'Lembrete',
            'h2': 'Lembrete do banho no WhatsApp do tutor',
            'lead': 'Cada horário gera um lembrete pelo WhatsApp, 24 horas e cerca de 3 horas antes, com o nome do pet e o botão “Confirmar presença”. Ele vem em todos os planos e só confirma a presença; mudança de horário continua sendo combinada com o pet shop. Faltas ficam registradas como “não compareceu”.',
            'links': [('/lembrete-de-agendamento-whatsapp/', 'Entenda o lembrete de agendamento pelo WhatsApp'), ('/blog/reduzir-faltas-no-show-agenda-online/', 'Como reduzir faltas no banho e tosa')],
        },
        {
            'id': 'retorno', 'menu': 'Retorno do pet',
            'h2': 'Agenda para pet shop que mostra quem passou da hora do banho',
            'lead': 'O cadastro guarda o último banho de cada pet. Quem passou do intervalo de costume aparece numa lista pronta para você chamar o tutor, com o nome do pet e a data da última visita.',
            'img': (I + 'sistema-para-pet-shop-cadastro-de-clientes-e-pets-aurora-premium.webp', ''), 'rev': True,
        },
        {
            'id': 'sabado', 'menu': 'Sábado cheio',
            'h2': 'Como organizar a agenda de banho e tosa no sábado',
            'lead': 'O sábado concentra a procura do pet shop. Quatro ajustes ajudam a dar conta:',
            'passos': [
                ('Defina o tempo de cada serviço pelo porte', 'do pet: o banho de um golden não cabe no tempo de um shih tzu.'),
                ('Separe a coluna do táxi dog', 'para a busca e a entrega não atrasarem o banho.'),
                ('Feche a escala da equipe', 'para o link mostrar só quem trabalha no dia.'),
                ('Veja quem não confirmou', 'o lembrete e chame só esses tutores na sexta.'),
            ],
        },
    ],
    'tabela': {
        'id': 'comparativo',
        'h2': 'Caderno ou agenda online para banho e tosa?',
        'lead': 'A diferença num dia de pet shop cheio.',
        'canto': 'Situação', 'colunas': ('Caderno e WhatsApp', 'Agenda do Aurora Premium'),
        'linhas': [
            ('Tutor quer marcar à noite', 'Resposta só no dia seguinte', 'Marca pelo link'),
            ('Dois banhos no mesmo horário', 'Pet esperando no balcão', 'O horário ocupado sai do link'),
            ('Pacote de banhos', 'Contagem no papel', 'Saldo de sessões na agenda'),
            ('Tutor esquece o banho', 'Banhista parado', 'Lembrete 24 horas e 3 horas antes'),
        ],
    },
    'trio': {
        'id': 'mais-do-pet-shop',
        'h2': 'A agenda faz parte do sistema do pet shop',
        'lead': 'O banho marcado aqui já entra no caixa, na comissão do banhista e no histórico do pet.',
        'cards': [
            ('Sistema para pet shop', 'Cadastro de tutores e pets, estoque, caixa e comissão.', '/sistema-para-pet-shop/', 'Ver o sistema para pet shop'),
            ('Aplicativo para pet shop', 'Os banhos do dia, a ficha do pet e a comissão no celular de cada banhista.', '/aplicativo-para-pet-shop/', 'Ver o aplicativo para pet shop'),
            ('Planos', 'A partir de R$ 39,90 por mês para quem atende sozinho e R$ 157 para pet shops com equipe.', '/planos/', 'Ver os planos'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre a agenda para banho e tosa',
    'faq': [
        ('O tutor precisa de aplicativo para marcar o banho?', 'Não. O tutor abre o link do pet shop no navegador do celular e escolhe o serviço, o profissional e o horário.'),
        ('Dá para colocar day care e táxi dog na agenda de banho e tosa?', 'Sim. Hotelzinho, day care e táxi dog são cadastrados como serviços, com duração e preço, e entram na mesma agenda.'),
        ('Como funciona o pacote de banhos na agenda?', 'O pacote guarda o saldo de sessões do pet, e falta ou cancelamento não desconta sessão.'),
        ('O tempo do banho muda pelo porte do pet?', 'Você cadastra cada serviço com a duração que ele leva, por exemplo banho de porte pequeno e de porte grande, e a agenda reserva esse tempo.'),
        ('Quando o tutor recebe o lembrete do banho?', 'O lembrete pelo WhatsApp sai 24 horas e cerca de 3 horas antes, com o botão para confirmar a presença.'),
        ('A agenda para banho e tosa tem teste grátis?', 'Sim. São 14 dias grátis, sem cartão de crédito.'),
    ],
    'final': {
        'h2': 'Organize a agenda de banho e tosa ainda hoje',
        'lead': 'Cadastre os serviços com duração e preço, coloque banhistas e tosadores na escala e divulgue o link do pet shop.',
    },
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Agenda para banho e tosa',
    'ld_desc': 'Agenda para banho e tosa com agendamento online pelo link do pet shop, coluna por banhista e tosador, hotelzinho, day care e táxi dog na mesma agenda, pacotes de banho com saldo e lembrete pelo WhatsApp para o tutor.',
    'ld_os': 'Web, Android, iOS',
    'ld_features': ['Agendamento online pelo link do pet shop', 'Coluna por banhista e tosador', 'Hotelzinho, day care e táxi dog na mesma agenda', 'Pacotes de banho com saldo de sessões', 'Banho recorrente', 'Lembrete pelo WhatsApp para o tutor'],
    'og': ('Agenda para|banho e tosa', 'O tutor marca pelo link e recebe o lembrete no WhatsApp', 'agenda-para-banho-e-tosa-sistema-para-pet-shop-aurora-premium.webp', None,
           'Arte de compartilhamento com a agenda de banho e tosa no notebook e o título “Agenda para banho e tosa”'),
}
APP = None
