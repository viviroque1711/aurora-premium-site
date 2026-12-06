// Auditoria automática das imagens do site aurorapremium.com.
// Uso:  node scripts/auditar-imagens.mjs            (relatório no terminal; sai com código 1 se houver FALHA)
//       node scripts/auditar-imagens.mjs --json     (relatório em JSON)
// Pode rodar no deploy (.github/workflows/deploy.yml) logo depois do "npm ci", para barrar regressões.
// Não altera nenhum arquivo.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import sharp from 'sharp';

const root = path.resolve(import.meta.dirname, '..');
const pub = path.join(root, 'public');
const pagesDir = path.join(root, 'src', 'content-pages');
const asJson = process.argv.includes('--json');

// ---------- segmentos ----------
const SEG_DIR = [
  ['salao', /salao-de-beleza|saloes-de-beleza/],
  ['barbearia', /barbearia/],
  ['estetica', /clinica-de-estetica/],
  ['odonto', /odontologic/],
  ['medico', /consultorio-medico|clinicas?-medicas?/],
  ['esmalteria', /esmalteria/],
  ['sobrancelha', /designer-de-sobrancelhas/],
  ['spa', /(^|-)spas?($|-)/],
  ['vet', /veterinari/],
  ['pet', /pet-shop/],
];
// termos que identificam o segmento no NOME DO ARQUIVO
const SEG_FILE = {
  salao: /salao|saloes|cabeleireiro/,
  barbearia: /barbearia|barbeiro/,
  estetica: /estetica|esteticista/,
  odonto: /odontolog|dentista/,
  medico: /medic/,
  esmalteria: /esmalteria|manicure/,
  sobrancelha: /sobrancelha/,
  spa: /(^|-)spas?(-|$)|terapeutas/,
  vet: /veterinari/,
  pet: /pet-shop|banho-e-tosa|(^|-)pets?(-|$)/,
};
// termos proibidos no ALT por família de segmento (seção 9 do prompt)
const BELEZA = ['salao', 'barbearia', 'estetica', 'esmalteria', 'sobrancelha', 'spa'];
const SAUDE = ['odonto', 'medico'];
const ANIMAL = ['vet', 'pet'];
const PROIBIDO_ALT = {
  beleza: /cachorr|\bc[aã]es\b|\bc[aã]o\b|\bpet\b|veterin|tutor|paciente|consulta|prontu[aá]rio|odontogram|dentist|\bdr\.|\bdra\./i,
  saude: /cachorr|\bpet\b|tutor|veterin|escova progressiva|colora[cç][aã]o|manicure|barba\b/i,
  animal: /escova progressiva|colora[cç][aã]o|manicure|\bbarba\b|odontogram/i,
};
const familia = (s) => (BELEZA.includes(s) ? 'beleza' : SAUDE.includes(s) ? 'saude' : ANIMAL.includes(s) ? 'animal' : null);
const segOfDir = (d) => (SEG_DIR.find(([, re]) => re.test(d)) || [null])[0];
const segsOfFile = (f) => Object.entries(SEG_FILE).filter(([, re]) => re.test(f)).map(([k]) => k);
const NAO_CONTEUDO = /^(aurora-premium-logo-onda|selo-google-play|selo-app-store|og-)/; // fora do escopo
const norm = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
const decode = (s) => s.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>');

// ---------- coleta ----------
const findings = [];
const add = (nivel, regra, onde, detalhe) => findings.push({ nivel, regra, onde, detalhe });
const meta = new Map();
async function info(src) {
  if (!meta.has(src)) {
    const file = path.join(pub, src);
    if (!fs.existsSync(file)) { meta.set(src, null); return null; }
    const m = await sharp(file).metadata();
    const md5 = crypto.createHash('md5').update(fs.readFileSync(file)).digest('hex');
    // dHash 8x8: impressão digital visual. Pega a mesma arte com só o texto trocado, que o md5 não pega.
    const px = await sharp(file).flatten({ background: '#ffffff' }).grayscale().resize(9, 8, { fit: 'fill' }).raw().toBuffer();
    let dh = 0n;
    for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) dh = (dh << 1n) | (px[y * 9 + x] > px[y * 9 + x + 1] ? 1n : 0n);
    meta.set(src, { w: m.width, h: m.height, md5, xmp: !!m.xmp, dh });
  }
  return meta.get(src);
}

const pages = fs.readdirSync(pagesDir).filter((d) => fs.existsSync(path.join(pagesDir, d, 'body.html')));
const uso = new Map(); // src -> Set(segmento|generico)
const altGlobal = new Map(); // alt -> Set(src)
let totalImg = 0;

