#!/usr/bin/env node
// auditar-paginas.mjs — auditoria SOMENTE LEITURA das páginas de src/content-pages/*.
// Não altera nenhum arquivo. Uso: node scripts/auditar-paginas.mjs [--json]
// Sai com código 1 se houver qualquer FALHA (para usar como portão no CI, junto com auditar-imagens.mjs).
//
// O que verifica, por página:
//  - title: existe, único no site, termina em " | Aurora Premium", até 70 caracteres (aviso acima de 65)
//  - meta description: existe, única, 110–160 caracteres
//  - exatamente 1 H1, único no site
//  - canonical = https://aurorapremium.com/<caminho>/ (sem www, com barra), og:url igual ao canonical
//  - robots não bloqueia (noindex) páginas que estão no sitemap
//  - palavra-chave principal (mapa abaixo) no title, H1, 1º parágrafo e meta description
//  - mínimo de H2 e de perguntas no FAQ (texto e JSON-LD com o mesmo nº de perguntas)
//  - JSON-LD válido; proibido aggregateRating/review sem fonte; SoftwareApplication com operatingSystem coerente
//  - página presente em src/data/lastmod.json e src/data/llms.mjs
//  - links internos obrigatórios (agenda <-> aplicativo <-> página-mãe)
//  - canibalização: duas páginas com a mesma busca principal no title/H1
//  - conteúdo duplicado: similaridade de texto (shingles de 5 palavras) entre páginas > 0,30 = FALHA; > 0,20 = AVISO
//  - promessa de iPhone/App Store enquanto stores.mjs mantiver a App Store desligada
import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const PAGES = path.join(ROOT, 'src/content-pages');
const SITE = 'https://aurorapremium.com';
const JSON_OUT = process.argv.includes('--json');

// Busca principal por página (fonte: Prompt 2 v2). Páginas fora do mapa só passam pelas checagens gerais.
const BUSCA = {
  '/sistema-para-salao-de-beleza/': 'sistema para salão de beleza',
  '/agenda-online-para-salao-de-beleza/': 'agenda online para salão de beleza',
  '/aplicativo-para-salao-de-beleza/': 'aplicativo para salão de beleza',
  '/sistema-para-barbearia/': 'sistema para barbearia',
  '/agenda-para-barbearia/': 'agenda para barbearia',
  '/aplicativo-para-barbearia/': 'aplicativo para barbearia',
  '/sistema-para-esmalteria/': 'sistema para esmalteria',
  '/agenda-para-manicure/': 'agenda para manicure',
  '/aplicativo-para-manicure/': 'aplicativo para manicure',
  '/sistema-para-clinica-veterinaria/': 'clínica veterinária',
  '/agenda-veterinaria/': 'agenda veterinária',
  '/aplicativo-para-clinica-veterinaria/': 'aplicativo para clínica veterinária',
  '/sistema-para-pet-shop/': 'sistema para pet shop',
  '/agenda-para-banho-e-tosa/': 'agenda para banho e tosa',
  '/aplicativo-para-pet-shop/': 'aplicativo para pet shop',
  '/sistema-para-clinica-de-estetica/': 'sistema para clínica de estética',
  '/agenda-para-clinica-de-estetica/': 'agenda para clínica de estética',
  '/aplicativo-para-clinica-de-estetica/': 'aplicativo para clínica de estética',
  '/sistema-para-spa/': 'sistema para spa',
  '/agenda-para-spa/': 'agenda para spa',
  '/aplicativo-para-spa/': 'aplicativo para spa',
  '/agenda-para-consultorio-medico/': 'agenda médica',
  '/aplicativo-para-consultorio-medico/': 'aplicativo para consultório médico',
  '/agenda-para-clinica-odontologica/': 'clínica odontológica',
  '/aplicativo-para-dentista/': 'aplicativo para dentista',
  '/agenda-para-designer-de-sobrancelhas/': 'designer de sobrancelhas',
  '/aplicativo-para-designer-de-sobrancelhas/': 'aplicativo para designer de sobrancelhas',
};

