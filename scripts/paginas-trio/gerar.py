#!/usr/bin/env python3
"""Gera as páginas de AGENDA e de APLICATIVO de cada segmento (frente 2, trio mãe ↔ agenda ↔ aplicativo).

Uso:  python3 scripts/paginas-trio/gerar.py [segmento ...]      (sem argumento = todos os segmentos de SEGMENTOS)

Cada segmento mora em scripts/paginas-trio/seg_<chave>.py e define AGENDA e APP (dicionários com o texto da página).
O script escreve src/content-pages/<slug>/ com head.html, body.html, ld.json, subnav.json, style.css e script.js
(estes dois copiados da página-mãe). Depois rode:  node scripts/optimize-images.mjs && node scripts/ld-imagens.mjs
Texto: tudo o que a página diz sai dos arquivos seg_*.py; aqui só mora a marcação. Nada de número ou depoimento inventado.
"""
import html, importlib, json, os, shutil, sys
from urllib.parse import quote

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PAGES = os.path.join(RAIZ, 'src', 'content-pages')
SITE = 'https://aurorapremium.com'
SIGNUP = 'https://app.aurorapremium.com/auth?mode=signup'
import re as _re
_ST = open(os.path.join(RAIZ, 'src', 'data', 'stores.mjs')).read()
PLAY = _re.search(r"googlePlay:\s*\{[\s\S]*?url:\s*'([^']+)'", _ST).group(1)  # sempre o endereço de stores.mjs
PLAY_LIVE = bool(_re.search(r"googlePlay:\s*\{[\s\S]*?live:\s*true", _ST))
AS_URL = _re.search(r"appStore:\s*\{[\s\S]*?url:\s*'([^']+)'", _ST).group(1)
AS_LIVE = bool(_re.search(r"appStore:\s*\{[\s\S]*?live:\s*true", _ST))
OG_ALTS = json.load(open(os.path.join(RAIZ, 'scripts', 'og-alts.json')))
SEGMENTOS = ['salao']

sys.path.insert(0, os.path.dirname(__file__))


def play_link(slug, local='pagina'):
    ref = f'utm_source=aurorapremium.com&utm_medium=site&utm_campaign={local}&utm_content={slug}'
    return f'{PLAY}&referrer={quote(ref, safe="")}'


def wa_link(msg):
    return 'https://wa.me/5511973967161?text=' + quote(msg, safe='')


def esc(s):
    return html.escape(s, quote=True)


def texto_puro(s):
    import re
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()


def cta(p, branco=False, extra=''):
    if branco:
        return f'''    <div class="cta" data-m="up" style="--dl:.16s">
      <div class="cta-main" style="align-items:center"><a class="btn btn--white" href="{SIGNUP}">Teste o Aurora Premium</a><small>14 dias grátis, sem cartão de crédito</small></div>
      <a class="btn btn--line" style="color:#fff;border-color:rgba(255,255,255,.5)" href="{wa_link(p['wa'])}">Implantar hoje com especialista</a>{extra}
    </div>'''
    return f'''      <div class="cta" data-m="up" style="--dl:.34s">
        <div class="cta-main"><a class="btn" href="{SIGNUP}">Teste o Aurora Premium</a><small>14 dias grátis, sem cartão de crédito</small></div>
        <a class="btn btn--line" href="{wa_link(p['wa'])}">Implantar hoje com especialista</a>{extra}
      </div>'''


def selo_play(slug, local='pagina'):
    if not PLAY_LIVE and not AS_LIVE:
        return ''
    play = (f'<a class="play-badge" href="{esc(play_link(slug, local))}" rel="noopener" style="display:inline-{"flex" if AS_LIVE else "block;margin-top:4px"}">'
            f'<img src="/img/selo-google-play-pt-br.png" width="646" height="250" style="width:168px;height:auto" '
            f'loading="lazy" decoding="async" alt="Disponível no Google Play"></a>') if PLAY_LIVE else ''
    if not AS_LIVE:
        return play
    apple = (f'<a class="app-store-badge" href="{esc(AS_URL)}" rel="noopener" style="display:inline-flex">'
             f'<img src="/img/selo-app-store-pt-br.svg" width="120" height="40" style="width:auto;height:48px" '
             f'loading="lazy" decoding="async" alt="Baixar o Aurora Premium na App Store"></a>')
    return f'<div class="app-badges">{apple}' + (f'\n      {play}' if play else '') + '</div>'


