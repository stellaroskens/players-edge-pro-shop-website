// render .dc.html boards with /_blob/ urls mapped to local files; usage: node render_local.js outdir map.json files...
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [outdir, mapf, ...files] = process.argv.slice(2); const map = JSON.parse(fs.readFileSync(mapf, 'utf8'));
  const b = await chromium.launch();
  for (const f of files) {
    let html = fs.readFileSync(f, 'utf8').replace('<script src="./support.js"></script>', '').replace(/\{\{accent\}\}/g, '#C6F432');
    for (const [k, v] of Object.entries(map)) html = html.split('/_blob/' + k).join('file://' + v);
    const m = html.match(/width:\s*(\d+)px;\s*height:\s*(\d+)px/); const w = +m[1], h = +m[2];
    const tmp = path.join(outdir, path.basename(f) + '.tmp.html'); fs.writeFileSync(tmp, html);
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await p.goto('file://' + tmp, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    const out = path.join(outdir, path.basename(f).replace('.dc.html', '.png'));
    await p.screenshot({ path: out, clip: { x: 0, y: 0, width: w, height: h } }); console.log(out);
    const over = await p.evaluate(() => { const r = document.body.scrollHeight; return r; }); console.log('scrollHeight', over);
    await p.close();
  }
  await b.close();
})();
