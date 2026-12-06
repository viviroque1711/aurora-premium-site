// Fase F: acrescenta ao ld.json de cada página, gerado a partir do body.html (nunca à mão):
//  - WebPage (@id <url>#webpage) com primaryImageOfPage = 1ª imagem de conteúdo
//  - screenshot do SoftwareApplication/MobileApplication = até 3 imagens da página
// Pode rodar de novo: refaz o que gerou. Uso: node scripts/ld-imagens.mjs
import fs from 'node:fs'; import path from 'node:path'; import sharp from 'sharp';
const root = path.resolve(import.meta.dirname, '..'), pub = path.join(root, 'public'), pd = path.join(root, 'src', 'content-pages');
const SITE = 'https://aurorapremium.com', ORG = SITE + '/#org';
const NAO = /^(aurora-premium-logo-onda|selo-google-play|selo-app-store|og-)/;
const dec = (s) => s.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>');
const url = (d) => (d === '_home' ? SITE + '/' : `${SITE}/${d.split('__').join('/')}/`);
let n = 0;
for (const d of fs.readdirSync(pd)) {
  const fb = path.join(pd, d, 'body.html'), fl = path.join(pd, d, 'ld.json'), fh = path.join(pd, d, 'head.html');
  if (!fs.existsSync(fb) || !fs.existsSync(fl)) continue;
  const imgs = [];
  for (const m of fs.readFileSync(fb, 'utf8').matchAll(/<img\b[^>]*>/g)) {
    const a = Object.fromEntries([...m[0].matchAll(/([\w-]+)="([^"]*)"/g)].map((x) => [x[1], dec(x[2])]));
    if (!a.src?.startsWith('/img/') || NAO.test(path.basename(a.src)) || imgs.some((i) => i.src === a.src)) continue;
    const md = await sharp(path.join(pub, a.src)).metadata();
    imgs.push({ src: a.src, alt: a.alt || '', w: md.width, h: md.height });
  }
  if (!imgs.length) continue;
  const obj = (i) => ({ '@type': 'ImageObject', contentUrl: SITE + i.src, url: SITE + i.src, width: i.w, height: i.h, caption: i.alt,
    creator: { '@id': ORG }, creditText: 'Aurora Premium', copyrightNotice: '© 2026 Roque Business Evolution Serviços Ltda.' });
  const j = JSON.parse(fs.readFileSync(fl, 'utf8'));
  const g = j['@graph'] || (Array.isArray(j) ? j : [j]);
  const u = url(d), title = ((fs.existsSync(fh) ? fs.readFileSync(fh, 'utf8') : '').match(/<title>([^<]*)<\/title>/) || [])[1];
  const out = g.filter((x) => x['@id'] !== u + '#webpage');
  out.push({ '@type': 'WebPage', '@id': u + '#webpage', url: u, ...(title ? { name: dec(title) } : {}), inLanguage: 'pt-BR', isPartOf: { '@id': SITE + '/#website' }, publisher: { '@id': ORG }, primaryImageOfPage: obj(imgs[0]) });
  for (const x of out) if (x['@type'] === 'SoftwareApplication' || x['@type'] === 'MobileApplication') x.screenshot = imgs.slice(0, 3).map(obj);
  const res = j['@graph'] ? { ...j, '@graph': out } : out;
  fs.writeFileSync(fl, JSON.stringify(res, null, 2) + '\n'); n++;
}
console.log('ld.json com ImageObject:', n);
