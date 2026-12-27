// Links da moldura (cabeçalho e rodapé). Um lugar só: mudou uma página de segmento, muda aqui.
// agenda/app: páginas próprias de agenda e de aplicativo do segmento (06/12/2026: aparecem no menu e no rodapé,
// porque sem isso o visitante não encontrava as páginas novas; a auditoria de lojas reprova página fora do menu e do rodapé).
export const SEGMENTOS = [
  { label: 'Salões de beleza', href: '/sistema-para-salao-de-beleza/', agenda: '/agenda-online-para-salao-de-beleza/', app: '/aplicativo-para-salao-de-beleza/', nome: 'salão de beleza' },
  { label: 'Barbearias', href: '/sistema-para-barbearia/', agenda: '/agenda-para-barbearia/', app: '/aplicativo-para-barbearia/', nome: 'barbearia' },
  { label: 'Clínicas de estética', href: '/sistema-para-clinica-de-estetica/', agenda: '/agenda-para-clinica-de-estetica/', app: '/aplicativo-para-clinica-de-estetica/', nome: 'clínica de estética' },
  { label: 'Clínicas odontológicas', href: '/agenda-para-clinica-odontologica/', app: '/aplicativo-para-dentista/', nome: 'dentista' },
  { label: 'Consultórios médicos', href: '/agenda-para-consultorio-medico/' },
  { label: 'Esmalterias', href: '/sistema-para-esmalteria/', agenda: '/agenda-para-manicure/', app: '/aplicativo-para-manicure/', nome: 'manicure' },
  { label: 'Designers de sobrancelha', href: '/agenda-para-designer-de-sobrancelhas/', app: '/aplicativo-para-designer-de-sobrancelhas/', nome: 'designer de sobrancelhas' },
  { label: 'Spas', href: '/sistema-para-spa/', agenda: '/agenda-para-spa/', app: '/aplicativo-para-spa/', nome: 'spa' },
  { label: 'Clínicas veterinárias', href: '/sistema-para-clinica-veterinaria/', agenda: '/agenda-veterinaria/', app: '/aplicativo-para-clinica-veterinaria/', nome: 'clínica veterinária', agendaLabel: 'Agenda veterinária' },
  { label: 'Pet shops', href: '/sistema-para-pet-shop/', agenda: '/agenda-para-banho-e-tosa/', app: '/aplicativo-para-pet-shop/', nome: 'pet shop', agendaLabel: 'Agenda para banho e tosa' },
];

/** Lista do rodapé "Agenda e aplicativo": nomes completos (bom para quem lê e para o Google). */
export const AGENDA_E_APP = SEGMENTOS.flatMap((s) => [
  ...(s.agenda ? [{ label: s.agendaLabel || (s.agenda.startsWith('/agenda-online') ? `Agenda online para ${s.nome}` : `Agenda para ${s.nome}`), href: s.agenda }] : []),
  ...(s.app ? [{ label: `Aplicativo para ${s.nome}`, href: s.app }] : []),
]);

export const REDES_HUB = { label: 'Redes e franquias', href: '/sistema-para-rede-de-saloes-e-clinicas/' };

export const REDES = [
  REDES_HUB,
  { label: 'Rede de salões de beleza', href: '/sistema-para-rede-de-saloes-de-beleza/' },
  { label: 'Rede de barbearias', href: '/sistema-para-rede-de-barbearias/' },
  { label: 'Rede de pet shops', href: '/sistema-para-rede-de-pet-shops/' },
  { label: 'Rede de clínicas veterinárias', href: '/sistema-para-rede-de-clinicas-veterinarias/' },
  { label: 'Rede de clínicas odontológicas', href: '/sistema-para-rede-de-clinicas-odontologicas/' },
  { label: 'Rede de clínicas médicas', href: '/sistema-para-rede-de-clinicas-medicas/' },
  { label: 'Rede de spas', href: '/sistema-para-rede-de-spas/' },
];

// Os 14 módulos do Aurora Premium (documento de funcionalidades do app). Abrem no menu ☰ do cabeçalho.
export const MODULOS = [
  { label: 'Agenda online', desc: 'Por profissional, recorrência e pacotes', href: '/modulos/#agenda' },
  { label: 'Lembrete pelo WhatsApp', desc: 'Confirmação e lembrete automáticos', href: '/modulos/#whatsapp' },
  { label: 'Clientes e CRM', desc: 'Retenção, fidelidade e avaliações', href: '/modulos/#clientes' },
  { label: 'Financeiro', desc: 'Caixa do dia e fluxo de caixa', href: '/modulos/#financeiro' },
  { label: 'Comissões', desc: 'Por serviço e por profissional', href: '/modulos/#comissao' },
  { label: 'Equipe', desc: 'Metas, ranking, ponto e aprovações', href: '/modulos/#equipe' },
  { label: 'Suprimentos', desc: 'Estoque e fornecedores', href: '/modulos/#estoque' },
  { label: 'Serviços e operação', desc: 'Precificação, salas e venda de produtos', href: '/modulos/#operacoes' },
  { label: 'Anamnese e prontuário', desc: 'Ficha por serviço, convênios', href: '/modulos/#saude' },
  { label: 'Relatórios com IA', desc: 'Análises e insights por prioridade', href: '/modulos/#ia' },
  { label: 'Aurora Consulting', desc: 'Consultoria estratégica com IA', href: '/modulos/#consultoria' },
  { label: 'Site e agendamento online', desc: 'Link por profissional e QR code', href: '/modulos/#site' },
  { label: 'Várias unidades', desc: 'Agenda, equipe e receita por unidade', href: '/modulos/#rede' },
  { label: 'Acessos, marca e dados', desc: 'Permissões, sua marca, exportação', href: '/modulos/#conta' },
];

export const PLATAFORMA = [
  { label: 'Módulos', href: '/modulos/' },
  { label: 'Diferenciais', href: '/diferenciais/' },
  { label: 'Lembrete pelo WhatsApp', href: '/lembrete-de-agendamento-whatsapp/' },
  { label: 'Perguntas frequentes', href: '/faq/' },
  { label: 'Blog', href: '/blog/' },
  { label: 'Planos', href: '/planos/' },
  { label: 'Sobre o Aurora Premium', href: '/sobre/' },
];

export const SIGNUP = 'https://app.aurorapremium.com/auth?mode=signup';
export const LOGIN = 'https://app.aurorapremium.com/auth';
export const WHATSAPP = { href: 'https://wa.me/5511973967161?text=Ol%C3%A1!%20Quero%20conhecer%20o%20Aurora%20Premium.', label: '+55 11 97396-7161' };
export const EMAIL = 'contato@aurorapremium.com';
export const SOCIAL = [
  { label: 'Instagram do Aurora Premium', href: 'https://www.instagram.com/aurorapremium.oficial/' },
];
export const EMPRESA = { nome: 'Roque Business Evolution Serviços Ltda.', cnpj: '47.308.584/0001-20' };
