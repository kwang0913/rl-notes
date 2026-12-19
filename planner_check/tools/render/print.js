const puppeteer = require('puppeteer-core');
const path = require('path');
(async () => {
  const html = path.resolve(process.argv[2]); const out = process.argv[3];
  const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true });
  const p = await b.newPage();
  await p.goto('file://' + html, { waitUntil: 'networkidle0', timeout: 120000 });
  try { await p.waitForFunction(() => { const s = window.__crossnoteMermaidExport; return !document.querySelector('div.mermaid') || (s && (s.status === 'complete' || s.status === 'error')); }, { timeout: 60000 }); } catch (e) { console.error('mermaid wait', e.message); }
  await new Promise(r => setTimeout(r, 3000));
  await p.pdf({ path: out, margin: { top: '1cm', bottom: '1cm', left: '1cm', right: '1cm' }, printBackground: true, format: 'Letter' });
  await b.close(); console.log('PDF', out);
})().catch(e => { console.error(e); process.exit(1); });
