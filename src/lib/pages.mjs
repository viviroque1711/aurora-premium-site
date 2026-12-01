import lastmodMap from '../data/lastmod.json';
import { LLMS } from '../data/llms.mjs';

const heads = import.meta.glob('/src/content-pages/*/head.html', { query: '?raw', import: 'default', eager: true });

const decode = (s) => s.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'");

// Data da última alteração REAL de cada página (src/data/lastmod.json). scripts/import-package.mjs atualiza
// sozinho quando o conteúdo de uma página muda; páginas editadas à mão precisam ter a data atualizada lá.
function lastmod(path) {
  return lastmodMap[path] || new Date().toISOString().slice(0, 10);
}

/** Todas as páginas importadas de pacotes: caminho, título, descrição, lastmod e dados do llms.txt. */
export function contentPages() {
  return Object.entries(heads).map(([file, head]) => {
    const dir = file.split('/').slice(-2, -1)[0];
    const path = dir === '_home' ? '/' : `/${dir.replace(/__/g, '/')}/`;
    const title = decode(head.match(/<title>([^<]*)<\/title>/)[1]);
    const description = decode(head.match(/<meta name="description" content="([^"]*)"/)[1]);
    return { dir, path, title, description, lastmod: lastmod(path), ...(LLMS[path] || {}) };
  }).sort((a, b) => a.path.localeCompare(b.path));
}

const parts = import.meta.glob('/src/content-pages/*/*', { query: '?raw', import: 'default', eager: true });

/** Pedaços (head, css, ld, body, js) de uma página importada. */
export function pageParts(dir) {
  const get = (name) => parts[`/src/content-pages/${dir}/${name}`];
  return { head: get('head.html'), css: get('style.css'), ld: get('ld.json'), body: get('body.html'), js: get('script.js'), subnav: get('subnav.json') };
}

export function pageDirs() {
  return [...new Set(Object.keys(parts).map((f) => f.split('/').slice(-2, -1)[0]))];
}

const NAO_CONTEUDO = /^(aurora-premium-logo-onda|selo-google-play|selo-app-store|og-)/;
const decodeAttr = (s) => s.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>');

/** Imagens de conteúdo de uma página, na ordem em que aparecem no body.html (sem logotipo, selo e og-).
 * Lidas sempre do body.html: o sitemap de imagens e o JSON-LD ImageObject nunca ficam desatualizados. */
export function contentImages(dir) {
  const body = pageParts(dir).body || '';
  const seen = new Set();
  const out = [];
  for (const m of body.matchAll(/<img\b[^>]*>/g)) {
    const a = Object.fromEntries([...m[0].matchAll(/([\w-]+)="([^"]*)"/g)].map((x) => [x[1], decodeAttr(x[2])]));
    if (!a.src || !a.src.startsWith('/img/')) continue;
    const name = a.src.split('/').pop();
    if (NAO_CONTEUDO.test(name) || seen.has(a.src)) continue;
    seen.add(a.src);
    out.push({ src: a.src, alt: (a.alt || '').trim(), width: +a.width || undefined, height: +a.height || undefined });
  }
  return out;
}
