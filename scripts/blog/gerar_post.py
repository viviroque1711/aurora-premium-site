#!/usr/bin/env python3
"""Gera um post do blog no mesmo molde dos posts atuais (head.html, body.html, ld.json, subnav.json, style.css, script.js).

Uso:  python3 scripts/blog/gerar_post.py <arquivo_do_post.py>
O arquivo do post define POST (dicionário). Depois rode optimize-images, aplicar-xmp, ld-imagens, build e as auditorias.
O card do post entra no topo de /blog/ e no Blog do ld.json de /blog/ (uma vez só).
"""
import html, importlib.util, json, os, re, shutil, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PAGES = os.path.join(RAIZ, 'src', 'content-pages')
SITE = 'https://aurorapremium.com'
MODELO = os.path.join(PAGES, 'blog__agenda-compartilhada-multiplos-profissionais')
MESES = ['jan.', 'fev.', 'mar.', 'abr.', 'maio', 'jun.', 'jul.', 'ago.', 'set.', 'out.', 'nov.', 'dez.']
sys.path.insert(0, os.path.join(RAIZ, 'scripts', 'paginas-trio'))


def esc(s):
    return html.escape(s, quote=True)


def puro(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()


def data_br(d):
    a, m, dia = d.split('-')
    return f'{int(dia)} de {MESES[int(m) - 1]} de {a}'


def autor():
    return {'@type': 'Person', 'name': 'Viviane Roque', 'jobTitle': 'Fundadora do Aurora Premium', 'worksFor': {'@id': f'{SITE}/#org'}}


def gerar(p):
    slug = p['slug']                      # ex.: como-administrar-salao-de-beleza
    url = f'{SITE}/blog/{slug}/'
    pasta = os.path.join(PAGES, 'blog__' + slug)
    os.makedirs(pasta, exist_ok=True)
    og = f'og-blog-{slug}.jpg'
    if not p.get('img_alt'):
        p['img_alt'] = json.load(open(os.path.join(RAIZ, 'scripts', 'alts.json')))[os.path.basename(p['img'])]
    corpo_txt = puro(p['resumo'] + ' ' + ' '.join(h + ' ' + c for _, h, c in p['secoes']) + ' ' + p['pratica'])
    palavras = len(corpo_txt.split()) + sum(len(puro(q + ' ' + a).split()) for q, a in p['faq'])
    minutos = max(3, round(palavras / 200))

    head = f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0A0A0F">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="article">
<meta property="article:published_time" content="{p['data']}">
<meta property="article:modified_time" content="{p['data']}">
<meta name="author" content="Viviane Roque">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(p['title'])}">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:image" content="{SITE}/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(p['og'][4])}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Aurora Premium">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Figtree:wght@400;500;600;700&display=swap">
''' + open(os.path.join(os.path.dirname(__file__), 'head-style.html')).read()

    toc = ''.join(f'<li><a href="#{i}">{puro(h)}</a></li>' for i, h, _ in p['secoes'])
    toc += '<li><a href="#na-pratica">Como fazer no Aurora Premium</a></li><li><a href="#perguntas">Perguntas frequentes</a></li>'
    secoes = '\n\n'.join(f'<h2 id="{i}">{h}</h2>\n{c}' for i, h, c in p['secoes'])
    links = ''.join(f'<a class="link" href="{h}">{r} →</a>' for h, r in p['pratica_links'])
    faq = ''.join(f'<details{" open" if n == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for n, (q, a) in enumerate(p['faq']))
    rel = ''.join(f'<a href="{SITE}/blog/{s}/"><b>{t}</b><span>{c} · {m} min de leitura</span></a>' for s, t, c, m in p['leia'])
    wa = 'https://wa.me/5511973967161?text=Ol%C3%A1!%20Li%20o%20blog%20do%20Aurora%20Premium%20e%20quero%20conhecer%20o%20sistema.'
    body = f'''<script>document.documentElement.classList.add('js')</script>
<main>
<section class="sec sec--light" id="inicio" style="padding-top:110px"><div class="wrap"><article class="post">
<nav class="crumb" aria-label="Trilha"><a href="{SITE}/">Início</a> › <a href="{SITE}/blog/">Blog</a> › {p['categoria']}</nav>
<h1>{p['h1']}</h1>
<p class="meta"><span>Por <b>Viviane Roque</b>, fundadora do Aurora Premium</span><span>Publicado em <time datetime="{p['data']}">{data_br(p['data'])}</time></span><span>{minutos} min de leitura</span></p>
<figure><img src="{p['img']}" fetchpriority="high" decoding="async" alt="{esc(p['img_alt'])}"></figure>
<p class="resumo">{p['resumo']}</p>
<nav class="toc" aria-label="Neste artigo"><b>Neste artigo</b><ol>{toc}</ol></nav>
<div class="body">
{secoes}

