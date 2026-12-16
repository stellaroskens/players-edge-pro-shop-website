// Renders the brand mockups (sign, cap, laptop and the 3-up board) for Direction 3 (classic) and Direction 2 (coach),
// plus Direction 3's hero art and the Logo 6 board.
// usage (from the repo root): THREE_DIR=<path to an installed three@0.170.0 package> node source/brand/render.js <out-dir> [step ...]
// steps: hero | logo6 | logo7 | classic | coach | <brand>-sign | <brand>-cap | <brand>-laptop | <brand>-board   (none = all of them)
//   classic / coach: that brand's four files, <out-dir>/<brand>-brand-{sign,cap,laptop,board}.jpg (the board is made from the other three).
//   logo6: the Logo 6 board, written to logos/logo-6-board@2x.png (run source/brand/script_logo.py first).
//   logo7: the Logo 7 (Frame Badge) board, written to logos/logo-7-board@2x.png (run source/brand/badge_logo.py first).
//   hero: Direction 3's ball and lane art, written straight to assets/img/ (classic-ball-1400/700.webp, classic-lane-2400/1200.webp).
// three.js is loaded from unpkg in the scene files; here those requests are served from THREE_DIR, so no network is needed for it.
// Each laptop screen is a fresh screenshot of <brand>/index.html (concept bar removed), so it always matches the current site.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const root = path.resolve(__dirname, '..', '..');
const out = path.resolve(process.argv[2] || path.join(root, 'mockups'));
const only = process.argv.slice(3);
const want = k => !only.length || only.includes(k) || only.includes(k.split('-')[0]);   // 'classic' selects every classic-* step
const threeDir = process.env.THREE_DIR || path.dirname(require.resolve('three/package.json'));
const LOGO6 = fs.readFileSync(path.join(root, 'source', 'site', 'script-logo.json'), 'utf8');   // the classic cap draws its embroidery from this
// per brand: the sign scene, the query that switches the shared cap and laptop scenes, and the site shown on the laptop
const BRANDS = {
  classic: { sign: 'classic-sign.html', cap: '?brand=classic', site: 'classic' },
  coach: { sign: 'sign.html', cap: '', site: 'coach' },
};
fs.mkdirSync(out, { recursive: true });

async function serveThree(page) {
  await page.route('https://unpkg.com/three@0.170.0/**', route => {
    const rel = route.request().url().replace('https://unpkg.com/three@0.170.0/', '');
    route.fulfill({ path: path.join(threeDir, rel), contentType: 'text/javascript' });
  });
}

(async () => {
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'] });
  const shot = async (file, size, name, before) => {
    const page = await browser.newPage({ viewport: size, deviceScaleFactor: 2 });
    const failed = new Promise((_, reject) => page.on('pageerror', e => reject(new Error(name + ': ' + e))));   // fail fast on a script error
    page.on('console', m => console.log(name, m.text()));
    await serveThree(page);
    await page.addInitScript(`window.__LOGO = ${LOGO6};`);
    if (before) await before(page);
    await page.goto('file://' + path.join(__dirname, file.split('?')[0]) + (file.includes('?') ? '?' + file.split('?')[1] : ''), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await Promise.race([failed, page.waitForFunction(() => window.__ready === true || !document.querySelector('script[type=module]'), null, { timeout: 120000 })]);
    await page.waitForTimeout(300);
    await page.locator('#scene').screenshot({ path: path.join(out, name), type: 'jpeg', quality: 90 });
    await page.close();
    console.log('wrote', name);
  };

  if (want('hero')) {
    for (const part of ['ball', 'lane']) {
      const page = await browser.newPage();
      const failed = new Promise((_, reject) => page.on('pageerror', e => reject(new Error('hero ' + part + ': ' + e))));
      await serveThree(page);
      await page.goto('file://' + path.join(__dirname, 'hero.html') + '?part=' + part);
      await Promise.race([failed, page.waitForFunction(() => window.__ready === true, null, { timeout: 240000 })]);
      const [big, small] = await page.evaluate(() => [window.__webp, window.__webpSmall]);
      const name = 'classic-' + part, dir = path.join(root, 'assets', 'img'), [w1, w2] = part === 'ball' ? [1400, 700] : [2400, 1200];   // file names carry the real widths
      fs.writeFileSync(path.join(dir, `${name}-${w1}.webp`), Buffer.from(big.split(',')[1], 'base64'));
      fs.writeFileSync(path.join(dir, `${name}-${w2}.webp`), Buffer.from(small.split(',')[1], 'base64'));
      await page.close();
      console.log(`wrote assets/img/${name}-{${w1},${w2}}.webp`);
    }
  }
  for (const n of ['6', '7']) {
    if (!want('logo' + n)) continue;
    const page = await browser.newPage({ viewport: { width: 1000, height: 700 }, deviceScaleFactor: 2 });
    await page.goto('file://' + path.join(__dirname, `logo${n}-board.html`), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(300);
    await page.locator('#scene').screenshot({ path: path.join(root, 'logos', `logo-${n}-board@2x.png`) });
    await page.close(); console.log(`wrote logos/logo-${n}-board@2x.png`);
  }
  for (const [b, cfg] of Object.entries(BRANDS)) {
    if (want(b + '-sign')) await shot(cfg.sign, { width: 1200, height: 500 }, `${b}-brand-sign.jpg`);
    if (want(b + '-cap')) await shot('cap.html' + cfg.cap, { width: 595, height: 495 }, `${b}-brand-cap.jpg`);
    if (want(b + '-laptop')) {
      const site = await browser.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });
      await site.goto('file://' + path.join(root, cfg.site, 'index.html'), { waitUntil: 'networkidle' });
      await site.evaluate(() => { const c = document.querySelector('.concept-bar'); if (c) c.remove(); });
      await site.waitForTimeout(3800);   // let the opening animation finish
      const screen = await site.screenshot({ type: 'png' });
      await site.close();
      await shot('laptop.html?site=' + cfg.site, { width: 595, height: 495 }, `${b}-brand-laptop.jpg`,
        page => page.route(`**/screen-${cfg.site}.png`, r => r.fulfill({ body: screen, contentType: 'image/png' })));
    }
    if (want(b + '-board')) {
      const img = n => 'data:image/jpeg;base64,' + fs.readFileSync(path.join(out, `${b}-brand-${n}.jpg`)).toString('base64');
      const page = await browser.newPage({ viewport: { width: 1200, height: 1001 }, deviceScaleFactor: 2 });
      await page.setContent(`<style>html,body{margin:0;background:#fff}#scene{display:grid;grid-template-columns:595px 595px;gap:8px 10px;width:1200px;background:#fff}
        #scene img{display:block;width:100%}#scene .wide{grid-column:1/-1;width:1200px}</style>
        <div id="scene"><img class="wide" src="${img('sign')}"><img src="${img('cap')}"><img src="${img('laptop')}"></div>`);
      await page.locator('#scene').screenshot({ path: path.join(out, `${b}-brand-board.jpg`), type: 'jpeg', quality: 88 });
      await page.close();
      console.log(`wrote ${b}-brand-board.jpg`);
    }
  }
  await browser.close();
})();
