# Fonts

Two Computer Modern families are bundled here, so that every build uses the same fonts whatever the machine has installed.

**Body text of the notes: New Computer Modern 10, Book weight** (New Computer Modern 8.1.1). It is the Computer Modern design of the KaTeX math with slightly heavier strokes than Latin Modern, which reads better at 10 pt. The four faces are loaded with `@font-face` in the style block at the top of `reinforcement_learning_foundations_and_evolution.md`.

| File | Face |
|---|---|
| `NewCM10-Book.otf` | Regular (Book weight) |
| `NewCM10-BookItalic.otf` | Italic |
| `NewCM10-Bold.otf` | Bold |
| `NewCM10-BoldItalic.otf` | Bold italic |

**Figure text: Latin Modern Roman 10** (Latin Modern 2.004), used by `figures/src/style.py` for the matplotlib figures, whose text is converted to paths in the SVGs.

| File | Face |
|---|---|
| `lmroman10-regular.otf` | Regular |
| `lmroman10-italic.otf` | Italic |
| `lmroman10-bold.otf` | Bold |
| `lmroman10-bolditalic.otf` | Bold italic |

An export with `planner_check/tools/render/exportpdf.js` uses these files and paginates identically on any machine (see `planner_check/tools/render/README.md`). An export from VS Code (Markdown Preview Enhanced) cannot load them and uses the fonts installed on the machine; to get the same PDF that way, install the four New Computer Modern files first.

Sources and licenses. The files are unmodified.
- New Computer Modern: CTAN package `newcomputermodern` (https://ctan.org/pkg/newcomputermodern). The four faces above are distributed under the GUST Font License (`GUST-FONT-LICENSE.txt`); `NewCM-License.txt` is the package's license file, which also covers faces not bundled here.
- Latin Modern: GUST e-foundry (https://www.gust.org.pl/projects/e-foundry/latin-modern), GUST Font License (`GUST-FONT-LICENSE.txt`).

The GUST Font License is a LaTeX Project Public License 1.3c variant. The fonts are not covered by the CC BY 4.0 license of the notes.
