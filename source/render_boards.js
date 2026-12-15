// usage: node render_boards.js outdir scale file1 file2 ...
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [outdir, scale, ...files] = process.argv.slice(2);
  const browser = await chromium.launch();
  for (const f of files) {
    let html = fs.readFileSync(f, 'utf8').replace('<script src="./support.js"></script>', '');
    html = html.replace(/\{\{accent\}\}/g, '#C6F432');
    const w = +(html.match(/width:\s*(\d+)px;\s*height:\s*(\d+)px/)||[0,1000])[1];
    const h = +(html.match(/width:\s*(\d+)px;\s*height:\s*(\d+)px/)||[0,0,700])[2];
    const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: +scale });
    await page.setContent(html, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    const out = path.join(outdir, path.basename(f).replace('.dc.html', '.png'));
    await page.screenshot({ path: out, clip: { x: 0, y: 0, width: w, height: h } });
    console.log(out);
    await page.close();
  }
  await browser.close();
})();
