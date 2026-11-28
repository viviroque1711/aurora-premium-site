import { contentPages, contentImages } from '../lib/pages.mjs';

const SITE = 'https://aurorapremium.com';
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// Sitemap de páginas e de imagens. As imagens de cada página saem do body.html (contentImages),
// com a URL absoluta do ORIGINAL (nunca as variantes -640w/-1024w), sem logotipo, selo e og-.
export function GET() {
  const urls = contentPages()
    .map((p) => {
      const imgs = contentImages(p.dir)
        .map((i) => `    <image:image>\n      <image:loc>${esc(SITE + i.src)}</image:loc>\n    </image:image>`)
        .join('\n');
      return `  <url>\n    <loc>${SITE}${p.path}</loc>\n    <lastmod>${p.lastmod}</lastmod>${imgs ? '\n' + imgs : ''}\n  </url>`;
    })
    .join('\n');
  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n${urls}\n</urlset>\n`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
}