for (const d of pages) {
  const body = fs.readFileSync(path.join(pagesDir, d, 'body.html'), 'utf8');
  const seg = segOfDir(d);
  const imgs = [...body.matchAll(/<img\b[^>]*>/g)].map((m) => {
    const a = Object.fromEntries([...m[0].matchAll(/([\w-]+)="([^"]*)"/g)].map((x) => [x[1], decode(x[2])]));
    return a;
  });
  const conteudo = imgs.filter((a) => a.src && a.src.startsWith('/img/') && !NAO_CONTEUDO.test(path.basename(a.src)));
  if (!conteudo.length) continue;
  const altsPagina = new Set();
  let prio = 0;
  conteudo.forEach((a, i) => {
    totalImg++;
    const onde = `${d} :: ${a.src}`;
    const base = path.basename(a.src).replace(/\.\w+$/, '');
    if (!uso.has(a.src)) uso.set(a.src, new Set());
    uso.get(a.src).add(seg || 'generico');
    // ALT
    const alt = (a.alt ?? '').trim();
    if (!alt) add('FALHA', 'alt-ausente', onde, 'imagem de conteúdo sem ALT');
    else {
      if (alt.length < 60 || alt.length > 160) add('FALHA', 'alt-tamanho', onde, `${alt.length} caracteres (faixa: 60 a 160; ideal 90 a 150)`);
      const marca = (norm(alt).match(/aurora premium/g) || []).length;
      if (marca > 1) add('FALHA', 'alt-marca-repetida', onde, alt);
      if (norm(alt).startsWith('aurora')) add('FALHA', 'alt-comeca-pela-marca', onde, alt);
      const fam = familia(seg);
      if (fam && PROIBIDO_ALT[fam].test(alt)) add('FALHA', 'alt-termo-de-outro-segmento', onde, alt);
      if (altsPagina.has(alt)) add('FALHA', 'alt-repetido-na-pagina', onde, alt);
      altsPagina.add(alt);
      if (!altGlobal.has(alt)) altGlobal.set(alt, new Set());
      altGlobal.get(alt).add(a.src);
      if (/reagend|remarc/i.test(alt)) add('FALHA', 'alt-funcao-inexistente', onde, 'o app não tem Reagendar/Remarcar');
    }
    // nome do arquivo
    if (/^aurora-premium-/.test(base)) add('FALHA', 'nome-comeca-pela-marca', onde, `renomear: ${base}`);
    if (seg) {
      const outros = segsOfFile(base).filter((s) => s !== seg && !(seg === 'estetica' && s === 'spa') && !(seg === 'spa' && s === 'estetica'));
      if (outros.length) add('FALHA', 'arquivo-de-outro-segmento', onde, `página de ${seg} usa arquivo de ${outros.join(', ')}`);
    }
    // carregamento
    if (a.fetchpriority === 'high') prio++;
    if (i === 0 && a.fetchpriority !== 'high') add('AVISO', 'prioridade-primeira-imagem', onde, 'a primeira imagem deveria ter fetchpriority="high"');
    if (i > 0 && a.loading !== 'lazy') add('FALHA', 'lazy-ausente', onde, 'imagem abaixo da dobra sem loading="lazy"');
    if (!a.width || !a.height) add('FALHA', 'dimensoes-ausentes', onde, 'sem width/height');
  });
  if (prio > 1) add('FALHA', 'prioridade-duplicada', d, `${prio} imagens com fetchpriority="high"`);
  // head: og:image:alt
  const head = fs.existsSync(path.join(pagesDir, d, 'head.html')) ? fs.readFileSync(path.join(pagesDir, d, 'head.html'), 'utf8') : '';
  if (!/og:image:alt/.test(head)) add('FALHA', 'og-image-alt-ausente', d, 'head.html sem <meta property="og:image:alt">');
  // ld.json: ImageObject
  const ld = fs.existsSync(path.join(pagesDir, d, 'ld.json')) ? fs.readFileSync(path.join(pagesDir, d, 'ld.json'), 'utf8') : '';
  if (ld && !/"ImageObject"/.test(ld)) add('FALHA', 'jsonld-sem-imageobject', d, 'ld.json sem ImageObject (primaryImageOfPage / screenshot)');
  // arquivos, dimensões, srcset (assíncrono abaixo)
  for (const a of conteudo) {
    const i0 = await info(a.src);
    const onde = `${d} :: ${a.src}`;
    if (!i0) { add('FALHA', 'arquivo-inexistente', onde, a.src); continue; }
    if (a.width && (+a.width !== i0.w || +a.height !== i0.h)) add('FALHA', 'dimensao-divergente', onde, `declarado ${a.width}x${a.height}, real ${i0.w}x${i0.h}`);
    if (i0.w > 640 && !a.srcset) add('FALHA', 'srcset-ausente', onde, `original com ${i0.w}px sem srcset (rode scripts/optimize-images.mjs)`);
    for (const s of (a.srcset || '').split(',').map((x) => x.trim().split(/\s+/)[0]).filter(Boolean)) {
      if (!fs.existsSync(path.join(pub, s))) add('FALHA', 'variante-inexistente', onde, s);
    }
    if (!i0.xmp) add('FALHA', 'xmp-ausente', onde, 'arquivo sem metadados XMP/IPTC (autor, direitos, origem digital)');
  }
}

// mesma arte (binário idêntico) com nomes diferentes ou em segmentos diferentes
const porMd5 = new Map();
for (const [src, i0] of meta) if (i0) { if (!porMd5.has(i0.md5)) porMd5.set(i0.md5, []); porMd5.get(i0.md5).push(src); }
for (const [, srcs] of porMd5) if (srcs.length > 1) add('FALHA', 'arte-duplicada-com-nomes-diferentes', srcs.join(' = '), 'cada segmento precisa da sua própria arte');
for (const [src, segs] of uso) {
  const s = [...segs].filter((x) => x !== 'generico');
  const fams = new Set(s.map(familia));
  if (fams.size > 1) add('FALHA', 'arte-usada-em-familias-diferentes', src, [...segs].join(', '));
}
// arte quase idêntica (mesmo desenho com o texto trocado) em segmentos diferentes
// Até 8 bits diferentes em 64 = FALHA; de 9 a 12 = AVISO (abrir as duas e comparar a olho). Exceção só com aprovação da Viviane, um par por linha em
// scripts/artes-parecidas-aprovadas.txt, no formato: /img/a.webp | /img/b.webp | motivo
const LIM_DH = 12, LIM_FALHA = 8;
const aprovadosTxt = path.join(root, 'scripts', 'artes-parecidas-aprovadas.txt');
const aprovados = new Set((fs.existsSync(aprovadosTxt) ? fs.readFileSync(aprovadosTxt, 'utf8') : '').split('\n')
  .map((l) => l.split('|').map((x) => x.trim())).filter((p) => p.length >= 2 && p[0] && p[1]).map((p) => [p[0], p[1]].sort().join(' ~ ')));
const bits = (v) => { let c = 0; while (v) { c += Number(v & 1n); v >>= 1n; } return c; };
const comDh = [...meta].filter(([src, i0]) => i0 && i0.dh !== undefined && uso.has(src));
for (let i = 0; i < comDh.length; i++) for (let j = i + 1; j < comDh.length; j++) {
  const [a, ia] = comDh[i], [b, ib] = comDh[j];
  if (ia.md5 === ib.md5) continue; // já coberto pela regra de binário idêntico
  const dist = bits(ia.dh ^ ib.dh);
  if (dist > LIM_DH) continue;
  const sa = [...uso.get(a)].filter((x) => x !== 'generico'), sb = [...uso.get(b)].filter((x) => x !== 'generico');
  const mesmoSegmento = sa.length && sb.length && sa.some((x) => sb.includes(x));
  const par = [a, b].sort().join(' ~ ');
  if (aprovados.has(par)) continue;
  if (!mesmoSegmento && dist > LIM_FALHA) add('AVISO', 'arte-parecida-em-segmentos-diferentes', par, `${dist}/64 bits de diferença (${sa.join(',') || 'geral'} × ${sb.join(',') || 'geral'}): abrir as duas e comparar`);
  else if (!mesmoSegmento) add('FALHA', 'arte-quase-identica-em-segmentos-diferentes', par, `${dist}/64 bits de diferença (${sa.join(',') || 'geral'} × ${sb.join(',') || 'geral'}): refazer uma das artes ou registrar aprovação em scripts/artes-parecidas-aprovadas.txt`);
  else if (dist <= 4) add('AVISO', 'arte-quase-identica-no-mesmo-segmento', par, `${dist}/64 bits de diferença`);
}
for (const [alt, srcs] of altGlobal) if (srcs.size > 1) add('FALHA', 'mesmo-alt-em-arquivos-diferentes', [...srcs].join(' | '), alt);

// sitemap de imagens
const sm = fs.readFileSync(path.join(root, 'src', 'pages', 'sitemap.xml.ts'), 'utf8');
if (!/image:image/.test(sm) || !/sitemap-image\/1\.1/.test(sm)) add('FALHA', 'sitemap-sem-imagens', 'src/pages/sitemap.xml.ts', 'sem <image:image> e namespace xmlns:image');

// ---------- saída ----------
const falhas = findings.filter((f) => f.nivel === 'FALHA');
if (asJson) console.log(JSON.stringify({ paginas: pages.length, imagens: totalImg, arquivos: uso.size, falhas: falhas.length, findings }, null, 2));
else {
  const porRegra = {};
  for (const f of findings) (porRegra[`${f.nivel} ${f.regra}`] ||= []).push(f);
  console.log(`Auditoria de imagens: ${totalImg} imagens de conteúdo, ${uso.size} arquivos, ${pages.length} páginas`);
  for (const [k, v] of Object.entries(porRegra).sort()) {
    console.log(`\n${k}: ${v.length}`);
    for (const f of v.slice(0, 8)) console.log(`  - ${f.onde}${f.detalhe ? ' → ' + f.detalhe : ''}`);
    if (v.length > 8) console.log(`  ... e mais ${v.length - 8}`);
  }
  console.log(`\nResultado: ${falhas.length ? 'REPROVADO' : 'APROVADO'} (${falhas.length} falhas)`);
}
process.exit(falhas.length ? 1 : 0);
