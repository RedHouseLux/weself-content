// Render the WeSelf pitch HTML files to PDF (1920x1080 pages) and PNG previews.
// Usage: node pitch/render.cjs
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  for (const lang of ['en', 'it']) {
    const file = path.join(__dirname, `weself-pitch-${lang}.html`);
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await p.goto('file://' + file);
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(__dirname, `weself-pitch-${lang}.pdf`), width: '1920px', height: '1080px', printBackground: true });
    const dir = path.join(__dirname, `png-${lang}`);
    fs.mkdirSync(dir, { recursive: true });
    const n = await p.evaluate(() => document.querySelectorAll('.s').length);
    for (let i = 0; i < n; i++) {
      const el = (await p.$$('.s'))[i];
      const over = await el.evaluate(s => [...s.querySelectorAll('*')].some(c => { const r = c.getBoundingClientRect(), R = s.getBoundingClientRect(); return r.width && (r.bottom > R.bottom - 100 && !c.closest('.foot') && c.tagName !== 'svg' && !c.closest('svg')); }));
      if (over) console.log(`${lang} slide ${i + 1}: content near/over the footer`);
      await el.screenshot({ path: path.join(dir, `slide-${i + 1}.png`) });
    }
    await p.close();
  }
  await b.close();
  console.log('ok');
})();