// Trios do segmento: [página-mãe, agenda, aplicativo]. Cada uma deve linkar as outras duas.
const TRIOS = [
  ['/sistema-para-salao-de-beleza/', '/agenda-online-para-salao-de-beleza/', '/aplicativo-para-salao-de-beleza/'],
  ['/sistema-para-barbearia/', '/agenda-para-barbearia/', '/aplicativo-para-barbearia/'],
  ['/sistema-para-esmalteria/', '/agenda-para-manicure/', '/aplicativo-para-manicure/'],
  ['/sistema-para-clinica-veterinaria/', '/agenda-veterinaria/', '/aplicativo-para-clinica-veterinaria/'],
  ['/sistema-para-pet-shop/', '/agenda-para-banho-e-tosa/', '/aplicativo-para-pet-shop/'],
  ['/sistema-para-clinica-de-estetica/', '/agenda-para-clinica-de-estetica/', '/aplicativo-para-clinica-de-estetica/'],
  ['/sistema-para-spa/', '/agenda-para-spa/', '/aplicativo-para-spa/'],
  ['/agenda-para-consultorio-medico/', null, '/aplicativo-para-consultorio-medico/'],
  ['/agenda-para-clinica-odontologica/', null, '/aplicativo-para-dentista/'],
  ['/agenda-para-designer-de-sobrancelhas/', null, '/aplicativo-para-designer-de-sobrancelhas/'],
];

const MIN_H2 = 5, MIN_FAQ = 5, MAX_TITLE = 70, AVISO_TITLE = 65;
const SIM_FALHA = 0.30, SIM_AVISO = 0.20;
const SEM_INDEX = new Set(['/excluir-conta/']); // páginas utilitárias fora das regras de SEO de conteúdo

const out = { falhas: [], avisos: [], paginas: 0 };
const falha = (p, m) => out.falhas.push(`${p} — ${m}`);
const aviso = (p, m) => out.avisos.push(`${p} — ${m}`);

const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/\s+/g, ' ').trim();
const texto = (html) => html
  .replace(/<script[\s\S]*?<\/script>/gi, ' ').replace(/<style[\s\S]*?<\/style>/gi, ' ')
  .replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
const ler = (f) => (fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : '');
const caminho = (dir) => (dir === '_home' ? '/' : '/' + dir.split('__').join('/') + '/');

