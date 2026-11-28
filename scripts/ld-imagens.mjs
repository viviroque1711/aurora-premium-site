#!/usr/bin/env node
// ld-imagens.mjs — gera o ImageObject do JSON-LD de cada página A PARTIR DO body.html (nunca à mão).
//   node scripts/ld-imagens.mjs           atualiza os ld.json de src/content-pages/*
//   node scripts/ld-imagens.mjs --check   não altera nada; sai com código 1 se algum ld.json estiver desatualizado
// Regras (prompt definitivo das imagens, fase F):
//  - primaryImageOfPage do WebPage = a 1ª imagem de conteúdo da página (cria o WebPage se a página não tiver);
//  - screenshot do SoftwareApplication = até 3 imagens da página;
//  - BlogPosting.image = a 1ª imagem;
//  - cada imagem é um ImageObject com contentUrl absoluto do ORIGINAL, width, height, caption (= ALT),
//    creator (o @id da Organization), creditText e copyrightNotice.
// Logotipo, selo do Google Play e og-* ficam de fora.
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.resolve(import.meta.dirname, '..');
const PAGES = path.join(ROOT, 'src/content-pages');
const SITE = 'https://aurorapremium.com';
const ORG = { '@id': `${SITE}/#org` };
const CREDITO = 'Aurora Premium';
const COPYRIGHT = '© 2026 Roque Business Evolution Serviços Ltda. Todos os direitos reservados.';
const NAO_CONTEUDO = /^(aurora-premium-logo-onda|selo-google-play|og-)/;
const CHECK = process.argv.includes('--check');

const decode = (s) => s.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>');
const caminho = (dir) => (dir === '_home' ? '/' : '/' + dir.split('__').join('/') + '/');

function imagens(body) {
  const seen = new Set();
  const out = [];
  for (const m of body.matchAll(/<img\b[^>]*>/g)) {
    const a = Object.fromEntries([...m[0].matchAll(/([\w-]+)="([^"]*)"/g)].map((x) => [x[1], decode(x[2])]));
    if (!a.src || !a.src.startsWith('/img/') || NAO_CONTEUDO.test(path.basename(a.src)) || seen.has(a.src)) continue;
    seen.add(a.src);
    out.push(a);
  }
  return out;
}

const imageObject = (a) => {
  const o = { '@type': 'ImageObject', '@id': SITE + a.src, contentUrl: SITE + a.src, url: SITE + a.src };
  if (a.width) o.width = +a.width;
  if (a.height) o.height = +a.height;
  if (a.alt) o.caption = a.alt.trim();
  return { ...o, creator: ORG, creditText: CREDITO, copyrightNotice: COPYRIGHT };
};

let desatualizadas = 0;
for (const dir of fs.readdirSync(PAGES).sort()) {
  const ldFile = path.join(PAGES, dir, 'ld.json');
  const bodyFile = path.join(PAGES, dir, 'body.html');
  if (!fs.existsSync(ldFile) || !fs.existsSync(bodyFile)) continue;
  const imgs = imagens(fs.readFileSync(bodyFile, 'utf8'));
  const original = fs.readFileSync(ldFile, 'utf8');
  const j = JSON.parse(original);
  const graph = j['@graph'] || [j];
  const url = SITE + caminho(dir);
  const head = fs.existsSync(path.join(PAGES, dir, 'head.html')) ? fs.readFileSync(path.join(PAGES, dir, 'head.html'), 'utf8') : '';
  const titulo = decode((head.match(/<title>([^<]*)<\/title>/) || [])[1] || '');

  // limpa o que este script gerou antes, para regenerar do zero
  for (const n of graph) { delete n.primaryImageOfPage; if (n['@type'] === 'SoftwareApplication') delete n.screenshot; if (n['@type'] === 'BlogPosting' && n.image && n.image['@type'] === 'ImageObject') delete n.image; }

  if (imgs.length) {
    const principal = imageObject(imgs[0]);
    let pagina = graph.find((n) => ['WebPage', 'AboutPage', 'CollectionPage', 'Blog'].includes(n['@type']));
    const post = graph.find((n) => n['@type'] === 'BlogPosting');
    if (post) post.image = principal;
    else {
      if (!pagina) {
        pagina = { '@type': 'WebPage', '@id': `${url}#webpage`, url, name: titulo, inLanguage: 'pt-BR', isPartOf: { '@id': `${SITE}/#website` }, publisher: ORG };
        const idx = graph.findIndex((n) => n['@type'] === 'Organization');
        graph.splice(idx + 1, 0, pagina);
      }
      pagina.primaryImageOfPage = principal;
    }
    const app = graph.find((n) => n['@type'] === 'SoftwareApplication');
    if (app) app.screenshot = imgs.slice(0, 3).map(imageObject);
  }
  const bonito = /^\{\n /.test(original); // mantém o estilo do arquivo (indentado ou compacto)
  const novo = (bonito ? JSON.stringify(j, null, 1) : JSON.stringify(j)) + (original.endsWith('\n') ? '\n' : '');
  if (novo !== original) {
    desatualizadas++;
    if (CHECK) console.log(`desatualizado: ${dir}/ld.json`);
    else fs.writeFileSync(ldFile, novo);
  }
}
if (CHECK) {
  console.log(desatualizadas ? `REPROVADO: ${desatualizadas} ld.json fora de sincronia com o body.html (rode node scripts/ld-imagens.mjs)` : 'APROVADO: ImageObject de todas as páginas igual ao body.html');
  process.exit(desatualizadas ? 1 : 0);
} else console.log(`ld.json atualizados: ${desatualizadas}`);
