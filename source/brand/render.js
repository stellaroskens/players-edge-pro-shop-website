// Renders the Coach's Corner brand mockups (sign, cap, laptop) and the 3-up board.
// usage (from the repo root): THREE_DIR=<path to an installed three@0.170.0 package> node source/brand/render.js <out-dir> [sign|cap|laptop|board ...]
// three.js is loaded from unpkg in the scene files; here those requests are served from THREE_DIR, so no network is needed for it.
// The laptop screen is a fresh screenshot of coach/index.html (concept bar removed), so it always matches the current site.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const root = path.resolve(__dirname, '..', '..');
const out = path.resolve(process.argv[2] || path.join(root, 'mockups'));
const only = process.argv.slice(3);
const want = k => !only.length || only.includes(k);
const threeDir = process.env.THREE_DIR || path.dirname(require.resolve('three/package.json'));
fs.mkdirSync(out, { recursive: true });

async function serveThree(page) {
  await page.route('https://unpkg.com/three@0.170.0/**', route => {
    const rel = route.request().url().replace('https://unpkg.com/three@0.170.0/', '');
    route.fulfill({ path: path.join(threeDir, rel), contentType: 'text/javascript' });
  });
}

(async () => {
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const shot = async (file, size, name, before) => {
    const page = await browser.newPage({ viewport: size, deviceScaleFactor: 2 });
    const failed = new Promise((_, reject) => page.on('pageerror', e => reject(new Error(name + ': ' + e))));   // fail fast on a script error
    page.on('console', m => console.log(name, m.text()));
    await serveThree(page);
    if (before) await before(page);
    await page.goto('file://' + path.join(__dirname, file), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await Promise.race([failed, page.waitForFunction(() => window.__ready === true || !document.querySelector('script[type=module]'), null, { timeout: 120000 })]);
    await page.waitForTimeout(300);
    await page.locator('#scene').screenshot({ path: path.join(out, name), type: 'jpeg', quality: 90 });
    await page.close();
    console.log('wrote', name);
  };

  if (want('sign')) await shot('sign.html', { width: 1200, height: 500 }, 'coach-brand-sign.jpg');
  if (want('cap')) await shot('cap.html', { width: 595, height: 495 }, 'coach-brand-cap.jpg');
  if (want('laptop')) {
    const site = await browser.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });
    await site.goto('file://' + path.join(root, 'coach', 'index.html'), { waitUntil: 'networkidle' });
    await site.evaluate(() => { const c = document.querySelector('.concept-bar'); if (c) c.remove(); });
    await site.waitForTimeout(3800);
    const screen = await site.screenshot({ type: 'png' });
    await site.close();
    await shot('laptop.html', { width: 595, height: 495 }, 'coach-brand-laptop.jpg',
      page => page.route('**/screen-coach.png', r => r.fulfill({ body: screen, contentType: 'image/png' })));
  }
  if (want('board')) {
    const img = n => 'data:image/jpeg;base64,' + fs.readFileSync(path.join(out, n)).toString('base64');
    const page = await browser.newPage({ viewport: { width: 1200, height: 1001 }, deviceScaleFactor: 2 });
    await page.setContent(`<style>html,body{margin:0;background:#fff}#scene{display:grid;grid-template-columns:595px 595px;gap:8px 10px;width:1200px;background:#fff}
      #scene img{display:block;width:100%}#scene .wide{grid-column:1/-1;width:1200px}</style>
      <div id="scene"><img class="wide" src="${img('coach-brand-sign.jpg')}"><img src="${img('coach-brand-cap.jpg')}"><img src="${img('coach-brand-laptop.jpg')}"></div>`);
    await page.locator('#scene').screenshot({ path: path.join(out, 'coach-brand-board.jpg'), type: 'jpeg', quality: 88 });
    await page.close();
    console.log('wrote coach-brand-board.jpg');
  }
  await browser.close();
})();
