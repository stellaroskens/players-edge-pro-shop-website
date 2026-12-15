// Vector PDFs at true print size: node print_pdf.js outdir "file:wIn:hIn" ...
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [outdir, ...specs] = process.argv.slice(2); const b = await chromium.launch();
  for (const spec of specs) {
    const [f, wi, hi] = spec.split(':');
    let html = fs.readFileSync(f, 'utf8').replace('<script src="./support.js"></script>', '').replace(/\{\{accent\}\}/g, '#C6F432');
    const m = html.match(/width:\s*(\d+)px;\s*height:\s*(\d+)px/); const w = +m[1];
    const zoom = (parseFloat(wi) * 96) / w;
    html = html.replace('body{margin:0;', `@page{size:${wi}in ${hi}in;margin:0}html{zoom:${zoom}}body{margin:0;`);
    const p = await b.newPage(); await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const out = path.join(outdir, path.basename(f).replace('.dc.html', '.pdf'));
    await p.pdf({ path: out, width: wi + 'in', height: hi + 'in', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 }, pageRanges: '1' });
    console.log(out); await p.close();
  }
  await b.close();
})();
