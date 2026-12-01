// Gera a imagem de compartilhamento (1200×630) de cada página de agenda e de aplicativo.
// Uso: node scripts/paginas-trio/og.cjs <slug> "<título em até 3 linhas, separadas por |>" "<subtítulo>" <arte em public/img> [celular]
// "celular" = a arte é uma tela do app em pé (fica numa moldura arredondada à direita).
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const root = path.resolve(__dirname, '..', '..');
const [slug, titulo, sub, arte, modo] = process.argv.slice(2);
const b64 = (f) => 'data:image/' + (f.endsWith('.png') ? 'png' : 'webp') + ';base64,' + fs.readFileSync(f).toString('base64');
const logo = b64(path.join(root, 'public/aurora-premium-logo-onda.png'));
const img = b64(fs.existsSync(arte) ? arte : path.join(root, 'public/img', arte));
const cel = modo === 'celular';
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;box-sizing:border-box} body{width:1200px;height:630px;overflow:hidden;font-family:Inter,sans-serif;
background:radial-gradient(900px 600px at 85% 30%,#3b1d7a 0,#16112b 55%,#0a0a0f 100%);color:#fff;position:relative}
.brand{position:absolute;left:64px;top:56px;display:flex;align-items:center;gap:14px;font-weight:700;font-size:30px}
.brand img{height:30px}
h1{position:absolute;left:64px;top:190px;width:${cel ? 700 : 620}px;font-size:56px;line-height:1.08;font-weight:800;letter-spacing:-.5px}
p{position:absolute;left:64px;bottom:70px;width:${cel ? 680 : 540}px;font-size:24px;color:#c9c2e6}
.art{position:absolute;${cel ? 'right:90px;top:40px;width:330px;height:560px;border-radius:38px;overflow:hidden;border:10px solid #221c36;box-shadow:0 30px 80px rgba(0,0,0,.6)' : 'right:30px;top:50%;transform:translateY(-50%);width:520px'}}
.art img{width:100%;${cel ? 'height:100%;object-fit:cover;object-position:50% 92%' : ''}}
</style></head><body>
<div class="brand"><img src="${logo}">Aurora Premium</div>
<h1>${titulo.split('|').join('<br>')}</h1><p>${sub}</p>
<div class="art"><img src="${img}"></div></body></html>`;
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await pg.setContent(html, { waitUntil: 'load' });
  const out = path.join(root, 'public', `og-${slug}.jpg`);
  await pg.screenshot({ path: out, type: 'jpeg', quality: 88 }); await b.close(); console.log(out);
})();
