# Onda 3: agenda para spa (pedido da Viviane em 26/12/2026: construir a onda 3).
MAE = ('sistema-para-spa', 'Sistema para spa')
WA = 'Olá! Tenho um spa e quero implantar a agenda do Aurora Premium hoje.'
I = '/img/'
AGENDA = {
    'slug': 'agenda-para-spa',
    'mae': MAE, 'wa': WA,
    'crumb': 'Agenda para spa',
    'title': 'Agenda para Spa: Salas, Terapeutas e Day Spa | Aurora Premium',
    'desc': 'Agenda para spa e day spa: a cliente marca pelo link, cada massagem reserva sala e terapeuta e o ritual entra em sequência na agenda. Teste 14 dias grátis.',
    'hero': {
        'h1': 'Agenda para spa com agendamento online por sala, terapeuta e ritual de day spa',
        'lead': 'Esta agenda para spa resolve o ponto que mais trava o dia: a massagem precisa da terapeuta livre e da sala livre ao mesmo tempo, e o ofurô não pode ser marcado duas vezes. Para começar, cadastre as salas, as terapeutas e os serviços com a duração de cada um e divulgue o link; são 14 dias grátis, sem cartão.',
        'sub': 'A cliente escolhe a massagem ou o ritual pelo celular, a qualquer hora, e só vê horários em que tudo o que o serviço precisa está disponível.',
        'rodape': 'Usa agenda de papel, planilha ou outro sistema? A Central de Migração traz clientes, pacotes e histórico.',
        'img': (I + 'agenda-para-spa-sistema-para-spa-aurora-premium.webp', ''),
    },
    'secoes': [
        {
            'id': 'agendamento-online', 'menu': 'Agendamento online',
            'h2': 'Agendamento online para spa pelo site e pelo Instagram',
            'lead': 'Quem procura um spa muitas vezes está planejando um presente ou um dia de descanso e quer resolver na hora. O site do spa já vem com o botão de agendar e a vitrine dos serviços.',
            'passos': [
                ('Escolhe o serviço ou o ritual,', 'com foto, duração e preço.'),
                ('Escolhe o dia e o horário,', 'entre os que têm sala e terapeuta livres.'),
                ('Recebe a confirmação pelo WhatsApp', 'assim que o horário é marcado, e o atendimento aparece na agenda.'),
            ],
            'paras': ['O mesmo link vai na bio do Instagram, no status do WhatsApp e no QR code da recepção, sem a cliente precisar instalar nada.'],
            'img': (I + 'sistema-para-spa-site-com-agendamento-aurora-premium.webp', ''),
        },
        {
            'id': 'salas', 'menu': 'Salas e terapeutas',
            'h2': 'Agenda de salas do spa cruzada com a agenda de cada terapeuta',
            'lead': 'Sala de massagem, cabine facial, ofurô e suíte de casal: cada espaço fica cadastrado com os serviços que comporta. Na recepção, a agenda mostra uma coluna por sala ou por terapeuta, por dia ou por semana.',
            'itens': [
                ('Horários, intervalos e folgas', 'de cada terapeuta, fora do link nos dias de descanso.'),
                ('Tempo de preparo da sala', 'entre uma cliente e outra: trocar a roupa de cama, aquecer as pedras, encher o ofurô.'),
                ('Encaixe sem conflito:', 'o espaço livre da grade já considera a sala e a terapeuta.'),
                ('Massagem toda semana', 'fica no automático com o agendamento recorrente.'),
                ('Status de cada horário:', 'pendente, confirmado, concluído, não compareceu ou cancelado.'),
            ],
        },
        {
            'id': 'day-spa', 'menu': 'Day spa',
            'h2': 'Agenda de day spa: o ritual inteiro em sequência',
            'lead': 'Um ritual de day spa junta, por exemplo, banho de ofurô, massagem e facial na mesma visita. Na agenda, cada etapa entra em seguida da outra, na sua sala e com a sua terapeuta, e a cliente recebe um único lembrete para a visita toda. No ritual a dois, as duas clientes ficam na mesma suíte e no mesmo horário.',
            'links': [('/sistema-para-spa/', 'Pacotes, terapeutas e caixa no sistema para spa')],
        },
        {
            'id': 'lembrete', 'menu': 'Lembrete',
            'h2': 'Lembrete de massagem pelo WhatsApp para não deixar a sala vazia',
            'lead': 'Uma sala parada no spa é um horário que não volta. Por isso, além da confirmação na marcação, a cliente recebe o lembrete cerca de 24 horas e de novo cerca de 3 horas antes, com o serviço, o horário, o endereço e o botão para confirmar a presença. O texto pode trazer orientações, como chegar alguns minutos antes para o roupão. O lembrete vem em todos os planos e serve para confirmar presença; mudança de horário é combinada com a recepção.',
            'img': (I + 'sistema-para-spa-lembrete-whatsapp-aurora-premium.webp', ''), 'retrato': True, 'rev': True,
            'links': [('/lembrete-de-agendamento-whatsapp/', 'Como funciona o lembrete de agendamento pelo WhatsApp'),
                      ('/blog/reduzir-faltas-no-show-agenda-online/', 'Como reduzir faltas na agenda do spa')],
        },
        {
            'id': 'pacotes', 'menu': 'Pacotes',
            'h2': 'Pacote de massagens e vale-presente na agenda do spa',
            'lead': 'No pacote de drenagem ou de massagem, cada atendimento concluído desconta uma sessão, e a falta não consome o saldo. Na hora de marcar, a recepção vê quantas sessões ainda restam e, quando o pacote está no fim, recebe o aviso para oferecer a renovação. O pagamento é registrado no caixa, no Pix ou na maquininha que o spa já usa.',
        },
        {
            'id': 'movimento', 'menu': 'Dias cheios',
            'h2': 'Agenda do spa nos dias de maior procura',
            'lead': 'Sábados, véspera de feriado e datas como Dia das Mães enchem a agenda de rituais e casais. Abra esses dias com antecedência no link, reserve a suíte de casal para os rituais a dois e acompanhe pelo status quem ainda não confirmou. Depois do movimento, a lista de clientes que passaram do intervalo de cuidado mostra quem chamar de volta.',
            'links': [('/planos/', 'Ver os planos do Aurora Premium')],
        },
    ],
    'tabela': {
        'id': 'comparativo',
        'h2': 'Agenda de papel ou agenda online para spa?',
        'lead': 'O que muda num sábado com massagens, ofurô e rituais de day spa.',
        'canto': 'Situação',
        'colunas': ('Agenda de papel e WhatsApp', 'Agenda do Aurora Premium'),
        'linhas': [
            ('Cliente quer presentear à noite', 'Espera a resposta do spa', 'Marca sozinha pelo site'),
            ('Ofurô marcado duas vezes', 'Alguém descobre na recepção', 'O horário ocupado nem aparece'),
            ('Ritual de day spa', 'Três anotações soltas', 'Etapas em sequência, cada uma na sua sala'),
            ('Cliente esquece', 'Sala e terapeuta paradas', 'Lembrete 24 horas e cerca de 3 horas antes'),
        ],
    },
    'trio': {
        'id': 'mais-do-spa',
        'h2': 'A agenda faz parte do sistema do spa',
        'lead': 'O atendimento concluído desconta a sessão do pacote, calcula a comissão da terapeuta e entra no caixa.',
        'cards': [
            ('Sistema para spa', 'Pacotes, comissão das terapeutas, estoque de cosméticos, caixa e fidelização.', '/sistema-para-spa/', 'Ver o sistema para spa'),
            ('Lembrete pelo WhatsApp', 'Confirmação na marcação e lembrete antes de cada horário.', '/lembrete-de-agendamento-whatsapp/', 'Ver o lembrete de agendamento'),
            ('Aplicativo para spa', 'A agenda de cada sala e de cada terapeuta no celular, no Android e no iPhone.', '/aplicativo-para-spa/', 'Ver o aplicativo para spa'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre a agenda para spa',
    'faq': [
        ('Como funciona a agenda de um spa?', 'Cada serviço fica ligado à sala que usa e às terapeutas que o fazem, com duração e tempo de preparo. A agenda só oferece um horário quando a sala e a terapeuta estão livres juntas, e a cliente pode marcar sozinha pelo link do spa.'),
        ('Dá para marcar um ritual de day spa com várias etapas?', 'Sim. As etapas entram em sequência na agenda, cada uma na sua sala e com a sua terapeuta, e a cliente recebe um único lembrete para a visita toda.'),
        ('A agenda para spa separa ofurô, cabine e sala de massagem?', 'Separa. Cada espaço é cadastrado com os serviços que comporta, e a recepção pode ver a agenda por sala ou por terapeuta.'),
        ('A cliente consegue agendar massagem pelo Instagram?', 'Sim. O link de agendamento do spa vai na bio do Instagram e no status do WhatsApp, e a cliente marca pelo navegador do celular, sem instalar aplicativo.'),
        ('Como agendar massagem para casal no mesmo horário?', 'Cadastre a suíte de casal como uma sala e marque as duas clientes nela, no mesmo horário, cada uma com a sua terapeuta.'),
        ('A agenda para spa tem teste grátis?', 'Sim. São 14 dias grátis, sem cartão de crédito, com o link de agendamento e o lembrete pelo WhatsApp já funcionando.'),
    ],
    'final': {
        'h2': 'Abra a agenda do seu spa no link hoje',
        'lead': 'Cadastre as salas, as terapeutas e os serviços com a duração de cada um e mande o link para as clientes.',
    },
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Agenda para spa',
    'ld_desc': 'Agenda para spa e day spa com agendamento online pelo link, sala e terapeuta reservadas juntas, tempo de preparo da sala, rituais de day spa em sequência, pacotes de sessões e lembrete pelo WhatsApp 24 horas e cerca de 3 horas antes.',
    'ld_os': 'Web, Android, iOS',
    'ld_features': ['Link de agendamento do spa', 'Agenda por sala e por terapeuta', 'Tempo de preparo da sala', 'Ritual de day spa em sequência', 'Agendamentos recorrentes', 'Saldo do pacote de sessões', 'Lembrete pelo WhatsApp 24 horas e cerca de 3 horas antes'],
    'og': ('Agenda para|spa', 'Sala, terapeuta e ritual de day spa na mesma agenda',
           'agenda-para-spa-sistema-para-spa-aurora-premium.webp', None,
           'Arte de compartilhamento com a agenda semanal de massagens e rituais do spa no notebook e o título “Agenda para spa”'),
}
APP = None
