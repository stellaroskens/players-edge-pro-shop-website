// render .dc.html boards with /_blob/ urls mapped to local files; usage: node render_local.js outdir map.json files...
// THEME=classic (default) recolors the canvas boards to the Classic look: red accent, Barlow, warm black.
// THEME=precision keeps the original volt-green (#C6F432) Space Grotesk look. SCALE=2 for a 2x render.
// map.json values may be a list of paths: the first one that exists is used.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [outdir, mapf, ...files] = process.argv.slice(2); const map = JSON.parse(fs.readFileSync(mapf, 'utf8'));
  const b = await chromium.launch();
  for (const f of files) {
    const classic = (process.env.THEME || 'classic') === 'classic';
    let html = fs.readFileSync(f, 'utf8').replace('<script src="./support.js"></script>', '').replace(/\{\{accent\}\}/g, classic ? '#FF6B73' : '#C6F432');
    if (classic) html = html
      .replace(/family=Space\+Grotesk[^"]*display=swap/, 'family=Barlow:ital,wght@0,400;0,500;0,600;0,700;0,800;1,800&amp;display=swap')
      .replace(/'Space Grotesk', sans-serif/g, "'Barlow', sans-serif").replace(/'JetBrains Mono', monospace/g, "'Barlow', sans-serif")
      .replace(/Inter, system-ui, sans-serif/g, "'Barlow', system-ui, sans-serif").replace(/"Inter, sans-serif"/g, '"Barlow, sans-serif"').replace(/"JetBrains Mono, monospace"/g, '"Barlow, sans-serif"')
      .replace(/#0C0D0F/g, '#121110').replace(/#C6F432/g, '#FF6B73');
    for (const [k, v] of Object.entries(map)) { const p = [].concat(v).find(x => fs.existsSync(x)); if (p) html = html.split('/_blob/' + k).join('file://' + p); else console.warn('missing', k); }
    const m = html.match(/width:\s*(\d+)px;\s*height:\s*(\d+)px/); const w = +m[1], h = +m[2];
    const tmp = path.join(outdir, path.basename(f) + '.tmp.html'); fs.writeFileSync(tmp, html);
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: +(process.env.SCALE || 1) });
    await p.goto('file://' + tmp, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    const out = path.join(outdir, path.basename(f).replace('.dc.html', '.png'));
    await p.screenshot({ path: out, clip: { x: 0, y: 0, width: w, height: h } }); console.log(out);
    const over = await p.evaluate(() => { const r = document.body.scrollHeight; return r; }); console.log('scrollHeight', over);
    await p.close();
  }
  await b.close();
})();
