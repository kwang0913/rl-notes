# Design decisions and conventions of the RL lecture notes

Document: `reinforcement_learning_foundations_and_evolution.md` (repository root), with the rendered `.pdf` beside it (206 pages, about 95,600 words). This file records how the notes are built and which trade-offs the author has already decided. It is meant for a reviewer who meets the notes for the first time.

## 1. Purpose and audience

- **Readers.** Lecture notes that a senior professor hands out after class. Readers are PhD and research-level graduate students, who must be able to learn from the notes alone. Rigor and full proofs are wanted.
- **Breadth.** The notes are meant to be comprehensive. The professor decides how to split them into lectures. Length alone is not a reason to cut or split.
- **Out of scope by the author's decision:**
  - exercises;
  - an appendix of code or library pointers;
  - imitation learning beyond behavior cloning (no DAgger, GAIL or IRL);
  - off-policy evaluation estimators (no WIS, doubly robust or FQE);
  - a separate model-based chapter (model-based RL is optional Extension E3);
  - offline-to-online methods;
  - evaluation statistics such as rliable;
  - regret and sample-complexity theory;
  - a background-mathematics primer.

## 2. Overall arc (the main line)

The main line is a chain of bottlenecks. Each chapter removes the limitation that the previous method hands forward, and the Preface lists the chain:

1. Known model: dynamic programming (Ch 1–2).
2. No model: sampled targets (Ch 3).
3. Too many states: function approximation (Ch 4).
4. Continuous actions: explicit policies and policy gradients (Ch 5).
5. Step size and batch reuse: controlled updates (Ch 6).
6. On-policy data only: off-policy actor–critic (Ch 7).
7. A policy family that cannot represent the improvement: improvement targets and policy fitting (Ch 8).

The book is laid out as follows:

| Part | Contents |
|---|---|
| Front matter | Preface; Notation at a glance |
| Part I Foundations | Ch 1–2 |
| Part II Value-based learning | Ch 3–4 |
| Part III Policy optimization | Ch 5–8 |
| Synthesis (unnumbered part) | Ch 9: guarantees, lineage figures 9.1–9.8, design space and data regimes |
| Optional extensions | E1–E8 |
| Appendices | A (overloaded notation only), B (derivations), C (auditing, debugging and evaluation) |
| References | |

Decisions behind this layout:

- **Parts.** A Part should hold more than one chapter, which is why there are three Parts and an unnumbered synthesis.
- **Former Part V dissolved.** It held data reuse, offline RL, exploration and evaluation. Its pieces now sit in Section 3.4 (data reuse), E2 (offline RL and exploration), Section 9.3 (data regimes) and Appendix C.4 (evaluation).
- **Chapter 8 is built around one equation.** The generic step, Eq. (8.1) (anchor `eq-8-9`), opens the chapter. Its first line, the **target line**, is a KL-regularized tilt with utility \(U_k\), proximal weight \(\eta_k\), and regularizer \(\beta,\pi_{\mathrm{ref}}\). Its second line, the **projection line**, fits the policy family with \(\ell_{\mathrm{proj}}\) under the state distribution \(\nu\). The sections follow the equation:
  - 8.1: the target line, policy mirror descent (PMD), the exact case;
  - 8.2: the projection line;
  - 8.3 MPO and 8.4 AWR: both lines;
  - 8.5: a table of how every main-line method and the extension methods choose these ingredients, then a list of the methods that depart from Eq. (8.1).
- **Extensions are optional.** No main chapter depends on them. E5 and E8 build on E4. Each extension's guide box lists its full prerequisites.

## 3. Uniform structure inside chapters and sections

Every chapter and extension follows the same frame:

- **Opener.** A paragraph that names the bottleneck inherited and what the chapter does.
- **Guide box.** A grey box with:
  - "In this chapter" questions, each one answered in the text;
  - **Prerequisites**: every section the text really uses, and nothing it does not use;
  - **Loop stages**: the stages of the Preface's common loop that the chapter changes.
