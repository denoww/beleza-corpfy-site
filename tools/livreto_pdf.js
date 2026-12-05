// Gera o /livreto.pdf a partir da própria página /livreto/ (A4, fundo impresso, uma .pg por folha)
// e, com PRINTS=<pasta>, tira os prints de conferência em 390 e 1440 px.
//
// Uso (na raiz do repo, com o site servido localmente):
//   python3 -m http.server 18731 --bind 127.0.0.1 &
//   TMPDIR=/tmp/bz PW=<caminho do playwright-core> node tools/livreto_pdf.js http://127.0.0.1:18731
//
// ⚠️ TMPDIR longo mata o Chromium sem aviso (CLAUDE.md): use TMPDIR=/tmp/bz.
// tools/ não é publicado (_config.yml), então este script não vai para o ar.
const path = require('path');
const { chromium } = require(process.env.PW || 'playwright-core');

(async () => {
  const base = (process.argv[2] || 'http://127.0.0.1:18731').replace(/\/$/, '');
  const raiz = path.resolve(__dirname, '..');
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await ctx.newPage();
  await page.goto(base + '/livreto/', { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);

  if (process.env.PRINTS) {
    const dir = process.env.PRINTS;
    await page.screenshot({ path: path.join(dir, 'livreto-1440.jpg'), fullPage: true, quality: 72, type: 'jpeg' });
    const cel = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    const p2 = await cel.newPage();
    await p2.goto(base + '/livreto/', { waitUntil: 'networkidle' });
    await p2.evaluate(() => document.fonts.ready);
    const larg = await p2.evaluate(() => document.documentElement.scrollWidth);
    console.log('390px: scrollWidth =', larg, larg > 390 ? '⚠️ ROLAGEM HORIZONTAL' : 'ok');
    await p2.screenshot({ path: path.join(dir, 'livreto-390.jpg'), fullPage: true, quality: 72, type: 'jpeg' });
  }

  await page.emulateMedia({ media: 'print' });
  // Conferência: nenhuma folha pode transbordar (o conteúdo é cortado pelo overflow:hidden).
  const estouros = await page.evaluate(() => [...document.querySelectorAll('.pg')].map((pg, i) => {
    const r = pg.getBoundingClientRect();
    let fundo = 0;
    pg.querySelectorAll('.pg-in *').forEach(el => { fundo = Math.max(fundo, el.getBoundingClientRect().bottom); });
    return { folha: i + 1, sobra_px: Math.round(r.bottom - fundo - 0) };
  }));
  console.log('folgas no fim de cada folha (px, negativo = transbordou):', JSON.stringify(estouros));
  await page.pdf({ path: path.join(raiz, 'livreto.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true,
                   margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await browser.close();
  console.log('livreto.pdf gerado');
})().catch(e => { console.error(e); process.exit(1); });
