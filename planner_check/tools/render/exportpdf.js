const cn = require('crossnote');
const path = require('path');
(async () => {
  const file = path.resolve(process.argv[2]);
  const base = cn.getDefaultNotebookConfig();
  let user = {};
  // user config is empty; skipped
  const config = Object.assign({}, base, user, { chromePath: '/usr/bin/google-chrome', enableLinkify: false, mathRenderingOption: 'KaTeX',
        mathInlineDelimiters: [["$","$"],["\\(","\\)"]], mathBlockDelimiters: [["$$","$$"],["\\[","\\]"]],
        breakOnSingleNewLine: true, enableWikiLinkSyntax: true, printBackground: false, puppeteerWaitForTimeout: 0,
        codeBlockTheme: 'auto.css', previewTheme: 'github-light.css', mermaidTheme: 'default', enableTypographer: false });
  const notebook = await cn.Notebook.init({ notebookPath: path.dirname(file), config });
  const engine = notebook.getNoteMarkdownEngine(file);
  const out = await engine.chromeExport({ fileType: 'pdf', runAllCodeChunks: false, openFileAfterGeneration: false });
  console.log('OUT', out);
  process.exit(0);
})().catch(e => { console.error('ERR', e); process.exit(1); });
