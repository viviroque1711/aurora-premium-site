# Manicure (página-mãe: esmalteria): agenda e aplicativo. Texto próprio de cada página.
MAE = ('sistema-para-esmalteria', 'Sistema para esmalteria')
WA = 'Olá! Tenho uma esmalteria e quero implantar o Aurora Premium hoje.'
I = '/img/'

AGENDA = {
    'slug': 'agenda-para-manicure',
    'mae': MAE, 'wa': WA,
    'crumb': 'Agenda para manicure',
    'title': 'Agenda para Manicure e Esmalteria Online | Aurora Premium',
    'desc': 'Agenda para manicure e esmalteria: a cliente agenda pelo link, recebe lembrete no WhatsApp e você organiza os horários de cada manicure. Teste 14 dias grátis.',
    'hero': {
        'h1': 'Agenda para manicure com agendamento online e lembrete no WhatsApp',
        'lead': 'Esta agenda para manicure serve tanto para quem atende sozinha quanto para a esmalteria com várias mesas: a cliente marca a mão, o pé ou o gel pelo link e o horário cai na coluna da manicure certa. Para começar, cadastre os serviços com a duração real e mande o link; são 14 dias grátis, sem cartão.',
        'sub': 'Sem mensagem perguntando horário no meio de uma cutilagem: a cliente vê só o que está livre, e o lembrete pelo WhatsApp pede a confirmação antes do atendimento.',
        'rodape': 'Usa caderno ou outro sistema? A Central de Migração traz as clientes e os serviços.',
        'img': (I + 'agenda-para-manicure-sistema-para-esmalteria-aurora-premium.webp', ''),
    },
    'secoes': [
        {
            'id': 'agenda-online', 'menu': 'Agenda online',
            'h2': 'Agenda online para manicure: a cliente marca sozinha',
            'lead': 'O link da esmalteria fica na bio do Instagram e no status do WhatsApp. A cliente escolhe o serviço, a manicure e um horário vago, a qualquer hora, sem baixar aplicativo.',
            'passos': [
                ('Serviço com o tempo certo.', 'Mão simples, pé e mão, esmaltação em gel, alongamento e nail art têm durações diferentes, e o horário oferecido respeita isso.'),
                ('Manicure preferida.', 'A cliente fiel marca direto com a profissional dela, pelo link da esmalteria ou pelo link pessoal da manicure.'),
                ('Confirmação na hora.', 'Assim que o horário é marcado, a cliente recebe a confirmação e o atendimento aparece na agenda.'),
            ],
            'img': (I + 'sistema-para-esmalteria-site-com-agendamento-aurora-premium.webp', ''),
        },
        {
            'id': 'mesas', 'menu': 'Por manicure',
            'h2': 'Agenda para esmalteria com uma coluna por manicure',
            'lead': 'Na recepção, cada manicure tem a sua coluna, por dia, semana ou mês. O sistema só aceita horário livre, então o encaixe nunca cai em cima de outra cliente.',
            'itens': [
                ('Intervalo entre atendimentos', 'para limpar a mesa e esterilizar o material.'),
                ('Folga de cada manicure', 'fora do link de agendamento.'),
                ('Encaixe pela grade:', 'um clique no espaço livre cria o atendimento.'),
                ('Status do horário:', 'pendente, confirmado, concluído, não compareceu ou cancelado.'),
            ],
        },
        {
            'id': 'manutencao', 'menu': 'Manutenção do gel',
            'h2': 'Manutenção do alongamento na agenda, no intervalo de cada cliente',
            'lead': 'Alongamento em gel pede manutenção a cada poucas semanas. Com o pacote de sessões, você define quantas manutenções e o intervalo em dias; quando uma é concluída, a próxima entra na agenda contando da visita real. Se a cliente faltar, a sessão não é descontada do pacote.',
        },
        {
            'id': 'lembrete', 'menu': 'Lembrete',
            'h2': 'Lembrete no WhatsApp com botão para confirmar o horário',
            'lead': 'Além da confirmação na hora da marcação, a cliente recebe o lembrete 24 horas e cerca de 3 horas antes, com serviço, horário e manicure, e confirma a presença pela mensagem. A mensagem pode ser ajustada ao tom da sua esmalteria, e o lembrete vem em todos os planos. Ele só confirma a presença; mudança de horário continua sendo combinada com a esmalteria.',
            'links': [('/lembrete-de-agendamento-whatsapp/', 'Detalhes do lembrete de agendamento pelo WhatsApp'), ('/blog/reduzir-faltas-no-show-agenda-online/', 'Como reduzir faltas na esmalteria')],
            'img': (I + 'sistema-para-esmalteria-lembrete-whatsapp-aurora-premium.webp', ''), 'rev': True,
        },
        {
            'id': 'sozinha', 'menu': 'Manicure autônoma',
            'h2': 'Agenda para manicure que atende sozinha ou em domicílio',
            'lead': 'Quem atende sozinha também ganha tempo: o link responde por você enquanto as mãos estão ocupadas, o lembrete reduz o bolo de última hora e o histórico mostra a cor e o serviço da última visita de cada cliente. O plano para quem trabalha sozinha começa em R$ 39,90 por mês.',
        },
    ],
    'tabela': {
        'id': 'comparativo',
        'h2': 'Agenda de papel ou agenda online para manicure?',
        'lead': 'O que muda num dia de esmalteria cheia.',
        'canto': 'Situação', 'colunas': ('Agenda de papel e WhatsApp', 'Agenda do Aurora Premium'),
        'linhas': [
            ('Cliente quer marcar à noite', 'Responde no dia seguinte', 'Marca sozinha pelo link'),
            ('Gel e mão simples no mesmo espaço', 'O gel atrasa o resto do dia', 'Cada serviço com a sua duração'),
            ('Manutenção do alongamento', 'Depende da memória da cliente', 'Próxima sessão no intervalo combinado'),
            ('Cliente esquece', 'Mesa parada', 'Lembrete 24 horas e 3 horas antes'),
        ],
    },
    'trio': {
        'id': 'mais-da-esmalteria',
        'h2': 'Da agenda ao celular de cada manicure',
        'lead': 'O horário marcado alimenta a comissão da manicure, o caixa e o estoque de esmaltes.',
        'cards': [
            ('Sistema para esmalteria', 'Comissão, caixa, estoque de esmaltes e fidelização.', '/sistema-para-esmalteria/', 'Ver o sistema para esmalteria'),
            ('Aplicativo para manicure', 'A agenda e a comissão de cada manicure no celular.', '/aplicativo-para-manicure/', 'Ver o aplicativo para manicure'),
            ('Planos', 'A partir de R$ 39,90 por mês para quem atende sozinha e R$ 157 para esmalterias com equipe.', '/planos/', 'Ver os planos'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre a agenda para manicure',
    'faq': [
        ('A cliente precisa instalar algo para marcar com a manicure?', 'Não. Ela abre o link da esmalteria no navegador do celular e escolhe o serviço, a manicure e o horário.'),
        ('Dá para deixar um intervalo entre uma cliente e outra?', 'Sim. Você define o intervalo entre atendimentos para a limpeza da mesa e dos materiais, e a agenda respeita esse tempo.'),
        ('Como a agenda controla a manutenção do gel?', 'Com o pacote de sessões: você define quantas manutenções e o intervalo em dias, e a próxima entra na agenda contando da visita real.'),
        ('Serve para manicure que atende em casa ou sozinha?', 'Sim. O plano para quem trabalha sozinha começa em R$ 39,90 por mês e tem link de agendamento, lembrete pelo WhatsApp e histórico das clientes.'),
        ('Quando a cliente recebe o lembrete do horário?', 'A confirmação sai na hora da marcação, e o lembrete chega 24 horas e cerca de 3 horas antes, com o botão para confirmar a presença.'),
        ('A agenda online para manicure tem teste grátis?', 'Sim. São 14 dias grátis, sem cartão de crédito.'),
    ],
    'final': {
        'h2': 'Abra a sua agenda para manicure no link hoje',
        'lead': 'Cadastre os serviços com a duração de cada um, defina o intervalo entre clientes e divulgue o link.',
    },
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Agenda para manicure',
    'ld_desc': 'Agenda para manicure e esmalteria com agendamento online pelo link, coluna por manicure, duração por serviço, intervalo entre atendimentos, pacote de manutenção do gel e lembrete pelo WhatsApp com botão de confirmar presença.',
    'ld_os': 'Web, Android, iOS',
    'ld_features': ['Link de agendamento da esmalteria e de cada manicure', 'Coluna por manicure', 'Duração própria por serviço', 'Intervalo entre atendimentos', 'Pacote de manutenção do alongamento em gel', 'Lembrete pelo WhatsApp 24 horas e cerca de 3 horas antes'],
    'og': ('Agenda para|manicure', 'A cliente marca pelo link e recebe o lembrete no WhatsApp', 'agenda-para-manicure-sistema-para-esmalteria-aurora-premium.webp', None,
           'Arte de compartilhamento com a agenda das manicures no notebook e no celular e o título “Agenda para manicure”'),
}

APP = {
    'slug': 'aplicativo-para-manicure',
    'mae': MAE, 'wa': WA,
    'crumb': 'Aplicativo para manicure',
    'play_no_fim': True,
    'title': 'Aplicativo para Manicure: Agenda e Clientes | Aurora Premium',
    'desc': 'Aplicativo para manicure no Android e iPhone: agenda, clientes, comissão e caixa no celular, para manicure autônoma ou esmalteria.',
    'hero': {
        'h1': 'Aplicativo para manicure: agenda, clientes e caixa no celular',
        'lead': 'Este aplicativo para manicure é para a profissional autônoma e para a esmalteria acompanharem horários, clientes, comissão e caixa no celular. Baixe o Aurora Premium no Google Play ou na App Store e entre com o e-mail da sua conta.',
        'sub': 'É o mesmo sistema da recepção: o horário marcado no computador aparece no celular da manicure na hora. O aplicativo está no Google Play, para Android, e na App Store, para iPhone.',
        'rodape': 'Sem conta ainda? São 14 dias grátis, sem cartão.',
        'img': (I + 'aplicativo-para-manicure-agenda-do-dia-no-celular-aurora-premium.webp', ''), 'retrato': True,
    },
    'secoes': [
        {
            'id': 'autonoma', 'menu': 'Manicure autônoma',
            'h2': 'App para manicure autônoma: a esmalteria inteira no celular',
            'lead': 'Para quem atende sozinha, o celular vira recepção, caixa e caderno de clientes ao mesmo tempo.',
            'itens': [
                ('Horários do dia', 'com a cliente e o serviço de cada um.'),
                ('Ficha de cada cliente', 'com o histórico das visitas.'),
                ('Caixa do dia:', 'o que entrou no Pix, no cartão e no dinheiro.'),
                ('Aviso de agendamento novo,', 'se as notificações estiverem ligadas no Android.'),
            ],
            'img': (I + 'aplicativo-para-manicure-clientes-no-celular-aurora-premium.webp', ''), 'retrato': True,
        },
        {
            'id': 'esmalteria', 'menu': 'Para a esmalteria',
            'h2': 'Aplicativo para esmalteria: a dona e cada manicure com o seu acesso',
            'lead': 'Na esmalteria com equipe, cada manicure entra com o próprio acesso e vê o que você liberar para o perfil dela.',
            'itens': [
                ('A própria agenda', 'e os próximos horários.'),
                ('Quanto tem de comissão a receber', 'e o que já foi pago.'),
                ('Escala e folgas', 'da semana.'),
            ],
            'nota': 'A dona vê a agenda de todas, o caixa e as comissões da equipe. Quem preferir pode usar o mesmo acesso pelo navegador do celular.',
            'img': (I + 'aplicativo-para-manicure-caixa-no-celular-aurora-premium.webp', ''), 'retrato': True, 'rev': True,
        },
        {
            'id': 'diferenca', 'menu': 'App e computador',
            'h2': 'O que muda entre o aplicativo e o sistema no computador',
            'lead': 'Os dados são os mesmos. No computador da recepção ficam a grade completa, o cadastro de serviços, o estoque de esmaltes e os relatórios. No celular ficam o dia de cada manicure, a ficha da cliente e a comissão. O atendimento concluído no celular já entra no caixa e na comissão.',
            'links': [('/agenda-para-manicure/', 'Veja a agenda para manicure com agendamento online'), ('/modulos/', 'Conheça os módulos do Aurora Premium')],
        },
        {
            'id': 'baixar', 'menu': 'Como baixar',
            'h2': 'Como instalar o aplicativo para manicure',
            'lead': 'Em poucos minutos, sem mudar nada na recepção:',
            'passos': [
                ('No celular Android, abra o Google Play', 'e procure por Aurora Premium, ou toque no botão desta página.'),
                ('Instale o Aurora Premium Agendamento CRM', 'da Roque Business Evolution.'),
                ('Entre com o e-mail da conta;', 'se ainda não tiver, crie uma com 14 dias grátis.'),
                ('Na esmalteria com equipe,', 'cadastre as manicures e escolha o que cada perfil vê.'),
            ],
        },
        {
            'id': 'iphone', 'menu': 'iPhone',
            'h2': 'Manicure com iPhone pode usar?',
            'lead': 'Pode. O aplicativo do Aurora Premium está na App Store. No iPhone, a conta é criada pelo site e o aplicativo é usado para entrar. As clientes não precisam instalar nada: elas marcam pelo link no navegador de qualquer celular e recebem o lembrete no WhatsApp.',
        },
    ],
    'trio': {
        'id': 'mais-da-esmalteria',
        'h2': 'O aplicativo faz parte do sistema da esmalteria',
        'lead': 'O que aparece no celular vem da agenda e do sistema de gestão.',
        'cards': [
            ('Agenda para manicure', 'Link de agendamento, coluna por manicure e manutenção do gel.', '/agenda-para-manicure/', 'Ver a agenda para manicure'),
            ('Sistema para esmalteria', 'Comissão, caixa e estoque de esmaltes.', '/sistema-para-esmalteria/', 'Ver o sistema para esmalteria'),
            ('Planos', 'O aplicativo vem em todos os planos, a partir de R$ 39,90 por mês.', '/planos/', 'Ver os planos'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre o aplicativo para manicure',
    'faq': [
        ('O aplicativo para manicure é grátis?', 'Ele vem incluído em todos os planos do Aurora Premium, que começam em R$ 39,90 por mês, e dá para testar 14 dias grátis, sem cartão.'),
        ('Tem o aplicativo para manicure no iPhone?', 'Sim. O aplicativo está na App Store, para iPhone, e no Google Play, para Android. No iPhone, a conta é criada pelo site.'),
        ('A manicure da equipe vê o faturamento da esmalteria?', 'Só se você permitir. As permissões são por perfil, e cada manicure vê o que for liberado para ela.'),
        ('A cliente precisa baixar o aplicativo?', 'Não. O aplicativo é da manicure e da esmalteria; a cliente marca pelo link e recebe o lembrete no WhatsApp.'),
        ('Dá para usar o aplicativo sem a internet?', 'O Aurora Premium precisa de internet para mostrar a agenda atualizada, porque o celular e o computador usam os mesmos dados ao mesmo tempo.'),
        ('Os dados do aplicativo e do computador são os mesmos?', 'Sim. É a mesma conta: o que a recepção marca aparece no celular, e o que a manicure conclui entra no caixa e na comissão.'),
    ],
    'final': {
        'h2': 'Baixe o aplicativo e organize as suas clientes hoje',
        'lead': 'Crie a conta com 14 dias grátis, instale o aplicativo e mande o link de agendamento para as clientes.',
    },
    'ld_tipo': 'MobileApplication',
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Aplicativo para manicure',
    'ld_desc': 'Aplicativo para manicure autônoma e esmalteria no Android e no iPhone: agenda do dia, ficha das clientes, comissão e caixa no celular, com permissões por perfil e aviso de agendamento novo.',
    'ld_os': 'Android, iOS',
    'ld_features': ['Agenda da manicure no celular', 'Ficha e histórico das clientes', 'Caixa do dia', 'Comissão de cada manicure', 'Permissões por perfil', 'Aviso de agendamento novo no Android'],
    'og': ('Aplicativo para|manicure', 'Agenda, clientes e caixa no celular, no Android', 'aplicativo-para-manicure-clientes-no-celular-aurora-premium.webp', 'celular',
           'Arte de compartilhamento com o resumo das clientes da esmalteria no aplicativo Android e o título “Aplicativo para manicure”'),
}
