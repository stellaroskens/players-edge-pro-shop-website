// Screenshots each homepage's opening screen (early concepts A-D and the full sites) (after its intro animation) for the hub cards.
// usage (from the repo root): node source/site_thumbs.js [name ...]   e.g. site-classic; no names = all of them
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const root = path.resolve(__dirname, '..'); const out = path.join(root, 'concepts', 'thumbs');
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const pages = { 'home-a': 'concepts/home-a.html', 'home-b': 'concepts/home-b.html', 'home-c': 'concepts/home-c.html',
                  'home-d': 'concepts/home-d.html', 'site-precision': 'precision/index.html', 'site-coach': 'coach/index.html',
                  'site-classic': 'classic/index.html', 'site-badge': 'badge/index.html' };
  const only = process.argv.slice(2);
  for (const [s, file] of Object.entries(pages)) {
    if (only.length && !only.includes(s)) continue;
    if (!fs.existsSync(path.join(root, file))) continue;   // pages that are not built right now (e.g. the unpublished directions)
    const p = await b.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: s.startsWith('site-') ? 2 : 1 });   // the site card is shown full width on the hub
    await p.goto('file://' + path.join(root, file), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(4000);
    await p.evaluate(() => { const n = document.querySelector('nav[aria-label="Concept navigation"]'); if (n) n.style.display = 'none'; const c = document.querySelector('.concept-bar'); if (c) c.style.display = 'none'; });
    await p.screenshot({ path: path.join(out, s + '.jpg'), type: 'jpeg', quality: 78 }); console.log(s); await p.close();
  }
  await b.close();
})();
