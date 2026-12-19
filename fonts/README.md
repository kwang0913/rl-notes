# Fonts

The notes' body text is set in **Latin Modern Roman 10** (Latin Modern 2.004), which matches the Computer Modern style of the KaTeX math. The four faces are bundled here and loaded with `@font-face` in the style block at the top of `reinforcement_learning_foundations_and_evolution.md`, so that an export with `planner_check/tools/render/exportpdf.js` uses the same font, and paginates identically, whatever fonts the exporting machine has installed (see `planner_check/tools/render/README.md`). An export from VS Code (Markdown Preview Enhanced) cannot load these files and uses the fonts installed on the machine; to get the same PDF that way, install the four files first.

| File | Face |
|---|---|
| `lmroman10-regular.otf` | Regular |
| `lmroman10-italic.otf` | Italic |
| `lmroman10-bold.otf` | Bold |
| `lmroman10-bolditalic.otf` | Bold italic |

Source: GUST e-foundry, Latin Modern 2.004 (https://www.gust.org.pl/projects/e-foundry/latin-modern). The files are unmodified and are distributed under the GUST Font License (`GUST-FONT-LICENSE.txt`), a LaTeX Project Public License 1.3c variant; they are not covered by the CC BY 4.0 license of the notes.
