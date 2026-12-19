# Reinforcement Learning: Foundations and Evolution

Lecture notes on reinforcement learning for graduate students. They run from Markov decision processes and dynamic programming through value-based learning and policy optimization. A synthesis chapter and eight optional extensions follow: distributional RL, offline RL and exploration, model-based RL, RLHF and preference optimization, RL with verifiable rewards, action chunking, flow and diffusion policies, and GFlowNets.

## Contents

| Path | What it is |
|---|---|
| `reinforcement_learning_foundations_and_evolution.md` | The notes (Markdown with KaTeX math). This file is the source of truth. |
| `reinforcement_learning_foundations_and_evolution.pdf` | The rendered PDF. |
| `figures/` | Figures as SVG; `figures/src/` holds the matplotlib scripts that generate them. |
| `planner_check/` | Design notes and a review prompt, plus scripts to check links, labels, math and numbering, and to export the PDF. |

## Building the PDF

The notes are written for [Markdown Preview Enhanced](https://github.com/shd101wyy/vscode-markdown-preview-enhanced) with KaTeX: open the `.md` file in VS Code and export with "Chrome (Puppeteer)". For a headless export, follow `planner_check/tools/render/README.md`.

## Checks

```bash
python3 planner_check/tools/fullcheck.py reinforcement_learning_foundations_and_evolution.md   # anchors, links, references
python3 planner_check/tools/labelcheck.py reinforcement_learning_foundations_and_evolution.md  # link text matches its target
```

To regenerate the figures, run the scripts in `figures/src/` (they need matplotlib and numpy; see `figures/src/make_all.sh`).
