const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname;
  const out = process.argv[2] || path.join(dir, 'Short-Form-Clip-Plans.pdf');
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(dir, 'index.html'));
  await p.pdf({ path: out, format: 'A4', printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;font-family:sans-serif;font-size:7.5px;color:#666;padding:0 18mm;display:flex;justify-content:space-between;"><span>Short-Form Clip Plans: TikTok and Facebook to YouTube</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',
    margin: { top: '20mm', bottom: '20mm', left: '18mm', right: '18mm' } });
  await b.close(); console.log('wrote', out);
})();