<div class="pratica" id="na-pratica"><h2>Como fazer isso no Aurora Premium</h2><p>{p['pratica']}</p><div class="links">{links}</div></div>
<h2 id="perguntas">Perguntas frequentes</h2><div class="faq">{faq}</div>
</div>
<div class="autor"><i aria-hidden="true">V</i><div><b>Viviane Roque</b>Fundadora do Aurora Premium e da Roque Business Evolution. Escreve sobre gestão de negócios de serviço: agenda, equipe, financeiro e relacionamento com o cliente.</div></div>
<h2 style="font-size:24px;margin-top:44px;color:var(--sec-title)">Leia também</h2>
<div class="rel">{rel}</div>
</article></div></section>
<section class="sec sec--brand final"><div class="wrap"><h2 data-m="up">Teste o Aurora Premium no seu negócio</h2><p class="lead" data-m="up" style="--dl:.06s;margin-inline:auto">Agenda, lembrete, comissão, caixa e clientes em um só lugar. 14 dias grátis, sem cartão de crédito.</p><div class="cta" data-m="up" style="--dl:0.12s"><div class="cta-main" style="align-items:center"><a class="btn btn--white" href="https://app.aurorapremium.com/auth?mode=signup">Teste o Aurora Premium</a><small>14 dias grátis, sem cartão de crédito</small></div><a class="btn btn--line" style="color:#fff;border-color:rgba(255,255,255,.5)" href="{wa}">Implantar hoje com especialista</a></div></div></section>
</main>
'''
    modelo_ld = json.load(open(os.path.join(MODELO, 'ld.json')))
    org = next(n for n in modelo_ld['@graph'] if n['@type'] == 'Organization')
    ld = {'@context': 'https://schema.org', '@graph': [
        org,
        {'@type': 'BlogPosting', '@id': url + '#post', 'headline': puro(p['h1']), 'description': p['desc'], 'image': f'{SITE}/{og}',
         'datePublished': p['data'], 'dateModified': p['data'], 'inLanguage': 'pt-BR', 'author': autor(),
         'publisher': {'@id': f'{SITE}/#org'}, 'mainEntityOfPage': url, 'articleSection': p['categoria'], 'wordCount': palavras},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': f'{SITE}/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Blog', 'item': f'{SITE}/blog/'},
            {'@type': 'ListItem', 'position': 3, 'name': puro(p['h1']), 'item': url}]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': puro(q), 'acceptedAnswer': {'@type': 'Answer', 'text': puro(a)}} for q, a in p['faq']]},
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': p['title'], 'inLanguage': 'pt-BR',
         'isPartOf': {'@id': f'{SITE}/#website'}, 'publisher': {'@id': f'{SITE}/#org'}},
    ]}
    open(os.path.join(pasta, 'head.html'), 'w').write(head)
    open(os.path.join(pasta, 'body.html'), 'w').write(body)
    open(os.path.join(pasta, 'ld.json'), 'w').write(json.dumps(ld, ensure_ascii=False, indent=2) + '\n')
    open(os.path.join(pasta, 'subnav.json'), 'w').write('[]')
    for f in ('style.css', 'script.js'):
        shutil.copy(os.path.join(MODELO, f), os.path.join(pasta, f))

    # card no topo de /blog/ e BlogPosting no ld.json de /blog/
    bf = os.path.join(PAGES, 'blog', 'body.html'); b = open(bf).read()
    if url not in b:
        card = f'<a href="{url}"><small>{p["categoria"]}</small><b>{puro(p["h1"])}</b><span>{p["card"]}</span><em>{data_br(p["data"])} · {minutos} min de leitura</em></a>'
        b = b.replace('<div class="cards">', '<div class="cards">' + card, 1); open(bf, 'w').write(b)
    lf = os.path.join(PAGES, 'blog', 'ld.json'); l = json.load(open(lf))
    blog = next(n for n in l['@graph'] if n['@type'] == 'Blog')
    if not any(x.get('url') == url for x in blog['blogPost']):
        blog['blogPost'].insert(0, {'@type': 'BlogPosting', 'headline': puro(p['h1']), 'url': url, 'datePublished': p['data'], 'dateModified': p['data'], 'author': autor()})
        open(lf, 'w').write(json.dumps(l, ensure_ascii=False, indent=2) + '\n')

    # arte de compartilhamento (mesmo gerador das páginas do trio)
    import gerar as trio
    trio.gerar_og({'slug': 'blog-' + slug, 'og': p['og']})
    print('ok', slug, '| title', len(p['title']), '| desc', len(p['desc']), '| palavras', palavras, '|', minutos, 'min')


if __name__ == '__main__':
    spec = importlib.util.spec_from_file_location('post', sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    gerar(m.POST)