ALTS = json.load(open(os.path.join(RAIZ, 'scripts', 'alts.json')))


def img(src, alt, primeira=False):
    alt = alt or ALTS[os.path.basename(src)]
    carga = 'fetchpriority="high" decoding="async"' if primeira else 'loading="lazy" decoding="async"'
    return f'<img src="{src}" {carga} alt="{esc(alt)}">'


def ticks(itens):
    out = ['        <ul class="ticks">']
    for i, (b, t) in enumerate(itens):
        out.append(f'          <li data-m="up" style="--dl:.{12 + i * 6:02d}s"><b>{b}</b> {t}</li>')
    out.append('        </ul>')
    return '\n'.join(out)


def passos(itens):
    out = ['        <ol class="ticks">']
    for i, (b, t) in enumerate(itens):
        out.append(f'          <li data-m="up" style="--dl:.{12 + i * 6:02d}s"><b>{i + 1}. {b}</b> {t}</li>')
    out.append('        </ol>')
    return '\n'.join(out)


def secao(s, cor):
    """s: id, h2, lead, itens (lista de (negrito, texto)) ou passos, img (src, alt) opcional, nota, link."""
    corpo = [f'        <p class="lead" data-m="up" style="--dl:.08s">{s["lead"]}</p>']
    for par in s.get('paras', []):
        corpo.append(f'        <p data-m="up" style="--dl:.1s;margin-top:12px">{par}</p>')
    if s.get('itens'):
        corpo.append(ticks(s['itens']))
    if s.get('passos'):
        corpo.append(passos(s['passos']))
    if s.get('nota'):
        corpo.append(f'        <p class="note" data-m="up">{s["nota"]}</p>')
    if s.get('extra'):
        corpo.append('        ' + s['extra'])
    for href, rot in ([s['link']] if s.get('link') else []) + s.get('links', []):
        corpo.append(f'        <a class="link" data-m="up" style="--dl:.46s;display:block;margin-top:8px" href="{href}">{rot}</a>')
    corpo = '\n'.join(corpo)
    if s.get('img'):
        src, alt = s['img']
        return f'''<section class="sec sec--{cor}" id="{s['id']}">
  <div class="wrap"><h2 data-m="up" class="sec-h">{s['h2']}</h2><div class="split split--below{' split--rev' if s.get('rev') else ''}"><div class="stack">
{corpo}
      </div>
      <div class="media" data-m="left"{' style="max-width:340px;margin-inline:auto"' if s.get('retrato') else ''}>{img(src, alt)}</div>
    </div>{s.get('depois', '')}
  </div>
</section>'''
    return f'''<section class="sec sec--{cor}" id="{s['id']}">
  <div class="wrap"><h2 data-m="up" class="sec-h">{s['h2']}</h2><div class="stack" style="max-width:46rem">
{corpo}
    </div>{s.get('depois', '')}
  </div>
</section>'''


def tabela(t):
    a, b = t['colunas']
    linhas = '\n'.join(f'          <tr><td>{x}</td><td data-label="{a}">{y}</td><td data-label="{b}">{z}</td></tr>' for x, y, z in t['linhas'])
    return f'''<section class="sec sec--dark" id="{t['id']}">
  <div class="wrap">
    <h2 data-m="up" style="max-width:40rem">{t['h2']}</h2>
    <p class="lead" data-m="up" style="--dl:.06s;margin-top:16px">{t['lead']}</p>
    <div class="cmp-wrap" tabindex="0" role="region" aria-label="Tabela comparativa, role para o lado para ver todas as colunas" data-m="up" style="--dl:.1s">
      <table class="cmp">
        <thead><tr><th scope="col">{t['canto']}</th><th scope="col">{a}</th><th scope="col">{b}</th></tr></thead>
        <tbody>
{linhas}
        </tbody>
      </table>
    </div>
  </div>
</section>'''


