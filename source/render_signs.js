// Renders the Classic signs written by source/signs_classic.py: a PNG preview at 2x and a vector PDF at true print size for each,
// plus the door lettering as a transparent PNG (what source/composite.py places on the door photo).
// usage (from the repo root): node source/render_signs.js [out-dir]     (default: signage/)
// Each sign's print size comes from its data-print attribute, e.g. data-print="20x42" (inches).
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const root = path.resolve(__dirname, '..');
const src = path.join(__dirname, 'signs-classic');
const out = path.resolve(process.argv[2] || path.join(root, 'signage'));
fs.mkdirSync(out, { recursive: true });

(async () => {
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  for (const name of ['Sign-Window', 'Sign-Door', 'Sign-Services', 'Sign-Hours']) {
    const file = 'file://' + path.join(src, name + '.html');
    const probe = await browser.newPage();
    await probe.goto(file, { waitUntil: 'networkidle' });
    const { w, h, print } = await probe.evaluate(() => { const s = document.querySelector('.sheet'); return { w: s.offsetWidth, h: s.offsetHeight, print: s.dataset.print }; });
    await probe.close();

    // preview PNG at 2x, and a check that nothing spills out of the sheet
    const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    await page.goto(file, { waitUntil: 'networkidle' });
    await page.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); });
    const spill = await page.evaluate(() => {
      const s = document.querySelector('.sheet').getBoundingClientRect();
      return [...document.querySelectorAll('.sheet *')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.bottom > s.bottom + 1 || r.right > s.right + 1) && !e.closest('.ball') && !e.closest('.swoosh'); })
        .map(e => e.className.baseVal ?? e.className).slice(0, 5);
    });
    if (spill.length) console.warn(name, 'content runs past the sheet:', spill);
    await page.screenshot({ path: path.join(out, name + '@2x.png'), clip: { x: 0, y: 0, width: w, height: h } });

    // true-size vector PDF: zoom the page so its width is the print width at 96 CSS px per inch
    const [wi, hi] = print.split('x').map(Number);
    await page.addStyleTag({ content: `@page{size:${wi}in ${hi}in;margin:0}html{zoom:${(wi * 96) / w}}` });
    await page.pdf({ path: path.join(out, name + '.pdf'), width: wi + 'in', height: hi + 'in', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 }, pageRanges: '1' });
    await page.close();
    console.log('wrote', name + '@2x.png', name + '.pdf', `(${wi} x ${hi} in)`);
  }
  const page = await browser.newPage({ viewport: { width: 1000, height: 300 }, deviceScaleFactor: 2 });
  await page.goto('file://' + path.join(src, 'door-vinyl.html'), { waitUntil: 'networkidle' });
  await page.locator('#v').screenshot({ path: path.join(out, 'door-vinyl-lettering@2x.png'), omitBackground: true });
  await page.close();
  console.log('wrote door-vinyl-lettering@2x.png');
  await browser.close();
})();
