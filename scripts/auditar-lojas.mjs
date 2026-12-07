// Auditoria sistêmica das lojas de aplicativo e da navegação (06/12/2026, pedido da Viviane: "para a gente não precisar voltar mais aqui").
// Abre TODAS as páginas do sitemap do build (dist/) no computador (1440 px) e no celular (390 px) e confere:
//  1. Links das lojas: App Store e Google Play apontam exatamente para os endereços de src/data/stores.mjs, com o selo oficial e texto alternativo.
//  2. Selos lado a lado: em cada grupo com os dois selos, os dois ficam na MESMA linha e com a MESMA altura (tolerância de 3 px).
//  3. Nada sai da tela: nenhum selo além da largura da janela e nenhuma rolagem lateral na página.
//  4. Links internos: todo link para o próprio site leva a uma página que existe no build (sem 404).
//  5. Encontrabilidade: toda página do sitemap fica a no máximo 2 cliques da página inicial.
//  6. Textos para robôs (llms.txt): com a App Store ligada, nenhuma descrição de aplicativo fala só de Android.
//  7. QR Code (quando existir no layout): leva para /app/ e tem o texto que diz o que é.
// Uso: npm run build && node scripts/auditar-lojas.mjs   (sai com código 1 se houver falha; roda no deploy.yml)
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
import { createRequire } from 'node:module';
// Playwright: o do projeto (deploy) ou, no computador de trabalho, o instalado globalmente.
let chromium;
const GLOBAL = '/opt/npm-tools/node_modules/playwright';
if (fs.existsSync(GLOBAL)) ({ chromium } = createRequire(import.meta.url)(GLOBAL)); else ({ chromium } = await import('playwright'));
import { LOJAS } from '../src/data/stores.mjs';

const root = path.resolve(import.meta.dirname, '..'), dist = path.join(root, 'dist');
const SITE = 'https://aurorapremium.com';
const AS = LOJAS.appStore, GP = LOJAS.googlePlay;
const falhas = [], avisos = [];
const falha = (p, m) => falhas.push(`${p} — ${m}`), aviso = (p, m) => avisos.push(`${p} — ${m}`);

// servidor estático simples do dist/
const MIME = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.xml': 'application/xml', '.txt': 'text/plain', '.json': 'application/json', '.ico': 'image/x-icon' };
const existe = (p) => { const f = path.join(dist, decodeURIComponent(p.split('#')[0].split('?')[0])); return fs.existsSync(f) && (fs.statSync(f).isFile() || fs.existsSync(path.join(f, 'index.html'))); };
const srv = http.createServer((req, res) => {
  let f = path.join(dist, decodeURIComponent(req.url.split('?')[0]));
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!fs.existsSync(f)) { res.writeHead(404); return res.end('404'); }
  res.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res);
});
await new Promise((r) => srv.listen(0, r));
const BASE = `http://localhost:${srv.address().port}`;

const sm = fs.readFileSync(path.join(dist, 'sitemap.xml'), 'utf8');
const paginas = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].replace(SITE, '')).filter((p) => p.endsWith('/'));

