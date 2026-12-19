const cn = require('crossnote');
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');

// Usage: node exportpdf.js /path/to/notes.md   (writes notes.pdf next to the .md)
// Set CHROME_PATH to override the Chrome executable (default: /usr/bin/google-chrome).
//
// Bundled fonts: crossnote prints from a temporary HTML file, so relative url("fonts/...")
// references in the notes' <style> block would not resolve. This script therefore exports a
// temporary copy of the notes, written next to the original (so figure paths still resolve),
// in which those references are rewritten to absolute file:// URLs. The copy is removed and
// its PDF is renamed to <notes>.pdf.
(async () => {
  const file = path.resolve(process.argv[2]);
  const dir = path.dirname(file);
  const stem = path.basename(file, '.md');
  const src = fs.readFileSync(file, 'utf8');
  const fontsUrl = pathToFileURL(path.join(dir, 'fonts')).href;
  const patched = src.replace(/url\((["'])fonts\//g, (m, q) => `url(${q}${fontsUrl}/`);
  const tmp = path.join(dir, `.${stem}.export-tmp.md`);
  const tmpPdf = path.join(dir, `.${stem}.export-tmp.pdf`);
  const outPdf = path.join(dir, `${stem}.pdf`);
  fs.writeFileSync(tmp, patched);
  try {
    const base = cn.getDefaultNotebookConfig();
    let user = {};
    // user config is empty; skipped
    const config = Object.assign({}, base, user, { chromePath: process.env.CHROME_PATH || '/usr/bin/google-chrome', enableLinkify: false, mathRenderingOption: 'KaTeX',
          mathInlineDelimiters: [["$","$"],["\\(","\\)"]], mathBlockDelimiters: [["$$","$$"],["\\[","\\]"]],
          breakOnSingleNewLine: true, enableWikiLinkSyntax: true, printBackground: false, puppeteerWaitForTimeout: 0,
          codeBlockTheme: 'auto.css', previewTheme: 'github-light.css', mermaidTheme: 'default', enableTypographer: false });
    const notebook = await cn.Notebook.init({ notebookPath: dir, config });
    const engine = notebook.getNoteMarkdownEngine(tmp);
    await engine.chromeExport({ fileType: 'pdf', runAllCodeChunks: false, openFileAfterGeneration: false });
    fs.renameSync(tmpPdf, outPdf);
    console.log('OUT', outPdf);
  } finally {
    fs.rmSync(tmp, { force: true });
  }
  process.exit(0);
})().catch(e => { console.error('ERR', e); process.exit(1); });
