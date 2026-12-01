# Salão de beleza: agenda online e aplicativo. Texto próprio de cada página (nada copiado da página-mãe).
MAE = ('sistema-para-salao-de-beleza', 'Sistema para salão de beleza')
WA = 'Olá! Tenho um salão de beleza e quero implantar o Aurora Premium hoje.'
OG = ('og-sistema-para-salao-de-beleza.jpg', 'Arte de compartilhamento com cabeleireiras, painel do salão no notebook e no celular e o título “Sistema para salão de beleza”')
I = '/img/'

AGENDA = {
    'slug': 'agenda-online-para-salao-de-beleza',
    'mae': MAE, 'wa': WA, 'og': OG,
    'crumb': 'Agenda online',
    'title': 'Agenda Online para Salão de Beleza e Cabeleireiro | Aurora Premium',
    'desc': 'Agenda online para salão de beleza: a cliente agenda pelo link, recebe lembrete no WhatsApp e você vê a agenda de cada cabeleireira. Teste 14 dias grátis.',
    'hero': {
        'h1': 'Agenda online para salão de beleza com agendamento online 24 horas',
        'lead': 'A agenda online para salão de beleza do Aurora Premium recebe horários pelo link do salão a qualquer hora, organiza cabeleireiras, manicures e coloristas lado a lado e manda o lembrete pelo WhatsApp antes de cada atendimento.',
        'sub': 'Você para de responder “tem horário amanhã?” no meio de uma escova. A cliente vê só os horários livres de cada profissional, e a recepção enxerga o dia inteiro em uma tela.',
        'rodape': 'Hoje a agenda está no caderno ou em outro sistema? A Central de Migração traz as clientes e os serviços.',
        'img': (I + 'agenda-online-para-salao-de-beleza-sistema-para-salao-de-beleza-aurora-premium.webp', ''),
    },
    'secoes': [
        {
            'id': 'como-marca', 'menu': 'Como a cliente marca',
            'h2': 'Agendamento online no salão de beleza: como a cliente marca pelo link',
            'lead': 'O link de agendamento vai na bio do Instagram, no status do WhatsApp e num QR code no balcão. Do outro lado, a cliente faz tudo em poucos toques, sem baixar aplicativo.',
            'passos': [
                ('Escolhe o serviço.', 'Corte, escova, coloração, pé e mão: cada um com a duração que você cadastrou.'),
                ('Escolhe a profissional.', 'Quem tem preferência pela colorista de sempre marca direto com ela, ou pelo link pessoal dela.'),
                ('Escolhe um horário livre.', 'Aparecem os horários vagos daquela profissional, sem conflito com quem já está marcada.'),
                ('Recebe a confirmação.', 'O horário entra na coluna da profissional na mesma hora, e a chave Pix do salão pode aparecer na confirmação.'),
            ],
            'img': (I + 'sistema-para-salao-de-beleza-site-com-agendamento-aurora-premium.webp', ''),
        },
        {
            'id': 'colunas', 'menu': 'Colunas da equipe',
            'h2': 'Agenda para cabeleireiro, manicure e colorista: uma coluna para cada',
            'lead': 'Na grade do dia, cada profissional ocupa uma coluna com os próprios horários, intervalos e folgas. A recepção encaixa a cliente que chegou sem hora olhando onde há espaço, e o sistema não deixa marcar um atendimento em cima de outro.',
            'itens': [
                ('Folga e intervalo respeitados:', 'a terça de folga da manicure não aparece no link.'),
                ('Encaixe com um clique:', 'toque no espaço vazio da coluna e o agendamento nasce ali.'),
                ('Serviço de cliente fiel que se repete:', 'a escova de toda sexta pode ficar marcada como recorrente.'),
                ('Pacote de sessões:', 'hidratação em quatro sessões, com saldo; se a cliente faltar, a sessão não é descontada.'),
                ('Google Agenda:', 'quem prefere ver os horários no Google Agenda do celular pode sincronizar.'),
            ],
            'img': (I + 'sistema-para-salao-de-beleza-gestao-de-equipe-aurora-premium.webp', ''),
            'rev': True,
        },
        {
            'id': 'lembrete', 'menu': 'Lembrete',
            'h2': 'Lembrete de horário pelo WhatsApp com botão de confirmar',
            'lead': 'Cada horário marcado gera o lembrete pelo WhatsApp, enviado 24 horas e cerca de 3 horas antes. A cliente toca em “Confirmar presença” e a confirmação aparece na agenda do salão.',
            'itens': [
                ('Incluído em todos os planos,', 'sem pacote de mensagens à parte.'),
                ('Número dedicado e API oficial do WhatsApp,', 'sem usar o celular da recepção.'),
                ('Falta registrada:', 'o status “não compareceu” mostra quem costuma faltar.'),
            ],
            'nota': 'O lembrete serve para confirmar a presença. Se a cliente precisar mudar o horário, ela fala com o salão como já faz hoje.',
            'link': ('/blog/reduzir-faltas-no-show-agenda-online/', 'Leia também: como reduzir faltas com a agenda online'),
            'img': (I + 'sistema-para-salao-de-beleza-lembrete-whatsapp-aurora-premium.webp', ''),
        },
        {
            'id': 'datas-cheias', 'menu': 'Datas cheias',
            'h2': 'Agenda para salão de beleza em dezembro, Dia das Mães e formaturas',
            'lead': 'Nas semanas mais procuradas, o que esvazia a cadeira é horário mal calculado e cliente que esquece. Quatro ajustes resolvem a maior parte:',
            'passos': [
                ('Abra a agenda do mês com antecedência', 'e mande o link para as clientes fiéis antes de divulgar para todo mundo.'),
                ('Revise a duração de cada serviço:', 'escova com babyliss não cabe no tempo de uma escova lisa.'),
                ('Feche a escala da equipe', 'com as folgas do período, para o link mostrar só quem vai trabalhar.'),
                ('Confie no lembrete:', 'veja na agenda quem ainda não confirmou e ligue só para essas clientes.'),
            ],
            'depois': '',
        },
    ],
    'tabela': {
        'id': 'comparativo',
        'h2': 'Caderno, WhatsApp ou agenda online salão de beleza: o que muda no dia',
        'lead': 'A diferença aparece nos detalhes de cada dia.',
        'canto': 'Situação', 'colunas': ('Caderno e WhatsApp', 'Agenda online do Aurora Premium'),
        'linhas': [
            ('Cliente quer marcar às 23h', 'Espera a resposta no dia seguinte', 'Marca na hora pelo link'),
            ('Duas pessoas marcam o mesmo horário', 'Descobre quando as duas chegam', 'O horário ocupado sai do link'),
            ('Manicure de folga', 'Alguém marca e precisa desmarcar', 'A folga some do link'),
            ('Cliente esquece', 'A cadeira fica vazia', 'Lembrete 24 horas e 3 horas antes'),
            ('Saber quem falta muito', 'Na memória de quem atende', 'Status “não compareceu” na ficha'),
        ],
    },
    'trio': {
        'id': 'mais-do-salao',
        'h2': 'Da agenda ao celular da equipe',
        'lead': 'A agenda é a porta de entrada. O mesmo cadastro alimenta a comissão, o caixa e o aplicativo de cada profissional.',
        'cards': [
            ('Sistema completo para o salão', 'Comissão por serviço, caixa do dia, estoque e relatórios ligados à agenda.', '/sistema-para-salao-de-beleza/', 'Ver o sistema para salão de beleza'),
            ('Aplicativo no celular', 'A dona acompanha o dia e cada profissional vê a própria agenda pelo aplicativo Android.', '/aplicativo-para-salao-de-beleza/', 'Ver o aplicativo para salão de beleza'),
            ('Planos', 'A partir de R$ 39,90 por mês para quem atende sozinha e R$ 157 para salões com equipe.', '/planos/', 'Ver os planos'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre a agenda online para salão de beleza',
    'faq': [
        ('A cliente precisa baixar algum aplicativo para marcar?', 'Não. A cliente abre o link do salão no navegador do celular, escolhe serviço, profissional e horário e pronto. Só a equipe do salão usa o aplicativo.'),
        ('Posso ter um link para cada profissional?', 'Sim. Além do link do salão, cada profissional tem o próprio link, bom para quem divulga o trabalho no Instagram pessoal.'),
        ('Como a agenda evita dois horários iguais?', 'O link mostra só os horários livres de cada profissional, e na grade da recepção o sistema não deixa marcar em cima de outro atendimento.'),
        ('Quando o lembrete pelo WhatsApp é enviado?', 'O lembrete sai 24 horas e cerca de 3 horas antes do horário, com o botão para confirmar a presença. Ele vem incluído em todos os planos.'),
        ('Dá para bloquear a agenda no dia de folga?', 'Sim. A escala de cada profissional define os dias, os horários e os intervalos de trabalho, e o link de agendamento respeita essa escala.'),
        ('Quanto custa a agenda online para salão de beleza?', 'A agenda vem em todos os planos do Aurora Premium, que começam em R$ 39,90 por mês, com 14 dias de teste grátis e sem cartão de crédito.'),
    ],
    'final': {
        'h2': 'Abra a agenda online do seu salão ainda hoje',
        'lead': 'Cadastre os serviços com a duração real, monte a escala da equipe e coloque o link na bio do Instagram.',
    },
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Agenda online para salão de beleza',
    'ld_desc': 'Agenda online para salão de beleza com link de agendamento do salão e de cada profissional, coluna por profissional com escala e folgas, recorrência, pacotes de sessões e lembrete pelo WhatsApp com botão de confirmar presença.',
    'ld_os': 'Web, Android',
    'ld_features': ['Link de agendamento do salão e de cada profissional', 'Coluna por profissional com escala, intervalos e folgas', 'Horários que respeitam a duração de cada serviço', 'Lembrete pelo WhatsApp 24 horas e cerca de 3 horas antes', 'Recorrência e pacotes de sessões', 'Sincronização com o Google Agenda'],
}

APP = {
    'slug': 'aplicativo-para-salao-de-beleza',
    'mae': MAE, 'wa': WA, 'og': OG,
    'crumb': 'Aplicativo',
    'play_no_fim': True,
    'title': 'Aplicativo para Salão de Beleza: Agenda no Celular | Aurora Premium',
    'desc': 'Aplicativo para salão de beleza no Android: agenda da equipe, clientes, comissão e caixa do dia no celular. Baixe no Google Play e teste 14 dias grátis.',
    'hero': {
        'h1': 'Aplicativo para salão de beleza: agenda, clientes e caixa no celular',
        'lead': 'O Aurora Premium é um aplicativo para salão de beleza disponível no Google Play para Android. Pelo celular você acompanha a agenda, o caixa do dia e as clientes, e cada profissional vê os próprios horários e a própria comissão.',
        'sub': 'É o mesmo sistema que a recepção usa no computador: o que entra no balcão aparece no celular na hora. No iPhone, a versão da App Store está em revisão na Apple; enquanto isso, o sistema abre no navegador do iPhone.',
        'rodape': 'Baixe o aplicativo, entre com o mesmo e-mail da conta e o seu salão já aparece.',
        'img': (I + 'aplicativo-para-salao-de-beleza-visao-do-dia-no-celular-aurora-premium.webp', ''), 'retrato': True,
    },
    'secoes': [
        {
            'id': 'dona', 'menu': 'Para a dona',
            'h2': 'O que a dona acompanha no app para salão de beleza',
            'lead': 'Você não precisa estar no salão para saber como o dia está indo.',
            'itens': [
                ('Agenda de todas as profissionais,', 'com quem confirmou pelo WhatsApp e quem ainda não respondeu.'),
                ('Caixa do dia:', 'o que já entrou, o que saiu e o que ainda vai entrar.'),
                ('Comissões da equipe', 'calculadas a cada atendimento concluído.'),
                ('Clientes que sumiram:', 'a lista de quem passou do prazo de voltar, pronta para uma mensagem.'),
                ('Estoque baixo:', 'aviso antes de faltar coloração ou esmalte.'),
            ],
            'img': (I + 'aplicativo-para-salao-de-beleza-financeiro-no-celular-aurora-premium.webp', ''), 'retrato': True,
        },
        {
            'id': 'profissional', 'menu': 'Para a equipe',
            'h2': 'Aplicativo para cabeleireiro e manicure: o que cada profissional vê',
            'lead': 'Cada profissional entra com o próprio acesso e vê o que é dela. Você decide, por perfil, o que cada pessoa da equipe pode abrir.',
            'itens': [
                ('Os horários do dia', 'com o serviço e o nome da cliente.'),
                ('“Minhas comissões”:', 'a receber, já recebido e o total, atendimento por atendimento.'),
                ('Escala e folgas', 'da semana.'),
                ('Avisos no celular', 'quando entra um agendamento novo, se ela ativar as notificações.'),
            ],
            'nota': 'Quem não quiser instalar nada pode usar o mesmo acesso pelo navegador do celular.',
            'img': (I + 'aplicativo-para-salao-de-beleza-agenda-da-equipe-no-celular-aurora-premium.webp', ''), 'retrato': True,
            'rev': True,
        },
        {
            'id': 'cliente', 'menu': 'Para a cliente',
            'h2': 'Aplicativo de agendamento para salão de beleza: a cliente não instala nada',
            'lead': 'O aplicativo é da equipe. A cliente marca pelo link do salão no navegador e recebe o lembrete no WhatsApp que ela já usa, com o botão para confirmar a presença.',
            'link': ('/agenda-online-para-salao-de-beleza/', 'Veja como funciona a agenda online para salão de beleza'),
            'img': (I + 'sistema-para-salao-de-beleza-lembrete-whatsapp-aurora-premium.webp', ''),
        },
        {
            'id': 'instalar', 'menu': 'Como instalar',
            'h2': 'Como instalar o aplicativo do salão no Android',
            'lead': 'Leva poucos minutos e não muda nada no que a recepção já usa.',
            'passos': [
                ('Abra o Google Play', 'e procure por Aurora Premium, ou toque no botão desta página.'),
                ('Instale o aplicativo', 'Aurora Premium Agendamento CRM, publicado pela Roque Business Evolution.'),
                ('Entre com o seu e-mail.', 'Quem ainda não tem conta cria uma com 14 dias grátis, sem cartão.'),
                ('Cadastre a equipe', 'e defina o que cada perfil pode ver.'),
            ],
            'extra': '',
        },
        {
            'id': 'dados', 'menu': 'Segurança',
            'h2': 'Dados do salão e das clientes protegidos no celular',
            'lead': 'Os dados trafegam criptografados e não são compartilhados com terceiros. Você controla quem da equipe vê o quê, e a conta pode ser excluída a qualquer momento.',
            'itens': [
                ('Permissões por perfil:', 'a manicure não precisa ver o caixa do salão.'),
                ('O aplicativo não processa pagamentos:', 'a cliente continua pagando na maquininha ou no Pix do salão.'),
            ],
            'link': ('/excluir-conta/', 'Como pedir a exclusão da conta e dos dados'),
            'img': (I + 'aplicativo-para-salao-de-beleza-lista-de-clientes-no-celular-aurora-premium.webp', ''), 'retrato': True, 'rev': True,
        },
    ],
    'trio': {
        'id': 'mais-do-salao',
        'h2': 'O aplicativo faz parte do sistema do salão',
        'lead': 'Tudo o que aparece no celular nasce na agenda e no sistema de gestão do salão.',
        'cards': [
            ('Agenda online', 'Link de agendamento, coluna por profissional e lembrete pelo WhatsApp.', '/agenda-online-para-salao-de-beleza/', 'Ver a agenda online para salão de beleza'),
            ('Sistema completo', 'Comissão, caixa, estoque, fidelização e relatórios do salão.', '/sistema-para-salao-de-beleza/', 'Ver o sistema para salão de beleza'),
            ('Planos', 'O aplicativo vem em todos os planos, a partir de R$ 39,90 por mês.', '/planos/', 'Ver os planos'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre o aplicativo para salão de beleza',
    'faq': [
        ('O aplicativo para salão de beleza é pago à parte?', 'Não. O aplicativo vem em todos os planos do Aurora Premium, que começam em R$ 39,90 por mês, com 14 dias de teste grátis.'),
        ('Tem aplicativo para iPhone?', 'A versão para iPhone foi enviada à App Store e está em revisão na Apple. Enquanto isso, quem usa iPhone acessa o mesmo sistema pelo navegador, com as mesmas informações.'),
        ('Cada profissional precisa de um celular próprio?', 'Não é obrigatório. Quem tem celular instala o aplicativo e vê a própria agenda e a comissão; quem não tem consulta pelo computador da recepção.'),
        ('A profissional vê o faturamento do salão?', 'Só se você permitir. As permissões são por perfil, então cada pessoa da equipe vê apenas o que você liberar.'),
        ('O aplicativo avisa quando entra um agendamento?', 'Sim, no Android, se as notificações estiverem ativadas no aparelho. Elas podem ser desligadas a qualquer momento nas configurações do celular.'),
        ('Os dados do computador e do aplicativo são os mesmos?', 'Sim. É o mesmo sistema: o que a recepção marca no computador aparece no aplicativo, e o que a profissional conclui no celular entra no caixa e na comissão.'),
    ],
    'final': {
        'h2': 'Coloque o salão no seu bolso hoje',
        'lead': 'Baixe o aplicativo no Google Play, crie a conta com 14 dias grátis e cadastre a equipe.',
    },
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Aplicativo para salão de beleza',
    'ld_desc': 'Aplicativo Android para salão de beleza: agenda de todas as profissionais, caixa do dia, comissão por profissional, clientes inativas e estoque baixo no celular, com permissões por perfil e notificação de novo agendamento.',
    'ld_os': 'Android',
    'ld_features': ['Agenda de todas as profissionais no celular', 'Caixa do dia e comissões da equipe', 'Minhas comissões para cada profissional', 'Permissões por perfil', 'Notificação de novo agendamento no Android', 'Mesmos dados do sistema no computador'],
}

# ALT de cada imagem: o mesmo de scripts/alts.json (um ALT por arquivo, regra do CLAUDE.md).
