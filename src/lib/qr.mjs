// QR Code do aplicativo (06/12/2026). Um código só, gerado no build (sem serviço externo, não expira), que leva a /app/:
// lá o iPhone vai para a App Store e o Android para o Google Play. Preto sobre branco para ler em qualquer câmera.
import QRCode from 'qrcode';

export const QR_ALVO = '/app/';
export const QR_URL = 'https://aurorapremium.com/app/';
export const QR_TITULO = 'Aponte a câmera do celular para baixar o Aurora Premium';
export const QR_ENDERECO = 'aurorapremium.com/app';

const svg = await QRCode.toString(QR_URL, { type: 'svg', margin: 0, errorCorrectionLevel: 'M', color: { dark: '#000000', light: '#ffffff' } });
export const QR_SVG = svg.replace('<svg ', `<svg role="img" aria-label="QR Code para baixar o Aurora Premium (${QR_ENDERECO})" `);

/** Bloco do QR para o computador (no celular fica escondido pelo CSS: lá o visitante toca direto no selo). */
export function blocoQr(extraClasse = '') {
  return `<div class="app-qr ${extraClasse}" data-qr-app="${QR_ALVO}"><span class="app-qr-code">${QR_SVG}</span><span class="app-qr-txt"><b>${QR_TITULO}</b><small>${QR_ENDERECO}</small></span></div>`;
}
