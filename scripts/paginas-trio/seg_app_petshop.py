# Onda 2: aplicativo para pet shop (a agenda de banho e tosa é da onda 1, em seg_petshop.py).
MAE = ('sistema-para-pet-shop', 'Sistema para pet shop')
WA = 'Olá! Tenho um pet shop e quero implantar o Aurora Premium hoje.'
I = '/img/'
AGENDA = None
APP = {
    'slug': 'aplicativo-para-pet-shop',
    'mae': MAE, 'wa': WA,
    'crumb': 'Aplicativo',
    'play_no_fim': True,
    'title': 'Aplicativo para Pet Shop e Banho e Tosa | Aurora Premium',
    'desc': 'Aplicativo para pet shop no Android e iPhone: agenda de banho e tosa, ficha dos pets, comissão e caixa no celular. Teste 14 dias grátis.',
    'hero': {
        'h1': 'Aplicativo para pet shop: banho e tosa, clientes e pets no celular',
        'lead': 'Este aplicativo para pet shop serve ao dono e a cada banhista e tosador: os banhos do dia, o tutor, o pet e a comissão ficam no celular. Baixe o Aurora Premium no Google Play ou na App Store e entre com o e-mail da conta do pet shop.',
        'sub': 'É o mesmo sistema do balcão, então o banho marcado na recepção aparece no celular do banhista na hora. Tem aplicativo para Android, no Google Play, e para iPhone, na App Store.',
        'rodape': 'Sem conta? Teste 14 dias grátis, sem cartão.',
        'img': (I + 'aplicativo-para-pet-shop-agenda-de-banho-e-tosa-no-celular-aurora-premium.webp', ''), 'retrato': True,
    },
    'secoes': [
        {
            'id': 'banhista', 'menu': 'Banhista e tosador',
            'h2': 'Aplicativo para banho e tosa: o dia de cada banhista e tosador',
            'lead': 'Com as mãos ocupadas na mesa de tosa, ninguém quer abrir o computador. No celular, cada profissional vê o que é dele.',
            'itens': [
                ('Os banhos e tosas do dia,', 'com o tutor e o serviço de cada horário.'),
                ('Ficha do pet:', 'raça, porte, observações e serviços anteriores.'),
                ('“Minhas comissões”:', 'quanto há a receber e o que já foi pago.'),
                ('Aviso de agendamento novo,', 'com as notificações ligadas no Android.'),
            ],
            'img': (I + 'aplicativo-para-pet-shop-comissoes-do-banhista-no-celular-aurora-premium.webp', ''), 'retrato': True,
        },
        {
            'id': 'dono', 'menu': 'Para o dono',
            'h2': 'App para pet shop: o que o dono acompanha de longe',
            'lead': 'Saiu para buscar ração ou está no táxi dog? A agenda de todos, o caixa do dia e o estoque continuam à vista.',
            'itens': [
                ('Agenda da equipe inteira,', 'com hotelzinho, day care e táxi dog no mesmo quadro.'),
                ('Caixa do dia', 'e comissão de cada banhista e tosador.'),
                ('Estoque baixo', 'de shampoo, condicionador e produtos da loja.'),
                ('Pets que passaram do intervalo de banho,', 'numa lista para chamar o tutor.'),
            ],
            'rev': True,
        },
        {
            'id': 'diferenca', 'menu': 'Celular e balcão',
            'h2': 'Celular e computador do balcão: a mesma conta',
            'lead': 'O computador do balcão fica com a grade completa, o cadastro de tutores e pets, o estoque e os relatórios. O celular fica com o dia de cada profissional. O que o banhista conclui no aplicativo entra no caixa, na comissão e no histórico do pet sem ninguém digitar de novo.',
            'links': [('/agenda-para-banho-e-tosa/', 'Veja a agenda para banho e tosa'), ('/modulos/', 'Conheça os módulos do Aurora Premium')],
        },
        {
            'id': 'baixar', 'menu': 'Como baixar',
            'h2': 'Como instalar o aplicativo do pet shop',
            'lead': 'Em poucos minutos:',
            'passos': [
                ('Abra o Google Play no Android ou a App Store no iPhone', 'e procure por Aurora Premium, ou toque no selo desta página.'),
                ('Instale o Aurora Premium Agendamento CRM', 'da Roque Business Evolution.'),
                ('Entre com o e-mail da conta;', 'sem conta, crie uma pelo site com 14 dias grátis.'),
                ('Cadastre banhistas e tosadores', 'e escolha o que cada perfil pode abrir.'),
            ],
        },
        {
            'id': 'iphone', 'menu': 'iPhone',
            'h2': 'Funciona no iPhone?',
            'lead': 'Funciona. O aplicativo do Aurora Premium está na App Store, e o banhista com iPhone usa a mesma agenda de quem tem Android. A conta do pet shop é criada pelo site. Para o tutor nada muda, porque ele marca o banho pelo link do pet shop e recebe o lembrete no WhatsApp.',
        },
    ],
    'trio': {
        'id': 'mais-do-pet-shop',
        'h2': 'O aplicativo é parte do sistema do pet shop',
        'lead': 'Tudo o que aparece no celular nasce na agenda e no cadastro de tutores e pets.',
        'cards': [
            ('Agenda para banho e tosa', 'Link de agendamento, coluna por banhista e tosador e lembrete ao tutor.', '/agenda-para-banho-e-tosa/', 'Ver a agenda para banho e tosa'),
            ('Sistema para pet shop', 'Cadastro de tutores e pets, estoque, caixa e comissão.', '/sistema-para-pet-shop/', 'Ver o sistema para pet shop'),
            ('Planos', 'O aplicativo vem em todos os planos, a partir de R$ 39,90 por mês.', '/planos/', 'Ver os planos'),
        ],
    },
    'faq_h2': 'Perguntas frequentes sobre o aplicativo para pet shop',
    'faq': [
        ('O aplicativo para pet shop é cobrado à parte?', 'Não. Ele vem em todos os planos do Aurora Premium, a partir de R$ 39,90 por mês, com 14 dias de teste grátis.'),
        ('O tosador vê a própria comissão no celular?', 'Sim. Em “Minhas comissões” ele vê o que tem a receber e o que já recebeu, serviço por serviço.'),
        ('Tem aplicativo do pet shop para iPhone?', 'Tem. O aplicativo está na App Store, para iPhone, e no Google Play, para Android. No iPhone, a conta é criada pelo site.'),
        ('O tutor precisa instalar o aplicativo para marcar o banho?', 'Não. O tutor marca pelo link do pet shop no navegador e recebe o lembrete no WhatsApp.'),
        ('O banhista consegue ver a ficha do pet?', 'Sim. A ficha mostra raça, porte, observações e os serviços anteriores do pet.'),
        ('Dá para limitar o que cada funcionário vê?', 'Sim. As permissões são por perfil: o banhista pode ver só a própria agenda e a comissão, sem o caixa do pet shop.'),
    ],
    'final': {
        'h2': 'Coloque o pet shop no celular da equipe hoje',
        'lead': 'Crie a conta com 14 dias grátis, baixe o aplicativo e cadastre banhistas e tosadores, no iPhone ou no Android.',
    },
    'ld_tipo': 'MobileApplication',
    'ld_nome': 'Aurora Premium',
    'ld_sub': 'Aplicativo para pet shop',
    'ld_desc': 'Aplicativo para pet shop e banho e tosa no Android e no iPhone: agenda de banhistas e tosadores, ficha do pet ligada ao tutor, comissão, caixa e estoque no celular, com permissões por perfil.',
    'ld_os': 'Android, iOS',
    'ld_features': ['Agenda de banho e tosa no celular', 'Ficha do pet ligada ao tutor', 'Minhas comissões do banhista e do tosador', 'Caixa do dia', 'Permissões por perfil', 'Aviso de agendamento novo no Android'],
    'og': ('Aplicativo para|pet shop', 'Banho e tosa, clientes e pets no Android e no iPhone', 'aplicativo-para-pet-shop-agenda-de-banho-e-tosa-no-celular-aurora-premium.webp', 'celular',
           'Arte de compartilhamento com a agenda de banho e tosa no aplicativo para celular e o título “Aplicativo para pet shop”'),
}
