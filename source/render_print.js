const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [outdir, ...files] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const f of files) {
    let html = fs.readFileSync(f, 'utf8').replace('<script src="./support.js"></script>', '').replace(/\{\{accent\}\}/g, '#C6F432');
    const m = html.match(/width:\s*(\d+)px;\s*height:\s*(\d+)px/); const w = +m[1], h = +m[2];
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const out = path.join(outdir, path.basename(f).replace('.dc.html', '@2x.png'));
    await p.screenshot({ path: out, clip: { x: 0, y: 0, width: w, height: h } }); console.log(out); await p.close();
  }
  const p = await b.newPage({ viewport: { width: 900, height: 200 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(__dirname, 'door-vinyl.html'), { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await (await p.$('#v')).screenshot({ path: path.join(outdir, 'door-vinyl@2x.png'), omitBackground: true });
  await b.close();
})();