- **Algorithm card.** A blockquote at the start of each algorithm section, listing:
  - the method and its origin;
  - Fixes (the predecessor's failure);
  - Idea;
  - Data;
  - Cost;
  - Knobs.
- **Algorithm box.** A numbered box with hierarchical step numbers (1., 1.1, 1.1.1). The text cites steps as "step 2.3".
- **Theory blocks.** Fields: *Setting*, *Claim*, *Why it matters*, *Proof*. *Why it matters* is usually one or two sentences, longer only if every sentence adds something; applications and side remarks go after the block. A first reading may skip them unless the guide box names them.
- **Running examples.** Example A (two-decision credit assignment) and Example B (two-peak action target) recur throughout, written "Example A (continued)".
- **Close.** Each chapter ends with **Key takeaways** (each one stated no more strongly than the text supports) and **Further reading**.

Numbering:

- Definitions, propositions, lemmas, corollaries, theory blocks, examples and remarks share one counter per chapter.
- Algorithms, equations and figures have separate counters.
- Only equations that are cited carry a tag.
- Numbers are generated by script from position. Old anchors are kept as aliases, so a link's id can differ from its visible number. This is intended.

## 4. Cross-section connections (policy)

Each idea is stated in full once, where it belongs. Other places get a one-sentence pointer with a link. The main connective threads, which are intended, are these:

- **PMD and the exponential tilt (Section 6.1, Ch 8, Eq. (8.1)).**
  - It covers policy iteration, the natural gradient, TRPO and PPO (approximations), SAC's soft target, MPO and AWR.
  - It also covers the RLHF optimum, DPO and iterative DPO, Kimi k1.5, best-of-n and rejection-sampling fine-tuning.
  - AlphaZero has the reversed KL direction, and GFlowNets are covered through Ent-PPO.
- **Potential-based shaping (Remark 2.10).** Linked to the advantage, baselines (5.2), GAE as a shaped return (5.4), the performance difference (6.2), intrinsic bonuses (E2.3) and GFlowNets (E8.5).
- **Maximization bias (Theory 3.6).** Linked to Double DQN, TD3's minimum, soft maxima, reward-model and best-of-n selection (E4.2), and model selection on noisy evaluations (C.4).
- **Coverage (Definition 3.7, Example 3.9).** Linked to offline RL (E2), the offline limits of DPO (E4.3) and compounding imitation error (E6).
- **Exploiting evaluator error.** TD3 (7.2), offline extrapolation (E2.1), model exploitation (E3.1), reward hacking and overoptimization (E4.2).
- **Soft values (7.3).** GFlowNets as maximum-entropy RL (E8.4); trajectory balance as REINFORCE with a baseline, and detailed balance as a soft TD error (E8.4); value-based LLM RL (E4.3).
- **Other single links.**
  - The simulation lemma is the model-side counterpart of the performance difference.
  - pass@K equals best-of-K.
  - Truncated importance sampling corresponds to V-trace.
  - The k3 estimator works like a baseline.
  - The soft Bellman operator is a contraction.
  - Discounting and \(\lambda\) can both be read as geometric stopping.

Lineage figures 9.1–9.8 follow these rules:

- A solid arrow means "builds on, usually by repairing a failure".
- A dotted arrow means a borrowed component.
- Years are those of the cited paper.
- Nodes appear only for methods treated in the text.
- Some methods are left out on purpose: RLAIF and Constitutional AI, DPO-Positive, STaR/ReST/RAFT, ProRL, Clip-Cov/KL-Cov, forward-looking GFlowNets, and Lyu et al. 2026.

## 5. Content decisions already taken

Do not propose these again unless you have a strong new reason. If you disagree, report it as a challenge to a decision.

- **Removed:**
  - comparisons with other fields used only for color, including the Preface table comparing RL with supervised learning;
  - remarks on publication history and benchmark anecdotes;
  - duplicated statements.
- **Kept on purpose:**
  - "On-policy" for PPO and iterative DPO means that each batch is collected by the current iterate. The note under the Section 9.3 table reconciles this with Definition 3.1; the other uses are not annotated.
  - The Chapter 8 takeaway on the proximal KL and the Chapter 3 takeaway on Retrace and V-trace omit the step-size condition and the fixed point. Both are true as written, and the text gives the details.
  - the potential-based shaping remark;
  - the Retrace and V-trace formulas (marked optional on a first reading);
  - batch-TD certainty equivalence;
  - pointers to gradient-TD and emphatic TD;
  - the numerically stable tanh Jacobian;
  - the note on code-level choices in PPO;
  - the entropy-as-KL-to-uniform identity;
  - "Why mirror descent";
  - Genie;
  - sources of process labels;
  - the link between chunks and semi-Markov options;
  - the definition of the optimal advantage \(A^*:=Q^*-V^*\) in 2.1 (it records that \(A^*\le0\) with equality exactly at the maximizers of \(Q^*(s,\cdot)\), the optimality condition in advantage form; the converse of Theory 8.2 uses the gap \(A^*\le-\Delta\)). E1's greedy next action is written \(A'\), not \(A^*\);
  - the position of Remark 2.10 (its proof uses Proposition 2.7);
  - Proposition 8.10 and Theory 8.11 inside the MPO section;
  - the interpretive paragraphs in 5.4 and 6.3;
  - the extension rows of the 8.5 table.