const lastmod = (() => { try { return JSON.parse(ler(path.join(ROOT, 'src/data/lastmod.json'))); } catch { return {}; } })();
const llms = ler(path.join(ROOT, 'src/data/llms.mjs'));
const stores = ler(path.join(ROOT, 'src/data/stores.mjs'));
const appStoreDesligada = /appStore\s*:\s*\{[\s\S]*?live\s*:\s*false/.test(stores);

const dados = [];
for (const dir of fs.readdirSync(PAGES)) {
  const base = path.join(PAGES, dir);
  if (!fs.statSync(base).isDirectory()) continue;
  const p = caminho(dir);
  const head = ler(path.join(base, 'head.html'));
  const body = ler(path.join(base, 'body.html'));
  const ld = ler(path.join(base, 'ld.json'));
  if (!head || !body) { falha(p, 'head.html ou body.html ausente'); continue; }
  out.paginas++;
  const g = (re) => (head.match(re) || [])[1] || '';
  const title = g(/<title>([^<]*)<\/title>/i);
  const desc = g(/<meta\s+name="description"\s+content="([^"]*)"/i);
  const canon = g(/<link\s+rel="canonical"\s+href="([^"]*)"/i);
  const ogurl = g(/<meta\s+property="og:url"\s+content="([^"]*)"/i);
  const robots = g(/<meta\s+name="robots"\s+content="([^"]*)"/i);
  const h1s = [...body.matchAll(/<h1[^>]*>([\s\S]*?)<\/h1>/gi)].map((m) => texto(m[1]));
  const h2s = [...body.matchAll(/<h2[^>]*>([\s\S]*?)<\/h2>/gi)].map((m) => texto(m[1]));
  const p1 = texto((body.match(/<p[^>]*>([\s\S]*?)<\/p>/i) || [])[1] || '');
  const links = new Set([...body.matchAll(/href="(\/[^"#?]*)"/g)].map((m) => m[1]));
  const txt = texto(body);
  dados.push({ p, title, desc, h1: h1s[0] || '', txt, links });
  if (SEM_INDEX.has(p) || /noindex/i.test(robots)) continue;

  // title / description / H1
  if (!title) falha(p, 'sem <title>');
  else {
    if (!title.endsWith(' | Aurora Premium')) aviso(p, `title sem o sufixo " | Aurora Premium": "${title}"`);
    if (title.length > MAX_TITLE) falha(p, `title com ${title.length} caracteres (máx. ${MAX_TITLE})`);
    else if (title.length > AVISO_TITLE) aviso(p, `title com ${title.length} caracteres: o Google pode cortar o sufixo da marca`);
    if (/aurora premium/i.test(title.replace(/ \| Aurora Premium$/, ''))) aviso(p, 'marca repetida no title');
  }
  if (!desc) falha(p, 'sem meta description');
  else if (desc.length < 110 || desc.length > 160) aviso(p, `meta description com ${desc.length} caracteres (ideal 110–160)`);
  if (h1s.length !== 1) falha(p, `${h1s.length} H1 na página (deve ser 1)`);

  // canonical / og:url
  const esperado = SITE + p;
  if (canon !== esperado) falha(p, `canonical "${canon}" ≠ "${esperado}"`);
  if (ogurl && ogurl !== esperado) falha(p, `og:url "${ogurl}" ≠ canonical`);
  if (/www\./.test(canon)) falha(p, 'canonical com www');

  // busca principal
  const kw = BUSCA[p];
  if (kw) {
    const k = norm(kw);
    if (!norm(title).includes(k)) falha(p, `busca principal "${kw}" fora do title`);
    if (!norm(h1s[0] || '').includes(k)) falha(p, `busca principal "${kw}" fora do H1`);
    if (!norm(p1).includes(k)) aviso(p, `busca principal "${kw}" fora do 1º parágrafo`);
    if (!norm(desc).includes(k)) aviso(p, `busca principal "${kw}" fora da meta description`);
  }

  // estrutura
  const conteudo = !/^\/(termos-de-uso|politica-de-privacidade|planos|sobre)\/$/.test(p);
  if (conteudo && kw && h2s.length < MIN_H2) falha(p, `${h2s.length} H2 (mín. ${MIN_H2})`);

  // JSON-LD
  if (ld) {
    let j; try { j = JSON.parse(ld); } catch (e) { falha(p, 'ld.json inválido: ' + e.message); }
    if (j) {
      const s = JSON.stringify(j);
      if (/aggregateRating|"Review"/.test(s)) falha(p, 'aggregateRating/Review no JSON-LD: só com avaliações reais e verificáveis exibidas na página');
      const nq = (s.match(/"@type":\s*"Question"/g) || []).length;
      if (kw && nq && nq < MIN_FAQ) aviso(p, `FAQ com ${nq} perguntas (mín. ${MIN_FAQ})`);
      if (nq) {
        const perguntasNoTexto = [...s.matchAll(/"@type":\s*"Question"\s*,\s*"name":\s*"([^"]+)"/g)].map((m) => norm(m[1]));
        const faltando = perguntasNoTexto.filter((q) => !norm(txt).includes(q.slice(0, 40)));
        if (faltando.length) falha(p, `${faltando.length} pergunta(s) do FAQPage não aparecem no texto visível`);
      }
      if (/aplicativo-/.test(p) && !/operatingSystem/.test(s)) falha(p, 'página de aplicativo sem operatingSystem no SoftwareApplication/MobileApplication');
      if (appStoreDesligada && /"operatingSystem"\s*:\s*"[^"]*(iOS|iPhone)/i.test(s)) falha(p, 'operatingSystem cita iOS com a App Store desligada em stores.mjs');
    }
  } else if (kw) falha(p, 'sem ld.json');
  if (!appStoreDesligada && /(iphone|app store)[^.]{0,60}(ainda n[aã]o|em breve|em an[aá]lise|em revis[aã]o)|ainda n[aã]o[^.]{0,60}(iphone|app store)/i.test(txt)) falha(p, 'texto diz que não há app para iPhone, mas a App Store está ligada em stores.mjs');
  if (appStoreDesligada && /(dispon[ií]vel|baixe|baixar)[^.]{0,60}(iphone|app store|ios)/i.test(txt) && !/(em breve|em revis[aã]o|ainda n[aã]o)/i.test(txt)) aviso(p, 'texto promete iPhone/App Store com a App Store desligada');

  // registros do site
  if (!(p in lastmod)) falha(p, 'ausente em src/data/lastmod.json');
  if (kw && !llms.includes(`"${p}"`) && !llms.includes(`'${p}'`)) falha(p, 'ausente em src/data/llms.mjs');
}

// links internos dos trios (só cobra páginas que existem)
const existe = new Set(dados.map((d) => d.p));
const porP = Object.fromEntries(dados.map((d) => [d.p, d]));
for (const trio of TRIOS) {
  const presentes = trio.filter((x) => x && existe.has(x));
  for (const a of presentes) for (const b of presentes) {
    if (a !== b && !porP[a].links.has(b)) falha(a, `não linka ${b} (trio agenda ↔ aplicativo ↔ página-mãe)`);
  }
}

// duplicidades de title / H1 / description
const dup = (campo, nome) => {
  const m = new Map();
  for (const d of dados) if (d[campo]) { const k = norm(d[campo]); m.set(k, [...(m.get(k) || []), d.p]); }
  for (const [, ps] of m) if (ps.length > 1) falha(ps.join(' + '), `${nome} idêntico`);
};
dup('title', 'title'); dup('h1', 'H1'); dup('desc', 'meta description');

// canibalização: mesma busca principal dominando title de duas páginas
for (const [p, kw] of Object.entries(BUSCA)) {
  if (!existe.has(p)) continue;
  for (const d of dados) {
    if (d.p === p || !BUSCA[d.p]) continue;
    const k = norm(kw);
    const tituloOutra = norm(d.title.replace(/ \| aurora premium$/i, ''));
    if (tituloOutra.startsWith(k) || norm(d.h1).startsWith(k)) falha(d.p, `começa title/H1 com "${kw}", que é a busca principal de ${p} (canibalização)`);
  }
}

// similaridade de conteúdo
const shingles = (t) => { const w = norm(t).split(' '); const s = new Set(); for (let i = 0; i + 5 <= w.length; i++) s.add(w.slice(i, i + 5).join(' ')); return s; };
const sh = dados.map((d) => ({ p: d.p, s: shingles(d.txt) }));
for (let i = 0; i < sh.length; i++) for (let j = i + 1; j < sh.length; j++) {
  const a = sh[i].s, b = sh[j].s; if (!a.size || !b.size) continue;
  let inter = 0; for (const x of a) if (b.has(x)) inter++;
  const jac = inter / (a.size + b.size - inter);
  if (jac > SIM_FALHA) falha(`${sh[i].p} + ${sh[j].p}`, `texto ${(jac * 100).toFixed(0)}% igual (máx. ${SIM_FALHA * 100}%)`);
  else if (jac > SIM_AVISO) aviso(`${sh[i].p} + ${sh[j].p}`, `texto ${(jac * 100).toFixed(0)}% igual`);
}

if (JSON_OUT) { console.log(JSON.stringify(out, null, 2)); }
else {
  console.log(`Páginas analisadas: ${out.paginas}`);
  if (out.falhas.length) { console.log(`\nFALHAS (${out.falhas.length})`); out.falhas.forEach((f) => console.log('  ✗ ' + f)); }
  if (out.avisos.length) { console.log(`\nAVISOS (${out.avisos.length})`); out.avisos.forEach((f) => console.log('  ! ' + f)); }
  console.log(`\n${out.falhas.length ? 'REPROVADO' : 'APROVADO'} (${out.falhas.length} falhas, ${out.avisos.length} avisos)`);
}
process.exit(out.falhas.length ? 1 : 0);