const b = await chromium.launch();
const grafo = {}; // página -> links internos (para a encontrabilidade)
let navDaHome = [];
for (const [w, h, disp] of [[1440, 900, 'computador'], [390, 844, 'celular']]) {
  const pg = await b.newPage({ viewport: { width: w, height: h } });
  for (const p of paginas) {
    await pg.goto(BASE + p, { waitUntil: 'load' });
    await pg.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 700) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 15)); } window.scrollTo(0, 0); });
    await pg.waitForTimeout(150);
    const r = await pg.evaluate(() => {
      const vis = (el) => { const s = getComputedStyle(el); const rc = el.getBoundingClientRect(); return s.display !== 'none' && s.visibility !== 'hidden' && rc.width > 0 && rc.height > 0 && !el.closest('[hidden],[aria-hidden="true"]'); };
      const lojas = [...document.querySelectorAll('a[href*="apps.apple.com"], a[href*="play.google.com"]')].map((a) => {
        const img = a.querySelector('img'); const rc = (img || a).getBoundingClientRect();
        return { href: a.href, loja: a.href.includes('apple.com') ? 'as' : 'gp', img: img ? img.getAttribute('src') : null, alt: img ? img.alt : a.getAttribute('aria-label'), vis: vis(a), top: rc.top + scrollY, h: rc.height, right: rc.right, left: rc.left, gclass: (a.closest('.ap-stores,.app-invite,.app-badges,.ap-nav,header,footer,section')||document.body).className.split(' ')[0] || 'header', grupo: (a.closest('.ap-stores,.app-invite,.app-badges,.ap-nav,header,footer,section') || document.body).outerHTML.slice(0, 80), gid: (() => { const g = a.closest('.ap-stores,.app-invite,.app-badges,header nav,header'); if (!g) return null; g.dataset.auditG = g.dataset.auditG || Math.random().toString(36).slice(2); return g.dataset.auditG; })() };
      });
      const internos = [...document.querySelectorAll('a[href]')].map((a) => a.getAttribute('href')).filter((h) => h && (h.startsWith('/') || h.startsWith('https://aurorapremium.com')) && !h.startsWith('//'));
      const nav = [...document.querySelectorAll('header a[href], footer a[href]')].map((a) => a.getAttribute('href'));
      const qr = [...document.querySelectorAll('[data-qr-app]')].map((q) => ({ vis: vis(q), alvo: q.getAttribute('data-qr-app'), texto: q.textContent.trim() }));
      return { lojas, internos, nav, qr, scrollW: document.documentElement.scrollWidth, innerW: innerWidth };
    });
    const tag = `${p} [${disp}]`;
    if (r.scrollW > r.innerW + 1) falha(tag, `rolagem lateral (${r.scrollW}px numa janela de ${r.innerW}px)`);
    for (const l of r.lojas) {
      if (l.loja === 'as') { if (!l.href.startsWith(AS.url)) falha(tag, `link da App Store errado: ${l.href}`); }
      else if (!l.href.startsWith(GP.url)) falha(tag, `link do Google Play errado: ${l.href}`);
      if (l.vis && l.img && !/selo-(app-store|google-play)/.test(l.img)) falha(tag, `selo que não é o oficial: ${l.img}`);
      if (!l.alt) falha(tag, 'link de loja sem texto alternativo');
      if (l.vis && (l.right > r.innerW + 1 || l.left < -1)) falha(tag, `selo ${l.loja === 'as' ? 'App Store' : 'Google Play'} sai da tela`);
    }
    // pares de selos no mesmo grupo: mesma linha e mesma altura
    const grupos = {};
    for (const l of r.lojas.filter((x) => x.vis && x.gid)) (grupos[l.gid] ||= []).push(l);
    for (const g of Object.values(grupos)) {
      const as = g.find((x) => x.loja === 'as'), gp = g.find((x) => x.loja === 'gp');
      if (!as || !gp) continue;
      const centroAs = as.top + as.h / 2, centroGp = gp.top + gp.h / 2;
      if (Math.abs(centroAs - centroGp) > 3) falha(tag, `selos fora de nível [${as.gclass}]: App Store e Google Play em alturas diferentes da página (${Math.round(centroAs)} x ${Math.round(centroGp)})`);
      // o PNG oficial do Google tem margem transparente: a arte visível ocupa 76,8% da altura da imagem (linhas 29 a 221 de 250)
      const gpVis = gp.img && gp.img.includes('selo-google-play') ? gp.h * 0.768 : gp.h;
      if (Math.abs(as.h - gpVis) > 3) falha(tag, `selos de tamanhos diferentes na tela (App Store ${Math.round(as.h)}px x Google Play ${Math.round(gpVis)}px visíveis)`);
    }
    if (AS.live && GP.live && r.lojas.filter((x) => x.vis).length === 0) aviso(tag, 'nenhum selo de loja visível na página');
    for (const q of r.qr) {
      if (q.alvo !== '/app/') falha(tag, `QR Code aponta para ${q.alvo}, e não para /app/`);
      if (q.vis && !/baixar o Aurora Premium/i.test(q.texto)) falha(tag, 'QR Code sem o texto que diz o que ele faz');
      if (disp === 'celular' && q.vis) falha(tag, 'QR Code aparecendo no celular (ali o visitante toca direto no selo)');
    }
    if (disp === 'computador' && p === '/') navDaHome = r.nav;
    if (disp === 'computador') {
      grafo[p] = [...new Set(r.internos.map((h) => h.replace(SITE, '').split('#')[0].split('?')[0]).filter(Boolean))];
      for (const h of grafo[p]) if (!existe(h)) falha(p, `link interno quebrado: ${h}`);
    }
  }
  await pg.close();
}
await b.close(); srv.close();

// toda página do sitemap precisa estar no menu ou no rodapé (é por ali que o visitante procura)
const navLinks = new Set(navDaHome.map((h) => h.replace(SITE, '').split('#')[0].split('?')[0]));
for (const p of paginas) if (p !== '/' && !navLinks.has(p) && !/^\/blog\/.+/.test(p)) falha(p, 'página fora do menu e do rodapé (o visitante não encontra)');

// encontrabilidade: cliques a partir da página inicial
const dist0 = { '/': 0 }, fila = ['/'];
while (fila.length) { const p = fila.shift(); for (const q of grafo[p] || []) if (!(q in dist0)) { dist0[q] = dist0[p] + 1; fila.push(q); } }
for (const p of paginas) {
  if (!(p in dist0)) falha(p, 'página sem nenhum link que leve até ela (órfã)');
  else if (dist0[p] > 2) falha(p, `página a ${dist0[p]} cliques da página inicial (o máximo é 2)`);
}

// /app/ (destino do QR Code): precisa existir e ter os endereços certos das duas lojas
const appHtml = fs.existsSync(path.join(dist, 'app', 'index.html')) ? fs.readFileSync(path.join(dist, 'app', 'index.html'), 'utf8') : '';
if (!appHtml) falha('/app/', 'a página do QR Code não existe');
else { if (AS.live && !appHtml.includes(AS.url)) falha('/app/', 'sem o link da App Store'); if (GP.live && !appHtml.includes(GP.url)) falha('/app/', 'sem o link do Google Play'); }

// llms.txt
const llms = fs.existsSync(path.join(dist, 'llms.txt')) ? fs.readFileSync(path.join(dist, 'llms.txt'), 'utf8') : '';
if (AS.live) for (const linha of llms.split('\n')) if (/aplicativo/i.test(linha) && /android/i.test(linha) && (!/iphone|app store|ios/i.test(linha) || /ainda n[aã]o[^.]{0,60}(iphone|app store)|(iphone|app store)[^.]{0,60}ainda n[aã]o/i.test(linha))) falha('/llms.txt', `aplicativo descrito só como Android: ${linha.slice(0, 110)}…`);

for (const a of avisos) console.log('  ! ' + a);
for (const f of falhas) console.log('  ✗ ' + f);
console.log(`${paginas.length} páginas x 2 telas. ${falhas.length ? 'REPROVADO' : 'APROVADO'} (${falhas.length} falhas, ${avisos.length} avisos)`);
process.exit(falhas.length ? 1 : 0);