- **Added small main-line pieces:**
  - TD(\(\lambda\)) with eligibility traces;
  - the reparameterization identity;
  - a Bellman-operator lemma;
  - A2C;
  - the PPO adaptive-KL variant;
  - compatible function approximation;
  - full proofs of Theory 8.2 (ii)–(iii).
- **Recent work.** Methods from 2024–2026 are included in E4, E5, E7 and E8 (GRPO variants, Kimi k1.5, value-based LLM RL, FlowRL, TBA, Ent-PPO, diffusion maximum-entropy RL, and others). External results are written as the authors' claims. Preprints are marked as such.
- **Length.** The current length is accepted. Chapter 8 is the longest chapter (about 9,000 words) and E5 is about 6,300 words.

## 6. Style, mathematics, and presentation

- **Prose.**
  - American spelling; no first person.
  - One claim per sentence, one idea per paragraph. The logic between claims is stated with plain connectives (since, so, whereas, "for example"). Avoid both extremes: several conditions or claims packed into one sentence or chained by semicolons and colons, and strings of short fragments that read like a talk. This replaces the earlier rule "short sentences".
  - Algorithm cards and boxes, lists, tables, captions and proofs may stay terser than body text.
  - Every named result is a link (e.g. `[Theory 4.2](#theory-4-2)`).
  - No math in headings.
- **Math.** KaTeX in Markdown, with `\( \)` inline and `\[ \]` display. Long derivations use `aligned`. The "Notation at a glance" page lists the main symbols; Appendix A lists only symbols with several meanings.
- **Figures.**
  - Plots are matplotlib SVGs in `figures/`, with their scripts in `figures/src/`.
  - Diagrams and lineage are mermaid, with left-to-right layout where a figure would otherwise be too wide.
- **Rendering.** Markdown Preview Enhanced (Chrome/Puppeteer export) with KaTeX, in a serif font that matches the math. The `planner_check/tools/render/README.md` file reproduces the export headlessly.
- **References.**
  - 185 entries, all checked against their source pages.
  - More than eight authors are shortened to "et al.".
  - Labels with the same first-author surname and year take a/b suffixes, even when the authors are different people.
  - The year is the year of the venue; an earlier arXiv version does not change it. A conference name carries no year unless the year is part of a proceedings or workshop title (ECML, workshops). Exception: DreamerV3 (Hafner et al., 2023) is cited as its preprint, whose title differs from the 2025 *Nature* version noted in the entry.
  - Conference papers give the venue only (no pages; a PMLR link is labeled by its volume); journal papers give volume(issue), pages. Workshops are listed as the venue.
  - Entries link a DOI, an official proceedings, JMLR or publisher page, OpenReview, or arXiv; Schulman's blog post, the Rummery–Niranjan report and the OPT 2025 workshop paper link their own pages. Bertsekas–Tsitsiklis, the Watkins thesis, and the 1999/2002 ICML papers of Ng et al. and Kakade–Langford have no link.

## 7. Verification already done

- Every equation, proof and worked number was re-derived once by independent reviewers. Later additions were each checked by a separate reviewer.
- Links, anchors, equation references and link labels are checked by script: 0 broken, 0 mismatched.
- Every reference is cited.
- KaTeX parses every math span.

Tools for these checks are in `planner_check/tools/`.
