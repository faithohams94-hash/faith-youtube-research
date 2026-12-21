// Render a screenplay HTML page to PDF using the page size and margins from its CSS.
// Usage: NODE_PATH=$(npm root -g) node tools/render_screenplay.js IN.html OUT.pdf
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [inHtml, outPdf] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(inHtml), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const ok = await p.evaluate(() => document.fonts.check('12pt "Courier Prime"'));
  if (!ok) console.log('warning: Courier Prime not loaded');
  await p.pdf({ path: outPdf, preferCSSPageSize: true, printBackground: true, tagged: true, outline: true });
  await b.close();
})();
