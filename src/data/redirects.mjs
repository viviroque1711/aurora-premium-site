// Rotas antigas que não existem mais como página. GitHub Pages não faz 301 de verdade:
// scripts/redirects-build.mjs grava em cada uma uma página de redirecionamento imediato
// (meta refresh 0 + canonical), SEM noindex, que o Google trata como mudança permanente.
export const REDIRECTS = {
  '/modules/': '/modulos/',
  '/agenda-para-clinica-veterinaria/': '/sistema-para-clinica-veterinaria/',
  '/segmentos/veterinarias/': '/sistema-para-clinica-veterinaria/',
  '/segmentos/clinicas/': '/agenda-para-consultorio-medico/',
  '/segmentos/saloes/': '/sistema-para-salao-de-beleza/',
  '/segmentos/spas/': '/sistema-para-spa/',
  '/segmentos/barbearias/': '/sistema-para-barbearia/',
  '/segmentos/petshops/': '/sistema-para-pet-shop/',
  // 18/12/2026: URLs antigas com impressões no Search Console caindo em 404.
  '/sistema-barbearia/': '/sistema-para-barbearia/',
  '/comparativo-melhor-sistema-barbearia-2026/': '/sistema-para-barbearia/',
};
