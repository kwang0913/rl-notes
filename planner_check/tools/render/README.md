# Headless PDF export (reproduces Markdown Preview Enhanced's "Chrome (Puppeteer)" export)

Setup (once, in a scratch folder):
    npm init -y && npm install crossnote@0.9.45 markdown-it@13.0.2
    rm -rf node_modules/crossnote/node_modules/markdown-it   # crossnote's bundled markdown-it 15 breaks it
Then copy export.js / exportpdf.js into that folder and run:
    node exportpdf.js /path/to/notes.md     # writes notes.pdf next to the .md (letter, 1 cm margins, KaTeX)
Settings copied from the MPE extension defaults (\( \) and \[ \] math delimiters, breakOnSingleNewLine, KaTeX);
linkify is disabled (version clash), which only affects bare URLs.
