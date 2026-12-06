# Clínica veterinária: só a agenda nesta onda (o aplicativo é da onda 2).
MAE = ('sistema-para-clinica-veterinaria', 'Sistema para clínica veterinária')
WA = 'Olá! Tenho uma clínica veterinária e quero implantar o Aurora Premium hoje.'
I = '/img/'
import os as _os
GRADE = open(_os.path.join(_os.path.dirname(__file__), 'grade_veterinaria.html')).read()

AGENDA = {
    'slug': 'agenda-veterinaria',
    'mae': MAE, 'wa': WA,
    'crumb': 'Agenda veterinária',
    'title': 'Agenda Veterinária Online para Consultas e Vacinas | Aurora Premium',
    'desc': 'Agenda veterinária online: consultas e vacinas por veterinário, agendamento pelo link e lembrete no WhatsApp para o tutor. Teste 14 dias grátis.',
    'hero': {
        'h1': 'Agenda veterinária online com consultas, vacinas e lembrete ao tutor',
        'lead': 'Esta agenda veterinária é para a clínica que quer o tutor marcando a consulta sozinho e cada veterinário com a própria coluna, de consulta a cirurgia. Para começar, cadastre os veterinários e os tipos de atendimento e divulgue o link da clínica; o teste é de 14 dias, sem cartão.',
        'sub': 'Consulta, retorno, exame, cirurgia e vacina entram com a duração de cada um, e o tutor recebe o lembrete pelo WhatsApp antes do horário do pet.',
        'rodape': 'A agenda está no papel ou em outro sistema? A Central de Migração traz tutores, pets e histórico.',
        'img': (I + 'sistema-para-clinica-veterinaria-site-com-agendamento-aurora-premium.webp', ''),
    },
    'secoes': [
        {
            'id': 'agendamento-online', 'menu': 'Agendamento online',
            'h2': 'Agendamento online veterinário: o tutor marca pelo link da clínica',
            'lead': 'O link da clínica fica no site, no Instagram e no WhatsApp da recepção. O tutor escolhe o tipo de atendimento, o veterinário e um horário livre, a qualquer hora, sem instalar nada. O horário entra direto na coluna do profissional, sem chance de duas consultas no mesmo horário.',
        },
        {
            'id': 'por-veterinario', 'menu': 'Por veterinário',
            'h2': 'Agenda online para clínica veterinária com cada veterinário em uma coluna',
            'lead': 'Na recepção, a grade mostra a clínica geral, a cirurgia, a vacinação e a estética lado a lado, por dia, semana ou mês. Cada atendimento tem a sua duração, então uma castração não é marcada no espaço de uma consulta de retorno.',
            'itens': [
                ('Duração própria', 'para consulta, retorno, exame, cirurgia e vacina.'),
                ('Retorno marcado na saída', 'da consulta, antes de o tutor ir embora.'),
                ('Atendimentos recorrentes', 'para o pet em tratamento contínuo.'),
                ('Encaixe da urgência:', 'a grade mostra quem está livre e o atendimento é criado com um clique.'),
                ('Cinco status:', 'pendente, confirmado, concluído, não compareceu e cancelado.'),
            ],
            'depois': GRADE,
        },
        {
            'id': 'vacinas', 'menu': 'Vacinas',
            'h2': 'Vacinas na agenda: o aviso chega para a clínica',
            'lead': 'Cada vacina registrada no prontuário guarda a data do próximo reforço, e a equipe vê no painel o que está para vencer. O aviso é para a clínica, que chama o tutor já com um horário na agenda; o sistema não envia esse aviso ao tutor sozinho. Para o pet que já tem a vacina marcada, vale o lembrete normal do horário.',
        },
        {
            'id': 'lembrete', 'menu': 'Lembrete ao tutor',
            'h2': 'Lembrete da consulta no WhatsApp do tutor',
            'lead': 'O tutor recebe o lembrete 24 horas e cerca de 3 horas antes, com o nome do pet e o botão “Confirmar presença”. O lembrete vem em todos os planos e serve para confirmar; se o tutor precisar de outro horário, ele fala com a recepção como hoje. Quem falta fica registrado como “não compareceu”.',
            'links': [('/lembrete-de-agendamento-whatsapp/', 'Saiba como funciona o lembrete de agendamento pelo WhatsApp'), ('/blog/reduzir-faltas-no-show-agenda-online/', 'Como reduzir faltas na clínica')],
            'img': (I + 'sistema-para-clinica-veterinaria-lembrete-whatsapp-aurora-premium.webp', ''), 'retrato': True,
        },
        {
            'id': 'plantao', 'menu': 'Rotina da clínica',
            'h2': 'Como montar a agenda veterinária da semana',
            'lead': 'Uma agenda veterinária organizada evita sala de espera lotada e veterinário ocioso. Na prática:',
            'passos': [
                ('Separe os blocos de cirurgia', 'em horários fixos, com o jejum combinado na marcação.'),
                ('Deixe espaço para encaixe', 'nas colunas da clínica geral.'),
                ('Marque o retorno antes de o tutor sair', 'da consulta.'),
                ('Confira no painel as vacinas que vencem na semana', 'e ligue para esses tutores.'),
            ],
        },
    ],
    'tabela': {
        'id': 'comparativo',
        'h2': 'Agenda de papel ou agenda veterinária online?',
        'lead': 'O que muda numa semana de clínica.',
        'canto': 'Situação', 'colunas': ('Papel e telefone', 'Agenda do Aurora Premium'),
        'linhas': [
            ('Tutor quer marcar à noite', 'Liga no dia seguinte', 'Marca pelo link da clínica'),
            ('Cirurgia e consulta no mesmo horário', 'Atraso para os dois', 'Cada atendimento com a sua duração'),
            ('Vacina vencendo', 'Ninguém lembra', 'Aparece no painel da clínica'),
            ('Tutor esquece a consulta', 'Horário perdido', 'Lembrete 24 horas e 3 horas antes'),
        ],
    },
    'trio': {
        'id': 'mais-da-clinica',
        'h2': 'A agenda está ligada ao prontuário e ao caixa da clínica',
        'lead': 'O atendimento marcado aqui abre o prontuário do pet e entra no caixa e na comissão da equipe.',
        'cards': [
            ('Sistema para clínica veterinária', 'Prontuário, carteira de vacinação, estoque e financeiro.', '/sistema-para-clinica-veterinaria/', 'Ver o sistema para clínica veterinária'),
            ('Aplicativo para clínica veterinária', 'A agenda de cada veterinário, o tutor e o histórico do pet no celular Android.', '/aplicativo-para-clinica-veterinaria/', 'Ver o aplicativo para clínica veterinária'),
            ('Planos', 'A partir de R$ 39,90 por mês para quem atende sozinho e R$ 157 para clínicas com equipe.', '/planos/', 'Ver os planos'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre a agenda veterinária',
    'faq': [
        ('O tutor consegue marcar a consulta do pet pela internet?', 'Sim. Ele abre o link da clínica no celular, escolhe o atendimento, o veterinário e o horário livre, sem instalar nada.'),
        ('A agenda veterinária separa consulta, cirurgia e vacina?', 'Sim. Cada tipo de atendimento tem a sua duração, e cada veterinário tem a própria coluna na agenda.'),
        ('O sistema avisa o tutor quando a vacina vai vencer?', 'Não automaticamente. A clínica vê no painel as vacinas que estão para vencer e chama o tutor; o lembrete automático vale para o horário já marcado.'),
        ('Quando o tutor recebe o lembrete da consulta?', 'O lembrete sai pelo WhatsApp 24 horas e cerca de 3 horas antes, com o botão para confirmar a presença.'),
        ('Dá para encaixar uma urgência na agenda?', 'Sim. A grade mostra quem está livre, e o atendimento é criado com um clique, sem sobrepor outro horário.'),
        ('A agenda veterinária online tem teste grátis?', 'Sim. São 14 dias grátis, sem cartão de crédito.'),
    ],
    'final': {
        'h2': 'Abra a agenda veterinária online da sua clínica hoje',
        'lead': 'Cadastre os veterinários e os tipos de atendimento, defina as durações e coloque o link no site da clínica.',
    },
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Agenda veterinária online',
    'ld_desc': 'Agenda veterinária online com agendamento pelo link da clínica, coluna por veterinário, duração por tipo de atendimento, retorno marcado na saída, alerta de vacina para a clínica e lembrete pelo WhatsApp para o tutor.',
    'ld_os': 'Web, Android, iOS',
    'ld_features': ['Agendamento online pelo link da clínica', 'Coluna por veterinário', 'Duração por consulta, retorno, exame, cirurgia e vacina', 'Retorno marcado na saída da consulta', 'Alerta de vacina no painel da clínica', 'Lembrete pelo WhatsApp para o tutor'],
    'og': ('Agenda veterinária|online', 'Consultas e vacinas por veterinário, com lembrete ao tutor no WhatsApp', 'sistema-para-clinica-veterinaria-site-com-agendamento-aurora-premium.webp', None,
           'Arte de compartilhamento com o site de agendamento da clínica veterinária e o título “Agenda veterinária online”'),
}
APP = None
