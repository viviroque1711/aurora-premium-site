## Development

When starting the dev server, use background mode:

```
astro dev --background
```

Manage the background server with `astro dev stop`, `astro dev status`, and `astro dev logs`.

## Documentation

Full documentation: https://docs.astro.build

Consult these guides before working on related tasks:

- [Adding pages, dynamic routes, or middleware](https://docs.astro.build/en/guides/routing/)
- [Working with Astro components](https://docs.astro.build/en/basics/astro-components/)
- [Using React, Vue, Svelte, or other framework components](https://docs.astro.build/en/guides/framework-components/)
- [Adding or managing content](https://docs.astro.build/en/guides/content-collections/)
- [Adding styles or using Tailwind](https://docs.astro.build/en/guides/styling/)
- [Supporting multiple languages](https://docs.astro.build/en/guides/internationalization/)

## Regras permanentes de SEO e mídia (valem para qualquer mudança no site)

**Portões obrigatórios antes de qualquer commit que toque páginas ou imagens:**
`npm run build` e `node scripts/auditar-imagens.mjs`, os dois APROVADOS.
O `node scripts/auditar-paginas.mjs` passa a ser portão quando entrar no `deploy.yml`. Até lá, nenhuma mudança pode aumentar o número de falhas dele.
Não publique e não faça merge sem aprovação expressa da Viviane.
Exceção aprovada pela Viviane em 27/12/2026: a rotina diária de melhoria das páginas publica sozinha mudanças de texto, title, meta, H1, perguntas frequentes, links internos e ALT em páginas que já existem, depois de todos os portões aprovados, seguindo `ROTINA.md` do repositório viviroque1711/painel-roque. Página nova, endereço, layout, animação, imagem nova, preço e fato não publicado continuam esperando o sim dela.

**Lojas, selos, QR Code e menu (auditoria de 06/12/2026)**
- `node scripts/auditar-lojas.mjs` (depois do build; também roda no `deploy.yml`) abre todas as páginas no computador e no celular e reprova: link de loja diferente de `stores.mjs`, selo que não é o oficial, selos fora de nível ou de tamanhos visíveis diferentes, selo saindo da tela, rolagem lateral, link interno quebrado, página fora do menu e do rodapé, página a mais de 2 cliques da inicial, QR Code que não leva a /app/ ou sem o texto, QR aparecendo no celular, `llms.txt` falando só de Android.
- Página nova de agenda ou de aplicativo: acrescentar `agenda`/`app` no segmento em `src/data/nav.mjs` (entra sozinha no menu Segmentos e no rodapé "Agenda e aplicativo").
- O PNG oficial do Google tem margem transparente (arte = 76,8% da altura): para a mesma altura visível, imagem do Google = altura da Apple ÷ 0,768 (ex.: 40 px Apple = 52 px Google).
- QR Code: um só, gerado no build (`src/lib/qr.mjs`), leva a `/app/` (`src/pages/app.astro`), que manda o iPhone para a App Store e o Android para o Google Play. Só aparece no computador. Não trocar o endereço /app/: ele pode estar impresso.
- No computador, a página da App Store não oferece download (só "Compartilhar"): é assim na Apple; o caminho do computador para o celular é o QR Code.

**Imagens**
- Abra e veja cada imagem antes de usar. Nada é dado como pronto sem o arquivo aberto.
- Nome: `busca-o-que-mostra-aurora-premium.webp`, em minúsculas, sem acento, com hífens. A marca só no fim.
- ALT de 90 a 150 caracteres, fiel ao que aparece. O segmento aparece uma vez. A marca no máximo uma vez e nunca no início. Arquivos diferentes nunca com o mesmo ALT.
- Pureza de segmento: nada de outro segmento. Nomes fictícios oficiais: Salão Lírio, Barbearia Ferro & Navalha, Estética Pele Viva, Esmalteria Mãos de Seda, Studio Arco Sobrancelhas, Spa Água Clara, Odonto Sorriso Leve, Consultório Bem-te-vi, Clínica Veterinária Bicho Bom e Pet Shop Rabo Abanando. Sem marcas reais, sem CNPJ, CRM, CRO ou CRMV.
- Fidelidade ao produto: o lembrete do WhatsApp só confirma presença (não existe reagendar nem remarcar) e sai 24 h e cerca de 3 h antes. Não existe app de iPhone enquanto `stores.mjs` mantiver a App Store desligada.
- Depois de `node scripts/optimize-images.mjs` (srcset, width e height), aplique o XMP com exiftool: Creator, Rights, Credit, Description = ALT e DigitalSourceType (screenCapture para telas reais, compositeWithTrainedAlgorithmicMedia para arte feita com IA).
- A primeira imagem da página leva `fetchpriority="high"` e não começa com opacidade 0. As outras levam `loading="lazy"` e `decoding="async"`.

**Páginas**
- Uma busca principal por página, presente no title, no H1, no 1º parágrafo e na meta description. Nenhuma outra página começa o title ou o H1 com ela.
- Title de até 70 caracteres terminando em ` | Aurora Premium`. Meta description de 110 a 160 caracteres.
- Canonical `https://aurorapremium.com/<endereço>/` (sem www, com barra no fim), igual ao og:url. `og:image` de 1200×630 com `og:image:alt`.
- Registre a página em `src/data/lastmod.json` e `src/data/llms.mjs`. O sitemap (páginas e imagens) é gerado sozinho: não edite à mão.
- JSON-LD: a mesma Organization pelo `@id`, BreadcrumbList, FAQPage com as perguntas visíveis no texto, e ImageObject gerado do body.html. Nunca use aggregateRating ou Review sem avaliação real exibida na página.
- Nunca copie texto de outra página trocando o segmento: o verificador reprova texto mais de 30% igual.
- Antes de mexer numa página que já tem resultado, registre a linha de base do Search Console, separando Web de Imagem.

**Como aplicar (scripts da frente de imagens, 29/11/2026)**
- ALTs: `scripts/alts.json` (um por arquivo) e `scripts/alts-gerais.json` (versão sem segmento para páginas gerais); aplicar com `python3 scripts/aplicar-alts.py`. ALT do compartilhamento em `scripts/og-alts.json`.
- Sequência depois de imagem nova: `node scripts/optimize-images.mjs` → `python3 scripts/aplicar-xmp.py <exiftool>` → `node scripts/ld-imagens.mjs` (ImageObject no ld.json) → `npm run build` → `node scripts/auditar-imagens.mjs`.
- Cópias com nomes antigos em `scripts/imagens-legadas.txt`: apagar em 01/03/2027. Retoques das artes em `scripts/artes/`.
