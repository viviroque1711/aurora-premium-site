// @ts-check
import { defineConfig } from 'astro/config';
import { redirectPages } from './scripts/redirects-build.mjs';

// Teste no GitHub Pages fica em /aurora-premium-site/; na produção o site está na raiz do domínio.
const staging = process.env.SITE_ENV === 'staging';
const B = staging ? '/aurora-premium-site' : '';

export default defineConfig({
  site: 'https://aurorapremium.com',
  base: staging ? '/aurora-premium-site' : '/',
  trailingSlash: 'always',
  build: { format: 'directory' },
  devToolbar: { enabled: false },
  integrations: [redirectPages({ base: B, site: 'https://aurorapremium.com' })],
});