def trio(p):
    cards = '\n'.join(
        f'      <article data-m="up" style="--dl:0.{8 + i * 6:02d}s"><h3>{h}</h3><p>{t}</p><a class="link" href="{href}">{rot}</a></article>'
        for i, (h, t, href, rot) in enumerate(p['trio']['cards']))
    return f'''<section class="sec sec--light" id="{p['trio']['id']}">
  <div class="wrap">
    <h2 data-m="up" class="sec-h">{p['trio']['h2']}</h2>
    <p class="lead" data-m="up" style="--dl:.06s;max-width:46rem">{p['trio']['lead']}</p>
    <div class="bento" data-m="up" style="--dl:.1s;margin-top:32px">
{cards}
    </div>
  </div>
</section>'''


def faq_html(p):
    itens = []
    for i, (q, a) in enumerate(p['faq']):
        itens.append(f'      <details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>')
    return f'''<section class="sec sec--lilac" id="faq">
  <div class="wrap">
    <h2 data-m="up">{p['faq_h2']}</h2>
    <div class="faq" data-m="up" style="--dl:.1s">
{chr(10).join(itens)}
    </div>
  </div>
</section>'''


def body(p):
    h = p['hero']
    extra_hero = ''
    if p.get('play_no_hero'):
        extra_hero = '\n        ' + selo_play(p['slug'], 'pagina-topo')
    partes = [f'''<script>document.documentElement.classList.add('js')</script>


<main>
<section class="sec sec--dark-glow hero" id="inicio">
  <div class="wrap split">
    <div class="stack">
      <nav class="crumb" aria-label="Trilha" data-m="up"><a href="{SITE}/">Início</a> › <a href="/{p['mae'][0]}/">{p['mae'][1]}</a> › {p['crumb']}</nav>
      <h1 data-m="up" style="--dl:.08s">{h['h1']}</h1>
      <p class="lead" data-m="up" style="--dl:.18s">{h['lead']}</p>
      <p class="sub" data-m="up" style="--dl:.26s">{h['sub']}</p>
{cta(p, extra=extra_hero)}
      <p class="crumb" data-m="up" style="--dl:.42s">{h['rodape']}</p>
    </div>
    <div class="hero-art"{' style="max-width:340px;margin-inline:auto"' if h.get('retrato') else ''}>
      <div class="halo" aria-hidden="true"></div>
      {img(h['img'][0], h['img'][1], primeira=True)}
    </div>
  </div>
</section>''']
    cores = ['light', 'dark', 'lilac', 'dark', 'light', 'lilac', 'dark', 'light']
    for i, s in enumerate(p['secoes']):
        partes.append(secao(s, s.get('cor', cores[i % len(cores)])))
    if p.get('tabela'):
        partes.append(tabela(p['tabela']))
    partes.append(trio(p))
    partes.append(faq_html(p))
    f = p['final']
    extra_final = ('\n      ' + selo_play(p['slug'], 'pagina-fim')) if p.get('play_no_fim') else ''
    partes.append(f'''<section class="sec sec--brand final">
  <div class="wrap">
    <h2 data-m="up">{f['h2']}</h2>
    <p class="lead" data-m="up" style="--dl:.08s;margin-inline:auto">{f['lead']}</p>
{cta(p, branco=True, extra=extra_final)}
  </div>
</section>
</main>
''')
    return '\n\n'.join(partes)


