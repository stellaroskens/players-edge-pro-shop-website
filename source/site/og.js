// Renders the social-share images (1200x630) and the 180px home-screen icons from og.html.
// usage (from the repo root): node source/site/og.js            (DIRS=classic,badge,precision,coach for more than the published two)
const { chromium } = require('playwright');
const path = require('path');
const root = path.resolve(__dirname, '..', '..');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  await page.goto('file://' + path.join(__dirname, 'og.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  for (const d of (process.env.DIRS || 'classic,badge').split(',')) {
    await page.locator('#og-' + d).screenshot({ path: path.join(root, 'assets', 'og', d + '.jpg'), type: 'jpeg', quality: 86 });
    await page.locator('#icon-' + d).screenshot({ path: path.join(root, 'assets', 'icons', d + '-180.png') });
  }
  await browser.close();
  console.log('og images and icons written');
})();
