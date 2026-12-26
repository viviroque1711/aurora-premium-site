# Onda 3: agenda para clínica de estética (pedido da Viviane em 26/12/2026: construir a onda 3).
MAE = ('sistema-para-clinica-de-estetica', 'Sistema para clínica de estética')
WA = 'Olá! Tenho uma clínica de estética e quero implantar a agenda do Aurora Premium hoje.'
I = '/img/'
AGENDA = {
    'slug': 'agenda-para-clinica-de-estetica',
    'mae': MAE, 'wa': WA,
    'crumb': 'Agenda para clínica de estética',
    'title': 'Agenda para Clínica de Estética Online e por Sala | Aurora Premium',
    'desc': 'Agenda para clínica de estética: a cliente marca pelo link, cada procedimento reserva sala e profissional e o pacote mostra a próxima sessão. 14 dias grátis.',
    'hero': {
        'h1': 'Agenda para clínica de estética com agendamento online, salas e sessões do pacote',
        'lead': 'Esta agenda para clínica de estética é para quem precisa encaixar avaliação, limpeza de pele, laser e drenagem sem duas clientes na mesma sala: cada procedimento tem a sua duração e já reserva a profissional e a sala certas. Para começar, cadastre os procedimentos, as salas e a equipe e divulgue o link; são 14 dias grátis, sem cartão.',
        'sub': 'A cliente escolhe o procedimento e o horário pelo celular, a qualquer hora. Quando ela chega, a esteticista já vê na agenda em que sessão do pacote ela está.',
        'rodape': 'Usa caderno, planilha ou outro sistema? A Central de Migração traz clientes, pacotes e histórico.',
        'img': (I + 'agenda-para-clinica-de-estetica-sistema-para-clinica-de-estetica-aurora-premium.webp', ''),
    },
    'secoes': [
        {
            'id': 'agendamento-online', 'menu': 'Agendamento online',
            'h2': 'Agendamento online para clínica de estética, 24 horas por dia',
            'lead': 'Boa parte das clientes de estética decide marcar à noite, depois do trabalho, quando a recepção já fechou. Com o link da clínica, ela não espera a resposta do dia seguinte.',
            'passos': [
                ('Escolhe o procedimento.', 'A vitrine mostra avaliação, faciais, corporais e depilação, cada um com a duração que você definiu.'),
                ('Escolhe a profissional, se quiser.', 'Quem já tem a esteticista preferida marca direto com ela; quem é nova vê o primeiro horário livre.'),
                ('Recebe a confirmação.', 'O horário entra na agenda como pendente, e a confirmação sai pelo WhatsApp assim que ele é marcado.'),
            ],
            'paras': ['O link vai na bio do Instagram, no status do WhatsApp e no QR code do balcão. A cliente não precisa baixar aplicativo nem criar senha.'],
        },
        {
            'id': 'salas', 'menu': 'Salas e equipamentos',
            'h2': 'Agenda de procedimentos estéticos com sala e equipamento reservados',
            'lead': 'Na clínica de estética, o gargalo raramente é a esteticista: é a sala do laser, a maca do corporal ou o aparelho de radiofrequência. Por isso cada procedimento fica ligado ao espaço que ele usa.',
            'itens': [
                ('Sala reservada junto com a profissional:', 'o horário só aparece livre quando as duas estão disponíveis.'),
                ('Duração por procedimento,', 'da avaliação de 30 minutos ao protocolo corporal mais longo.'),
                ('Tempo de preparo entre clientes,', 'para higienizar a maca e trocar o material.'),
                ('Folgas, feriados e bloqueios', 'saem do link na mesma hora em que você marca na agenda.'),
                ('Encaixe pela grade:', 'um clique no espaço livre cria o atendimento, sem sobrepor outro.'),
            ],
        },
        {
            'id': 'protocolos', 'menu': 'Sessões do pacote',
            'h2': 'Agenda de sessões de estética no intervalo de cada protocolo',
            'lead': 'Laser pede semanas de intervalo, drenagem pode ser duas vezes por semana, e o resultado depende de a cliente voltar na data certa. A agenda trabalha junto com o pacote de sessões:',
            'itens': [
                ('O número da sessão aparece no horário,', 'como 3 de 10, para a profissional saber em que ponto do protocolo a cliente está.'),
                ('A próxima sessão é marcada na saída,', 'respeitando o intervalo que você definiu para aquele procedimento.'),
                ('Falta e cancelamento não descontam sessão', 'do saldo da cliente.'),
                ('Pacote parado:', 'a lista mostra quem tem sessões pagas e nenhum horário marcado, para a recepção chamar.'),
            ],
            'links': [('/sistema-para-clinica-de-estetica/', 'Pacotes, anamnese e fotos no sistema para clínica de estética')],
        },
        {
            'id': 'lembrete', 'menu': 'Lembrete',
            'h2': 'Lembrete da sessão pelo WhatsApp, com orientações antes do procedimento',
            'lead': 'Depois da confirmação na hora da marcação, a cliente recebe o lembrete cerca de 24 horas e de novo cerca de 3 horas antes, com o procedimento, o horário e o botão para confirmar a presença. O texto é editável, então a mesma mensagem pode lembrar de vir sem maquiagem ou de evitar sol antes do laser. O lembrete está incluído em todos os planos e serve só para confirmar presença; mudança de horário continua combinada com a clínica.',
            'img': (I + 'sistema-para-clinica-de-estetica-lembrete-whatsapp-aurora-premium.webp', ''), 'retrato': True, 'rev': True,
            'links': [('/lembrete-de-agendamento-whatsapp/', 'Como funciona o lembrete de agendamento pelo WhatsApp'),
                      ('/blog/reduzir-faltas-no-show-agenda-online/', 'Como reduzir faltas na agenda da clínica')],
        },
        {
            'id': 'primeira-visita', 'menu': 'Primeira visita',
            'h2': 'Da avaliação ao protocolo: a agenda da cliente nova',
            'lead': 'A primeira visita costuma ser uma avaliação. Ela entra na agenda com duração própria, a ficha de anamnese fica pronta para a profissional preencher e, se a cliente fechar o protocolo, o pacote é criado ali mesmo, com as sessões seguintes já marcadas. Para a cliente que faltou mais de uma vez, a clínica pode pedir um sinal pelo Pix próprio na confirmação; é opcional e configurado por cliente.',
        },
        {
            'id': 'esteticista-autonoma', 'menu': 'Esteticista autônoma',
            'h2': 'Agenda para esteticista que atende sozinha',
            'lead': 'Quem atende sozinha não consegue responder mensagem com as luvas na mão. O link marca por você, o lembrete reduz o horário vazio e o histórico mostra o que foi feito em cada sessão. O plano para profissional autônoma começa em R$ 39,90 por mês, com o lembrete pelo WhatsApp incluído.',
            'links': [('/planos/', 'Ver os planos')],
        },
    ],
    'tabela': {
        'id': 'comparativo',
        'h2': 'Agenda de papel ou agenda online para clínica de estética?',
        'lead': 'O que muda numa semana com laser, faciais e pacotes ao mesmo tempo.',
        'canto': 'Situação',
        'colunas': ('Caderno e WhatsApp', 'Agenda do Aurora Premium'),
        'linhas': [
            ('Cliente quer marcar às 22h', 'Espera a resposta de manhã', 'Marca sozinha pelo link'),
            ('Duas clientes para a sala do laser', 'Alguém percebe na hora', 'O horário ocupado nem aparece'),
            ('Sessão 6 de 10', 'Conta no cartão de papel', 'Aparece no próprio horário'),
            ('Cliente some no meio do protocolo', 'Ninguém nota', 'Entra na lista de pacote parado'),
        ],
    },
    'trio': {
        'id': 'mais-da-clinica',
        'h2': 'A agenda conversa com o resto da clínica',
        'lead': 'O atendimento concluído desconta a sessão do pacote, calcula a comissão e entra no caixa.',
        'cards': [
            ('Sistema para clínica de estética', 'Pacotes, anamnese, prontuário com fotos, comissão, estoque e caixa.', '/sistema-para-clinica-de-estetica/', 'Ver o sistema para clínica de estética'),
            ('Aplicativo para clínica de estética', 'A agenda do dia, a ficha e as fotos da cliente no celular da esteticista.', '/aplicativo-para-clinica-de-estetica/', 'Ver o aplicativo para clínica de estética'),
            ('Planos', 'A partir de R$ 39,90 por mês para quem atende sozinha, com 14 dias grátis.', '/planos/', 'Ver os planos'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre a agenda para clínica de estética',
    'faq': [
        ('Como organizar a agenda de uma clínica de estética?', 'Cadastre cada procedimento com a duração real, ligue-o à sala ou ao aparelho que ele usa e defina os horários e folgas de cada profissional. Depois, deixe a cliente marcar pelo link e use o lembrete pelo WhatsApp para confirmar a presença. No Aurora Premium, a agenda só oferece horários em que a sala e a profissional estão livres juntas.'),
        ('A agenda impede marcar duas clientes na mesma sala?', 'Sim. Cada procedimento fica ligado à sala ou ao equipamento que usa, e o horário só aparece livre quando a sala e a profissional estão disponíveis ao mesmo tempo.'),
        ('Dá para marcar todas as sessões do pacote de uma vez?', 'Sim. Ao criar o pacote, as próximas sessões podem ser marcadas no intervalo do protocolo, e cada uma mostra o número da sessão na agenda.'),
        ('A cliente pode escolher a esteticista ao agendar online?', 'Pode. Pelo link da clínica, ela escolhe o procedimento e, se quiser, a profissional; se não escolher, vê os horários livres de toda a equipe que faz aquele procedimento.'),
        ('Quanto tempo antes a cliente recebe o lembrete da sessão?', 'Cerca de 24 horas e de novo cerca de 3 horas antes, pelo WhatsApp, com o botão para confirmar a presença. A confirmação também sai assim que o horário é marcado.'),
        ('A agenda para clínica de estética tem teste grátis?', 'Sim. São 14 dias grátis, sem cartão de crédito, já com o link de agendamento e o lembrete pelo WhatsApp.'),
    ],
    'final': {
        'h2': 'Abra a agenda da sua clínica de estética no link hoje',
        'lead': 'Cadastre os procedimentos com a duração de cada um, ligue cada um à sua sala e mande o link para as clientes.',
    },
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Agenda para clínica de estética',
    'ld_desc': 'Agenda para clínica de estética com agendamento online pelo link, sala e equipamento reservados junto com a profissional, duração por procedimento, sessões do pacote no intervalo do protocolo e lembrete pelo WhatsApp 24 horas e cerca de 3 horas antes.',
    'ld_os': 'Web, Android, iOS',
    'ld_features': ['Link de agendamento da clínica', 'Agenda por profissional e por sala', 'Duração própria por procedimento', 'Tempo de preparo entre atendimentos', 'Número da sessão do pacote na agenda', 'Lista de pacotes parados', 'Lembrete pelo WhatsApp 24 horas e cerca de 3 horas antes'],
    'og': ('Agenda para|clínica de estética', 'A cliente marca pelo link e cada sessão reserva a sala certa',
           'agenda-para-clinica-de-estetica-sistema-para-clinica-de-estetica-aurora-premium.webp', None,
           'Arte de compartilhamento com a agenda semanal de procedimentos estéticos no notebook e o título “Agenda para clínica de estética”'),
}
APP = None