def head(p):
    url = f'{SITE}/{p["slug"]}/'
    t, d = esc(p['title']), esc(p['desc'])
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0A0A0F">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{SITE}/og-{p['slug']}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(OG_ALTS['og-' + p['slug'] + '.jpg'])}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Aurora Premium">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Figtree:wght@400;500;600;700&display=swap">
'''


def ld(p, data):
    url = f'{SITE}/{p["slug"]}/'
    mae = json.load(open(os.path.join(PAGES, p['mae'][0], 'ld.json')))
    org = next(n for n in mae['@graph'] if n.get('@type') == 'Organization')
    app = {
        '@type': p.get('ld_tipo', 'SoftwareApplication'),
        'name': p['ld_nome'],
        'applicationCategory': 'BusinessApplication',
        'applicationSubCategory': p['ld_sub'],
        'description': p['ld_desc'],
        'operatingSystem': p['ld_os'],
        'inLanguage': 'pt-BR',
        'url': url,
        'dateModified': data,
        'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'BRL', 'lowPrice': '39.90', 'url': f'{SITE}/planos/'},
        'featureList': p['ld_features'],
        **(({'downloadUrl': [PLAY, AS_URL], 'installUrl': [PLAY, AS_URL]} if (AS_LIVE and 'Web' not in p['ld_os']) else {'downloadUrl': PLAY, 'installUrl': PLAY}) if PLAY_LIVE else {}),
        'publisher': {'@id': f'{SITE}/#org'},
    }
    crumbs = [('Início', f'{SITE}/'), (p['mae'][1], f'{SITE}/{p["mae"][0]}/'), (p['crumb'], url)]
    faq = [{'@type': 'Question', 'name': texto_puro(q), 'acceptedAnswer': {'@type': 'Answer', 'text': texto_puro(a)}} for q, a in p['faq']]
    return {'@context': 'https://schema.org', '@graph': [
        org, app,
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs)]},
        {'@type': 'FAQPage', 'mainEntity': faq},
    ]}


def gerar_og(p):
    """Imagem de compartilhamento própria (1200×630) e o ALT dela em scripts/og-alts.json."""
    import subprocess, tempfile
    from PIL import Image
    titulo, sub, arte, modo, alt = p['og']
    src = os.path.join(RAIZ, 'public', 'img', arte)
    if modo == 'celular':  # recorta só a tela do celular da moldura
        im = Image.open(src); w, h = im.size
        tmp = os.path.join(tempfile.gettempdir(), 'og-' + p['slug'] + '.png')
        im.crop((int(w * .09), int(h * .05), int(w * .91), int(min(h * .95, w * 1.7)))).save(tmp); src = tmp
    subprocess.run(['node', os.path.join(RAIZ, 'scripts', 'paginas-trio', 'og.cjs'), p['slug'], titulo, sub, src] + (['celular'] if modo else []), check=True, cwd=RAIZ)
    f = os.path.join(RAIZ, 'scripts', 'og-alts.json'); s = open(f).read().rstrip(); j = json.loads(s)
    chave = 'og-' + p['slug'] + '.jpg'
    if chave not in j:
        s = s[:-1].rstrip() + ',\n%s: %s\n}\n' % (json.dumps(chave, ensure_ascii=False), json.dumps(alt, ensure_ascii=False))
        json.loads(s); open(f, 'w').write(s); OG_ALTS[chave] = alt


def escrever(p, data):
    d = os.path.join(PAGES, p['slug'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'head.html'), 'w').write(head(p))
    open(os.path.join(d, 'body.html'), 'w').write(body(p))
    open(os.path.join(d, 'ld.json'), 'w').write(json.dumps(ld(p, data), ensure_ascii=False, indent=2) + '\n')
    sub = [{'href': '#' + s['id'], 'label': s['menu']} for s in p['secoes'] if s.get('menu')] + [{'href': '#faq', 'label': 'Dúvidas'}]
    open(os.path.join(d, 'subnav.json'), 'w').write(json.dumps(sub, ensure_ascii=False, indent=1))
    for f in ('style.css', 'script.js'):
        shutil.copy(os.path.join(PAGES, p['mae'][0], f), os.path.join(d, f))
    print('ok', p['slug'], '| title', len(p['title']), '| desc', len(p['desc']))


if __name__ == '__main__':
    from datetime import date
    hoje = date.today().isoformat()
    for chave in (sys.argv[1:] or SEGMENTOS):
        m = importlib.import_module('seg_' + chave)
        for p in (m.AGENDA, m.APP):
            if p:
                if p.get('og'):
                    gerar_og(p)
                escrever(p, hoje)
