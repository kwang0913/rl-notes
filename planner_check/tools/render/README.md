# Headless PDF export (reproduces Markdown Preview Enhanced's "Chrome (Puppeteer)" export)

Setup (once, in a scratch folder):
    npm init -y && npm install crossnote@0.9.45 markdown-it@13.0.2
    rm -rf node_modules/crossnote/node_modules/markdown-it   # crossnote's bundled markdown-it 15 breaks it
Then copy export.js / exportpdf.js into that folder and run:
    node exportpdf.js /path/to/notes.md     # writes notes.pdf next to the .md (letter, 1 cm margins, KaTeX)
Set CHROME_PATH if Chrome is not at /usr/bin/google-chrome, e.g. on macOS:
    CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" node exportpdf.js /path/to/notes.md
Settings copied from the MPE extension defaults (\( \) and \[ \] math delimiters, breakOnSingleNewLine, KaTeX);
linkify is disabled (version clash), which only affects bare URLs.

Fonts: exportpdf.js uses the Latin Modern Roman files bundled in fonts/ (next to the notes), whatever fonts
the machine has installed, so its output is reproducible. It does this by exporting a temporary copy of the
notes in which the url("fonts/...") references of the <style> block are made absolute; crossnote prints from
a temporary HTML file, where relative font URLs would not resolve. An export from VS Code (Markdown Preview
Enhanced) does not get this treatment and uses the fonts installed on the machine: without Latin Modern Roman
installed, it falls back to another serif and paginates differently.
