# planner_check

This folder holds everything needed to re-run the planning review on the finished notes, plus the tools that maintain them.

| File | Purpose |
|---|---|
| `PROMPT.md` | The prompt to paste into a fresh session (plan mode). |
| `DESIGN_DECISIONS.md` | Structure, conventions and decided trade-offs. This is the only background the reviewer gets. |
| `REVIEW_REPORT.md` | Written by the new session. After its findings are applied, move it to `archive/` as `REVIEW_REPORT_<date>_round<n>.md` so the next review starts without it. |
| `archive/` | Earlier review reports with their revision status: `REVIEW_REPORT_2026-12-19_round1.md` (first round) and `REVIEW_REPORT_2026-12-19_round2.md` (second round, §7–§9 record how it was applied), `REVIEW_REPORT_2026-12-23_round3.md` (third round, in Chinese: do different readers understand the text the same way; §7 records how it was applied), and `REVIEW_REPORT_2026-12-23_round4.md` (fourth round: presentation, then a conflict audit of the whole text; its last section records how it was applied). Also `RESEARCH_IDEAS_2026-12-23.md`, in Chinese: research questions the notes suggested, with a literature check; it is not a source of changes to the notes. |
| `tools/fullcheck.py` | `python3 tools/fullcheck.py NOTES.md [EARLIER.md]` checks for duplicate anchors, broken links, uncited references and unreferenced equations. With `EARLIER.md`, it also checks that every anchor of the earlier version survives. |
| `tools/labelcheck.py` | `python3 tools/labelcheck.py NOTES.md` checks that each link's text (e.g. "Theory 4.2") matches the number at its target. |
| `tools/katex_check.js` | `NODE_PATH=<dir>/node_modules node tools/katex_check.js NOTES.md` parses every math span with KaTeX. It needs the npm setup in `tools/render/README.md`. |
| `tools/renumber.py` | `python3 tools/renumber.py IN.md OUT.md --report R.txt` renumbers headings, items, equations and figures by position and rewrites link texts. Run it on an unchanged file first: the output should be identical to the input. |
| `tools/render/` | Headless reproduction of Markdown Preview Enhanced's PDF export (see its README). |

**Convergence test.** Read the verdict and the Major list in `REVIEW_REPORT.md`. If there are no Major findings, or only items the author has already decided (listed under "Challenges to decisions"), the revision process has converged.
