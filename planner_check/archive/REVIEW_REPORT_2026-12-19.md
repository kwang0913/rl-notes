> **Archived 2026-12-19.** This report reviewed the notes at commit dcb3ba9. Its findings were addressed in the revision committed alongside this archive (Major MJ-1 to MJ-7 and the Minor tiers), followed by an edit re-check and a whole-document flow, consistency and prose pass. Line numbers below refer to the reviewed version.

# Review report: `reinforcement_learning_foundations_and_evolution.md`

Reviewed: 2026-12-19, against the `.md` (8,093 lines) and its PDF (202 pages). The PDF was exported 49 s after the last `.md` edit, so the two agree.

Basis of the review:
- `planner_check/DESIGN_DECISIONS.md`;
- the Preface "Conventions" paragraph.

**Classification rule (set by the user during the review).** A *mathematical* statement that is **false as written** counts as **Major**, even when one added condition or a corrected number fixes it. This covers statements in the body, a theorem, a caption or a Key takeaway. Wording that is only loose or ambiguous, and claims about what a paper reports, are Minor. The user's other Major criteria are unchanged: a change to the Part or chapter structure, moving or rewriting whole sections, adding or removing a substantial topic, and a main line a reader would get lost in.

## 1. Verdict

**Yes, a major revision is needed, but only under the rule above, and it is a correction round, not a restructuring.**
- **What makes it Major: thirteen statements are false as written** (Section 3.1).
  - The most consequential is the KL-estimator table of E4/E5. It states gradient rules that hold per token but not for the sequence-level KL that the text sets up.
  - Others: a proximal-versus-regularizer claim that the notes' own Theory 8.2(iii) contradicts; a statement about squashed-Gaussian modes that Theory 8.8 contradicts; Remark 2.10 applied at γ=1 although its proof needs γ<1; two wrong figure captions; and seven Key takeaways that are false without the condition their text states.
- **Each fix is a sentence, a condition or a number.** None needs a section rewritten.
- **The structure needs no change.** A dedicated structural pass found nothing to add, discard, split, merge or reorder at Part, chapter or section level:
  - the bottleneck chain carries a reader from Chapter 1 to Chapter 9;
  - Chapter 8 follows Eq. (8.1);
  - the extensions are optional.
- **Beyond the thirteen corrections, about 190 Minor findings remain.** Most are systematic:
  - external results written in the notes' own voice;
  - preprints never marked, against DESIGN §5;
  - five dotted lineage arrows that print solid;
  - incomplete guide-box prerequisites;
  - missing cross-links;
  - gaps in Appendix A;
  - about 3 blank pages in Section 9.2.
- **Convergence.** Once the thirteen corrections and the Minor round are done, the notes should pass the convergence test. That needs one more review: a full math re-pass is not required, only a check of the changed passages and a re-rendered PDF.

---

## 2. How the review was done, and who checked what

1. **Scripts (by me).**
   - `fullcheck.py`: 615 anchors, 2,158 links, 0 duplicates, 0 broken, 181 references with 0 uncited, 57 equation anchors with 0 unreferenced.
   - `labelcheck.py`: 0 mismatches.
   - `katex_check.js`: **not run**, because `node_modules` is not installed. As a substitute, the layout reviewer searched all 202 PDF pages for raw TeX, KaTeX errors and red error text, and found none.
   - My own scripts: an anchor-alias map, a per-chapter frame matrix, a prerequisites-versus-links diff, and a reference-format scan.
2. **Full reading in parallel (16 reviewers; findings verbatim in the Appendix).**
   - Reader reviewers (dimensions 2, 3, 4, 5 and the wording side of 8), eight of them: R1 Preface–Ch 2; R2 Ch 3–4; R3 Ch 5–6; R4 Ch 7–8; R5 E1–E3; R6 E4–E5; R7 E6–E8 with Appendices A and C; R8 Appendix B.
   - Mathematics reviewers (dimension 6), five of them: M1 Ch 1–4 with B.1; M2 Ch 5–6 with B.2–B.4; M3 Ch 7–8 with B.5–B.8; M4 Ch 9 with E1–E3; M5 E4–E8 with B.9–B.10.
   - F: figures, tables and lineage.
   - L: PDF layout. It triaged all 202 pages by script and inspected about 90 by eye.
   - S: structure (add, discard, split, merge, reorder). S judged the extension bodies from their headings, openers, guide boxes and takeaways, not from a full reading.
   - The mathematics reviewers re-derived every equation, proof and worked number in their ranges, with Python checks where possible. The TRPO bound was tested on 3,000 random MDPs.
   - Every claim of a missing link or undefined term was checked by a search of the whole file.
   - Chapter 9 frame checks (guide questions, takeaways, prerequisites) were done by me and by S. Section 9.1's rows were checked by M4, and the 9.2 figures and captions by F.
3. **What I checked myself.**
   - I read the Preface and Notation, every opener and guide box, Eq. (8.1) through Section 8.1, Section 8.5, and Sections 9.1 and 9.3, and walked the DESIGN §4 thread endpoints.
   - I re-derived Prop. 8.1, Prop. 8.4, Prop. 8.6, Theory 8.2(i)–(iii) and Theory 8.3. I also re-derived the M5-1 counterexample and the M1-01 bound.
   - I recomputed the Fig. 8.1 fit from `figures/src/F9_kl_directions.py`. The truncated standard deviation is 0.986, against 1.32 in the caption.
   - I confirmed the solid-printed dotted edges on PDF p. 104.
   - I checked that every quotation in Sections 3.1–3.2 occurs in the notes.
4. **Deviations from the agreed method.**
   - The agreed scope for dimension 8 was a wording audit with no web look-ups. Despite that, R5 ran a web search, and M4 checked some statements against the papers themselves (Grill et al. 2020; Xiao 2022; the DreamerV2 paper). One further web fetch came from an unidentified reviewer.
   - Findings that rest on such source checks, or on a reviewer's memory of a paper, are marked **[confirm against the paper]** below: A7, M4-1, M4-1b, M4-2, R5-5 (Gumbel MuZero) and F8.

---

## 3. Checks per dimension

| # | Dimension | Status | Evidence |
|---|---|---|---|
| 1 | Main line and organization | **Partly met** | **Bottleneck chain: met.** Each opener names what it inherits and hands forward. The Preface list, the conceptual map and the openers agree. S found no topic in the wrong Part and no section-level change warranted.<br>**Chapter 8 develops Eq. (8.1):** 8.1 is the target line with PMD as the exact case; 8.2 the projection line; 8.3 and 8.4 implement both lines; 8.5 tabulates the ingredients and the departures. The 8.5 rows agree with their source sections (F, M3, and my own check).<br>**Optionality:** every main-chapter link into E1–E8 is a pointer, an accepted 8.5 row, or a Ch 9 entry flagged "skim".<br>**Gaps:**<br>• 8.3 and 8.4 never name the two lines (R4-03);<br>• the 8.5 departure list omits GRPO's reversed-KL gradient and MPO's projection trust region (R4-01, F5);<br>• DDPG, TD3, REINFORCE and A2C are absent from 8.5 without comment (R4-05);<br>• the "Optional extensions" overview omits E3→E2.3, E6→E2.1, E7→E8 and E5→E8.3 (S1, S2, R5-2, R7-05, F3). |
| 2 | Consistency within chapters | **Partly met** | **Present everywhere:** opener, guide box, Key takeaways and Further reading in every chapter and extension. Cards have all six fields from Ch 3 on (frame-matrix script), except §3.1 (R2-M13).<br>**Gaps:**<br>• Theory blocks missing fields: E1.2, E4.8, E5.4 and Prop. E8.6 (R5-4, R6-12, R7-04).<br>• Guide-box answers sit in Theory blocks the box does not name (R3-01). Ch 1 Q2 is answered only in a takeaway (R1-04). Ch 9 Q4 is answered only by a pointer (S2).<br>• Prerequisite lists are incomplete in Ch 3, 6, 7 and 8 and in E2–E7 (B5).<br>• Listed prerequisites that are never linked are all used in the text (Ch 4 → 2.4, E3 → 8.2, E6 → 4.2, E8 → 5.4): fine.<br>• Takeaways stronger than the text in 12 places; seven of them are false as written (3.1, MJ-7).<br>• Examples A/B are absent from E1, E4, E5 and E8, and E7 continues Example B without the label (R7-14). |
| 3 | Connections across sections | **Partly met** | **DESIGN §4 threads, verified by script:** shaping, maximization bias, coverage, simulation lemma ↔ performance difference, soft Bellman contraction, λ and discounting as stopping.<br>**Endpoints not linked back:** the evaluator-exploitation thread at E2.1, E3.1 and E4.2 (R5-1, R6-06, R4-07); 5.2 → Remark 2.10 (R3-07).<br>**Further missing links, each confirmed by search:** B7, among them FQI ↔ approximate value iteration (R1-03), Prop. B.6.1 ↔ Theory 2.14 (R8-6), and the GFlowNet objective ↔ RLHF objective / β (M5-7).<br>**Full restatements:** Prop. E5.3 vs B.9 (R6-08); Def. B.8.1 and Prop. B.8.2 vs Eq. (8.8) and Prop. 8.10 (R8-1); off-policy basics in 3.1, 3.3 and 3.4 (R2-M2); PMD shown in 6.3 and 8.1 (R4-17). |
| 4 | Main-line focus | **Partly met** | Color comparisons and history are gone, and no section serves no purpose (S). Residues: B/C4, which includes R3-12, R4-11, R4-12, R5-7, R6-21, R7-09 and F6. |
| 5 | First-time reader | **Partly met** | Chapters 1–4 read cleanly, and every "this"/"above" in Part I has a clear referent.<br>**Gaps:**<br>• terms used before they are defined (C1);<br>• the Markov property is stated vacuously (R1-06);<br>• γ=1 is never admitted (MJ-4);<br>• the E5.3 trajectory-balance paragraph needs E8 (S1);<br>• overloaded paragraphs (C5);<br>• ambiguous references (C6). |
| 6 | Mathematics | **Partly met** | **Six claims are false as written** (MJ-1 to MJ-6, plus the takeaways in MJ-7); all are local.<br>**No derivation step is wrong**, and every proof, worked number and script number reproduces, except those listed.<br>**Borderline items kept Minor** (true under a natural reading, true but loose, or a true claim with a wrong citation): listed after 3.1.<br>**Notation:** gaps in Appendix A (C3). α_ent's slot in Eq. (8.1) is ambiguous on the Notation page (B2).<br>**Typesetting:** long inline chains wrap mid-formula (M2-2, M3-09, M4-8). |
| 7 | Figures, tables, lineage | **Partly met** | Every caption number reproduces from `figures/src`, except Fig. 8.1 and Fig. 7.1 (MJ-5, MJ-6).<br>**Lineage rules:**<br>• five dotted edges print solid (F1, L2);<br>• solid arrows disagree with the cards' *Fixes* (F2);<br>• unsupported or misdrawn edges: F7, F8 [confirm against the paper];<br>• Fig. 9.7 nodes are absent from the body (F6).<br>The excluded methods are absent, as required. Four captions lack a takeaway (F12). |
| 8 | External claims and references | **Partly met** | **Results stated in the notes' own voice:** A3.<br>**Preprints never marked:** `grep -i preprint` finds 0 hits. **23** reference entries are arXiv-only with no venue and no "Published at" note:<br>`abdolmaleki-2018b`, `bai-2022`, `baker-2025`, `brown-2025`, `chen-2025-pirl`, `cui-2025`, `cui-2025-entropy`, `dong-2023`, `gulcehre-2023`, `guo-2024`, `ha-2018`, `haarnoja-2018b`, `kimi-2025`, `levine-2020`, `liu-2025-drgrpo`, `minimax-2025`, `mnih-2013`, `pal-2024`, `peng-2019`, `schulman-2017`, `shao-2024`, `zheng-2025-gspo`, `zykova-2026`.<br>**Format:** 6 entries use "[arXiv]. Published at …" where 75 use "In *Proceedings of …*"; two RSS styles; Lan 2023 is described two ways (M3-10); two "(year)" citations in E7.3 (R7-09).<br>"et al." beyond eight authors and the a/b suffixes are consistent. |
| 9 | Layout | **Partly met** | No rendering failures, no overflow, 57 equation tags clear.<br>**Problems:**<br>• 9.2 is about 3.2 blank pages (L1);<br>• p. 3 is 55% blank (L6);<br>• third-level step labels break in six boxes (L3);<br>• two orphaned headings (L4);<br>• seven split tables (L5);<br>• Fig. E3.2 renders at 6.7 pt (L7);<br>• label collisions (L8, F16). |

---

## 4. Findings

Exact replacement text for every item is in the Appendix under the cited ID. For the Major items it is also given here. Line numbers refer to the `.md` as reviewed.

### 4.1 Major: mathematical statements that are false as written

All are local corrections. They are ranked by what a reader would carry away.

**MJ-1. KL-estimator gradients are stated for the whole-output KL, but hold only per history** (M5-1; counterexample re-derived by me).
- **Location.**
  - E4, "Reference model and sampled KL": the table at l. 5236–5240, "The gradient of \(D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\mathrm{ref}})\)".
  - Prop. E5.3, l. 5711: "With the sampled tokens held fixed, however, its expected gradient is that of the opposite direction".
  - E5 takeaway, l. 5934.
  - B.9, l. 7209.
- **Problem.** The text introduces \(D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\mathrm{ref}})\) as the KL of the whole output. A per-token k2 or k3 loss with sampled tokens held fixed differentiates only the per-token KLs at the sampled histories. It drops the effect of θ on which histories occur. Example: two tokens, with the policy and reference agreeing at the root and a KL of c after token 1. The sequence-KL derivative in the root logit is c/4; the per-token k2 derivative is 0. The gradient sentence of Prop. E5.3 also needs θ=θ_k.
- **Fix.**
  - Change the table's last column header to: "Expected gradient as a loss (sampled token and its history held fixed, at \(\theta=\theta_k\))".
  - After the table, add: "The rows hold at each history \(h\), for the per-token KL \(D_{\mathrm{KL}}(\pi_\theta(\cdot\mid h)\Vert\pi_{\mathrm{ref}}(\cdot\mid h))\). Summed over the tokens of an output, k1 and k3 remain unbiased for the sequence-level KL, but a k2 or k3 loss differentiates only the per-token KLs at the sampled histories: it drops the effect of \(\theta\) on which histories occur. k1 placed in the reward keeps that effect through the returns of later tokens, and so yields the gradient of the sequence-level KL."
  - Apply the matching edits to Prop. E5.3, the E5 takeaway and B.9 given in M5-1.
- **Why it matters.** The table is offered as a guide to "where an estimator may be placed". As written, it tells practitioners that a per-token k2 loss reproduces the RLHF penalty for multi-token outputs, which is false.

**MJ-2. "Tightening a proximal control therefore only slows training toward the same optimum"** (Definition 8.5, l. 3710; M3-03).
- **Problem.** Theory 8.2(iii) proves that summable steps \(\sum_k1/\eta_k<\infty\) stop short of the optimum.
- **Fix.** "… only slows training toward the same optimum, as long as the steps \(1/\eta_k\) are not summable ([Theory 8.2](#theory-8-4)(iii)); a regularizer, by contrast, trains the policy toward a different target however long training runs."

**MJ-3. "The squashed Gaussian can thus be bimodal but only with modes near the bounds"** (§8.2, l. 3794; M3-05).
- **Problem.** Theory 8.8, just above, places its modes at the interior peaks ±1.
- **Fix.** Replace "only with modes near the bounds" with the qualified statement in M3-05: pronounced bimodality only when the pre-squash variance is large, which pushes the modes toward the bounds, while the best case of Theory 8.8 has interior modes at ±1.

**MJ-4. Remark 2.10 is applied at γ=1, although its proof needs γ<1** (R1-04).
- **Location.** E8.4 and E8.5, l. 6461 and 6521: "the argument of Remark 2.10 applies with \(\gamma=1\)". The uniqueness step of Remark 2.10 uses Prop. 2.7, a γ<1 contraction. Chapter 1 fixes γ∈[0,1) (l. 280), yet E3 (l. 5005), E4 (l. 5228) and E8 use γ=1.
- **Fix.**
  - After Eq. (1.1)/(1.2), add: "If every episode ends within a fixed number of steps, \(\gamma=1\) also gives finite returns; the extensions on games, sequence policies and GFlowNets (E3, E4, E8) use this undiscounted case, where backward induction over the bounded horizon replaces the contraction of [Section 2.4](#sec-2-4)."
  - In E8.5, write "the conclusion of Remark 2.10 holds with \(\gamma=1\) on a bounded-depth DAG, by backward induction in place of the contraction".

**MJ-5. Fig. 8.1 caption gives the wrong standard deviation** (l. 3750, "mean 0, standard deviation 1.32"; M3-04; recomputed by me).
- **Problem.** 1.32 is the scale of the parent Gaussian before truncation to [−2, 2]. The fitted truncated Gaussian has standard deviation 0.986, which equals the target's, as forward-KL moment matching requires.
- **Fix.** "(mean 0; parent-Gaussian scale \(\sigma=1.32\) before truncation, standard deviation 0.99 after)".

**MJ-6. Fig. 7.1 caption: "overestimates by an amount that grows more slowly than the bound \(\sqrt{2\ln N}\)"** (l. 3193; F4).
- **Problem.** The gap to the bound shrinks over the plotted range: at N=2 the values are 0.564 and 1.177, and at N=50 they are 2.25 and 2.80. So the bias grows faster than the bound while staying below it.
- **Fix.** "overestimates by an amount that grows with \(N\) but stays below the standard Gaussian bound \(\mathbb E[\max_a e_a]\le\sqrt{2\ln N}\) (measured 2.25 at \(N=50\), against \(\sqrt{2\ln 50}\approx2.80\)); at \(N=2\) it is \(1/\sqrt\pi\approx0.56\), the value of [Theory 3.6](#maximization-bias)(ii)."

**MJ-7. Key takeaways that are false as written.** Each contradicts a condition or statement in its own chapter.

| Where | As written | Why false | Replacement |
|---|---|---|---|
| Ch 2, l. 893 (R1-01) | "so policy iteration stops after finitely many improvements at an optimal policy" | l. 819: with approximate evaluation "the stop test may never pass" | "Acting greedily on the exact \(Q^\pi\) never lowers the value at any state, so policy iteration with exact evaluation stops after finitely many improvements at an optimal policy; …" |
| Ch 2, l. 894 (R1-02) | "The contraction needs exact expectations and a table" | A table is sufficient, not necessary; projected linear TD contracts (Theory 4.2) | "The contraction argument covers exact expectations over a table; sampled updates add noise, and fitted functions follow each backup with a projection that need not contract" |
| Ch 3, l. 1385 (M1-02) | "Q-learning converges to \(Q^*\) under infinite visitation" | Theory 3.5 also needs Robbins–Monro steps; a constant step does not converge | "… converges to \(Q^*\) when every pair is updated infinitely often with Robbins–Monro steps …" |
| Ch 3, l. 1386 (R2-M7) | files Q-learning under "a target conditioned on the stored action … no ratio" only | l. 1319: its maximization "also queries actions by route (c), which is why replay still needs coverage" | replacement in R2-M7 |
| Ch 7, l. 3494 (R4-10, M3-07) | "The twin minimum is pessimistic by half the mean absolute disagreement of the critics' errors" | Theory 7.2(a) proves this only for an action chosen independently of the errors | "At an action chosen independently of the critics' errors, the twin minimum is pessimistic by half …" |
| Ch 7, l. 3496 (R4-10, M3-07) | "SAC's reparameterized gradient has lower variance than the score function" | Not true in general; l. 3411 says "typically" | "typically has lower variance" |
| E2, l. 4851 (R5-11) | "whereas optimistic Q-learning succeeds within \(n+1\)" | Theory E2.3(ii) needs \(\widehat Q_0\equiv1\) and step size one | "whereas Q-learning with optimistic initial values (\(\widehat Q_0\equiv1\)) and step size one succeeds within \(n+1\)" |

**Borderline mathematical items kept Minor**, each true under a natural reading, true but loose, or a true claim with a wrong citation:
- M1-01: the value-iteration bound \(2\gamma\epsilon/(1-\gamma)\) is true but loose; \(2\epsilon\) holds, and I verified it.
- M3-01: true claims cited to B.7, which does not show them.
- M4-1 and M4-1b: "not a contraction in any metric" follows Bellemare et al.'s own wording; add "in general" and the p-range. [confirm against the paper]
- M4-4: "it changes the optimal policy" refers to non-potential bonuses; write "can change".
- M4-5: "exponential cost of undirected exploration" generalizes a lower-bound example.
- M5-4 and M5-5: true if "target law" means the path law, or in the limit u↑1.
- R7-06: regularity conditions dropped from E7 and E8 takeaways.
- R8-5: §8.4 says the AWR normalizer needs several actions per state, where B.8.3 relies on generalization instead.
- Other loosely worded takeaways: R4-10 (Ch 8 bullets 2 and 4), R5-11 (E1), R3-04 and M1-03.

### 4.2 Minor

The items are grouped in three tiers:
- **Tier A:** what a reader will believe or implement.
- **Tier B:** frame, wiring and DESIGN conformance.
- **Tier C:** clarity, notation, focus and layout.

#### Tier A

**A3. External results written in the notes' own voice** (R3-12, R4-11, R5-5, R6-02, R6-03, R7-09). Recast each as "X et al. report …"; exact text is in the Appendix. Examples:
- §6.5, l. 2957: "Much of PPO's gain over TRPO … comes from code-level choices" → "[Engstrom et al. (2020)] attribute much of PPO's gain over TRPO … to code-level choices".
- "PPO is also the RL step used in RLHF" → "PPO was the RL step of the RLHF pipeline of [Ouyang et al., 2022] ([Extension E4])".
- Delete "PPO has largely replaced TRPO" (l. 2819).
- E3.3, l. 5065: Gumbel MuZero's guarantee holds when the root action values are correct. [confirm against the paper]
- E4.2, l. 5352: Gao et al.'s rise-then-fall curve is their empirical finding, not a consequence of Theory 3.6.

**A4. Preprints never marked.** This breaks DESIGN §5.
- Append "Preprint." to the 23 arXiv-only entries listed in dimension 8, unless a venue has since appeared.
- Add to the References preamble: "Entries marked 'Preprint' had not appeared in a peer-reviewed venue when these notes were written."
- Unify the 6 "Published at" entries with the "In *Proceedings of …*" style, and the two RSS styles.
- In the text, mark the first citation of a preprint result in E4, E5, E7 and E8.

**A7. Dreamer KL balancing is misdescribed** (l. 5117; M4-3). [confirm against the paper]
- **As written:** "DreamerV2 and V3 weight the two directions of the KL unequally".
- **Problem:** KL balancing keeps one direction and splits its gradient between prior and posterior with stop-gradients.
- **Fix:** see M4-3.

**A9. Other mathematical wording:**
- M1-04 and R2-M6: the "soft maxima" paragraph credits convexity, and η is undefined there.
- M2-1: "need not be the gradient of any objective" needs a citation.
- M2-3: Theory 5.6 says nothing about the random segment length.
- M2-4 and R3-13: "true KL" → "exact batch-average KL".
- M1-06 and M1-07: say which objective the residual-gradient bias concerns; state the terminal-value condition.
- R1-11: \(V^*\) → \(V^*(s)\).
- M3-02: (iv) says "cited, not proved", although the (iii) proof gives the O(1/k) rate.
- M3-08 and M3-10.
- M4-2: [confirm against the paper].
- M5-2 and M5-3.

#### Tier B

**B1. Chapter 8 should name its frame inside 8.3–8.5** (R4-01, R4-03, R4-05, R4-04, R4-02, F5).
- **8.3.** After the E-step paragraph (≈ l. 3913), add: "In the notation of [Eq. (8.1)](#eq-8-9), the E-step is the target line with \(U_k=\widehat Q^{\pi_k}\), \(\beta=0\), and the proximal weight \(\eta_k=\eta\) set by the budget instead of by hand." After Eq. (8.7), add: "The M-step is the projection line, with \(\ell_{\mathrm{proj}}\) the target-to-actor KL and \(\nu\) the replay states, plus a trust region that Eq. (8.1) does not have ([Section 8.5](#sec-8-5))."
- **8.4.** After the weighted-target display, add: "This fit is the projection line of [Eq. (8.1)](#eq-8-9), averaged over the recorded states."
- **8.5, l. 4168.** Under "KL direction", add GRPO's k3 gradient ([Proposition E5.3](#prop-e3-8)). Add a bullet "**Constrained projection.** MPO's M-step fits under an old-to-new KL budget, TRPO's trust region applied to the projection line." Update the intro count and Takeaway 1.
- **8.5, missing families.** Add: "Two main-line families are not rows. DDPG and TD3 are the SAC row at \(\alpha_{\mathrm{ent}}\to0\) …; REINFORCE and A2C take one gradient step on the expected advantage with no KL term."
- **ν.** Add the sentence that the opener promises (R4-04).
- **Representation bottleneck.** Add the sentence on how separating the two lines relieves it (R4-02).

**B2. The slot of α_ent in Eq. (8.1) is ambiguous on the Notation page** (l. 225; M3-06, R4-15).
- **As written:** "the role \(\eta\) plays in PMD and MPO". Under Eq. (8.1), α_ent is the regularizer weight β with a uniform reference.
- **Fix:** "SAC's entropy temperature: the tilt temperature of [Proposition 6.2](#prop-6-2), which in [Eq. (8.1)](#eq-8-9) is the regularizer weight \(\beta\) with a uniform reference". In the 8.5 SAC row, write "Entropy with \(\beta=\alpha_{\mathrm{ent}}\)".

**B3. Lineage figures break their stated rules.**
- **F1 and L2.** These edges are dotted in the source but print solid wherever mermaid draws a line hop: l. 4346 PPO→GRPO, l. 4347 PMD→Kimi, l. 4350 TB→FlowRL, l. 4388 PPO→DPPO, l. 4389 AWR→EWFM (PDF pp. 104, 106). Force the dash with `linkStyle <n> stroke-dasharray:3 3`, or reorder nodes to remove the crossings, then re-render.
- **F2.** Align the solid parents with the cards' *Fixes* for GRPO, IQL, SAC, GAE and weighted CFM, or change the cards.
- **F6.** Name Q-score matching, DPMD and MaxEntDP in the E7.3 body.
- **F7.** Support PILCO→PETS→MBPO in the text, or drop the chain.
- **F8.** Draw Rainbow from C51. [confirm against the paper]

**B4. Theory-block fields** (DESIGN §3).
- Theory E1.2 (l. 4609): restructure as Setting / Claim / Why it matters / Proof (cited).
- Theory E4.8 and E5.4: add *Why it matters*.
- Prop. E8.6: unwrap it from the theory box, or add the fields (R5-4, R6-12, M5-3, R7-04).

**B5. Guide-box prerequisites and extension dependencies.** Add to the prerequisites:

| Guide box | Add | Source |
|---|---|---|
| Ch 3 | 2.1–2.2 | R2-M1 |
| Ch 6 | 5.3 | R3-02 |
| Ch 7 | "Section 2.4 (contraction, Proposition 2.7)" in place of "Section 2.3 (… contraction …)", plus 2.5 | R4-08; also in my diff |
| Ch 8 | 3.3, 3.4, 4.2, 4.4 | R4-09 |
| E2 | 8.2 | R5-3 |
| E3 | Theory 3.6, Example B, Theory 8.3 | R5-3 |
| E4 | Theory 3.6, 7.2 | R6-11 |
| E6 | B.3 | R7-05 |
| E7 | 8.1, B.8 and E8 (for E7.3) | R7-05, S1 |
| E8 | Prop. B.9.4 | R7-05 |

In the "Optional extensions" bullets (l. 4496–4500), name E3→E2.3, E6→E2.1 and E7→E8 (S1, R5-2), and add the matching dotted arrows to the conceptual map (F3).

For E5.3's trajectory-balance paragraph (l. 5838), either move its TBA sentence to E8.5 and leave a one-sentence pointer, or list E8.3 as an optional prerequisite (S1, R6-11).

**B6. Guide boxes should name the Theory blocks that answer their questions** (R3-01).
- Ch 5: Theory 5.4 and 5.6. Ch 6: Theory 6.13. Otherwise the Conventions rule tells a first reader to skim the answers.
- Ch 9, Q4: answer it in the text, naming both C.1 and C.4 (S2).

**B7. Missing connections** (each confirmed by search; add one-sentence linked pointers).
- **R1-03 and R2-M3.** In §4.1, after "…and compounds." (l. 1468): "FQI is value iteration ([Algorithm 2.1](#alg-2-2)) with each sweep replaced by a sampled regression; [Corollary 2.8](#cor-2-6a) and [Theory 2.14](#theory-2-11) quantify how such per-iteration errors are amplified and compound." Add a pointer from FQI to E2.1.
- **R5-1, R6-06, R4-07.** Evaluator-exploitation thread: E2.1 → 7.2 and Theory 3.6; E3.1 ↔ 7.2, E2.1 and E4.2.
- **R4-06 and R2-M9.** Theory 7.2(b) → Theory 4.4 and 3.6(i). Link "Double DQN" at l. 3126 to §4.3, and add a pointer from 4.3 to 7.2.
- **R3-05 to R3-09.**
  - 5.2 → Remark 2.10.
  - 6.1's state-only shift → Remark 2.10 and Prop. 5.3.
  - Prop. 6.4 proof → Prop. 5.5.
  - PPO Limits → V-trace.
  - Retarget "previewed in Section 6.1" to the PMD statement in 6.3.
- **R6-05 and R6-07.** E5.4 selection → E4.2 and Theory 3.6. Kimi k1.5 ↔ iterative DPO (the same tilt).
- **R7-12, R7-13, M5-7, R8-6, R2-M10.** E8.5 → GAE as shaping; Ent-PPO paragraph ↔ its 8.5 row; GFlowNet objective = RLHF objective / β; Prop. B.6.1 ↔ Theory 2.14; λ-return → geometric stopping.

**B8. Full restatements to turn into pointers.**
- Prop. E5.3 vs B.9.1–B.9.2 (R6-08).
- Def. B.8.1 and Prop. B.8.2 vs Eq. (8.8) and Prop. 8.10 (R8-1).
- Off-policy basics in 3.1, 3.3 and 3.4 (R2-M2).
- The PMD closed form in 6.3 and 8.1 (R4-17).
- Definition 8.7 vs Eq. (8.1) (R4-16).
- "An LM judge is a learned evaluator", stated four times (R6-20).

**B9. Algorithm, card and label consistency.**
- Algorithm 2.2 needs an iteration cap (R1-10).
- Algorithm 6.2's step offsets (R3-15).
- §3.1 has no card (R2-M13).
- The MPO card's *Fixes* gives history. Use the mechanism from its own "Relation to REPS" paragraph: REPS bounds the KL of the joint state–action distribution and has no separately constrained parametric fit (R4-12).
- The unnumbered "*Remark (normalization)*" (R4-19).
- "Definition B.4.1a" (M2-5, R8-4).
- The B intro table's B.4 and B.9 rows (R8-3).
- Retarget the C.3 link from B.9.4 to B.9.5 (R8-8).
- "Appendix B.5 derives this loss" (R8-2).
- "B.8 quantifies the Jensen bias" (R8-9).

#### Tier C

**C1. Terms used before they are defined.**
- relative trajectory balance (R7-03);
- stop-gradient (R6-14);
- diffusion "score", "denoising chain" and "SDE" (R7-07);
- best-of-n in E4 (R6-09);
- "expectile" in E1 (R5-8);
- prioritized replay, HL-Gauss and AntMaze (R5-7, R5-10);
- "reverse-KL", "clipped double" and "soft policy iteration" (R4-14);
- soft Q-learning (R4-13);
- "explained variance" (R7-16);
- θ in 4.4 (R2-M11);
- flows in Fig. E8.1 (F13).

Also add the common-loop disclaimer: "The examples in parentheses are defined in the chapters that introduce them; on a first reading only the five stage names matter." (R1-07).

**C2. Foundations wording.**
- Markov property about the process (R1-06).
- Continuous states from Ch 4 (R1-05).
- Ch 1 Q2 answered in the body (R1-04).
- Linear algebra in the prerequisites (R1-12).
- A Preface pointer to C.4 (R1-13).

**C3. Appendix A and Notation gaps.** Add rows for:
- \(P_\pi\), \(r_\pi\), \(R_{\max}\) (R1-08);
- \(\delta_{s_0}\), \(\mathbf 1\) (R1-09);
- Π, e (M1-05);
- R, w, K, C, μ_B (R7-01);
- ξ (R4-20);
- N, S, m, q (M4-7);
- μ_θ (R3-17);
- the first definition of ψ (M2-6);
- the \(c_{t+1}\) target (R8-11).

Also replace plain H with \(\mathcal H\) (M5-6, R6-18), and set π₀ (the model) in roman (R7-08).

**C4. Focus residues.**
- "largely superseded DDPG" and the MuJoCo anecdote (R4-11);
- the VLA benchmark percentages (R7-09);
- the E1 benchmark list (R5-7);
- "ReST and RAFT are variants of it" (R6-21);
- the DQN error-clipping wording (R2-M5);
- the TBA speedup anecdote (R6, l. 5838).

**C5. Overloaded paragraphs and abrupt transitions.**
- Theory 8.2(iii) proof (M3-09);
- E8.4 DB-as-soft-TD, whose last sentence is garbled (R7-10);
- the Kimi paragraph (R6-13);
- the Ch 8 roadmap and the optional KL-direction aside (R4-18);
- l. 1855: make it a display (M2-2, R3-11);
- "Back to computing…" (R3-10);
- E4.3 flow and the placement of the KL-estimator block (R6-10, R6-16);
- E5.3 "Outcome and process rewards" (R6-15).

**C6. Ambiguous references.**
- "comparison above", l. 1178 (R2-M12);
- "This changes the execution rule" (R7-11);
- "stated fitting interval" (R2-M8);
- "as stipulated in the main text" (R8-7).

**C7. Figures and captions.**
- four captions without a takeaway (F12);
- F9, F10, F11 and F14;
- Fig. E7.1(b): \(X_u\) → \(Y_u\) (R7-15);
- conceptual-map caption (R1-14);
- label collisions (L8, F16).

**C8. Layout.** Re-render after each change.
- **L1.** 9.2 lineage pages 99–105. Reduce spacing and the compact cap so figures pair on a page.
- **L3.** Third-level step labels in Algorithms 6.2, 7.1, 7.3, E3.1, E3.2 and E5.1. Widen the depth-3 label box, for example `.algorithm ol ol ol > li::before { left:-3.2em; width:2.9em; }` with `padding-left:3.2em` (untested).
- **L6.** Preface p. 3. Move the map, or give it the compact class.
- **L4.** Orphaned headings for 5.1 and E8.1.
- **L5.** Split tables (also R7-17, M3-11, R6-23).
- **L7.** Fig. E3.2 renders at 6.7 pt.

### 4.3 Challenges to decisions

**None.**
- No reviewer, including the structural pass, found reason to reopen a decision in DESIGN §1 or §5.
- S considered two decided items explicitly and found that both hold: exploration only in E2.3, and 8.2 relying on Prop. 8.10 in 8.3.
- A4, B3, B4 and B5 report non-conformance *with* DESIGN, not disagreement with it.

---

## 5. What works well, to be preserved

- **The bottleneck spine.** Every opener names what it inherits and hands forward. The Preface, the conceptual map and the openers tell one story, and S found the section order follows the argument in every chapter.
- **Eq. (8.1) as an organizing device.** Its two lines make PMD, TRPO/PPO, SAC, MPO, AWR and the extension methods comparable in one table, and that table is accurate row by row.
- **Proof architecture.** It runs from the Chapter 2 operator lemma, to the contraction, to the greedy loss, to approximate PI. Further examples:
  - full proofs of PMD convergence and its converse;
  - the TRPO bound, which survived 3,000 random MDPs;
  - the DPO derivation;
  - best-of-n KL (log n − (n−1)/n);
  - the GFlowNet ↔ soft-RL identities.
  
  Every worked number in Examples A and B reproduces.
- **Statement discipline in the theory.** Remark 2.11, Theory 2.14's "Why it matters", 9.1's "what practice gives up" column, and B.9's "value identities are not gradient identities" all say where each guarantee stops.
- **Running examples.** Example A is carried by hand from DP through GAE, PMD and the extensions. Example B carries the multimodal-target argument through Ch 4, 7, 8 and E7.
- **Connective threads.** The DESIGN §4 threads are linked, apart from the endpoints in B7.
- **Mechanical hygiene and figures.**
  - 0 broken links, 0 label mismatches, 0 uncited references.
  - No rendering failures.
  - Every matplotlib number reproduces from `figures/src`.

---

## Appendix: reviewer findings (raw notes)

These are the 16 reviewers' findings files, reproduced unedited. They are **raw reviewer notes, not individually endorsed**. The ranking, severity and dedup decisions in Sections 4.1–4.3 above take precedence. In particular, every "Severity proposal: Minor" for an item listed in 4.1 is overridden by the classification rule.

Other notes on the appendix:
- Script paths under `/private/tmp/.../scratchpad/` are session-temporary and may no longer exist.
- Line numbers refer to the `.md` as reviewed.

| ID | Role | Range |
|---|---|---|
| R1 | Reader | Preface–Ch 2 |
| R2 | Reader | Ch 3–4 |
| R3 | Reader | Ch 5–6 |
| R4 | Reader | Ch 7–8 |
| R5 | Reader | E1–E3 |
| R6 | Reader | E4–E5 |
| R7 | Reader | E6–E8, App. A, C |
| R8 | Reader | App. B |
| M1 | Mathematics | Ch 1–4, B.1 |
| M2 | Mathematics | Ch 5–6, B.2–B.4 |
| M3 | Mathematics | Ch 7–8, B.5–B.8 |
| M4 | Mathematics | Ch 9, E1–E3 |
| M5 | Mathematics | E4–E8, B.9–B.10 |
| F | Figures, tables, lineage | whole document |
| L | PDF layout | whole document |
| S | Structure | whole document |



---

### Appendix R1

#### R1 findings: Contents, Preface, Notation at a glance, Part I (Chapters 1–2), NOTES lines 1–910

Reviewer scope: Dim 2 (chapter frame), Dim 5 (first-time reader), Dim 4 (focus), Dim 3 (local connections), Dim 1 (Preface set-up), Dim 8 (external claims), Notation at a glance. Whole range read in full. Math reported only where I tripped over it. All Ch 2 proofs (Lemma 2.6, Prop 2.7, Cor 2.8, Theory 2.9, Remark 2.10, Prop 2.12–2.13, Theory 2.14) and every Example A number were re-derived and are correct (see "Checked and fine").

**No Major candidates.** 15 Minor findings, ranked by importance. 0 challenges.

---

#### Minor

##### [R1-01] Ch 2 Key takeaway on policy iteration drops the exact-evaluation condition
- Location: Ch 2, Key takeaways, line 893: "Acting greedily on \(Q^\pi\) never lowers the value at any state, so policy iteration stops after finitely many improvements at an optimal policy"
- Dimension: 2 (takeaway stronger than text)
- Severity proposal: Minor
- Problem: Proposition 2.13 (line 841) is stated "with exact evaluation", and line 819 says that "With approximate evaluation the stop test may never pass". As written, the takeaway claims finite termination for policy iteration in general. That contradicts line 819, and it contradicts the next-but-one takeaway about approximate policy iteration.
- Fix: "Acting greedily on the exact \(Q^\pi\) never lowers the value at any state, so policy iteration with exact evaluation stops after finitely many improvements at an optimal policy; in Example A, improving the later decision changes which earlier action is better."
- Why it matters: a student who revises from the takeaways would think policy iteration always terminates, and that is false for the approximate evaluation used in every later chapter.

##### [R1-02] Ch 2 Key takeaway turns a sufficient condition for contraction into a necessary one
- Location: Ch 2, Key takeaways, line 894: "The contraction needs exact expectations and a table; sampled updates add noise and fitted functions need not contract"
- Dimension: 2
- Severity proposal: Minor
- Problem: Remark 2.11 (line 779) says "Exact expectations, bounded rewards, and \(\gamma<1\) are enough", which is a sufficient condition. It also says that fitted functions bring a projection that "need not be a sup-norm non-expansion", so the composition "need not contract". The takeaway turns this into a requirement ("needs ... a table"). That is false in general: a fitted family whose projection is a sup-norm non-expansion still contracts, which is exactly the exception the remark allows. Projected on-policy linear TD also contracts, in a different norm (Theory 4.2).
- Fix: "The contraction argument covers exact expectations over a table; sampled updates add noise, and fitted functions follow each backup with a projection that need not contract, which is where Part II starts."
- Why it matters: Chapter 4's message is "the contraction can fail", not "the contraction always fails". The takeaway primes the reader for the wrong one of the two.

##### [R1-03] Missing link: fitted Q-iteration and DQN are approximate value iteration, and Ch 2 already quantifies how their errors compound
- Location: Section 4.1, line 1468: "Each iteration regenerates the targets from the newly fitted estimator, so a regression error enters the next iteration's targets and compounds." Ch 2 counterparts: Algorithm 2.1 (value iteration), Corollary 2.8(b) (greedy loss \(2\gamma\varepsilon/(1-\gamma)\)), Theory 2.14 (\(2\gamma\varepsilon/(1-\gamma)^2\) for approximate iteration), and line 692: "in approximate policy iteration this loss also compounds across iterations".
- Dimension: 3 (connection missed)
- Severity proposal: Minor
- Problem: two passages rest on the same mechanism, an evaluation error that is amplified by the greedy step and compounds across iterations, but neither points to the other. FQI's update is \(\mathcal T^*\) applied to the current estimate and then regressed, that is, value iteration with a projection. The text never says so. Theory 2.14's "Why it matters" points forward to Theory 4.2, but nothing in Ch 4 points back to Algorithm 2.1, Corollary 2.8 or Theory 2.14.
- Evidence of search: `grep -n -i 'value iteration'` gives no hit between lines 910 and 2690. Later hits are only about PMD and policy iteration, and Appendix A. `grep -n -i 'approximate dynamic\|approximate value\|generalized policy iteration'` hits only lines 403, 692, 849, 851, 896, 902 (Ch 2) and 4482. References to `#alg-2-2` after line 910: only Appendix A (line 6566). References to `#theory-2-11` after line 910: only line 6566. References to `#cor-2-6a` after line 910: none.
- Fix: in Section 4.1, after "...and compounds.", add: "FQI is value iteration ([Algorithm 2.1](#alg-2-2)) with each sweep replaced by a sampled regression; [Corollary 2.8](#cor-2-6a) and [Theory 2.14](#theory-2-11) quantify, in the sup-norm, how such per-iteration errors are amplified by the greedy step and compound across iterations, and [Theory 4.2](#theory-4-2) explains why regression controls only a \(\nu\)-weighted error." (The fix sits in R? range Ch 4; flag for that reviewer.)
- Why it matters: this is the main-line bridge from exact dynamic programming to deep value-based RL. The reader should see DQN as Ch 2's algorithm with two approximations added, not as a new object.

##### [R1-04] Ch 1 guide question "How do episodic and continuing tasks fit into one return?" is answered only implicitly, and the \(\gamma=1\) episodic case used later is never set up
- Location: Ch 1 guide box, line 248. Definition 1.3, line 308: "It is represented by an absorbing terminal state that is never left and produces no further reward". Definition 1.1, line 280: "\(\gamma\in[0,1)\) discounts later rewards".
- Dimension: 2 (guide question) / 5 (first-time reader) / 3
- Severity proposal: Minor
- Problem: (a) The answer, that the infinite sum in Eq. (1.1) truncates at \(T\) because the absorbing state pays zero, is stated only in the Key takeaway (line 388) and never in the body. (b) Chapter 1 fixes \(\gamma<1\), yet several later passages use undiscounted bounded-length episodes:
  - E3.3 two-player convention, line 5005: "with \(\gamma=1\) and a bounded game length";
  - Definition E4.1 / line 5228: "Outputs are finite and undiscounted (\(\gamma=1\))";
  - E8.4 / E8.5, line 6461 and line 6521: "the argument of Remark 2.10 applies with \(\gamma=1\)". The uniqueness step of Remark 2.10 uses Proposition 2.7, a \(\gamma<1\) contraction, so at \(\gamma=1\) it needs a different argument.

  Chapter 1 never says when \(\gamma=1\) is admissible.
- Evidence of search: `grep -n 'gamma=1'` gives lines 5005, 5228, 6521. `grep -n -i undiscounted` gives lines 360, 2303, 5228, 6461. None is in Ch 1–2 except Remark 1.5's stopping reading.
- Fix: after Eq. (1.1)/(1.2), add: "For an episodic task the absorbing state pays zero, so the sum stops at \(j=T-t-1\); one formula covers both kinds of task. If every episode ends within a fixed number of steps, \(\gamma=1\) also gives finite returns; the extensions on games, sequence policies and GFlowNets (E3, E4, E8) use this undiscounted case, where backward induction over the bounded horizon replaces the contraction of [Section 2.4](#sec-2-4)." Optionally, add the same last clause to Remark 2.10.
- Why it matters: it answers the chapter's own guide question in the text. It also prevents a careful reader from thinking that E4/E8 violate Definition 1.1, and it gives Remark 2.10's later \(\gamma=1\) use a footing.

##### [R1-05] Definition 1.1's scope sentence covers continuous actions but not the large or continuous state spaces of Chapter 4 on
- Location: Definition 1.1, line 280: "Chapters 1–3 use this finite setting; later chapters state the additional conditions needed for continuous actions."
- Dimension: 5
- Severity proposal: Minor
- Problem: Section 4.1 (line 1424) introduces "large or continuous state spaces", but the MDP is never re-stated for non-finite \(\mathcal S\), with sums over \(s'\) becoming integrals against a kernel. The Notation table says "finite in Chapters 1–3" but is silent on what follows.
- Evidence of search: `grep -n -i 'continuous state\|general state space\|measurable\|infinite state'` gives only line 1424 and 4797.
- Fix: "Chapters 1–3 use this finite setting. From Chapter 4 on, states may be continuous, and from Chapter 5 on actions may be too; sums over \(s'\) and \(a\) then become integrals against the transition kernel and the policy density, rewards stay bounded, and each chapter states the further regularity it needs."
- Why it matters: PhD readers will ask which results of Ch 2 survive for continuous states. One sentence tells them that the definitions carry over and where the extra conditions are.

##### [R1-06] The Markov property is stated as a property of the kernel instead of the process
- Location: Section 1.1, line 292: "The kernel \(p(s',r\mid s,a)\) depends on the past only through \((s,a)\); this is the **Markov property**"
- Dimension: 5
- Severity proposal: Minor
- Problem: \(p\) is by definition a function of \((s,a)\), so the sentence is vacuous as written. The property is about the process: the conditional law of the next state and reward given the whole history equals \(p(\cdot,\cdot\mid S_t,A_t)\). This matters later, where "Markov state" is used substantively, for example the token-MDP state in Definition E4.1, world-model latent states, and POMDPs being out of scope.
- Fix: "Given the whole history \((S_0,A_0,R_1,\ldots,S_t,A_t)\), the next pair \((S_{t+1},R_{t+1})\) has law \(p(\cdot,\cdot\mid S_t,A_t)\): the past matters only through the current state and action. This is the **Markov property**, and such an \(S_t\) is a **Markov state**."
- Why it matters: this is the first rigorous definition a new student meets, and the proofs of Proposition 2.2 and Theory 2.9 invoke it ("By the Markov property and stationarity").

##### [R1-07] Preface common loop uses many undefined terms, with no "not needed yet" disclaimer
- Location: Preface, The common loop, lines 119–122: "(returns, TD targets, a critic)", "(a greedy choice, a gradient, a tilted target)", "(replay, delayed targets, trust regions, clipping)"; line 161: "softened by a KL penalty".
- Dimension: 5
- Severity proposal: Minor
- Problem: Chapter 1's guide box lists the common loop as a prerequisite, so a new reader is told to absorb it before Chapter 1. It names about ten mechanisms that are defined only in Chapters 3–6. The PMD paragraph has a disclaimer ("None of these methods needs to be familiar yet"); the loop has none. "KL" itself is first defined in Definition 6.1.
- Fix: after the sentence that ends "...collects again, with stabilizers (5) acting on evaluation and fitting.", add: "The examples in parentheses are defined in the chapters that introduce them; on a first reading only the five stage names matter." Optionally write "KL (Kullback–Leibler) penalty, a measure of policy change defined in [Section 6.1](#sec-6-1)" at line 161.
- Why it matters: it keeps a first-time reader from stalling on jargon in the first two pages.

##### [R1-08] \(P_\pi\), \(r_\pi\) and \(R_{\max}\) are used across the book but appear in neither notation table; \(P_\pi\) collides with \(P_\theta\)
- Location: Section 2.3, lines 538–544: "In vector form, \(\mathcal T^\pi V=r_\pi+\gamma P_\pi V\)". Definition 1.1, line 280: "\(\mathcal R\subset[-R_{\max},R_{\max}]\)".
- Dimension: Notation (6/5)
- Severity proposal: Minor
- Problem: \(P_\pi\) is used 23 times (Ch 2, Theory 4.2, Theory E3.1, Appendix B.1) and \(R_{\max}\) 11 times, including Theory 8.2. Neither is in Notation at a glance or Appendix A. Appendix A's row "\(P_\theta\): trajectory distribution under \(\pi_\theta\)" sits next to \(P_\pi\), the state-transition matrix. \(P_{\pi_\theta}\) and \(P_\theta\) therefore mean different objects, and nothing warns the reader.
- Evidence of search: `grep -c 'P_\\pi\|P_{\\pi'` gives 23; `grep -c 'R_{\\max}'` gives 11; neither symbol is in lines 192–228 or 6557–6596.
- Fix: add to Notation at a glance: "\(r_\pi\), \(P_\pi\) | Expected one-step reward vector and state-transition matrix under \(\pi\) | [Section 2.3](#sec-2-3)" and "\(R_{\max}\) | Bound on \(\lvert R_{t+1}\rvert\) | [Definition 1.1](#def-1-1)". In Appendix A's \(P_\theta\) row, add: "not to be confused with the state-transition matrix \(P_\pi\) of [Section 2.3](#sec-2-3)".
- Why it matters: the reader who meets \(P_\pi\) in Theory 4.2 or E3.1 has no table entry to look up.

##### [R1-09] Two unlisted overloads in Part I: \(\delta_{s_0}\) (point mass) and \(\mathbf 1\) ("constant table" and indicator)
- Location: Example A, line 364: "(so \(p_0=\delta_{s_0}\))", repeated at line 483. Lemma 2.6, line 562: "let \(\mathbf 1\) be the constant table". Theory 2.9, line 732: "\(\pi^*(a\mid s)=\mathbf 1\{a=m^*(s)\}\)".
- Dimension: Notation / 5
- Severity proposal: Minor
- Problem: \(\delta\) is reserved for the TD residual (Notation table, Appendix A \(\delta\) row), but Example A uses \(\delta_{s_0}\) for a Dirac mass, and Appendix A does not list that meaning. "The constant table" is ambiguous, since any \(c\mathbf 1\) is constant; what is meant is the all-ones table. Bold \(\mathbf 1\) is also the indicator in Theory 2.9, the eligibility traces (line 1145) and E1. Neither overload appears in Appendix A.
- Evidence of search: `grep -n 'delta_{s_0}'` gives only lines 364 and 483. `grep -n 'mathbf 1\\{'` gives lines 732, 1145, 1150, 2702, 3181, 4562, 4568, 4726.
- Fix: line 364, "(so \(p_0(s_0)=1\))"; line 483, "because \(p_0(s_0)=1\)". Line 562: "let \(\mathbf 1\) be the all-ones table". Add an Appendix A row: "\(\mathbf 1\), \(\mathbf 1\{\cdot\}\) | All-ones table or vector ([Lemma 2.6](#lem-2-5a)); indicator of an event ([Theory 2.9](#theory-2-7) onward)".
- Why it matters: these are small, but they occur in the first worked example and the first lemma, where a new reader calibrates notation.

##### [R1-10] Algorithm 2.2 box omits the iteration cap that the text says is required
- Location: line 819: "With approximate evaluation the stop test may never pass, so cap the number of iterations". Algorithm 2.2, step 1.1: "or approximately by iterating \(V\leftarrow\mathcal T^{\pi_k}V\) ... until successive iterates differ by at most a chosen tolerance".
- Dimension: 2 (algorithm box states "the complete update loop", Conventions line 181)
- Severity proposal: Minor
- Problem: the box explicitly allows approximate evaluation but loops "For \(k=0,1,2,\ldots\)" with no cap. The safeguard that the text demands is absent from the box that is supposed to be complete.
- Fix: in the Input line, add "maximum number of iterations \(K_{\max}\) (needed when evaluation is approximate)". Change step 1 to "For \(k=0,1,\ldots,K_{\max}-1\):", and add step 2: "If the loop ends without the stop test passing, return the last \(\pi_k\) and its estimated value; [Theory 2.14](#theory-2-11) bounds its loss."
- Why it matters: the box is what students implement, and they should not have to merge it with a prose caveat.

##### [R1-11] Typo in the proof of Theory 2.9: missing state argument
- Location: Theory 2.9, Proof, line 754: "therefore \(V^*=\max_aQ^*(s,a)\), which is [Eq. (2.2)]"
- Dimension: 6 (notation glitch; noticed in passing)
- Severity proposal: Minor
- Fix: "therefore \(V^*(s)=\max_aQ^*(s,a)\) at every \(s\), which is [Eq. (2.2)]"
- Why it matters: the left side is a function and the right side a number at \(s\), which trips a careful reader.

##### [R1-12] Preface prerequisites omit linear algebra
- Location: Preface, line 165: "The main text assumes probability, multivariable calculus, and gradient-based optimization"
- Dimension: 1/5
- Severity proposal: Minor
- Problem: Part I already uses matrix inverses, the induced \(\infty\)-norm and Neumann series (Lemma 2.6(c)). Later chapters use orthogonal projections and eigenvalues (Theory 4.2–4.3), Fisher matrices and conjugate gradient (Ch 6). The Banach fixed-point theorem is explained inline, so it is fine.
- Fix: "The main text assumes probability, linear algebra, multivariable calculus, and gradient-based optimization; ..."
- Why it matters: it lets the student self-assess accurately before starting.

##### [R1-13] Preface describes Appendix C only as an audit checklist; its evaluation section (C.4) has no pointer from the Preface
- Location: Preface, line 171: "[Appendix C](#appendix-c) turns the chapters' failure modes into an audit and debugging checklist."
- Dimension: 1
- Severity proposal: Minor
- Problem: DESIGN §2 says the former Part V's evaluation material now lives in Appendix C.4 ("Measuring performance and comparing training budgets", line 7346, anchor `sec-9-5`). The Preface's reading guide does not tell the reader where evaluation methodology is. C.4 is linked only from the C.2 table (line 7313).
- Evidence of search: `grep -n 'sec-9-5'` gives line 7313 (C.2 table) and its own anchor.
- Fix: "...turns the chapters' failure modes into an audit and debugging checklist, and [Appendix C.4](#sec-9-5) explains how to measure performance and compare methods fairly."
- Why it matters: PhD students will run experiments, so the one place that covers evaluation should be findable from the reading guide.

##### [R1-14] The conceptual-map caption says every italic line names a bottleneck, but Chapter 2's label names the starting regime
- Location: Preface figure caption, line 155: "The italic line under a chapter names the bottleneck it addresses, that is, the limitation handed forward by the previous chapter." Mermaid node C2: "model known: compute".
- Dimension: 1/7
- Severity proposal: Minor (low)
- Problem: Chapter 1 hands forward "credit assignment" (line 241), not "model known". Bottleneck item 1 in the Preface list ("Known model") is likewise a regime, not a limitation. The caption's rule therefore fails for its first instance.
- Fix: caption: "The italic line under a chapter names the bottleneck it addresses, that is, the limitation handed forward by the previous chapter (for Chapter 2, the starting regime of a known model)."
- Why it matters: the map is the reader's first picture of the main line, so its legend should hold for every node.

##### [R1-15] Layout: about half of PDF page 3 is blank before the conceptual map
- Location: PDF p. 3. Text ends at y≈360 of 792 after "Conceptual map. The map below follows the bottleneck list above. Section 9.2 draws the method-level lineage."; the map fills p. 4.
- Dimension: 9 (outside my assigned dims; reported because it is in my range)
- Severity proposal: Minor
- Problem: the tall top-to-bottom mermaid figure (`break-inside: avoid`) does not fit the remaining space and is pushed to p. 4, leaving a gap of about 55% of a page.
- Fix: either move the "Conceptual map" paragraph and figure after the "One improvement rule behind many methods" paragraph, so that text fills p. 3, or cap the figure height (`class="figure compact"`), or reduce `rankSpacing`. Then re-check pp. 3–5.
- Why it matters: it is the first content page a reader turns to, and the gap looks like an error.

---

#### Guide-box audit (Dim 2)

Chapter 1 questions, and where each is answered:
1. "What does a Markov decision process specify, and what is a policy?" Definition 1.1 and Definition 1.2. Answered.
2. "How do episodic and continuing tasks fit into one return?" Definition 1.3 and Eq. (1.1), but the explicit statement is only in a Key takeaway. Partly answered (R1-04).
3. "What objective does a policy optimize, and what does the discount factor mean?" Definition 1.4 and Remark 1.5. Answered.
4. "Why can a single action not be judged without the policy that follows it?" Example A, closing paragraph (line 383). Answered.

Chapter 1 prerequisites: probability, plus the common loop and the conventions. The common loop is used only by the "Loop stages" field, which is acceptable. No earlier section is used.

Chapter 2 questions:
1. Value definition and its equation: Definition 2.1 and Proposition 2.2. Answered.
2. Optimal values, and why deterministic stationary policies suffice: Definition 2.3 and Theory 2.9. Answered.
3. Why exact updates converge, and how fast: Proposition 2.7 (rate \(\gamma^k\); about \(1/(1-\gamma)\) sweeps per factor \(e\)). Answered.
4. When greedy improvement helps, and what evaluation error costs: Proposition 2.12, Proposition 2.13 and Theory 2.14. Answered.
5. Which bonuses leave the optimal policy unchanged: Remark 2.10. Answered.

Chapter 2 prerequisites: Chapter 1 and the common loop, both used (Section 1.2 in Definition 2.3, Eq. (1.2) in Proposition 2.2, the loop in Theory 2.14). No unlisted earlier section is used. Loop stages are consistent with the Preface stage names.

Chapter 2 has algorithm boxes without cards, as the Conventions intend ("From Chapter 3 on"). Steps are hierarchical. Both Theory blocks have Setting, Claim, Why it matters and Proof. Example A continuations are labeled correctly (lines 475, 592, 817).

Key takeaways checked one by one:
- Ch 1: all four are supported.
- Ch 2: bullets 1, 2, 3, 6 and 7 are supported; bullet 4 is overstated (R1-01) and bullet 5 is overstated (R1-02).

Further reading is present in both chapters.

#### Notation at a glance: "First defined" targets
I followed every row. Each target defines the symbol, or is its first defining use:
- \(d_{t+1}\) at line 1004;
- \(\delta_t\) and \(\lambda\) in Section 3.2;
- \(\alpha\) in Section 3.1;
- \(\mu\) in Definition 3.1;
- \(\rho\) at line 1313/1342; Section 3.1 uses the ratio unnamed;
- \(\epsilon\) in Section 3.3;
- \(\nu\) in Theory 4.2; its forward mention in Theory 2.14 carries a link;
- \(\mathcal D\) at line 1459;
- \(\phi\) and \(\bar\phi\) in Sections 4.1 and 4.2;
- \(n_\theta\) in Proposition 6.9;
- \(\omega_\gamma^\pi\) in Definition 5.1;
- \(D_{\mathrm{KL}}\) and \(\mathcal H\) in Definition 6.1;
- \(q_{\mathrm{ref}}, U, \eta, Z\) in Proposition 6.2;
- \(\alpha_{\mathrm{ent}}\) in Definition 7.3;
- \(\pi_{\mathrm{ref}},\beta,U_k,\eta_k,\ell_{\mathrm{proj}}\) in Eq. (8.1);
- \(\pi_k\) in Algorithm 2.2;
- \(\pi^*\) in Theory 2.9;
- \(J(\theta)\) is written in the Definition 1.4 row but defined at line 1841. The row is acceptable.

No symbol in Part I is used before its definition apart from the deliberate, linked forward uses (\(A^*\) in 2.1, \(V^*\) in Proposition 2.7). Gaps: R1-08 and R1-09.

#### Checked and fine
- Example A numbers:
  - \(Q^\pi(s_1,\cdot)=(0,2)\), \(V^\pi(s_1)=1\), \(Q^\pi(s_0,\mathrm{go})=0.9\), \(V^\pi(s_0)=0.95\), \(A^\pi(s_0,\mathrm{go})=-0.05\);
  - the DP table (0.5, 1) → (0.95, 1) and (1, 2) → (1.8, 2);
  - policy-iteration trace (stop, try) → (go, try);
  - Figure 1.2 labels in `figures/src/F4_example_a_tree.py` match the text.
- Lemma 2.6 (a)–(c), including the Neumann-series argument.
- Proposition 2.7, including "at most about \(1/(1-\gamma)\)" sweeps per factor \(e\), since \(\ln(1/\gamma)\ge1-\gamma\).
- Corollary 2.8(a) and (b), and Algorithm 2.1's stop threshold \(\epsilon_{\mathrm{tol}}(1-\gamma)/\gamma\) giving \(\|V_K-V^*\|\le\epsilon_{\mathrm{tol}}\).
- Theory 2.9 proof: no circularity with Proposition 2.4 or Proposition 2.7.
- Remark 2.10: \(Q'^*=Q^*-\Phi\), and the telescoping to \(-\Phi(S_0)\) with bounded \(\Phi\).
- Proposition 2.12 and Eq. (2.6).
- Proposition 2.13: strictness from the first inequality of Eq. (2.6); tie handling through the stop test.
- Theory 2.14: chain constant \(c=2\gamma\varepsilon\), the \(c/(1-\gamma)\) step, and the final \(2\gamma\varepsilon/(1-\gamma)^2\approx2\times10^4\) at \(\gamma=0.99\).
- Remark 1.5's stopping reading is linked from Section 5.1 (line 1837) and Section 5.4 (line 2175), so the DESIGN "discounting and \(\lambda\) as geometric stopping" thread is present.
- The improvement argument of Section 2.5 is linked back from 6.2 (line 2447), 7.3 (Proposition 7.5 proof) and 8.2 (line 3811, which cites Proposition 2.12).
- Reading route: every section it cites covers the topic named (IS identity in 3.1, maximization bias in 3.3, deadly triad in 4.1, Example B in 4.4).
- Section 9.3 does tabulate per-method choices, with loop stages regrouped into its columns.
- The Preface bottleneck list, chapter openers (Ch 1 → credit assignment → Ch 2; Ch 2 → model + table → Ch 3/4), the conceptual map, and the extension dependencies (E5 and E8 on E4) agree with DESIGN §2 and the Optional-extensions list.
- Dim 8: the four references in Part I (Bellman 1957; Bertsekas and Tsitsiklis 1996; Sutton and Barto 2018, chs. 1, 3, 4; Ng et al. 1999) are described accurately and no more strongly than the sources.
- Dim 4: no color comparisons, history or anecdotes in the range. The only asides (statistical-bootstrap disambiguation; "a simulator does not make a method model-based") are one clause each and serve the definitions.
- Ambiguous "this/above": scanned every occurrence in lines 232–910; all have a clear referent.
- No "step x.y" citation in Part I needs checking (none occur).

#### What works well
- The Ch 2 proof architecture: the Bellman-operator lemma (monotonicity, constant shift, closed form) feeds the contraction, the stopping rule, the greedy loss and the approximate-PI bound. Each proof is short and self-contained, and line 692 explains why the exponent goes from \(1\) to \(2\).
- Example A is computed by hand at every stage (values, DP sweeps, policy iteration), and the "improving the later decision changes the earlier one" point lands concretely.
- The openers name the hand-forward bottleneck explicitly (Ch 1: credit assignment; Ch 2: the model and the table), so the main line is visible from the first page.
- Remark 2.11 and Theory 2.14's "Why it matters" state exactly where Ch 2's guarantees stop applying, and point forward to the chapters where they fail.
- The Preface reading route is precise, section by section, and correct.


---

### Appendix R2

#### R2 findings: NOTES lines 911–1762 (Part II intro, Chapter 3, Chapter 4)

Reviewer scope: dims 1, 2, 3, 4, 5, 8 (math only if obvious). The whole range was read in full. Line numbers refer to NOTES (`reinforcement_learning_foundations_and_evolution.md`).

**Result: 0 Major candidates, 13 Minor, 0 Challenges.**

---

#### Frame maps (evidence for dim 2)

##### Guide-box questions and where the text answers them

| Ch | Question (abridged) | Answered at |
|---|---|---|
| 3 | How is a backup estimated from samples; why does bootstrapping from a wrong estimate converge? | 1030 "Design choice: sample the Bellman backup"; Theory 3.3 (1059–1075) |
| 3 | What does a complete return, one-step target, or λ-mixture gain or lose? | 949 (MC), 1026 (TD), 1104 (λ) |
| 3 | SARSA vs Q-learning; why does the max bias upward? | 1194–1221; Theory 3.6 (1267–1289) |
| 3 | When can data from another policy be reused? | Section 3.4: Def 3.7, Prop 3.8, Example 3.9 (1298–1378) |
| 4 | What does a gradient update mean when the target depends on the parameters? | 1438 frozen-target convention; Def 4.1 (1453) |
| 4 | What does on-policy linear TD converge to; why can the triad diverge? | Theory 4.2, Theory 4.3, 1550 |
| 4 | What do replay and the target network fix, and not fix? | 1571–1573; Limits 1647 |
| 4 | How does Double DQN reduce overestimation; why does continuous control defeat greedy selection? | 4.3 (1661–1720); 4.4 (1726–1739) |

All eight are answered.

##### Prerequisites against links (`](#` dump of each chapter)

- **Ch 3.** Lists 2.3, 2.4, 2.5 and Example A. The text links `eq-2-1` (Section 2.1), `eq-2-2` (Section 2.2), `eq-2-3` and `sec-2-3` (Section 2.3) and `example-a`. `sec-2-4` and `sec-2-5` occur only in the guide box. The content of 2.4 and 2.5 is used implicitly (see R2-M1).
- **Ch 4.** Lists 2.3, 2.4, 3.2, 3.3, 3.4 and Theory 3.6. The text links `sec-2-3`, `sec-3-2` / `time-limit-convention`, `sec-3-3`, `sec-3-4` / `coverage-counterexample` and `maximization-bias`. `sec-2-4` occurs only in the guide box, but the contraction is used in Theory 4.2. Appendix B.1 is cited, which is fine because appendices are not prerequisites. The list is acceptable.

---

#### Major

None.

---

#### Minor (ranked by importance)

##### [R2-M1] Chapter 3 prerequisites omit Sections 2.1–2.2 that the text cites, and Sections 2.4–2.5 are listed but never linked in the text
- **Location.** Ch 3 guide box, line 930: "**Prerequisites:** [Section 2.3](#sec-2-3), [Section 2.4](#sec-2-4), [Section 2.5](#sec-2-5), [Example A](#example-a)."
- **Dimension.** 2 (chapter frame).
- **Severity proposal.** Minor.
- **Problem.**
  - Section 3.3 line 1194 cites "the second lines of [Eq. (2.1)] and [Eq. (2.2)]". Eq. (2.1) is in Section 2.1 (line 457) and Eq. (2.2) in Section 2.2 (line 506). Q-learning's target \(Q^*\) is defined in 2.2 (Definition 2.3).
  - Neither 2.1 nor 2.2 is listed. Chapter 5's guide box, by contrast, lists "[Section 2.1] (values, advantages, Example A)".
  - Conversely, `sec-2-4` and `sec-2-5` are linked only in the guide box. The text uses their content without a link:
    - the γ-contraction in the proof of Theory 3.3 (line 1073: "fixed point of the \(\gamma\)-contraction \(\mathcal T^\pi\)"), which is Proposition 2.7;
    - policy improvement in Monte Carlo control (line 951: "alternates those estimates with policy improvement"), which is Proposition 2.12;
    - the greedy optimal policy behind Q-learning, which is Theory 2.9.
- **Fix.**
  - Replace the prerequisite line with: "**Prerequisites:** [Sections 2.1](#sec-2-1)–[2.3](#sec-2-3) (values, Bellman equations and operators, [Example A](#example-a)), [Section 2.4](#sec-2-4) (contraction, [Proposition 2.7](#prop-2-6); greedy optimal policies, [Theory 2.9](#theory-2-7)), [Section 2.5](#sec-2-5) (policy improvement, [Proposition 2.12](#prop-2-9))."
  - Add the corresponding links in the text:
    - line 1073: "the \(\gamma\)-contraction \(\mathcal T^\pi\) ([Proposition 2.7](#prop-2-6))";
    - line 951: "with policy improvement ([Proposition 2.12](#prop-2-9))".
- **Why it matters.** A student who skims Ch 2 uses the guide box to decide what to revisit. Here it points at sections whose use is invisible and omits two that the text actually needs.
- **Evidence of search.** Link dump for lines 915–1396: `sec-2-4` 1 hit, `sec-2-5` 1 hit, both on line 930. `prop-2-6`, `prop-2-9` and `theory-2-7` have 0 hits in that range.

##### [R2-M2] Off-policy basics are stated in full two or three times across 3.1, 3.3 and 3.4
- **Location.**
  - (a) Coverage. 3.1, line 986: "The proviso in [Eq. (3.1)](#eq-3-1) is a requirement on the data: reweighting cannot recover actions the behavior policy never takes." Definition 3.7, line 1307: "it is a requirement on the data: reweighting observations cannot recover consequences outside the support of what was observed." Line 1340 says it a third time: "Had \(\mu\) never chosen try, no reweighting of its returns could reveal".
  - (b) Example A importance-sampling case. Line 984: "ratios \(0\) for pass and \(2\) for try, so the reweighted mean return is \(2=V^{\pi_{\mathrm{try}}}(s_1)\)". It is redone at 1326–1340: "[Section 3.1] quoted the case of a uniform behavior policy … Written out".
  - (c) Off-policy without ratios. The full argument is at line 1221: "The update conditions on the stored pair \((s_t,a_t)\), and the environment draws the reward and next state from the same kernel". It is repeated as Proposition 3.8(b) and its proof (1314, 1317), and a third time more briefly at 1572.
  - (d) Ratio-product variance. Line 988: "whose variance can grow exponentially with the horizon". Line 1313: "which compounds along a trajectory". Line 1351: "The variance of such products can grow exponentially with the horizon".
- **Dimension.** 3 (restatement).
- **Severity proposal.** Minor.
- **Problem.** DESIGN §4 asks for one full statement with pointers elsewhere. Section 3.4 is the home of coverage and data reuse. Sections 3.1 and 3.3 pre-state its content in full, and 3.4 then states it again. This looks like a seam from folding the old Part V into 3.4.
- **Fix.**
  - (a) Replace lines 986 and 988 by one pointer: "The proviso is a requirement on the data, and correcting a complete return multiplies one ratio per later decision; [Section 3.4](#sec-3-4) develops both (coverage, [Definition 3.7](#def-9-1); ratio products and their variance). Because Monte Carlo waits for complete episodes, the next section turns to updates that learn mid-episode."
  - (b) Keep line 984 as the one-line numeric check. Shorten 1326–1340 to the displayed computation, without re-quoting the case. Alternatively, drop 984 and keep the 3.4 version; keep one or the other, not both.
  - (c) Shorten line 1221 after "yet its one-step update needs no action importance ratio" to: "the reason, that the environment draws \((r,s')\) from \(p(\cdot\mid s_t,a_t)\) however \(a_t\) was chosen, is route (b) of [Proposition 3.8](#prop-9-2)."
  - (d) Let 1351 carry the variance statement. Make 1313's parenthesis "(see the ratio products below)" the only other mention.
- **Why it matters.** The reader meets the same three sentences two or three times in 30 lines and cannot tell what is new in 3.4. Pointers would make 3.4 visibly the place where data reuse is settled.

##### [R2-M3] Fitted Q-iteration is never connected in the text to offline RL or to the approximate-iteration error bound
- **Location.** Section 4.1, line 1469: "Each iteration regenerates the targets from the newly fitted estimator, so a regression error enters the next iteration's targets and compounds." Line 1471: "FQI as defined here reuses one fixed batch across these iterations".
- **Dimension.** 3 (missing connection).
- **Severity proposal.** Minor.
- **Problem.**
  - FQI on a fixed batch is the basic offline value method. Its \(\max_{a'}\) queries actions the batch may not contain (route (c) of Proposition 3.8).
  - Figure 9.4 (line 4324) says "The offline methods fan out from fitted Q-iteration, because each repairs the same failure". The prose never makes the link: neither 4.1 nor E2.1 mentions FQI in connection with offline RL.
  - Separately, "a regression error … compounds" is the phenomenon that Theory 2.14 and Corollary 2.8 quantify. The Preface asks readers to study that approximate-iteration bound closely, yet FQI never points to it.
- **Fix.** After line 1471, add: "Because its batch is fixed, FQI is also the basic offline value method; its maximization queries actions the batch may not contain (route (c) of [Proposition 3.8](#prop-9-2)), the failure that the optional [Section E2.1](#sec-9-2) takes up. How per-iteration errors accumulate is quantified for approximate policy iteration in [Theory 2.14](#theory-2-11)." Optionally, in E2.1's table row "Support-constrained policy", add "(FQI, [Section 4.1](#fitted-q-iteration), with the actor restricted)".
- **Why it matters.** Without this sentence, Figure 9.4 draws an edge (FQI → BCQ, CQL, IQL, …) that the text never explains, and the error-amplification theory of Ch 2 is never applied to the method it was built for.
- **Evidence of search.**
  - `grep -n -i 'fitted q\|FQI\|fitted-q'` finds hits only at 216, 1457–1611, 1752–1753, the Figure 9.1/9.4 mermaid lines (4252–4318), 4324 (caption), 4433 (table) and 6580. There is none in E2.1's prose (4666–4705).
  - `theory-2-11)` is linked only at 412, 582, 692, 819 and 901, none of them in Ch 4.

##### [R2-M4] Proposition 3.8(b) bundles an unproved forward claim about AWR and uses "critic" before it is defined
- **Location.** Section 3.4, Proposition 3.8(b), line 1314: "A loss that weights stored actions by a function of the stored transition or of \(\mu\)'s return from it, as AWR does ([Section 8.4](#sec-8-4)), likewise needs no ratio; it targets an improvement of \(\mu\), not of \(\pi\)." The same bullet has "a maximum or a \(\pi\)-average of the current critic at \(s'\)". Line 1319 has "Critic targets of later actor–critic methods".
- **Dimension.** 5 (first-time reader). Secondarily 6 (claim stronger than its proof).
- **Severity proposal.** Minor.
- **Problem.**
  - The proof of (b) (line 1317, "(b) is the Markov property") covers only the Bellman-target statement. The AWR statement, about which policy a weighted maximum-likelihood fit improves, is a different claim that is not proved here and cannot be followed before Chapter 8.
  - "Critic" first occurs at 1285, 1314 and 1319, but it is defined only in 4.4 (line 1726, bold "**critic**") and again at 1786.
  - The result is an overloaded proposition bullet.
- **Fix.**
  - In (b), replace "of the current critic at \(s'\)" with "of the current action-value estimate \(\widehat Q(s',\cdot)\)". Delete the AWR sentence from the proposition.
  - Append to the paragraph after the proof (line 1319): "Route (b) also covers losses that weight stored actions by a function of the stored transition, as AWR does ([Section 8.4](#sec-8-4)); such a loss needs no ratio but improves on \(\mu\), not on \(\pi\)."
  - At line 1319, replace "Critic targets of later actor–critic methods" with "The value targets of the later actor–critic methods ([Chapter 7](#sec-7))".
- **Why it matters.** A proposition should state only what its proof shows. A new reader stalls on "AWR" and "critic" inside a formal statement in Chapter 3.
- **Evidence of search.** `awk 'NR<1800 && /critic/'` gives 1285, 1314, 1319, 1726 and 1730. The definition is the bold "**critic**" at 1726.

##### [R2-M5] DQN error clipping is described in a way that invites a known implementation error
- **Location.** Section 4.2, line 1601: "the 2015 agent clipped the error \(y-Q\) to \([-1,1]\), equivalent to a Huber loss, and used RMSProp."
- **Dimension.** 5 (step that cannot be followed). Also 8 (faithfulness to source).
- **Severity proposal.** Minor.
- **Problem.**
  - Mnih et al. (2015) clip the error term in the *update* (the gradient). Doing so equals the gradient of a Huber loss with threshold 1.
  - Read literally, "clipped the error \(y-Q\)" suggests clipping inside the squared loss. That gives zero gradient for large errors, the opposite of a Huber loss, and is a well-known DQN implementation mistake.
  - "Huber loss" is used without definition here (it is next mentioned for QR-DQN in E1). "Used RMSProp" serves no argument.
- **Fix.** Replace the sentence with: "The squared loss is the conceptual form: the 2015 agent clipped the error term \(y-Q\) *in the gradient* to \([-1,1]\), which is the gradient of the Huber loss (quadratic for \(|y-Q|\le1\), linear beyond); clipping the error inside the squared loss would instead zero the gradient of large errors."
- **Why it matters.** Students implement DQN from these notes. The current wording reads as an instruction to do the wrong thing.

##### [R2-M6] The "Soft maxima" paragraph uses an undefined η and justifies the extension by a property the shown proof does not use
- **Location.** Section 3.3, line 1291: "Part (i) uses only the convexity of the maximum, so it extends to smooth maxima such as the soft value \(\eta\log\sum_a e^{\widehat Q(s,a)/\eta}\) used in later chapters."
- **Dimension.** 5 (symbol before definition; step that cannot be followed).
- **Severity proposal.** Minor.
- **Problem.**
  - The first body occurrence of `\eta` is this line. It is next used at Proposition 6.2 (line 2373), about 1,100 lines later, and is not defined here.
  - The proof of Theory 3.6(i) (line 1287) uses domination ("\(\max_a\widehat Q\ge\widehat Q(s,a')\) for every fixed \(a'\)"), not convexity, so "uses only the convexity" does not match the argument the reader has just seen. The extension to log-sum-exp needs Jensen's inequality.
  - "Used in later chapters" has no link.
- **Fix.** Replace with: "Part (i) is also Jensen's inequality for the convex function \(\max\), so it holds for any convex smooth maximum, such as the soft value \(\eta\log\sum_a e^{\widehat Q(s,a)/\eta}\) with temperature \(\eta>0\) of SAC ([Section 7.3](#sec-7-3)): \(\mathbb E[\eta\log\sum_a e^{\widehat Q/\eta}]\ge\eta\log\sum_a e^{Q_{\mathrm{true}}/\eta}\)."
- **Why it matters.** The paragraph is the Ch 3 endpoint of the maximization-bias thread (DESIGN §4). As written, a first-time reader can neither parse the symbol nor see why the extension holds.
- **Evidence of search.** `awk 'NR>232 && /\\eta/'` first hits 1291, then 2373.

##### [R2-M7] Some Key takeaways are stronger than, or diverge from, the text
- **Location.** Ch 3 Key takeaways, lines 1383, 1385 and 1386; Ch 4 Key takeaways, line 1748.
- **Dimension.** 2 (takeaways no stronger than the text).
- **Severity proposal.** Minor.
- **Problem and fix.**
  - **Line 1383.** "converges … because the sampled target has the exact Bellman backup as its mean and decaying steps average out the noise". This omits the γ-contraction of \(\mathcal T^\pi\), which is what makes the wrong estimate get forgotten (proof of Theory 3.3, line 1073). New: "Tabular TD(0) converges even though its target uses an inaccurate estimate: the sampled target's mean is the backup of the \(\gamma\)-contraction \(\mathcal T^\pi\), and Robbins–Monro steps average out the noise ([Theory 3.3](#theory-3-3))."
  - **Line 1385.** "Q-learning converges to \(Q^*\) under infinite visitation" drops the step-size condition of Theory 3.5. New: "… converges to \(Q^*\) when every pair is updated infinitely often with Robbins–Monro steps …".
  - **Line 1386.** "a target conditioned on the stored action (one-step Q-learning, no ratio), or a queried action (relies on generalization, so needs coverage)". This files Q-learning under route (b) only, whereas line 1319 says "the maximization in Q-learning also queries actions by route (c), which is why replay still needs coverage". A reader of the takeaway concludes that Q-learning needs no coverage. New: "… a target conditioned on the stored action (Expected SARSA, or the Q-learning target at the stored pair; no ratio), or a queried action (the maximization inside the Q-learning target; relies on generalization, so needs coverage)."
  - **Line 1748.** "\(\arg\max_aQ_\phi(s,a)\) is a nonconvex optimization at every use". Line 1726 says "a separate, generally nonconvex optimization problem". New: "is a separate, generally nonconvex optimization at every use".
- **Why it matters.** Students review from the takeaways. Line 1386 in particular contradicts a caveat the text makes explicitly.

##### [R2-M8] "Stated fitting interval" in the frozen-target convention is unclear at first use
- **Location.** Section 4.1, line 1438: "The target is a constant over its stated fitting interval, a pseudo-label that is not differentiated."
- **Dimension.** 5 (ambiguous phrase).
- **Severity proposal.** Minor.
- **Problem.**
  - At this point only the one-sample update exists, and no "fitting interval" has been stated.
  - The convention is reused from 5.3, 7.x and Appendix B (`frozen-target-convention` is linked at 2199, 2997 and 6618), so its first statement should name the three cases.
- **Fix.** Replace with: "The target is held constant while \(\phi\) is fitted to it (for one gradient step in [Eq. (4.1)](#eq-4-1), for one full regression in fitted Q-iteration below, and for one refresh period of the target network in DQN, [Section 4.2](#sec-4-2)); it is a pseudo-label that is not differentiated."
- **Why it matters.** Later chapters point back here when they say a target is frozen, so the reader needs the full meaning at this point.

##### [R2-M9] Double DQN and TD3 rest on the same failure, but the link is missing in both directions (cross-range)
- **Location.**
  - Section 4.3 Limits, line 1720: "The target network is a delayed copy of the online network, so the selecting and scoring estimates stay correlated and some bias remains."
  - Section 7.2, line 3126 (outside R2's range): "Double DQN's decoupling of selection from evaluation helps little here, because the slowly averaged target critic and the slowly changing actor leave the current and target critics nearly identical."
- **Dimension.** 3 (missing connection).
- **Severity proposal.** Minor.
- **Problem.** TD3's justification for the clipped minimum is exactly the correlation limit of 4.3 / Theory 4.4. Line 3126 names Double DQN without a link, and 4.3 does not point forward to 7.2.
- **Fix.**
  - At line 3126, make "Double DQN's decoupling" read "Double DQN's decoupling ([Section 4.3](#sec-4-3))".
  - At the end of the first two sentences of line 1720, add: "In continuous control the correlation is stronger still, which is why TD3 replaces decoupling by a minimum over two critics ([Section 7.2](#sec-7-2))."
  - For the orchestrator: the 3126 edit is in Ch 7's range, so dedupe with that reviewer.
- **Why it matters.** It shows the reader that TD3's minimum is a repair of a limit already seen, which is the bottleneck logic of the notes.
- **Evidence of search.** `theory-4-4)` is linked only at 1661. `sec-4-3)` is linked at 167, 1647, 4262, 4432, 4450 and 7311, none of them in 3114–3222. Range 3114–3222 has no `sec-4-3`.

##### [R2-M10] The λ-return weights have no pointer to the geometric-stopping thread
- **Location.** Section 3.2, line 1096: "the **\(\lambda\)-return** … a geometric mixture of all \(n\)-step targets".
- **Dimension.** 3 (DESIGN §4 thread "Discounting and λ can both be read as geometric stopping").
- **Severity proposal.** Minor (low).
- **Problem.**
  - The thread is realized only in 5.4 (line 2175, "The weights are also a stopping law … in the manner of the stopping reading of discounting in [Remark 1.5]").
  - Section 3.2, where the weights \((1-\lambda)\lambda^{n-1}\) and the \((\gamma\lambda)^j\) of Eq. (3.4) are introduced, has no pointer to 5.4 or to Remark 1.5.
- **Fix.** After "how the weights \((1-\lambda)\lambda^{n-1}\) spread over \(n\)" (line 1104), add: "These weights are the law of a geometric stopping time, like discounting in [Remark 1.5](#rem-1-5); [Section 5.4](#sec-5-4) uses this reading to explain the factor \((\gamma\lambda)^j\)."
- **Why it matters.** The reader meets λ first here. The stopping reading explains at once why the residual weights are \((\gamma\lambda)^j\).
- **Evidence of search.** `rem-1-5)` is linked at 1782 and 2175 only. `grep -i 'stopping'` in 911–1762 finds only line 1120 ("stopping at termination").

##### [R2-M11] Notation: θ arrives unannounced, and three local overloads are unflagged
- **Location and problem.**
  - **(a) θ.** Section 4.4, line 1731: "learn an **actor** \(m_\theta(s)\in\mathcal A\)". This is the first occurrence of \(\theta\) in the body (`awk 'NR>232 && NR<1740 && /\\theta/'` gives 1731 and 1733 only). It is not introduced as the actor's parameters, and Notation at a glance lists \(\theta\) as first defined in "Chapter 5".
  - **(b) π as a number.** Theory 3.6(ii), line 1277: "the overestimate is \(\sigma_e/\sqrt\pi\)". Here \(\pi\) is the circle constant, while everywhere else it is the policy. A first-time reader can pause on this.
  - **(c) x two ways.** Theory 4.2 Setting, line 1483: "rows \(x(s)^\top\)" and, in the same sentence, "\(\|x\|_\nu:=(x^\top D_\nu x)^{1/2}\)". This uses \(x\) both as the feature map and as a generic vector.
  - **(d) e two ways.** The trace \(e_t(s)\) (line 1141) and the errors \(e_a\) (line 1269) share a letter in the same chapter, and Appendix A has no row for \(e\).
- **Dimension.** 6 (notation) / 5.
- **Severity proposal.** Minor (low).
- **Fix.**
  - (a) "learn an **actor** \(m_\theta(s)\in\mathcal A\) with parameters \(\theta\)". In Notation at a glance, change the \(\theta\) row's "First defined" to "[Section 4.4](#sec-4-4)", or leave it and rely on line 1786.
  - (b) Write "\(\sigma_e/\sqrt{\pi}\) (with \(\pi\approx3.14\) here)" at its first occurrence.
  - (c) Write \(\|v\|_\nu:=(v^\top D_\nu v)^{1/2}\).
  - (d) Add a one-line \(e\) row to Appendix A (renaming is harder, because \(z\) and \(\varepsilon\) are already overloaded): "\(e_t(s)\): eligibility trace ([Section 3.2](#sec-3-2)); \(e_a\), \(e_j\): estimation errors ([Theory 3.6](#theory-3-6), [Theory 7.2](#theory-7-2))".
- **Why it matters.** These are small, but each one makes a careful reader stop to resolve a symbol.

##### [R2-M12] An ambiguous "above" points 150 lines back
- **Location.** Section 3.2 Limits, line 1178: "keeping only the go transitions of the Example A comparison above would estimate \(Q^\pi(s_0,\mathrm{go})=0.9\), not \(V^\pi(s_0)=0.95\)".
- **Dimension.** 5 (ambiguous reference).
- **Severity proposal.** Minor (low).
- **Problem.** The referent is the Example A paragraph at line 1032. Between the two lie Algorithm 3.1, the truncation paragraph, Theory 3.3, the multistep returns, Figure 3.1, Proposition 3.4, the eligibility traces and Algorithm 3.2. Line 1178 also does not say why \(0.95\) is the right value, namely that the uniform policy at \(s_0\) averages stop (1) and go (0.9).
- **Fix.** "keeping only the go transitions of the Example A comparison earlier in this section (complete return versus one-step bootstrap) would estimate \(Q^\pi(s_0,\mathrm{go})=0.9\), not \(V^\pi(s_0)=\tfrac12(1)+\tfrac12(0.9)=0.95\)".
- **Why it matters.** It makes the Limits sentence checkable without searching back.

##### [R2-M13] Section 3.1 is the only learning method in Part II without an algorithm card
- **Location.** Section 3.1, line 940: "#### 3.1 Monte Carlo learning: complete sampled returns". The section opens directly with "**Data, targets, and updates.**".
- **Dimension.** 2 (frame consistency).
- **Severity proposal.** Minor (low).
- **Problem.**
  - The Conventions (line 181) say: "From Chapter 3 on, a blockquote card opens each algorithm section".
  - Cards open 3.2, 3.3, 4.2, 4.3, 5.2 (REINFORCE, also a Monte Carlo method), 5.3, 5.4 and so on. Section 3.1 presents MC evaluation, MC control and an update rule, and the TD card names it as the predecessor ("Fixes: … Monte Carlo's delayed, high-variance feedback"), yet it has neither a card nor a box.
  - Concept sections (3.4, 4.1, 4.4, 5.1, 6.1, …) legitimately lack cards, but 3.1 is a method section.
- **Fix.** Add a short card after the heading:

  > **Monte Carlo evaluation and control** ([Sutton and Barto, 2018, Chapter 5](#ref-sutton-barto-2018))
  >
  > - **Fixes:** dynamic programming's need for the model \(p\).
  > - **Idea:** average complete sampled returns; alternate with \(\epsilon\)-greedy improvement for control.
  > - **Data:** on-policy complete episodes (off-policy with importance ratios).
  > - **Cost:** feedback only at episode end; high variance; episodic tasks only.
  > - **Knobs:** step size \(\alpha\), first- or every-visit, \(\epsilon\).

  Alternatively, state in the Conventions that 3.1 is treated as background.
- **Why it matters.** It keeps the card chain unbroken. Every card's "Fixes" field then names a predecessor that itself has a card.

---

#### Challenges to decisions

None.

---

#### Not reported (deliberately)

- Retrace/V-trace formulas, batch-TD certainty equivalence, gradient-TD/emphatic pointers and TD(λ) are kept per DESIGN §5.
- The Rainbow and Double DQN result sentences at 1720 are phrased as the authors' claims, and Rainbow is a Figure 9.1 node that needs a text anchor. QT-Opt and NAF (1728, 1730) describe mechanisms; NAF ties to Example B.
- Mnih et al. 2013 is an arXiv-only reference (line 7775). The notes contain no "preprint" wording anywhere (0 hits), so preprint marking seems to be implicit (arXiv-only versus "Published at …"). This is for the orchestrator or references reviewer to judge globally.

---

#### Checked and fine

- **Ch 2 → Ch 3 handoff.** Ch 2 ends with "needs the model \(p\) and a table" (886) and "where Part II starts" (894). The Ch 3 opener (919) removes the model and keeps the table, then hands the table to Ch 4.
- **Ch 3 → Ch 4 handoff.** Line 1378, "generalizing across inputs requires a shared representation", leads to the Ch 4 opener (1401).
- **Section 4.4 → Ch 5 handoff.** Section 4.4 lists four responses, ending with the explicit actor. The Ch 5 opener (1771) picks up "the route that Section 4.4 lists last", and 1786–1790 explain why Ch 5 starts with stochastic actors and Ch 7 returns to \(m_\theta\). The Part II intro (913) matches.
- **Placement.** Topics sit in the right Part: data reuse in 3.4 matches DESIGN §2, and Example B is introduced in 4.4, where continuous actions arise.
- **Algorithm cards.** The cards of 3.2, 3.3, 4.2 and 4.3 have all six fields: method and origin, Fixes, Idea, Data, Cost, Knobs.
- **Algorithm boxes.** Algorithms 3.1, 3.2, 3.3, 4.1 and 4.2 use hierarchical steps.
- **Step citations.** "skip steps 2.3–2.5" (1626) and "step 2.3 replaced by" (1714) point to the right steps. "Appendix B.1, step 5" and "steps 2 and 5" (1546, 1550) match Remark B.1.3, steps 2 and 5.
- **Theory blocks.** Theories 3.3, 3.5, 3.6, 4.2, 4.3 and 4.4 all have Setting, Claim, Why it matters and Proof.
- **Example A continuations.** The continuations in Ch 3 (955, 984, 1032, 1178, 1241, 1326) agree with the Example A table (line 362): \(V(s_1)=1\), \(Q(s_1,\mathrm{try})=2\), \(Q(s_0,\mathrm{go})=0.9\), \(V(s_0)=0.95\) and the SARSA target 0 or 1.8.
- **Example B.** Example B (1739) is correct: \(r(0)=-1\) with peaks at \(\pm1\). Its forward links to 7.1, 7.3 and Ch 8 are present. Ch 4 has no Example A, which is consistent with its prerequisites.
- **Thread: maximization bias.** Theory 3.6 is linked from 4.3 (1661, 1677), 7.2, E2, E4.2 and C.4 (hits at 3124, 3177, 4660, 4844, 4946, 5352 and 7354). Theory 3.6 itself points to Theory 7.2 and 8.4.
- **Thread: coverage.** Definition 3.7 and Example 3.9 are linked from E2.1 (4668 onward), E4.3 (5513) and E6 (5976, 5982, 6026). Line 1378 links out to E2.1 and E2.3.
- **Thread: truncated IS and V-trace.** Section E5.3 (5834) points back to V-trace in 3.4.
- **Thread: λ and stopping.** The λ reading is present at 5.4 (2175); the missing pointer in 3.2 is R2-M10.
- **Notation-glance "first defined" entries.** Checked: \(\alpha\) (3.1), \(\mu\) (Definition 3.1), \(d_{t+1}\), \(\delta_t\) and \(\lambda\) (3.2), \(\epsilon\) (3.3), \(\rho\) (3.4), \(\nu\) (Theory 4.2), \(\mathcal D\) (FQI), \(\phi\) (4.1) and \(\bar\phi\) (4.2). The exception is \(\theta\) (R2-M11).
- **Worked numbers (re-checked).** Prop. 3.4 proof algebra; the Figure 3.1 caption (\(\lambda^3\) residual weight for a four-step episode); Theory 3.6(ii), \(\sigma_e/\sqrt\pi\); Theory 4.3's growth factor \(1+\alpha(2\gamma-1)\); the Retrace trace \(\lambda\min(1,\rho)\); V-trace's \(v_t\) and its fixed point \(\propto\min(\bar\rho\mu,\pi)\).
- **External claims.** The Double DQN and Rainbow results (1720) are phrased as the authors' findings. The GLIE schedule \(\epsilon=c/n_t(s)\) (Singh et al.) and the attributions for Lin 1992 replay, Polyak/DDPG and Ernst/Riedmiller FQI are accurate.
- **Focus.** No color comparisons and no publication-history digressions remain in the range. QT-Opt and NAF are mechanism examples.

---

#### What works well

- **The three routes.** Proposition 3.8 (ratio, conditioned target, queried action) is an excellent organizing device. Later chapters (4.2, 5, 7, E2, E6) reuse it by letter, and it explains why Q-learning replay is valid but still needs coverage.
- **Theory 4.2's "Why it matters".** It assigns each ingredient of the deadly triad to one piece of the projected Bellman equation, and Theory 4.3 then gives a two-line divergence that a student can verify by hand.
- **DQN as incremental FQI.** Reading DQN as incremental fitted Q-iteration (1611), with the frozen-target convention made explicit, gives a clean conceptual bridge from batch regression to online deep RL.
- **Section 4.4.** It turns the continuous-action bottleneck into a concrete four-way design choice, and Example B makes the failure of averaging and of single-peak critics visible before Part III.
- **Example A as the check-by-hand thread.** It carries Chapter 3 (MC, TD, SARSA, Q-learning and Expected SARSA targets, importance ratios) with consistent numbers.


---

### Appendix R3

#### R3 findings: Part III intro, Chapter 5 (Policy gradients and advantage estimation), Chapter 6 (Controlled policy updates)

Range read in full: NOTES lines 1763–2979. Also read for context: DESIGN_DECISIONS.md, NOTES 91–232, 6557–6596, 755–782 (Remark 2.10), 1724–1762 (Section 4.4), 3552–3600 (Section 8.1 opening), 5640–5653 (E5 group baseline), 7239–7245 (B.9 k3). PDF pages 43 and 62 rendered.

No Major candidates. All findings below are Minor (local text or link changes). Ranked by importance.

---

#### Minor

##### [R3-01] Guide boxes do not name the Theory blocks that answer their questions
- Location: Ch 5 guide box, line 1778, "Why does a baseline reduce variance without changing the expected gradient, and when does that fail?"; Ch 6 guide box, line 2337, "How far can a policy move before estimates made under the collection policy stop being valid?"
- Dimension: 2
- Severity proposal: Minor
- Problem: The Conventions paragraph (line 180) says a first reading may skim Theory blocks "except those that a chapter's guide box names". Neither guide box names any Theory block. However, the "when does that fail" part of Ch 5 Q2 is answered only by Theory 5.4. The "exact critic" half of Ch 5 Q3 is answered by Theory 5.6, though the GAE-as-shaping paragraph also states it. Ch 6 Q2, and the "what guarantees are lost" part of Q5, depend on Theory 6.13. So a reader who follows the stated skimming rule skips the answers to the chapter's own questions.
- Fix: Ch 5 guide box Q2 → "Why does a baseline reduce variance without changing the expected gradient, and when does that fail ([Theory 5.4](#theory-5-5))?". Q3 → append "([Theory 5.6](#theory-5-7))". Ch 6 Q2 → "How far can a policy move before estimates made under the collection policy stop being valid ([Theory 6.13](#theory-6-13))?"
- Why it matters: The skimming rule and the guide box disagree, and only on the points the chapter says it will teach.

##### [R3-02] Chapter 6 prerequisites omit Section 5.3, which the chapter uses
- Location: Ch 6 guide box, line 2342, "**Prerequisites:** [Section 2.5](#sec-2-5) (policy improvement), [Section 3.1](#sec-3-1) (importance-sampling identity), [Section 5.1]…"
- Dimension: 2
- Severity proposal: Minor
- Problem: Ch 6 links Section 5.3 three times (link census of lines 2326–2977: `](#sec-5-3)` ×3, plus `](#compatible-fa)` ×1). It needs 5.3 for real content: the discussion after Proposition 6.11 ("satisfies the [compatibility condition] of Section 5.3"; "the state-value critic of Section 5.3"), and Section 6.5 ("Actor and critic use separate parameter vectors as in Section 5.3"). Section 6.2 also relies on Remark 2.10 (line 2449) for the shaping reading of the performance difference. Every listed prerequisite is used (checked: 2.5 ×3, 3.1 via `#importance-sampling-identity` at line 961, which is in 3.1; 5.1, 5.2, 5.4, Remark 5.7).
- Fix: Insert "[Section 5.3](#sec-5-3) (actor–critic, compatible function approximation)," after the 5.2 item. Optionally add "[Remark 2.10](#rem-2-7a) (shaping, for the reading of the performance difference)".
- Why it matters: DESIGN §3 requires that the prerequisites list every section the text really uses. A reader who enters Ch 6 from the listed sections meets compatible function approximation without having seen it.

##### [R3-03] Chapter 5 "Loop stages" lists only two of the stages the chapter changes
- Location: Ch 5 guide box, line 1782, "**Loop stages:** the improvement rule becomes a gradient step weighted by a return or advantage, and the data return from replay to fresh on-policy batches."
- Dimension: 2
- Severity proposal: Minor
- Problem: Chapter 5's defining change is stage 4 (representation): the policy becomes an explicit parameterized family. The Preface (line 124) says policy-gradient methods "merge improvement and fitting into one gradient step". Stage 2 (evaluation) also changes: baselines, a state-value critic, and GAE. The box mentions neither.
- Fix: "**Loop stages:** the policy becomes an explicit parameterized family whose improvement and fitting merge into one gradient step weighted by a return or advantage (stages 3–4); evaluation supplies advantage estimates from a baseline, a critic, or GAE (stage 2); and the data return from replay to fresh on-policy batches (stage 1)."
- Why it matters: The loop stages are how the notes tie each chapter to the common loop and to Section 9.3's table. As written, the box misses the chapter's main change.

##### [R3-04] A Ch 5 takeaway merges the next two bottlenecks
- Location: Ch 5 Key takeaways, line 2314, "every method here needs fresh on-policy data, which [Chapter 6](#sec-6) and [Chapter 7](#sec-7) relax."
- Dimension: 1 / 2
- Severity proposal: Minor
- Problem: The main line keeps "step size and batch reuse" (Ch 6) separate from "on-policy data only" (Ch 7). Section 6.5's Limits say PPO "is an on-policy control method: its ratios support limited reuse of a batch collected by the current policy." The takeaway puts both chapters under one verb, which blurs the hand-off the chain depends on.
- Fix: "…every method here uses each fresh on-policy batch once; [Chapter 6](#sec-6) allows limited reuse of a batch by controlling the step, and [Chapter 7](#sec-7) removes the on-policy restriction."
- Why it matters: The takeaway is the reader's summary of the chain of bottlenecks, and here it hides the step between Ch 6 and Ch 7.

##### [R3-05] The performance-difference proof restates Proposition 5.5 without linking it
- Location: Section 6.2, proof of Proposition 6.4, line 2445, "Given the current state and action, the expected residual is the old advantage, which gives the second."
- Dimension: 3
- Severity proposal: Minor
- Problem: That sentence is Proposition 5.5 (TD residual as an advantage estimate) with \(V^\pi\) in place of \(V^{\pi_k}\). The proof of Theory 5.6 rests on the same fact. `grep -n 'prop-5-6'` gives lines 2064, 2087, 2177, 2261, all in Chapter 5, so Ch 6 never points back. GAE (5.4) and the performance difference (6.2) are two endpoints of the shaping thread in DESIGN §4, and this identity joins them.
- Fix: "Given the current state and action, the expected residual is the old advantage ([Proposition 5.5](#prop-5-6) with \(V^\pi\) in place of \(V^{\pi_k}\)), which gives the second."
- Why it matters: The reader sees that the performance difference is the GAE/TD-residual identity summed along the candidate's trajectory. This is the conceptual bridge from Ch 5 to Ch 6.

##### [R3-06] The tilt's invariance to state-only shifts is not linked to baseline invariance
- Location: Section 6.1, line 2405, "Adding a function of the state alone to \(U\) changes \(Z\) but not \(q^*\)."
- Dimension: 3
- Severity proposal: Minor
- Problem: Remark 2.10 (line 775) states the general principle: "subtracting a function of the state alone leaves every comparison between actions at that state intact". It names the advantage and the baseline (5.2) as instances. The tilt fact is a third instance, and Proposition 6.12 (line 2700) uses it. Line 2405 has no links (checked by extracting `](#` from the line: none).
- Fix: Append to that sentence: "; this is the tilt's form of the principle in [Remark 2.10](#rem-2-7a) behind baseline invariance ([Proposition 5.3](#prop-5-4)), so \(Q^{\pi_k}\) and \(A^{\pi_k}\) give the same tilt."
- Why it matters: The fact is used two sections later (Proposition 6.12) and again in Ch 8 (PMD with \(Q\) or \(A\)). The link shows that it is not a new trick.

##### [R3-07] Section 5.2 does not point back to the shaping remark that points to it
- Location: Section 5.2, line 1990, "Thus an action-independent baseline is a **control variate**: a zero-mean term whose subtraction can reduce variance without changing the expected gradient."
- Dimension: 3
- Severity proposal: Minor
- Problem: DESIGN §4 lists "shaping ↔ baselines (5.2)" as an intended thread. Remark 2.10 (line 775) links forward to Section 5.2, but Section 5.2 never links to Remark 2.10: `grep -n 'rem-2-7a'` gives in-range hits only at 1782 (guide box), 2177 (5.4) and 2449 (6.2). A reader who reaches baselines from Ch 5 does not see the thread. It first appears two sections later, in GAE.
- Fix: Add after the quoted sentence: "It is the policy-gradient case of the principle in [Remark 2.10](#rem-2-7a): a function of the state alone does not change comparisons between actions."
- Why it matters: The thread is meant to be visible at each endpoint. Without this link, the baseline looks like a variance trick and not an instance of the shaping identity.

##### [R3-08] PPO's Limits call for "a separately justified off-policy method" without pointing to V-trace
- Location: Section 6.5 Limits, line 2955, "so historical replay needs a separately justified off-policy method; [Chapter 7](#sec-7) removes the on-policy restriction for continuous actions."
- Dimension: 3
- Severity proposal: Minor
- Problem: Section 3.4 already gives such a method for score-function actor–critics: truncated per-action ratios, V-trace (lines 1353–1376). Section 9.x (line 4467) makes this link ("Replayed data need per-action importance weights, truncated to control variance as in V-trace ([Section 3.4](#sec-9-1)) … ([Section 6.5](#sec-6-5))"). Chapter 6 does not: neither `sec-3-4` nor `sec-9-1` occurs in lines 1763–2977.
- Fix: "…so historical replay needs a separately justified off-policy method, such as truncated ratios with V-trace targets ([Section 3.4](#sec-9-1)); [Chapter 7](#sec-7) removes the on-policy restriction for continuous actions."
- Why it matters: The reader learns that off-policy score-function methods exist and are already covered, and that Chapter 7's route is a choice, not the only fix.

##### [R3-09] "Previewed in Section 6.1" links land on a two-sentence stub; the PMD statement is in Section 6.3
- Location: Preface, line 161, "[Section 6.1](#pmd-tilt-preview) previews it"; Section 8.1, line 3556, "one update rule, previewed in [Section 6.1](#pmd-tilt-preview)"; target at line 2417, "**Preview: policy mirror descent.** … [Section 6.3](#pmd-tilt-step) states it…"
- Dimension: 3 (also answers the Dim 1 PMD check)
- Severity proposal: Minor
- Problem: The PMD rule is not stated in full twice before Ch 8. Section 6.1 only points, Section 6.3 (line 2687) gives the one-line rule needed for Proposition 6.12, and Section 8.1 gives the full Eq. (8.2). So the structure meets the design. The links do not: both the Preface and Section 8.1 send the reader to the 6.1 stub, which sends the reader on to 6.3. A reader in Ch 8 who looks back for "where was this previewed" makes two hops and lands on the pointer, not on the rule or on Proposition 6.12.
- Fix: In line 3556, change the link to "previewed in [Section 6.3](#pmd-tilt-step)". In line 161, change to "[Section 6.3](#pmd-tilt-step) states it and shows that the natural gradient reproduces it for a tabular softmax policy". Keep the 6.1 stub as a forward pointer.
- Why it matters: Back-references should land on content, especially for the idea that holds Part III together.

##### [R3-10] Abrupt return to NPG computation after the interpretive block in Section 6.3
- Location: Section 6.3, line 2704, "Back to computing the natural-gradient step in practice: [Algorithm 6.1](#alg-6-1) never forms \(F\)…"
- Dimension: 5
- Severity proposal: Minor
- Problem: After the NPG iteration is defined (line 2652), the section runs Example A, Remark 6.10, Proposition 6.11 with the critic route, the PMD paragraph and Proposition 6.12. Only then does it return, with "Back to…", to the algorithm the card announced. DESIGN §5 keeps the interpretive paragraphs of 6.3, so they should not be cut. But nothing marks where the detour starts, so a first-time reader cannot tell which part is needed for Algorithm 6.1.
- Fix: Insert a bold run-in label before Remark 6.10 (line 2662): "**Three readings of the natural gradient (optional on a first reading).** Reparameterization invariance, the compatible critic, and the policy-mirror-descent step explain why the direction is natural; [Algorithm 6.1](#alg-6-1) below needs none of them." Replace line 2704's opening with "**Computing the step.** [Algorithm 6.1](#alg-6-1) never forms \(F\)…". Section 6.4 already uses this label (line 2794).
- Why it matters: It gives a skimming path through the longest section of Ch 6 without removing the kept material.

##### [R3-11] Overloaded paragraph with a long inline derivation before Eq. (5.1)
- Location: Section 5.1, line 1855, "Two facts do the work. The score has zero mean given the history up to \(S_t\), because \(\mathbb E[\psi_t\mid\text{history up to }S_t]=\sum_a…=\nabla_\theta1=0\)"
- Dimension: 5 (also 9)
- Severity proposal: Minor
- Problem: One paragraph defines \(\psi_t\) and \(G_t\), states two facts, carries a four-equality inline derivation, and invokes the tower property. In the PDF (page 43) the inline chain breaks across lines in the middle of "\(\pi_\theta(a\mid / S_t)\)", so it is hard to parse at the most important step of the chapter.
- Fix: Split the paragraph after the definitions, and display the identity:
  "Two facts do the work. First, the score has zero mean given the history up to \(S_t\):
  \[\mathbb E[\psi_t\mid\text{history up to }S_t]=\sum_a\pi_\theta(a\mid S_t)\nabla_\theta\log\pi_\theta(a\mid S_t)=\sum_a\nabla_\theta\pi_\theta(a\mid S_t)=\nabla_\theta1=0\]
  (the identity behind [Proposition 5.3](#prop-5-4)), so its product with any earlier reward \(R_{j+1}\), \(j<t\), has zero expectation. Second, replacing a sampled return by its conditional expectation given \((S_t,A_t)\) does not change the expected product (the tower property)."
- Why it matters: This identity is the basis of causality, baselines, the Fisher-as-covariance fact and compatible function approximation. It should be readable at a glance.

##### [R3-12] Three external or field claims in Section 6.5 are stated as fact or overgeneralized
- Location: Section 6.5, line 2957, "Much of PPO's gain over TRPO, including how well it stays near the old policy, comes from code-level choices ([Engstrom et al., 2020]…)" and "PPO is also the RL step used in reinforcement learning from human feedback (RLHF; [Ouyang et al., 2022]…)"; Section 6.4 Limits, line 2819, "PPO has largely replaced TRPO."
- Dimension: 8 (and 4)
- Severity proposal: Minor
- Problem: (a) DESIGN §5 requires external results to be written as the authors' claims, but the Engstrom sentence states their finding as a fact. The note itself is kept on purpose; only the phrasing needs to change. (b) "the RL step used in RLHF" generalizes from one paper. The notes' own E4/E5 show that RLHF also uses REINFORCE/RLOO, GRPO and DPO. The sentence also has no link to Extension E4, the natural pointer here: `ext-sequences` occurs in Ch 6 only at line 2352. (c) "PPO has largely replaced TRPO" is an unsourced remark about adoption. It serves no step of the argument, since the preceding sentences already give the mechanism, "one step per batch, which PPO removes".
- Fix: (a) "[Engstrom et al. (2020)](#ref-engstrom-2020) attribute much of PPO's gain over TRPO, including how well it stays near the old policy, to code-level choices, and a large study maps which choices matter ([Andrychowicz et al., 2021](#ref-andrychowicz-2021))." (b) "PPO was the RL step of the RLHF pipeline of [Ouyang et al., 2022](#ref-ouyang-2022) ([Extension E4](#ext-sequences))." (c) Delete "PPO has largely replaced TRPO."
- Why it matters: It brings the text in line with the notes' own policy on external claims, and it gives the reader a link into the LLM extensions at the point where PPO is defined.

##### [R3-13] "True KL" overstates what TRPO's line search checks
- Location: NPG card, line 2555, "nothing checks the true KL"; NPG Limits, line 2728, "verifies both the true average KL and the surrogate"; TRPO card, line 2737, "a backtracking line search on the true KL and the surrogate"; Ch 6 takeaway, line 2964, "backtracks on the true KL and the surrogate".
- Dimension: 5 / 2
- Severity proposal: Minor
- Problem: The line search (Algorithm 6.2 step 1.4.2) checks the exact average old-to-new KL at the batch states and the empirical surrogate. It does not check the population (occupancy-weighted) KL or the true improvement. TRPO's own Limits (line 2819) make this distinction. "True" is meant as "not the quadratic model", but a first-time reader will take it as "population". In the takeaway that makes the claim stronger than the text supports.
- Fix: Replace "true KL" with "exact batch-average KL" in lines 2737 and 2964, and "true average KL" with "exact average KL over the batch states" in line 2728. Line 2555 can read "nothing checks the actual KL (as opposed to its quadratic model) or the improvement of the step".
- Why it matters: The difference between batch-state KL and the worst-case KL of Theory 6.13 is the reason TRPO's guarantee is lost. The wording should not blur it.

##### [R3-14] Chapter 5 claims the continuous-action bottleneck but gives no continuous-action instance (optional)
- Location: Ch 5 opener, line 1771, "[Chapter 4](#sec-4) ended with a critic that can score continuous actions but cannot cheaply choose among them."; Section 5.1, line 1841 (the only continuous-action content: the Gaussian score formula).
- Dimension: 1
- Severity proposal: Minor (optional)
- Problem: The chain hand-off is stated correctly, and 4.4 ends by naming stochastic-policy methods. After the opener, though, every worked example in Ch 5–6 is discrete (Example A), and "Why stochastic policies" argues from discrete actions. Example B, the continuous running example introduced in 4.4 to motivate this chapter, does not return until Section 7.1. `grep -n 'example-b' NOTES` gives no hit in lines 1763–2977. A reader is not shown how a policy gradient escapes the per-decision argmax on the task that posed the problem.
- Fix: Add a short "Example B (continued)" after the Gaussian-score sentence in 5.1 (re-derived). For \(\pi=\mathcal N(m,\sigma^2)\) with fixed \(\sigma\), \(J(m)=\mathbb E[r(A)]=-(m^4+6m^2\sigma^2+3\sigma^4-2m^2-2\sigma^2+1)\), so \(\partial J/\partial m=-4m(m^2+3\sigma^2-1)\). The score-function estimate \(r(a)(a-m)/\sigma^2\) needs only samples of \(r\). For \(\sigma^2<1/3\) the mean \(m=0\) (the poor average action) is an unstable stationary point, and ascent moves \(m\) to one peak at \(\pm\sqrt{1-3\sigma^2}\), slightly inside \(\pm1\) because of the noise. No maximization over actions is needed, but a unimodal Gaussian commits to one peak, which Section 7.3 and Chapter 8 return to.
- Why it matters: It ties the chapter to its own stated bottleneck and to the running example that the Conventions say connects "continuous action search … and actor fitting".

##### [R3-15] Algorithm 6.2's sub-step numbers are offset from the Algorithm 6.1 steps they replace
- Location: Algorithm 6.2, lines 2809–2815, "1. Keep step 1.1 of [Algorithm 6.1]… Step 1.2 of [Algorithm 6.1] is unchanged…", "2. Replace step 1.3 of…"
- Dimension: 5 (2)
- Severity proposal: Minor
- Problem: Algorithm 6.2's steps 1.1–1.5 correspond to Algorithm 6.1's steps 1.1+1.2, 1.3, 1.4, 1.5 and 1.6. So "step 1.2 of Algorithm 6.2" replaces "step 1.3 of Algorithm 6.1", and "step 1.4.2" of 6.2 is the line search that replaces 6.1's step 1.5. A reader cross-checking the two boxes has to translate the numbers each time.
- Fix: Split 6.2's first sub-step in two so the numbers match: "1.1 Step 1.1 of Algorithm 6.1, also storing the old log probabilities…"; "1.2 Step 1.2 of Algorithm 6.1, unchanged…"; "1.3 Replace step 1.3…"; "1.4 Step 1.4…"; "1.5 Replace step 1.5…" (with 1.5.1 and 1.5.2); "1.6 Step 1.6 unchanged."
- Why it matters: The box is defined as a diff of Algorithm 6.1, and matching numbers make that diff readable.

##### [R3-16] Third-level step markers render with stray periods (PDF page 62)
- Location: Algorithm 6.2 steps 1.4.1 and 1.4.2, line 2813–2814, "Scale to the budget:" and "For \(j=0,1,\ldots,n_{\mathrm{bt}}-1\)".
- Dimension: 9
- Severity proposal: Minor
- Problem: In the rendered PDF, the marker "1.4.2" has a stray dot above it, and a stray "." starts the next line (". surrogate satisfies …"). "1.4.1" has no trailing period, unlike levels 1–2 ("1.", "1.4."). This is probably the CSS rule for third-level ordered-list markers, so other boxes with x.y.z steps may show the same glitch.
- Fix: Correct the level-3 counter CSS (marker content "counters(item, '.') '.'" with a fixed marker width). Then re-check every algorithm box that has three levels.
- Why it matters: A visible rendering glitch in a numbered box that the text cites by step number.

##### [R3-17] Gaussian mean \(\mu_\theta(s)\) in Section 5.1 is not listed under \(\mu\) in Appendix A
- Location: Section 5.1, line 1841, "a Gaussian policy \(\mathcal N(\mu_\theta(s),\sigma^2)\) with fixed \(\sigma\) has score…"
- Dimension: 6 (notation)
- Severity proposal: Minor
- Problem: The Notation page lists \(\mu\) as the behavior policy. The Appendix A \(\mu\) row lists its exceptions and defines \(\mu_\theta(s)\) only as "pre-squash Gaussian mean output by SAC's actor network". The 5.1 use is an unsquashed generic Gaussian policy mean and is the first occurrence. It is not listed.
- Fix: In the Appendix A \(\mu\) row, change to "\(\mu_\theta(s)\): mean of a Gaussian actor (first in the score example of [Section 5.1](#sec-5-1-3); pre-squash in SAC's actor network), distinct from the deterministic actor \(m_\theta\)."
- Why it matters: DESIGN §6 says overloaded symbols are listed in Appendix A, and the first occurrence should be findable there.

##### [R3-18] The E5 group-mean passage points to the appendix remark instead of Theory 5.4
- Location: Section E5.1, line 5652, "the dependence of a baseline on its own sample that [Remark B.2.2](#rem-b-2-2) warns about"; Theory 5.4, line 2012 ("*Why it matters.*").
- Dimension: 3
- Severity proposal: Minor (low)
- Problem: The main-text statement of this failure mode is Theory 5.4. `grep -n 'theory-5-5'` gives only line 6726 (Appendix B.2). So E5 sends the reader to the appendix, and Theory 5.4 does not mention its best-known instance, GRPO's group mean.
- Fix: At line 5652: "…that [Theory 5.4](#theory-5-5) warns about ([Remark B.2.2](#rem-b-2-2))". At the end of Theory 5.4's *Why it matters*, add: "GRPO's group mean is such a baseline; [Proposition E5.2](#prop-e3-7) shows its cost is a factor \((M-1)/M\)."
- Why it matters: It links a main-line failure mode to the place where it matters most in practice, in line with the DESIGN policy of stating an idea once and pointing to it.

##### [R3-19] Part III intro uses "exponential tilt" and "generic improvement step" with no link
- Location: Part III intro, line 1765, "first constructs an improved action distribution, an exponential tilt of the old policy," and "Chapter 8 also opens with one generic improvement step".
- Dimension: 5 / 3
- Severity proposal: Minor (low)
- Problem: This is the first use of "exponential tilt" in running text (`grep -n -i 'tilt' NOTES`: earlier hits are only the table of contents, the loop's "tilted target", and the notation table). It is defined in Section 6.1. The sentence on the generic step repeats the Preface's "One improvement rule" paragraph (line 161) but links neither Eq. (8.1) nor Section 6.1.
- Fix: "…an exponential tilt of the old policy ([Section 6.1](#exponential-tilt-identity)), …" and "Chapter 8 also opens with one generic improvement step, [Eq. (8.1)](#eq-8-9), …".
- Why it matters: The Part opener is where a reader forms a map of Part III, and its two key terms should be clickable.

---

#### Challenges to decisions

None.

---

#### Dimension checks for this range

- **Dim 1 (main line), mostly met.** Ch 5 picks up the 4.4 bottleneck in its opener (line 1771 names "the route that Section 4.4 lists last, an explicit actor", which matches item 4 of 4.4 and its closing sentence about stochastic-policy methods), but gives no continuous worked instance (R3-14). Ch 6 picks up "step size and batch reuse" in its opener (line 2330) and in the Limits of 5.2 (line 2037). Ch 6 hands "on-policy data only" to Ch 7 in the PPO Limits (line 2955). The Ch 5 takeaway blurs the two hand-offs (R3-04). The 6.1 PMD preview is a pointer only. The rule is stated briefly in 6.3, as Proposition 6.12 needs, and in full in 8.1, so it is not stated in full twice before Ch 8. The back-links aim at the stub (R3-09).
- **Dim 2 (chapter frame), partly met.** Both chapters have an opener, a guide box, algorithm cards with all six fields, boxes with hierarchical steps, Theory blocks with all four fields, Example A continuations, Key takeaways and Further reading. Gaps: Theory blocks not named in the guide boxes (R3-01), a Ch 6 prerequisite missing (R3-02), Ch 5 loop stages incomplete (R3-03), one takeaway too strong (R3-04, R3-13).
- **Dim 3 (connections), partly met.** The DESIGN threads in range are present: GAE as a shaped return (5.4 → Remark 2.10), the performance difference as shaping (6.2 → Remark 2.10), PMD (6.1/6.3 → 8.1), λ and occupancy as geometric stopping (5.1, 5.4 → Remark 1.5), and k3 ↔ baseline (B.9 line 7239 → 5.2). Missing links: R3-05, R3-06, R3-07, R3-08, R3-18.
- **Dim 4 (focus), met with one exception.** Only "PPO has largely replaced TRPO" serves no step of the argument (R3-12c). The A3C/A2C paragraph, compatible function approximation, the adaptive-KL variant, the code-level note, entropy as KL to uniform, the reparameterization remark, and the 5.4/6.3 interpretive paragraphs are all kept per DESIGN §5 and are not flagged. Remark 6.3 (Bayesian reading) is used later (MPO line 3859, line 5925), so it is not an orphan.
- **Dim 5 (first-time reader), partly met.** R3-10, R3-11, R3-13, R3-15, R3-19. No ambiguous "this/above" found that misleads. Each "displayed above" in the algorithm boxes points to a unique display.
- **Dim 8 (external claims), partly met.** R3-12. Other claims match their sources as the authors state them: PPO paper ε = 0.2, adaptive-KL constants called heuristic and the scheme insensitive to them, KL penalty worse than clipping and kept as a baseline; GAE λ = 0.95 in the PPO paper; TRPO δ = 0.01; Theory 6.13's constant \(4\epsilon\gamma/(1-\gamma)^2\) with old-to-new KL; TRPO's difficulty with shared networks per Schulman 2017; Konda–Tsitsiklis two-timescale condition; Sutton et al. 2000 Theorem 2. Preprint convention (an arXiv-only entry with no venue) is followed for Schulman 2017.

#### Guide-box questions and where they are answered

Ch 5:
1. Gradient estimation with unknown, non-differentiable dynamics → 5.1, score-function estimator (lines 1845–1853) and Eq. (5.1).
2. Baseline invariance and when it fails → Proposition 5.3, line 1990, Example A table, Theory 5.4 (R3-01).
3. Critic trade-off and GAE interpolation → 5.3 Design choice, 5.4 bullets λ = 0/1, Theory 5.6, Figure 5.1.
4. State weighting of exact identities versus practical losses → Remark 5.7.

Ch 6:
1. Exponential tilt → Proposition 6.2 and the paragraph after it.
2. How far a policy can move → Proposition 6.6, Example A surrogate error, Theory 6.13 (R3-01).
3. KL rather than parameter distance → 6.3 Bottleneck, Proposition 6.8, Remark 6.10.
4. Natural gradient, saturation, mirror-descent step → Proposition 6.9, the Example A table and Figure 6.1, Proposition 6.12.
5. TRPO step, its replacement in PPO, guarantees lost → 6.4 Computing the step and Limits, 6.5 Design choice, card ("no hard KL bound") and Limits.

#### Checked and fine

- Example A numbers: \(J=1-p_{go}+1.8p_{go}p_{try}\); derivatives −0.1 and 0.9 at uniform; \(\omega(s_1)=0.09p_{go}\); PG-theorem check of both partials; baseline table means 0.5, variances 0.75 → 0.5; \(\partial J/\partial z=0.225\); GAE \(\widehat A_0=-0.05+2.7\lambda\), \(\widehat R_0=0.9+2.7\lambda\), conditional mean −0.05; tilt 0.73/0.88; surrogate 0.08 against actual 0.098; plain gradient 0.00891 (25.3×); natural direction 20 = 2/(1−γ).
- Eq. (5.1) derivation steps, and the GAE stopping-law weights \(\Pr(N_\lambda>\ell)=\lambda^\ell\).
- Prop 6.6, Prop 6.8 (both KL directions), Prop 6.9, Prop 6.11 \(w^\star=(1-\gamma)F^{-1}\nabla J\), consistent with Prop 6.12 \(w=A/(1-\gamma)+\xi\), with the 5.3 compatible-FA text, and with Remark B.4.5/8.1 normalization \(\eta_k=1/\alpha\) for Algorithm 6.1.
- Prop 6.14 case form and Example 6.15.
- Every "step x.y" citation in range (Algorithm 6.1 step 1.5 → 1.2; Algorithm 6.2 → Algorithm 6.1 steps 1.1–1.6) points to the right step.
- Every Ch 5 prerequisite is used, and every section Ch 5 uses is listed, apart from Chapter-1 basics (Sections 1.2, 1.3, Eq. (1.1)) and the one-line recall of Section 2.4, both reasonable to leave implicit.
- `frozen-target-convention` (line 1436) and `time-limit-convention` (line 1051) lie in listed prerequisite sections (4.1, 3.2).
- Section 2.4 holds Theory 2.9 (deterministic optimal policy), so the "Why stochastic policies" reference is correct.
- Notation: \(\epsilon:=\epsilon_{\mathrm{clip}}\) in 6.5, \(\kappa\), \(\beta_{\mathrm{bt}}\), \(d_{\mathrm{targ}}\)/\(\bar d\), \(c_V\)/\(c_H\), \(\psi\), \(\varrho\), \(k\) per update (5.3) versus per outer iteration (5.2, 5.4, 6), all as in Appendix A.
- Ch 5 and Ch 6 Further reading lists match the cited sources and their roles.

#### What works well

- The two running Example A threads (the derivatives of \(J(p_{go},p_{try})\) and the softmax at \(s_1\)) carry through 5.1 → 5.2 → 6.2 → 6.3 with the same numbers, so every identity (PG theorem, baseline variance, surrogate error, Fisher, natural direction) can be checked by hand.
- The Ch 6 opener ("natural policy gradient reshapes the step, TRPO budgets it, and PPO flattens the incentive to exceed it") is an exact one-line map of the chapter.
- The boundary convention for GAE (Eq. (5.4), with separate bootstrap and recursion masks) and Algorithm 5.3 are precise and implementation-ready.
- Claims are scoped carefully: Remark 5.7 on dropping \(\gamma^t\), TRPO's Limits on why the bound does not survive, and PPO's "encouraged, not enforced" closeness with Example 6.15.
- The Part III intro's three routes (score-function, pathwise, target-fitting) give a clear frame that Ch 7 and Ch 8 can hang on.


---

### Appendix R4

#### R4 findings: Chapter 7 (DDPG, TD3, SAC) and Chapter 8 (improvement targets and policy fitting), NOTES lines 2980–4196

Reviewer scope: dimensions 1, 2, 3, 4, 5 and 8 (math only where obvious). I read the whole range in order. I checked links and definitions elsewhere by grep and by reading: 6.1 and the 6.3 PMD paragraph, 2.3–2.5, 3.3 Theory 3.6, 4.3 Theory 4.4, Example A, E2 (4676–4678), E3.2, E4.4–E4.5, E5.1/E5.3/E5.6, E8.5 and Appendix A.

**Major candidates: none.** Chapter 8 does follow Eq. (8.1), and every candidate below can be fixed locally with a sentence, a link, or a table cell.

---

#### Minor findings (ranked)

##### [R4-01] The 8.5 departures list misses two departures that its own table records: GRPO's KL direction and MPO's projection trust region
- Location: Section 8.5, NOTES 4168: "**KL direction.** TRPO's budget reverses PMD's KL argument order. So does AlphaZero's search target". Also the GRPO row (4160): "whose expected gradient is that of the reversed KL ([Proposition E5.3](#prop-e3-8))". Also the MPO row (4153): "Old-to-new projection budget: \(D_{\mathrm{KL}}(\pi_k\Vert\pi_\theta)\) at most \(\epsilon_{\mathrm{proj}}\)". Takeaway 4174: "TRPO and AlphaZero reverse the KL direction".
- Dimension: 1 (Chapter 8 development of Eq. (8.1)); 3
- Severity proposal: Minor
- Problem:
  - **GRPO.** Eq. (8.1)'s regularizer is \(\beta D_{\mathrm{KL}}(q\Vert\pi_{\mathrm{ref}})\). Proposition E5.3 (line 5711) shows that the k3 penalty's expected gradient is that of \(D_{\mathrm{KL}}(\pi_{\mathrm{ref}}\Vert\pi_\theta)\), the opposite argument order. The table says so, but the "KL direction" bullet and Takeaway 1 name only TRPO and AlphaZero.
  - **MPO.** The projection line of Eq. (8.1) is an unconstrained \(\arg\min\). MPO's M-step, Eq. (8.7), adds an old-to-new KL constraint. That is a departure from Eq. (8.1), and it uses the same argument order as TRPO's budget. The table puts this budget in the "Proximal control" column, but neither the departures list nor 8.3 mentions that it is (a) outside Eq. (8.1) and (b) TRPO's trust region applied to the projection.
  - **Missing link.** `sec-6-4` appears in Chapter 8 only in the prerequisites.
- Fix:
  - (1) Replace the bullet with: "**KL direction.** TRPO's budget reverses PMD's KL argument order. So does AlphaZero's search target, which is the rational reweighting of [Theory 8.3](#theory-8-5) rather than an exponential tilt. GRPO's k3 penalty has the value of the actor-to-reference KL but the gradient of the reference-to-actor KL ([Proposition E5.3](#prop-e3-8)), so in effect its regularizer is reversed too."
  - (2) Add a bullet: "**Constrained projection.** MPO's M-step, [Eq. (8.7)](#eq-new-mpo-mstep), fits under an old-to-new KL budget, TRPO's trust region ([Section 6.4](#sec-6-4)) applied to the projection line, which Eq. (8.1) leaves unconstrained."
  - (3) Change the intro sentence to "Three kinds of method depart from Eq. (8.1), and a fourth sets one of its terms to zero."
  - (4) In Takeaway 1, write "TRPO, AlphaZero and (through its k3 gradient) GRPO reverse the KL direction".
- Why it matters: the departures list is where a reader checks which methods are not instances of Eq. (8.1). As it stands, it disagrees with the table above it on GRPO. It also hides the fact that MPO's second budget is a TRPO-style trust region.
- Evidence of search: `grep -n 'reversed\|opposite direction\|reverses'` finds the reversal only at 4160 (table), 4168 (TRPO and AlphaZero only), 5240 and 5711 (E5). `grep 'sec-6-4'` inside lines 3530–4188 finds only the prerequisites line.

##### [R4-02] Chapter 8 never says how separating the two lines relieves the bottleneck it opens with, and Chapter 7 does not hand the bottleneck forward
- Location:
  - Chapter 8 opener, NOTES 3515: "but an actor from a restricted family cannot hold both, and the resulting fitting error can consume the improvement. The two steps are therefore studied separately".
  - Chapter 7, Takeaway 6 (3497): "SAC's squashed-Gaussian actor cannot place clear modes on both peaks of Example B; at low temperature its reverse-KL fit settles on one peak".
- Dimension: 1 (main line)
- Severity proposal: Minor
- Problem:
  - The Preface names the Chapter 8 bottleneck as "the chosen policy family must be able to represent the intended improvement".
  - Chapter 8 diagnoses it: Proposition 8.9, Theory 8.8, and the forward/reverse fits.
  - Chapter 8 never says what the target/projection split buys against it. The target is computed without reference to the family. A weighted-likelihood projection (Proposition 8.10) works for any family with a tractable log density, so a mixture or another richer family can be fitted to the same target. MPO's own example shows this (the mixture at 4029). The point is only implicit in the policy-family table, and richer families are deferred to E7.
  - Chapter 6 hands its bottleneck forward explicitly (2955: "[Chapter 7](#sec-7) removes the on-policy…"). Chapter 7 ends with a pointer to 8.2 (3488) and a takeaway. Neither names the limitation as the next bottleneck.
- Fix:
  - (1) Before "From the exact rule to practical methods" (3732), or at the end of 8.2 (after 3843), add: "Separating the two lines is what relieves the representation bottleneck. The target line never refers to the family. A target-to-actor projection is weighted maximum likelihood ([Proposition 8.10](#prop-8-9)), available for any family with a tractable log density, so a richer family, such as the two-component mixture of [Section 8.3](#sec-8-3-3) or the generative actors of [Extension E7](#extension-flow), can be fitted to the same target without changing how the target is built."
  - (2) Append to Chapter 7, Takeaway 6: "Chapter 8 separates the improvement target from the fitted actor to address this limit."
- Why it matters: the chain-of-bottlenecks frame promises that each chapter removes the limitation it inherits. Without these sentences the reader sees the representation limit diagnosed in Chapter 8, but never told how Chapter 8 removes it.
- Evidence of search: `grep -i 'any family\|richer family\|swap\|independent of the family\|without reference to the family'` over lines 3511–4190 finds only 3794, which is unrelated.

##### [R4-03] MPO (8.3) and AWR (8.4) never place themselves on the two lines of Eq. (8.1)
- Location: Section 8.3, NOTES 3896: "the solution has the exponential-tilting form from [Section 6.1](#exponential-tilt-identity), with the old actor as reference and the critic as utility". The AWR card (4062): "**Data:** off-policy replay or fixed dataset".
- Dimension: 1 (design: "8.3 MPO and 8.4 AWR: both lines")
- Severity proposal: Minor
- Problem:
  - Between line 3768 (Definition 8.7) and line 4142 (8.5), the terms "target line", "projection line" and `eq-8-9` never occur.
  - MPO's E-step is tied only to the Section 6.1 tilt, and its \(\eta\) (without the subscript \(k\)) is not identified with \(\eta_k\). The M-step is never called the projection line, so its \(\ell_{\mathrm{proj}}\), its \(\nu\), and its extra constraint (see R4-01) are left for the reader to work out from the table.
  - AWR maps its target to Eq. (8.2) and Proposition 8.4 (4081), but covers only two cases: on-policy (\(\mu=\pi_k\)) and a fixed dataset. The replay case on its card is left out. There \(\mu\) is the mixture of recent policies, an anchor that moves but is not \(\pi_k\).
- Fix:
  - (1) After the paragraph that follows Eq. (8.6) (3913), add: "In the notation of [Eq. (8.1)](#eq-8-9), the E-step is the target line with \(U_k=\widehat Q^{\pi_k}\), \(\beta=0\), and the proximal weight \(\eta_k=\eta\) set by the budget instead of by hand."
  - (2) After Eq. (8.7) (3966), add: "The M-step is the projection line, with \(\ell_{\mathrm{proj}}\) the target-to-actor KL and \(\nu\) the replay states, plus a trust region that Eq. (8.1) does not have ([Section 8.5](#sec-8-5))."
  - (3) In 8.4, after "…with weight \(e^{\widehat A(s,a)/\eta}/Z_{\mu,\widehat A}(s)\)" (4081), add: "This fit is the projection line of [Eq. (8.1)](#eq-8-9), averaged over the recorded states. With a replay buffer of recent policies, \(\mu\) is their mixture: an anchor that moves more slowly than \(\pi_k\), between the two cases above."
- Why it matters: the design makes Eq. (8.1) the frame for the whole chapter. A reader who meets MPO and AWR without seeing them mapped onto it learns the mapping only from the table at the end.
- Evidence of search: `grep -n 'eq-8-9\|target line\|projection line\|generic step'` gives hits at 3515–3550, 3556, 3738, 3768, 4142, 4166 and 4174, and none in 3769–4141.

##### [R4-04] The state distribution \(\nu\) is promised to Section 8.2 but never discussed there, and the 8.5 table has no place for it
- Location: Section 8 opener, NOTES 3548: "and the state distribution \(\nu\) it is averaged over ([Section 8.2](#sec-8-1))."
- Dimension: 1
- Severity proposal: Minor
- Problem:
  - \(\nu\) first appears in Section 8.3 (3875: "a state distribution \(\nu\) (in practice, states drawn from replay)"). Section 8.2 never mentions it.
  - The only hint of its role is 3811: "a state-averaged KL fit does not check the premise state by state". The role is this: which states the fit trades off, given that the realized improvement is weighted by the new policy's occupancy (Eq. (6.3)).
  - The 8.5 table lists \(U_k\), \(\eta_k\), \(\beta,\pi_{\mathrm{ref}}\) and \(\ell_{\mathrm{proj}}\), but not \(\nu\). Some cells state it in passing ("on recorded actions", "on self-play positions", "on fixed pairs"), but not all do.
- Fix:
  - (1) In 8.2, after the paragraph that follows Proposition 8.9 (after 3811), add: "**Which states the fit averages over.** The projection averages its loss under \(\nu\): fresh on-policy states for TRPO and PPO, replay states for SAC and MPO, recorded states for AWR and IQL. Proposition 8.9 holds state by state, and the realized gain is weighted by the new policy's occupancy ([Eq. (6.3)](#eq-6-3)). So a fit that is good on average under \(\nu\) can still lose the margin at states that \(\nu\) rarely visits."
  - (2) In the table header, rename the last column "Projection \(\ell_{\mathrm{proj}}\) onto the family, and states \(\nu\)", and make sure each cell names its states.
- Why it matters: the text names \(\nu\) as an ingredient of the generic step, and the Notation page defines it through \(\ell_{\mathrm{proj}}\). A reader checking the ingredients against 8.2 and 8.5 finds it nowhere.
- Evidence of search: `awk 'NR>=3530&&NR<=4190&&/\\nu[^a-z]/'` gives hits only at 3538, 3548, 3875–3885, 3950–3957 and 3975–3976.

##### [R4-05] The 8.5 table has no row for Chapter 7's DDPG and TD3, or for Chapter 5's REINFORCE and A2C, and does not say why
- Location: Chapter 8 opener, NOTES 3531: "Every improvement rule in the table of [Section 8.5](#sec-8-5), from policy iteration to IQL". Takeaway 1 (4174): "Nearly every method of the chapter, and the extension methods in its table".
- Dimension: 1 (design §2: the table covers "every main-line method")
- Severity proposal: Minor
- Problem:
  - A reader who has just finished Chapter 7 finds SAC in the table, but not DDPG or TD3. The vanilla score-function methods are missing too, and no sentence says where they sit.
  - Both have a one-line placement that follows from the text:
    - DDPG/TD3 is the SAC row in the limit \(\alpha_{\mathrm{ent}}\to0\). The greedy target (\(\eta_k=\beta=0\)) is projected onto deterministic actors by ascending \(Q\). Proposition 7.4 gives the objective \(\mathbb E_\pi Q+\alpha_{\mathrm{ent}}\mathcal H\), which reduces to \(Q(s,m_\theta(s))\), and 7.3.3 already notes the \(\sigma\to0\) limit.
    - REINFORCE and A2C take one first-order step on the linearized target line, with a Euclidean step in \(\theta\) in place of a KL term.
  - "Nearly every method of the chapter" is also ambiguous, because Chapter 8's own methods are only PMD, MPO and AWR.
- Fix:
  - (1) After the departures list, add: "Two main-line families are not rows. DDPG and TD3 are the SAC row at \(\alpha_{\mathrm{ent}}\to0\): a greedy target projected onto deterministic actors by ascending the critic ([Proposition 7.4](#prop-7-4), [Section 7.3.3](#sec-7-3-3)). REINFORCE and A2C ([Chapter 5](#sec-5)) take one gradient step on the expected advantage with no KL term, a Euclidean rather than KL proximal step in parameter space."
  - (2) In Takeaway 1, replace "Nearly every method of the chapter" with "Nearly every improvement rule of Chapters 2–8".
- Why it matters: the frame claims to cover every main-line method. The chapter just before it is the most visible omission.
- Evidence of search: `grep -n 'DDPG\|TD3\|REINFORCE\|A2C'` after line 3500 gives, in Chapter 8, only 3831 and 4179 (optimizer interfaces), and nothing in 8.5.

##### [R4-06] Theory 7.2(b) re-derives Theory 4.4 and Theory 3.6(i) without pointing to them, and 7.2 names Double DQN without a link
- Location:
  - Section 7.2, Theory 7.2 proof, NOTES 3181: "(b) \(Q\) is deterministic, so \(a^\ast\) is a function of \(e_1\) alone and is independent of \((e_2(a))_a\)."
  - Design choice, 3126: "Double DQN's decoupling of selection from evaluation helps little here".
- Dimension: 3 (restatement and missing link; design §4 thread "Maximization bias ↔ Double DQN, TD3's minimum")
- Severity proposal: Minor
- Problem:
  - The setting and first step of 7.2(b) are Theory 4.4 (1663–1680) word for word: one estimator selects, an independent one evaluates, and the evaluator is unbiased at the selected action. Its third inequality is Theory 3.6(i).
  - Theory 4.4 is linked only from its own section (1661), so the two results never point to each other.
  - The mechanism comparison at 3126 ("Double DQN's decoupling…") has no link to Section 4.3.
- Fix:
  - (1) Replace the opening of proof (b) with: "(b) Theory 4.4 with \(\widehat Q^A=\widehat Q_1\) and \(\widehat Q^B=\widehat Q_2\) gives \(\mathbb E[\widehat Q_2(s,a^\ast)]=\mathbb E[Q(s,a^\ast)]\) ([Theory 4.4](#theory-4-4)). Since \(\min(x,y)\le y\), the first inequality follows. The second holds pointwise, and the third is [Theory 3.6](#maximization-bias)(i) applied to critic 1."
  - (2) At 3126, write "Double DQN's decoupling of selection from evaluation ([Section 4.3](#sec-4-3))".
  - (3) Optionally, in Theory 7.2's *Why it matters*: "Part (b) is the double-estimator argument of [Theory 4.4](#theory-4-4) followed by a minimum."
- Why it matters: the reader sees the same argument proved twice and is never told so. The link also makes clear why TD3 needs a second critic rather than Double DQN's target network.
- Evidence of search: `grep -n 'theory-4-4'` finds only 1661 and 1663. `grep -n 'sec-4-3'` finds no hit in 2980–3510.

##### [R4-07] Offline RL's "the minimum of two critics does not fix this" (E2.1) never links Theory 7.2(a), and 7.2 has no pointer to the "exploiting evaluator error" thread (cross-range)
- Location:
  - E2.1, NOTES 4678: "Taking the minimum of two critics does not fix this: both are fitted to the same data and extrapolate under similar inductive biases".
  - 7.2 *Why it matters* (3177): "so the minimum does not remove overestimation that both critics share".
- Dimension: 3 (design §4 thread "Exploiting evaluator error: TD3 (7.2), offline extrapolation (E2.1), model exploitation (E3.1), reward hacking (E4.2)")
- Severity proposal: Minor (flag to the orchestrator for de-duplication with the E2 reviewer)
- Problem:
  - Both passages rest on the same fact, Theory 7.2(a): the penalty vanishes when the errors coincide. Neither points to the other.
  - The thread's origin, 7.1 Limits and 7.2, gives no forward pointer. Only E4.2 (5352) and Appendix C (7319) point back to 7.2.
- Fix:
  - (1) At 4678, write "Taking the minimum of two critics does not fix this ([Theory 7.2](#theory-7-2)(a): the minimum removes only the part of the error the critics do not share)".
  - (2) Append to 7.2 *Limits* (3218): "The same exploitation of evaluator error recurs with a fixed dataset ([Section E2.1](#sec-9-2)), a learned model ([Section E3.1](#ext-models-1)) and a learned reward model ([Section E4.2](#ext-sequences-2))."
- Why it matters: the thread is one of the design's named connections. A reader of E2.1 should see that the shared-error failure of twin critics has already been proved.
- Evidence of search: `grep -n '#theory-7-2'` finds 1285, 3193, 3494 and 4844, and not 4678. `grep '](#sec-9-2)\|ext-models-1\|ext-sequences-2'` finds no hit in 2980–3510.

##### [R4-08] Chapter 7 prerequisites: contraction is attributed to 2.3 (it is in 2.4), and 2.5 is used but not listed
- Location: Chapter 7 guide box, NOTES 2993: "[Section 2.3](#sec-2-3) (Bellman operators and contraction, for the soft Bellman equations)".
- Dimension: 2
- Severity proposal: Minor
- Problem:
  - Definition 2.5 (operators) is in 2.3. Proposition 2.7 (contraction, line 609), which 3283 cites, is in 2.4 ("Bellman fixed points and convergence", 603).
  - The proof of Proposition 7.5 (3342) is "the entropy-regularized counterpart of [Section 2.5](#sec-2-5)'s improvement argument", and 2.5 is not listed.
  - Lesser omissions: the convention links to 4.1 (frozen-target convention, 2997) and 5.4 (state-weighting convention, Remark 5.7, 3044).
- Fix: replace with "[Section 2.3](#sec-2-3) and [Section 2.4](#sec-2-4) (Bellman operators and contraction, for the soft Bellman equations), [Section 2.5](#sec-2-5) (policy improvement, for Proposition 7.5)". Optionally add "[Remark 5.7](#rem-5-3) (state-weighting convention)".
- Why it matters: the design requires that the prerequisites list every section the text uses. A student reviewing "contraction" in 2.3 does not find it there.

##### [R4-09] Chapter 8 prerequisites omit sections the text relies on
- Location: Chapter 8 guide box, NOTES 3527: "**Prerequisites:** [Section 2.5](#sec-2-5) (policy improvement), [Section 6.1](#sec-6-1) (entropy, KL, exponential tilt), …".
- Dimension: 2
- Severity proposal: Minor
- Problem: these sections are used and not listed:
  - [Section 3.4](#sec-9-1) (Retrace, coverage): five links, in MPO's evaluator, Algorithm 8.1 step 1.2, MPO *Limits*, and 8.2's closing paragraph.
  - [Section 3.3](#sec-3-3): Expected-SARSA backup without a ratio (3871); maximization bias, Theory 3.6, for AWR *Limits* (4132).
  - [Section 4.2](#sec-4-2): target-network refresh (Algorithm 8.1, step 1.2).
  - [Section 5.1](#sec-5-1-3): the policy-gradient theorem behind \(\partial J/\partial\pi(a\mid s)\) in "Why mirror descent" (3587).
  - [Section 2.4](#sec-2-4): a deterministic optimum exists (3815).
  - [Section 7.4](#sec-7-4): gradient paths (3819).
- Fix: append "[Section 3.3](#sec-3-3) (Expected SARSA, maximization bias) and [Section 3.4](#sec-3-4) (Retrace, coverage), for MPO and AWR; [Section 4.2](#sec-4-2) (target networks); [Section 5.1](#sec-5-1) (policy-gradient theorem, for "Why mirror descent"); [Section 7.4](#sec-7-4) (actor-gradient routes)".
- Why it matters: same as R4-08. Coverage and Retrace carry weight in MPO's *Limits*.

##### [R4-10] Key takeaways stronger than the text (Chapter 7, bullets 3 and 5; Chapter 8, bullets 2 and 4)
- Location and problem, with exact fixes:
  - **Chapter 7, 3494:** "The twin minimum is pessimistic by half the mean absolute disagreement of the critics' errors". Theory 7.2(a) proves this only for an action chosen independently of the errors. For the actor-selected action, part (b) gives only an inequality. Fix: "At an action chosen independently of the critics' errors, the twin minimum is pessimistic by half the mean absolute disagreement of their errors, …".
  - **Chapter 7, 3496:** "SAC's reparameterized gradient has lower variance than the score function". The text (3411) says the score-function form "typically has much higher variance". Fix: "typically has lower variance than the score function".
  - **Chapter 8, 4175:** "…with policy iteration as the \(\eta_k\to0\) limit and monotone improvement." Theory 8.2 requires exact action values. Fix: "…and, with exact action values, monotone improvement."
  - **Chapter 8, 4177:** "On Example B a reverse-KL fit keeps the return but loses a mode; a forward-KL fit loses return." The text (3742) says: "These are numerical findings for this target and family, not universal properties of either direction". At \(\alpha_{\mathrm{ent}}=1\) the fit centers at 0 (3794). Fix: "On Example B at \(\alpha_{\mathrm{ent}}=0.1\), a single truncated Gaussian fitted by reverse KL keeps the return but loses a mode, and one fitted by forward KL loses return (numerical fits)."
- Dimension: 2
- Severity proposal: Minor
- Why it matters: the design requires each takeaway to be no stronger than the text. Readers revise from the takeaways.

##### [R4-11] Benchmark anecdotes and external results stated as facts (7.1 *Limits*, 7.3 *Limits*, the OU-noise note)
- Location:
  - NOTES 3110: "Seed-to-seed variance on standard benchmarks is large ([Henderson et al., 2018](#ref-henderson-2018)), and TD3 and SAC have largely superseded DDPG."
  - 3472: "SAC learns more sample-efficiently and with less seed sensitivity than DDPG on MuJoCo".
  - 3106: "TD3 found no benefit from it over independent Gaussian noise".
- Dimension: 4 (design §5 removed benchmark anecdotes); 8
- Severity proposal: Minor
- Problem:
  - "Largely superseded" has no source and is a historical remark.
  - The MuJoCo comparison is a benchmark result stated as fact, not as the authors' claim.
  - "TD3 found" reads as an established fact.
  - None of the three serves the argument, except that the seed sensitivity backs the DDPG card's "Cost".
- Fix:
  - (1) At 3110, delete "and TD3 and SAC have largely superseded DDPG", and phrase the rest as: "Henderson et al. (2018) report large seed-to-seed variance for DDPG on standard benchmarks."
  - (2) At 3472, either delete the sentence or write "Haarnoja et al. (2018b) report better sample efficiency and lower seed sensitivity than DDPG on MuJoCo tasks."
  - (3) At 3106, write "Fujimoto et al. (2018) report no benefit from it over independent Gaussian noise."

##### [R4-12] The MPO card's *Fixes* gives publication history, not a failure mechanism
- Location: MPO card, NOTES 3851: "relative entropy policy search (REPS; [Peters et al., 2010](#ref-peters-2010)) was demonstrated only on small discrete and feature-based tasks."
- Dimension: 2 (the card field "Fixes" names the predecessor's failure); 4
- Severity proposal: Minor
- Problem:
  - Every other card names a mechanism. This one gives a history of demonstrations, worded as an absolute ("only").
  - Lineage Figure 9.4 draws REPS → MPO with a solid arrow ("repairing a failure"), so the card should name that failure.
  - The mechanism is already in the "Relation to REPS" paragraph (3861).
- Fix: "**Fixes:** REPS ([Peters et al., 2010](#ref-peters-2010)) bounds the KL of the joint state–action distribution and solves for sample weights through a dual, with no separately constrained fit of a parametric actor; MPO bounds the KL at each state and adds a constrained fit."

##### [R4-13] Soft Q-learning appears only in the SAC card (and as a lineage node), never in the body
- Location: SAC card, NOTES 3226: "the separate sampler network that soft Q-learning ([Haarnoja et al., 2017](#ref-haarnoja-2017)), a critic-only method, needs in order to draw actions".
- Dimension: 5 (term used without explanation); 7 (lineage rule "Nodes appear only for methods treated in the text": Figures 9.3 and 9.5 have an SQL node)
- Severity proposal: Minor
- Problem: the body of 7.3 never mentions soft Q-learning. A first-time reader cannot tell from the card why a critic-only method needs a sampler, or what SAC changes.
- Fix: after the sentence following Eq. (7.5) (3305), add: "Soft Q-learning ([Haarnoja et al., 2017](#ref-haarnoja-2017)) learns the soft critic alone, and must train a separate sampler network to draw actions from this target. SAC instead fits its actor to the target directly ([Proposition 7.4](#prop-7-4))."
- Evidence of search: `grep -n 'soft Q-learning\|haarnoja-2017'` finds 3226 (card), 4297 and 4348 (lineage), and 7593 (reference).

##### [R4-14] Chapter 7 terms used before they are glossed: "reverse-KL", "clipped double", "soft policy iteration"
- Location:
  - SAC card, NOTES 3229: "the reverse-KL fit of a squashed-Gaussian actor can collapse onto one mode".
  - Takeaway 3497: "its reverse-KL fit settles on one peak".
  - Theory 7.2 title (3152): "The clipped double critic is pessimistic".
  - Further reading 3504 and table 4152: "soft policy iteration".
- Dimension: 5
- Severity proposal: Minor
- Problem:
  - "Reverse" is first glossed at 3742 (8.2). Definition 6.1 (2367) also sets the convention that each use "names it by its arguments (old-to-new, target-to-actor)".
  - "Clipped double" is TD3's name for the twin minimum, and the body never uses it.
  - "Soft policy iteration" is never defined. The text has soft policy improvement (Proposition 7.5) and soft evaluation (Definition 7.3).
- Fix:
  - At 3229 and 3497, write "actor-to-target KL fit".
  - Retitle Theory 7.2 "The twin-critic minimum (clipped double Q) is pessimistic".
  - After Proposition 7.5, add one sentence: "Alternating exact soft evaluation ([Definition 7.3](#def-7-3)) with this improvement step is **soft policy iteration**."

##### [R4-15] The SAC row of the 8.5 table never states \(\beta=\alpha_{\mathrm{ent}}\), and the Notation page assigns \(\alpha_{\mathrm{ent}}\) the role of \(\eta\) (cross-range, line 225)
- Location:
  - 8.5 SAC row (4152): "Entropy, that is, KL to the uniform distribution up to sign and a constant; temperature fixed or adapted".
  - Notation (225): "SAC's entropy temperature (the role \(\eta\) plays in PMD and MPO)".
- Dimension: 1; notation
- Severity proposal: Minor
- Problem:
  - Proposition 8.4 (3702) and the SAC row put SAC at \(\eta_k=0\) and \(\beta=\alpha_{\mathrm{ent}}\) with a uniform \(\pi_{\mathrm{ref}}\). That makes \(\alpha_{\mathrm{ent}}\) a regularizer weight, not the proximal weight that \(\eta\) is in PMD and MPO.
  - The Notation entry tells the reader the opposite. The table cell never writes \(\beta=\alpha_{\mathrm{ent}}\).
- Fix:
  - In the table cell, write "Entropy with \(\beta=\alpha_{\mathrm{ent}}\): KL to the uniform distribution up to sign and a constant; temperature fixed or adapted".
  - At 225, write "SAC's entropy temperature: the tilt temperature of [Proposition 6.2](#prop-6-2), which in [Eq. (8.1)](#eq-8-9) is the regularizer weight \(\beta\) with a uniform reference".
- Why it matters: the proximal/regularizer distinction (Definition 8.5) is a stated learning goal of the chapter, and this entry blurs it for the clearest example.

##### [R4-16] Definition 8.7 restates the two lines of Eq. (8.1)
- Location: Section 8.2, NOTES 3758–3768: "These are the two lines of [Eq. (8.1)](#eq-8-9) with \(U_k=\widehat Q^{\pi_k}\): improvement builds \(\widetilde\pi_{k+1}\) and fitting projects it onto the family."
- Dimension: 3 (restatement); 5
- Severity proposal: Minor
- Problem:
  - Eq. (8.1) and the paragraph after it (3543) already define \(\widetilde\pi_{k+1}\) as the output of the target line and the fitted \(\pi_{\theta_{k+1}}\) as the output of the projection line.
  - Definition 8.7 defines both again, under new names ("ideal target", "represented policy"), a page after the reader has met them.
- Fix: turn Definition 8.7 into an unnumbered sentence before the diagram: "Call \(\widetilde\pi_{k+1}\) of [Eq. (8.1)](#eq-8-9) the **ideal target**, which need not belong to the **policy family**, and \(\pi_{\theta_{k+1}}\) the **represented policy**, which belongs to it and is used to act:" Keep the diagram. If the counter must stay stable, keep the label but cut the body to the diagram and one sentence.
- Why it matters: a second definition of objects already defined suggests they are different. A first-time reader may look for the difference.

##### [R4-17] The PMD closed form is displayed in both 6.3 and Proposition 8.1, and 8.1 does not point back to 6.3; DAPO's drift is said three times
- Location:
  - Section 8.1, NOTES 3556: "each realizes or approximates one update rule, previewed in [Section 6.1](#pmd-tilt-preview)".
  - The 6.3 paragraph `pmd-tilt-step` displays \(\pi_{k+1}\propto\pi_ke^{Q^{\pi_k}/\eta_k}\), with the greedy limit and the full-support requirement.
  - DAPO drift: 3730 "Recipes that set \(\beta=0\) have no fixed anchor and can drift like PPO", and 4170 "DAPO sets \(\beta=0\), so no fixed reference holds the policy and it can drift like PPO".
- Dimension: 3
- Severity proposal: Minor (low)
- Problem:
  - The tilt itself is stated in full once (Proposition 6.2). Propositions 7.4 and 8.1 are specializations with pointer proofs, which is fine.
  - The 6.3 paragraph, however, gives the full PMD step that Proposition 8.1 then states again. 8.1 links to the 6.1 preview, not to 6.3, so the reader is not told that this is the step already met.
  - DAPO's drift is said at 3730, at 4170, and again in E5.1 (5715).
- Fix:
  - At 3556, write "previewed in [Section 6.1](#pmd-tilt-preview) and stated, for the natural gradient, in [Section 6.3](#pmd-tilt-step)".
  - Delete the last sentence of 3730 ("Recipes that set \(\beta=0\) … ([Extension E5](#ext-rlvr)).") and keep the 8.5 bullet.

##### [R4-18] Chapter 8 navigation: the roadmap paragraph after Eq. (8.1) is overloaded, and the optional KL-direction block interrupts the main line of 8.1
- Location:
  - NOTES 3550: "[Section 8.1](#sec-8-2) studies the target line: policy mirror descent, its closed form and its improvement and convergence guarantees, the difference between a proximal term and a fixed-reference regularizer, and, by [Proposition 8.4](#prop-8-6), …".
  - 3656: "**KL direction (optional).** The tilt above comes from penalizing the target-to-old KL; reversing the arguments changes the solution."
- Dimension: 5
- Severity proposal: Minor (low)
- Problem:
  - Paragraph 3550 packs into one sentence the exact case, the policy-iteration limit, five contents of 8.1 with forward references to Proposition 8.4 and Eq. (8.4), and then 8.2, 8.3/8.4 and 8.5.
  - In 8.1, the "KL direction (optional)" block (3656–3684, with Theory 8.3) sits between PMD's guarantees and the fixed-reference tilt. The main line is proximal → regularizer → Definition 8.5 → Proposition 8.6, and the block splits it. Its own text tells the reader to skip it.
- Fix:
  - (1) Rewrite 3550 as a four-item list: "8.1: the target line, its exact PMD case and guarantees, and a fixed reference; 8.2: the projection line; 8.3–8.4: MPO and AWR, which implement both lines; 8.5: every method's choices."
  - (2) Move the block 3656–3684 to the end of 8.1, just before "From the exact rule to practical methods" (3732), and drop the skip instruction.

##### [R4-19] An unnumbered "*Remark (normalization)*" breaks the shared counter
- Location: Section 8.1, NOTES 3597: "*Remark (normalization).* [Algorithm 6.1](#alg-6-1) estimates \((1-\gamma)\nabla J\) instead of \(\nabla J\)".
- Dimension: 2
- Severity proposal: Minor (low)
- Problem: it is the only unnumbered remark in the file. Its content repeats Algorithm 6.1, step 1.5, and Appendix B.4.
- Fix: fold it into the preceding paragraph as "… is this update with \(\eta_k=(1-\gamma)/\alpha\) ([Kakade, 2001](#ref-kakade-2001)); [Algorithm 6.1](#alg-6-1), which estimates \((1-\gamma)\nabla J\), takes the step with \(\eta_k=1/\alpha\) ([Appendix B.4](#appendix-b-4-normalization))."
- Evidence of search: `grep -n '^\*Remark'` finds only 3597.

##### [R4-20] \(\xi\) is overloaded but missing from Appendix A
- Location: TD3, NOTES 3134: "\xi_i&\sim\mathcal N(0,\sigma_{\mathrm{smooth}}^2 I)". Other uses: Proposition 6.12 (2694, "\(+\xi(s)\)", a state function) and IQL (4735, \(V_\xi\), state-value parameters).
- Dimension: notation (6)
- Severity proposal: Minor (low)
- Fix: add an Appendix A row: "\(\xi\), \(\xi_i\) | \(\xi(s)\): state-only null-space term in [Proposition 6.12](#prop-6-12); \(\xi_i\): TD3's target-smoothing noise ([Eq. (7.4)](#eq-7-4)); \(\xi\): parameters of IQL's state value \(V_\xi\) ([Section E2.2](#sec-9-3))".
- Evidence of search: `\xi` occurs at 2694, 2702, 3134–3214 and 4731–4788. The Appendix A rows (6557–6600) have no \(\xi\) entry.

---

#### Challenges to decisions

None. The kept items in my range (the tanh Jacobian; "Why mirror descent"; Proposition 8.10 and Theory 8.11 inside MPO; the 8.5 extension rows; the proofs of Theory 8.2 (ii)–(iii)) all serve the argument.

---

#### Checked and fine

**Guide-box questions, mapped to where each is answered**
- Chapter 7, Q1 (critic trains actor without a ratio): answered at 3083 ("Neither update needs an importance ratio…").
- Chapter 7, Q2 (exploitation; TD3's three changes): answered at 3124–3126 and in Theory 7.2.
- Chapter 7, Q3 (what SAC optimizes; KL fit to a Boltzmann target): answered by Definition 7.3, Eq. (7.5), Proposition 7.4 and the remark after Eq. (7.8).
- Chapter 7, Q4 (pathwise versus score function): answered by the 7.4 table and the paragraph after Eq. (7.7).
- Chapter 8, Q1 (single step): answered by Eq. (8.1) and the 8.5 table.
- Chapter 8, Q2 (exact update; proximal versus regularizer): answered by Proposition 8.1, Theory 8.2, Proposition 8.4 and Definition 8.5.
- Chapter 8, Q3 (what a fitted actor loses; what families offer): answered by Example B in 8.2, Theory 8.8, Proposition 8.9 and the interfaces table.
- Chapter 8, Q4 (MPO and AWR as a supervised fit; what they give up): answered by Eqs. (8.5)–(8.9), Proposition 8.10, and the *Limits* of 8.3 and 8.4.
- Chapter 8, Q5 (KL direction and anchor per method): answered by the 8.5 table and Theory 8.3.

**Main line**
- Chapter 7 picks up "on-policy data only" in its opener (2982), which matches Chapter 6's handoff (2955) and the Preface (102).
- The Chapter 8 opener picks up the representation limit through SAC's target versus its actor (3513–3515).

**Section-by-section development of Eq. (8.1)**
- 8.1 develops the target line: PMD, the exact case, guarantees, the KL direction, the fixed reference, and bounded drift.
- 8.2 develops the projection line.
- 8.3 and 8.4 carry targets and fits, apart from the explicit mapping requested in R4-03.

**8.5 table rows checked against source text**
- Policy iteration; tabular natural policy gradient (Proposition 6.12); TRPO (old-to-new, 2819); PPO (entropy bonus, 2928); SAC (Proposition 8.4); MPO; AWR (4081).
- IQL (4741, 4770); PPO-based RLHF (k1 in the reward, 5238–5242); DPO (Proposition E4.4); iterative DPO (5533).
- GRPO and DAPO (Proposition E5.3; table at 5793); Kimi k1.5 (5717); best-of-n (Proposition E5.6); rejection-sampling fine-tuning (5927); AlphaZero (Remark E3.2); Ent-PPO (6523).
- Only R4-01 and R4-15 are inconsistencies.

**Chapter frame**
- Algorithm cards are present with all six fields in 7.1, 7.2, 7.3, 8.3 and 8.4.
- Algorithm boxes are numbered hierarchically.
- Algorithm 7.2's step citations (1.2.2, 1.2.3, 1.2.4 and 1.2.5) match Algorithm 7.1.
- Theory 7.2, 8.2, 8.3, 8.8 and 8.11 all have the *Setting*, *Claim*, *Why it matters* and *Proof* fields.
- Both chapters close with Key takeaways and Further reading.

**Running examples**
- Example B continues coherently: pathwise step (7.1), soft target (7.3.2), forward and reverse fits (8.2), squashed-Gaussian bimodality (Theory 8.8), and MPO's weighted candidates and moment matching (8.3). It connects SAC's target to actor fitting, as the design intends.
- Example A in 8.1 is consistent with the definition: the \(s_1\) actions terminate, so \(Q(s_1,\cdot)\) is policy-independent. The odds \(4^k\) are correct for \(\eta=1/\log2\), and the temperature is shared with the MPO example.

**Design §4 threads**
- The soft Bellman operator is a contraction (3283).
- Soft values ↔ GFlowNets: E8.4 links back to 7.3 and Proposition 7.4 (6438, 6486).
- Soft values ↔ value-based LLM RL: E4.3 links back to 7.3 (5551).
- Theory 3.6 ↔ Theory 7.2 are linked both ways (1285, 3177).
- Proposition 8.6 ↔ E4.5 are linked by a pointer proof (no restatement).

**Spot checks of mathematics**
- The Theory 8.8 density ratio \(\tfrac43 3^{-1/4}\approx1.013\) and the mode condition \(\sigma^2=\tfrac12\ln3\) are correct.
- The Theory 8.2(iii) telescoping argument checks out.
- The pathwise step in Example B checks out: \(r'(\pm0.5)=\pm1.5\).
- The MPO weights 0.4/0.2/0.4 and the moments \((0,0.8)\) are correct.

**Notation**
- \(\mu\) (behavior, pre-squash mean, start distribution, \(\mu_{\mathrm G}\)), \(\alpha_{\mathrm{ent}}\), \(\epsilon_{\mathrm{KL}}\), \(\epsilon_{\mathrm{proj}}\), \(c\), \(x\) and \(q\) are all listed in Appendix A.

**External claims**
- TD3's ablation (3218), MPO's use of Retrace and its follow-up (3865), and the PMD rates in Theory 8.2(iv) are all phrased as the authors' results.

---

#### What works well (preserve)

- **Eq. (8.1) as the organizing device.** The ingredient list, the 8.5 table, and the extension pointers back to it (for example Remark E3.2, E4.5 and Ent-PPO) make one frame cover methods from policy iteration to RLHF. The table rows are accurate against their sources.
- **Example B as the thread from SAC to fitting.** The same two-peak reward carries the reader from the pathwise step, through the soft target and both KL directions, to Theory 8.8 and MPO's moment-matching failure, with exact numbers that can be checked.
- **Theory 7.2 with Figure 7.1.** The decomposition into an independent-action penalty and a selection bias, with honest limits ("idealizations of the mechanism, not exact statements about TD3"), is a model of a claim stated exactly as strongly as its proof.
- **The proximal versus regularizer distinction** (Definition 8.5, Proposition 8.6), with the bounded-drift bound reused by E4.5, is crisp and is reused across the notes.
- **Algorithm boxes for DDPG, TD3 and SAC.** TD3 is expressed as step-wise replacements of DDPG, which makes the three methods' differences auditable.


---

### Appendix R5

#### R5 findings: Optional-extensions intro, E1 (distributional), E2 (offline RL and exploration), E3 (model-based RL)

Range read in full: NOTES lines 4490–5204. Other parts read to check links and definitions: Preface and Notation (91–232), Example A (362–380), Remarks 2.10–2.11 (758–780), Section 3.4 and Example 3.9 (1296–1340), Section 7.1 Limits and 7.2 (3106–3128), Theory 8.3 (3650–3680), the 8.5 table rows (4160–4166), every main-chapter line that links into E1–E3, Appendix A (6555–6596), and the reference entries cited in the range.

No major findings. Dimension 1 is met: every link from the main chapters into E1–E3 is an optional pointer. They are at lines 1077, 1293, 1378, 1720, 3042, 3146, 3531, 3843 and 4136, plus the Chapter 9 tables (4224–4469), and no main-line argument needs them.

---

#### Minor

##### [R5-1] The "exploiting evaluator error" thread is not linked at its E2.1 and E3.1 endpoints
- Location:
  - E2.1, line 4678: "Taking the minimum of two critics does not fix this: both are fitted to the same data and extrapolate under similar inductive biases".
  - E2.1, line 4689: "a critic fitted to recorded actions can be arbitrarily wrong between and beyond them, and a maximization seeks out the largest error."
  - E3.1, line 4946: "in general a planner that maximizes over a learned model selects its favorable errors, the [optimizer's curse](#maximization-bias) applied to dynamics".
  - E3.4 card, line 5076: "**Cost:** the actor exploits model error".
- Dimension: 3 (connections)
- Severity proposal: Minor
- Problem: DESIGN §4 names the thread "Exploiting evaluator error: TD3 (7.2), offline extrapolation (E2.1), model exploitation (E3.1), reward hacking (E4.2)".
  - E4.2 (line 5352) links 7.2 and E2.1.
  - E2.1 links neither TD3 (Section 7.2 or Theory 7.2) nor Theory 3.6, although its first quoted sentence refers to TD3's twin-critic minimum without naming it.
  - Theory 3.6 is listed in the E2 guide box as a prerequisite "for the remarks of E2.1", but E2.1 never cites it. Its only use in E2 is in E2.3 (line 4844).
  - E3.1 links only Theory 3.6. It does not point to the actor–critic case (7.2), the offline case (E2.1) or the reward-model case (E4.2), and nothing points to E3.1 from 7.2, E2.1 or E4.2.
- Fix:
  - Line 4678: replace "Taking the minimum of two critics does not fix this:" with "Taking the minimum of two critics, TD3's remedy for online exploitation ([Section 7.2](#sec-7-2)), does not fix this:".
  - Line 4689: append ", the maximization bias of [Theory 3.6](#maximization-bias) at its extreme" after "a maximization seeks out the largest error".
  - Line 4946: after "applied to dynamics instead of action values", add: "; it is the same failure as an actor climbing a critic ([Section 7.2](#sec-7-2)) and an offline maximizer leaving the data ([Section E2.1](#sec-9-2))".
  - Optionally, in E4.2 (line 5352), add "(the model-based version is [Section E3.1](#ext-models-1))" after the offline pointer.
- Why it matters: this is one of the main failure modes in the notes. A reader who meets it in E2 or E3 should see that it is the TD3 failure again, not a new one.
- Evidence of search:
  - Links inside E2.1 (lines 4664–4702) go only to coverage-counterexample, ext-models, fig-f7, sec-4-1-3, sec-8-4, sec-9-1, sec-9-3, theory-4-3 and references. There is no sec-7-2, theory-7-2 or maximization-bias.
  - `grep -n 'ext-models-1'` finds only lines 1077, 4881 (the anchor) and 7325, so nothing in 7.2, E2.1 or E4.2 points to E3.1.

##### [R5-2] The extensions list and the E2/E3 guide boxes disagree on dependencies
- Location:
  - Optional extensions, line 4496: "Builds on Chapters [1](#sec-1) to [5](#sec-5), [7](#sec-7) and [8](#sec-8) and on [Section 6.2](#sec-6-2)."
  - Line 4492: "the extensions are independent of one another, except where a bullet below names another extension or section as a prerequisite (E5 and E8 build on E4)".
  - E3 guide box, line 4877: "tree search also uses the UCB idea of [Section E2.3](#sec-9-4)".
  - E2 bullet, line 4495: "Builds on Chapters [3](#sec-3), [4](#sec-4), [6](#sec-6), [7](#sec-7) and [8](#sec-8)." The E2 guide box (line 4660) also lists "[Remark 2.10](#rem-2-7a) (shaping)".
- Dimension: 1 (main line; extension dependencies)
- Severity proposal: Minor
- Problem: the E3 guide box lists Section E2.3 as a prerequisite, but the list of extensions says E3 depends on no other extension. The E8 bullet already uses the right pattern ("[Section E2.3](#sec-9-4) is cited only for exploration"). The E2 bullet also leaves out Remark 2.10 (Chapter 2), which its guide box lists.
- Fix:
  - E3 bullet: append "; [Section E2.3](#sec-9-4) is cited only for the UCB bonus of tree search".
  - E2 bullet: change it to "Builds on [Remark 2.10](#rem-2-7a) and Chapters 3, 4, 6, 7 and 8."
  - Alternative: E3.3 already gives the UCB formula in full (line 4978), so the guide box could call E2.3 an optional pointer instead.
- Why it matters: a reader or lecturer who picks extensions from this list is told that E3 can be read without E2.

##### [R5-3] The guide-box prerequisites leave out sections that the E2 and E3 texts use
- Location: E2 guide box (line 4660) and E3 guide box (line 4877).
- Dimension: 2 (chapter frame)
- Severity proposal: Minor
- Problem: DESIGN §3 requires that the prerequisites list "every section the text really uses". Listing the internal links in each body against its guide box gives these gaps:
  - **E2** uses Section 8.2 twice in E2.2 Limits, and the box does not list it:
    - line 4797: "a family that must represent the weighted action distribution ([Section 8.2](#sec-8-6))";
    - line 4799: "The gap is a case of fitting consuming improvement ([Section 8.2](#sec-8-1))".
  - **E3** uses three things the box does not list:
    - Theory 3.6 (Section 3.3) at line 4946, "the [optimizer's curse](#maximization-bias)";
    - Example B (Section 4.4) at line 5102, "the lesson of [Example B](#example-b) applied to dynamics";
    - Theory 8.3 and Eq. (8.3) (Section 8.1), and Section 8.5, in Remark E3.2 at line 5032, "the rational reweighting of [Eq. (8.3)](#eq-8-2)". The box lists only Eq. (8.1) "for Remark E3.2".
- Fix:
  - E2 box: add "[Section 8.2](#sec-8-1) (fitting consumes improvement; for the Limits of E2.2)".
  - E3 box: add "[Theory 3.6](#maximization-bias) (maximization bias) and [Example B](#example-b), for the remarks of E3.1 and E3.4", and change "[Eq. (8.1)](#eq-8-9) (the generic step, for Remark E3.2)" to "[Eq. (8.1)](#eq-8-9) and [Theory 8.3](#theory-8-5) (the generic step and the reversed-KL reweighting, for Remark E3.2)".
  - This follows the E2 box, which already uses the phrase "for the remarks of E2.1 and E2.3".
- Why it matters:
  - Theory 8.3 sits in an aside of Section 8.1 marked "KL direction (optional)", so a reader who skipped it will not follow Remark E3.2.
  - A reader who skipped Section 8.2 will not follow "fitting consuming improvement".
- Evidence of search: the internal links in the E2 body (lines 4662–4860) and the E3 body (lines 4880–5200), with references excluded, compared with each box.

##### [R5-4] Theory E1.2 is the only Theory block in the notes without Setting, Claim and Why it matters
- Location: E1, line 4609: "**Theory E1.2 (Cited results: contraction and projection).** Compare return-distribution functions by \(\bar d_p\). Then:"
- Dimension: 2 (chapter frame)
- Severity proposal: Minor
- Problem:
  - An awk scan of every `<div class="theory">` block shows that only Theory E1.2 has none of the fields *Setting*, *Claim* or *Why it matters*.
  - Other cited-result blocks, such as Theory 3.3 and 3.5, use the fields.
  - The interpretation the block needs sits outside it, in the paragraph after it (line 4619: "Items 2 and 3 have the shape of [Theory 4.2]...").
- Fix: restructure the block without changing its content.
  - *Setting.* Return-distribution functions on finite state and action sets with bounded rewards, compared by \(\bar d_p\) or \(\bar\ell_2\); exact operators without function approximation.
  - *Claim.* Items 1–3, as they stand.
  - *Why it matters.* Move in the paragraph at line 4619 and the sentence "The distributions themselves need not converge even when the greedy rule does, and with function approximation none of these guarantees transfers to the deep algorithms."
  - *Proof.* Not reproduced; see the cited papers.
- Why it matters: the guide box asks "Which contraction guarantees hold ... and which fail?", and the frame is how a reader learns where a claim's conditions are stated.

##### [R5-5] External results stated as fact rather than as the authors' claims, and one missing condition
- Location and fix:
  - (a) E2.2, line 4799: "Advantage-weighted extraction also makes less use of a learned \(Q\) than behavior-regularized pathwise extraction ([Park et al., 2024](#ref-park-2024))." This is an empirical finding of that paper. Change it to: "[Park et al., 2024](#ref-park-2024) report that advantage-weighted extraction makes less use of a learned \(Q\) than behavior-regularized pathwise extraction."
  - (b) E3.3 Limits, line 5065: "Gumbel MuZero samples root actions without replacement and keeps a policy-improvement guarantee with few simulations". The guarantee in Danihelka et al. holds when the root action values are evaluated correctly. Change it to: "Gumbel MuZero samples root actions without replacement and, its authors show, improves the policy even with few simulations when the root action values are correct ([Danihelka et al., 2022](#ref-danihelka-2022))."
  - (c) E3.4, line 5119: "Together with the return normalization of the actor update below, it lets one set of hyperparameters work across reward scales." Change it to: "...the authors credit it, together with the return normalization of the actor update below, with letting one set of hyperparameters work across reward scales ([Hafner et al., 2023](#ref-hafner-2023))."
  - (d) E3 Further reading, line 5198: "matching AlphaZero without the rules". Change it to "reported to match AlphaZero in Go, chess and shogi without being given the rules".
- Dimension: 8
- Severity proposal: Minor
- Why it matters: DESIGN §5 says external results are written as the authors' claims. Items (a) and (c) are empirical findings that read as established facts. Item (b) states a theorem without the condition it needs.

##### [R5-6] Exploration: the noisy-TV sentence suggests that RND is the bonus attracted to noise
- Location: E2.3, line 4842: "The RND bonus is the error of a network trained to predict a fixed random network's output on the state. Unlearnable randomness can attract a novelty bonus, the \"noisy TV\" problem."
- Dimension: 5 (ambiguous reference) and 8
- Severity proposal: Minor
- Problem: the two sentences do not say which bonuses suffer from the noisy-TV problem. Placed together, they suggest RND does. The problem mainly affects prediction-error bonuses on the next state, the forward-model row (Pathak et al.), whose error never shrinks under stochastic transitions. RND predicts a deterministic function of the current state, and Burda et al. designed it to remove that source of error.
- Fix: replace both sentences with "The RND bonus is the error of a network trained to predict a fixed random network's output on the current state. A bonus that predicts the next state, such as forward-model error, is drawn to unlearnable randomness, because its error never shrinks there (the \"noisy TV\" problem); RND's target is a deterministic function of the state, which removes that source of error, although observations that are genuinely new each time still attract it."
- Why it matters: the reader cannot tell which design choice addresses which failure, which is the whole point of the table.

##### [R5-7] E1's evidence paragraphs use undefined method names and benchmark lists
- Location:
  - E1, line 4621: "in Rainbow's ablation the distributional loss ranked just below prioritized replay and multistep targets".
  - E1, line 4623: "scales better on Atari, robotic manipulation, chess without search and a Wordle agent task. Among their losses, HL-Gauss, which does not model the return distribution, outperforms C51".
- Dimension: 5 (term before definition) and 4 (focus)
- Severity proposal: Minor
- Problem:
  - "Prioritized replay" appears nowhere else in the notes (`grep -ni prioritized` finds only line 4621).
  - "HL-Gauss" is never defined: the only hit is line 4623, and the text says only what it does not do.
  - The list of four benchmark domains is a benchmark anecdote that the argument does not use.
- Fix:
  - Line 4621: change it to "ranked just below prioritized replay (sampling transitions with large TD errors more often) and multistep targets".
  - Line 4623: change it to "report that training value functions with categorical cross-entropy instead of regression scales better across several domains. Among their losses, HL-Gauss, which spreads each scalar target over neighboring bins with a Gaussian and so does not model the return distribution, outperforms C51 on online Atari, ...".
- Why it matters: the paragraph answers the fourth guide-box question, why distributional RL helps. Its conclusion, that the cross-entropy loss may matter more than the distribution, depends on the reader knowing what HL-Gauss is.

##### [R5-8] E1 uses "expectile" before E2.2 defines it
- Location: E1, line 4573: "For \(\kappa>0\) the minimizer is no longer exactly the quantile (it moves toward an expectile, [Section E2.2](#sec-9-3))".
- Dimension: 5
- Severity proposal: Minor
- Problem: E1 comes before E2, and the extensions can be read separately. The term "expectile" is defined only in Definition E2.1 (line 4723). A reader of E1 alone meets an undefined term.
- Fix: change it to "(it moves toward an expectile, the minimizer of the asymmetric squared loss, which the Huber loss approaches for large \(\kappa\); [Definition E2.1](#def-9-6))".
- Evidence of search: `grep -n expectile` first finds lines 4155, 4224 and 4459 (tables in 8.5 and Ch 9, which give no definition), then 4573, then the definition at 4723.

##### [R5-9] Algorithm E3.2 mixes three Dreamer versions in one box
- Location: Algorithm E3.2, lines 5169–5180:
  - "slowly updated copy of the critic (DreamerV2 onward)";
  - step 1.4: "DreamerV2 computes the targets with the copy ... while DreamerV3 computes them with the current critic";
  - step 1.5: "plus an entropy bonus in DreamerV2–V3 (not in DreamerV1). ... (DreamerV2 sits between the two ...)", with substeps 1.5.1 (V1) and 1.5.2 (V3).
  - Line 5117 adds KL balancing (V2/V3) and free bits (V3).
- Dimension: 4 (over-detailed aside) and 5 (overloaded passage)
- Severity proposal: Minor
- Problem: the box is meant to state "the complete update loop" (Conventions), but steps 1.4 and 1.5 read as version history. A first-time reader cannot pull out one runnable algorithm. The V1/V2/V3 differences in target and actor gradient are not used anywhere later. The Chapter 9 table row at line 4460 needs only "pathwise or score-function".
- Fix:
  - State the box for DreamerV3, the version the text and Further reading recommend:
    - step 1.4: λ-returns from the current critic, regularized toward the slow copy;
    - step 1.5: score-function gradient with the normalized advantage and an entropy bonus.
  - Add one sentence after the box: "DreamerV1 instead backpropagated the imagined return through the learned dynamics, a [pathwise gradient](#sec-7-1) through the model as well as the critic, which is the 'gradients through the model' row of [Section E3.2](#ext-models-2); DreamerV2 used target-network critic targets and mixed the two gradients."
  - Keep the DreamerV1 mention, because the E3.2 table and the Key takeaways cite DreamerV1 for gradients through the model.
- Why it matters: an algorithm box is where a student checks their understanding of the loop. Version branches inside it hide the loop.

##### [R5-10] E2.2's closing paragraph: AntMaze is undefined, and the paragraph mixes two points
- Location: E2.2, line 4801: "Online fine-tuning keeps IQL's three losses. ... IQL reports strong offline results where stitching matters, in particular on AntMaze". The card at line 4713 also uses "0.9 on AntMaze".
- Dimension: 5
- Severity proposal: Minor
- Problem:
  - AntMaze is never described (`grep -n AntMaze` finds only lines 4713, 4801 and 4858). The reader cannot see why it is the benchmark "where stitching matters".
  - The paragraph also sets a remark on online fine-tuning next to an unrelated offline result.
- Fix:
  - Move the last sentence to the end of the Bottleneck paragraph (line 4715) and gloss the benchmark: "IQL reports its strongest offline gains where stitching matters, on AntMaze, maze-navigation tasks whose datasets contain trajectories between other start and goal points ([Kostrikov et al., 2021](#ref-kostrikov-2021-iql))."
  - Keep the two online fine-tuning sentences as they are. They do not develop offline-to-online methods, which DESIGN §1 puts out of scope, and they link to E2.3.
- Why it matters: the bottleneck claim about stitching then has its evidence next to it, and the benchmark name means something.

##### [R5-11] Two Key takeaways are slightly stronger than the text
- Location:
  - E1, line 4634: "neither guarantee survives function approximation."
  - E2, line 4851: "whereas optimistic Q-learning succeeds within \(n+1\)."
- Dimension: 2 (Key takeaways)
- Severity proposal: Minor
- Problem:
  - E1: the text (line 4615) says only that "none of these guarantees transfers to the deep algorithms", meaning the theorems do not cover them. "Does not survive" reads as a proven failure.
  - E2: Theory E2.3(ii) needs \(\widehat Q_0\equiv1\) (an upper bound on the values), step size one, and the deterministic chain. "Optimistic Q-learning" alone suggests that any optimistic initialization works.
- Fix:
  - E1: change "neither guarantee survives function approximation" to "neither guarantee covers the deep algorithms with function approximation".
  - E2: change the end of the takeaway to "whereas Q-learning with optimistic initial values (\(\widehat Q_0\equiv1\)) and step size one succeeds within \(n+1\)".
- Why it matters: DESIGN §3 requires every Key takeaway to be no stronger than the text.

##### [R5-12] E1 has no running-example continuation, though Example A fits naturally
- Location: E1, lines 4532–4627. There is no "Example A (continued)" between the Bottleneck and the Key takeaways.
- Dimension: 2 (running examples)
- Severity proposal: Minor (low priority)
- Problem: E1's Bottleneck makes the abstract point "Two actions with equal means can differ in spread ... or tail risk", and its last paragraph introduces risk-sensitive control. Example A illustrates both with numbers the reader already has. E2 and E3 each carry an Example A continuation; E1 does not.
- Fix: insert before "Using the full distribution beyond an auxiliary target ..." (line 4627):
  "**Example A (continued).** Under the optimal policy, \(Z(s_1,\mathrm{try})\) is \(0\) or \(4\) with probability \(\tfrac12\) each, and \(Z(s_0,\mathrm{go})=\gamma Z(s_1,\mathrm{try})\) is \(0\) or \(3.6\), with mean \(1.8\), whereas \(Z(s_0,\mathrm{stop})\) is the point mass at \(1\). QR-DQN with \(N=2\) represents both exactly (quantiles \(0\) and \(3.6\) for go), and the mean-greedy rule goes. A risk-averse rule that acts on the mean of the worst half of outcomes (CVaR at level \(\tfrac12\)) compares \(0\) with \(1\) and stops: the distribution changes the decision only when the decision rule changes."
  - Numbers checked against Example A (line 364): \(\gamma=0.9\), stop pays 1, try pays 0 or 4 with probability 1/2 each.
  - QR-DQN check: with \(N=2\) the levels are \(\tau=\tfrac14,\tfrac34\), whose quantiles are 0 and 3.6.
- Why it matters: it shows, with the reader's own numbers, the extension's central point that a mean-greedy rule leaves decisions unchanged.

---

#### Challenges to decisions

None.

---

#### Checked and fine

- Dimension 1: every main-chapter link into E1–E3 is an optional pointer (lines 1077, 1293, 1378, 1720, 3042, 3146, 3531, 3843, 4136). No main argument needs them.
- DESIGN §4 coverage thread: Section 3.4 (line 1378) points to E2.1 and E2.3, and E2.1 opens from Section 3.4 and Example 3.9. Linked both ways.
- Simulation lemma and performance difference: Theory E3.1 "Why it matters" links Proposition 6.4 and explains the correspondence. The link runs one way only, which is enough for a pointer.
- Shaping and intrinsic bonuses: E2.3 (line 4842) links Remark 2.10 and explains why a bonus changes the optimal policy.
- AlphaZero's reversed KL and PMD: Remark E3.2 links Eq. (8.1), Eq. (8.3) and Section 8.5, and the AlphaZero row of the 8.5 table links Remark E3.2 and Theory 8.3. Linked both ways.
- All guide-box questions in E1, E2 and E3 are answered in the text:
  - E1 Q1 in the Bottleneck, Q2 in items 1–2, Q3 in Theory E1.2, Q4 in Limits;
  - E2 Q1 in E2.1, Q2 in E2.2 and its Limits, Q3 in E2.3 and Theory E2.3;
  - E3 Q1 in E3.1, Q2 in the E3.2 table, Q3 in E3.3 and Remark E3.2 plus the MuZero paragraph, Q4 in E3.4.
- Algorithm cards in E1, E2.2, E3.3 and E3.4 have all six fields, and the step citations ("steps 2.3–2.6", "Steps 2.2–2.4 ... step 2.5", "steps 1.4 and 1.5") match their boxes.
- Example A (continued) numbers:
  - E2.2: \(m_\tau=2\tau\); 1, 1.4 and 1.8 at \(\tau=\tfrac12\), 0.7 and 0.9.
  - E3.1: threshold \(1/3.6\approx0.28\), stop probability \(1/8\), expected loss 0.1.
  - Figure E2.1: \(-(0.82)^2\approx-0.67\).
- Proofs re-derived in passing:
  - Theory E2.2 proof, including the bound \(h_\tau(v)\ge\tau p\varepsilon/2-(1-\tau)(M-Q_{\min})\);
  - Theory E2.3(ii), the induction that the correct action keeps a positive value;
  - Theory E3.1, the bound and the \(2\delta\) consequence;
  - MOPO's lower-bound argument, unrolled along the model's trajectory;
  - the reward-error term \(\varepsilon_r/(1-\gamma)\);
  - Remark E3.2's closed form \(y=\lambda_NP_\theta/(c-\bar Q)\);
  - the limit of the quantile Huber loss \(\mathcal L_\kappa/\kappa\to|u|\).
- Theory E1.2 item 1, "not a contraction in any metric": the source has this wording. Bellemare et al. (2017), §3.4: "this operator is not a contraction in any metric between distributions".
- IQL card values (\(\tau_{\mathrm{exp}}\) = 0.7 on locomotion, 0.9 on AntMaze) and AlphaZero's \(\epsilon_{\mathrm{root}}=0.25\) and 800 simulations match the papers.
- MuZero values (\(n=10\) on Atari, \(K=5\), final outcome on board games) match the paper.
- DreamerV3 details (free bits at one nat, the 5th-to-95th-percentile return scale, critic regularized toward the slow copy) match the paper.
- External claims that are already worded as the authors' claims: "IQL reports", "[Farebrother et al.] report", "[Bellemare et al.] suggest", Rainbow's ablation ranking, and Genie (kept on purpose).
- References cited in the range are consistent in format. Preprints carry arXiv-only entries, or a "Published at / Published as" note (Kostrikov 2021, Hafner 2023), the same pattern as the other such entries.
- Appendix A covers the overloaded symbols of the range: \(\tau\) family, \(\kappa\), \(\beta\) (optimism weight), \(\widehat\sigma\), \(M\), \(h_\tau\), \(h_t\), \(H\), \(P_\theta\), \(\psi\), \(Z\) (return distribution), \(\bar d_p\), \(v\), \(u\).
- Out-of-scope check (DESIGN §1): E1–E3 propose no DAgger, GAIL, IRL, OPE estimators, regret theory or offline-to-online methods. The two-sentence online fine-tuning remark in E2.2 only bridges to exploration.

#### What works well

- E2 states the offline failure once, in Figure E2.1 and Example 3.9, and makes every remedy in the strategy table answer "how is the critic kept away from unsupported actions". The "Optimism online, pessimism offline" paragraph then turns the same ensemble spread into the exploration bonus. This is an excellent connective passage.
- Theory E2.2 says exactly what it proves and what it only interprets (its "Reading": "it is not a convergence result"), and the Example A continuation makes the expectile ceiling concrete.
- Theory E3.1 is proved in full, tied to the performance difference, and then used to derive MOPO's penalty. Example A then shows model error interacting with exploration, with exact numbers.
- Remark E3.2 places AlphaZero inside the generic step Eq. (8.1) with the KL direction stated, which carries the Chapter 8 frame into planning.
- E1 is honest about what is not known (decision rule unchanged, auxiliary-target hypothesis not established, the HL-Gauss evidence), which is the right register for PhD readers.


---

### Appendix R6

#### R6 findings: Extension E4 (RLHF, preference optimization) and Extension E5 (RLVR), NOTES lines 5205–5958

I read the whole range in full. PDF pages 133–154 were rendered and inspected. Notes on the searches:

- Links into E4/E5 anchors from the main chapters (lines 233–4489) were listed by a script over all 47 anchors in the range.
- All checks used grep over the whole of NOTES.
- I checked by hand the worked numbers and short derivations in the range (see "Checked and fine"). None is wrong.

**Severity summary:** 0 Major, 23 Minor, 0 Challenge.

---

#### Minor findings (ranked by importance)

##### [R6-01] Two E5 Key takeaways are stronger than the text (cause of the pass@K reversal; remedies for entropy collapse)
- **Location.** E5, Key takeaways, line 5938: "that reversal reflects diversity lost in training, and prolonged training with KL control may expand what is solvable". Line 5936: "Entropy collapses when probable outputs carry high advantage, and clip-higher or covariance-based clipping counters it."
- **Dimension.** 2 (Key takeaways), 8.
- **Severity proposal.** Minor.
- **Problem.**
  - (a) The body is hedged at line 5854: "A likely cause is diversity lost during training". That is the notes' own conjecture and carries no citation. The takeaway turns it into a fact ("reflects").
  - (b) The body reports the remedies as the authors' claims ("DAPO reports", "Cui et al. … restricts", line 5826 "were reported").
  - (c) The takeaway states as fact that they "counter" collapse.
  - (d) The takeaway calls KL-Cov "clipping", but it is a KL penalty (line 5825).
  - (e) The entropy mechanism is a first-order result for a tabular softmax (line 5816: "For a tabular softmax policy at one state … to first order"). The takeaway drops that qualifier.
- **Fix.** Replace the two bullets.
  - "With \(\beta=0\) the KL bound no longer applies. For a softmax policy, to first order, entropy falls when probable outputs carry high advantage; DAPO's clip-higher and Cui et al.'s covariance-based controls are reported to counter the collapse."
  - "A tilt reweights within the reference's support, so it predicts that the trained model's pass@\(K\) advantage over the base model vanishes as \(K\) grows large, not that the base model wins; a likely cause of that reversal is diversity lost in training, and ProRL reports that prolonged training with KL control can expand what is solvable."
- **Why it matters.** Students quote Key takeaways. A conjecture stated as a finding, and a reported remedy stated as an established fix, would be passed on as settled results.

##### [R6-02] E4.2: the overoptimization curve is presented as a consequence of maximization bias and as a law, but it is an empirical fit from one study
- **Location.**
  - E4.2, line 5352: "The reward-model score therefore keeps rising while the intended objective first rises and then falls."
  - Line 5354: "the gold score follows simple functions of the square root of the KL divergence".
  - E4 Key takeaways, line 5557: "Optimizing a learned reward overoptimizes: the proxy score keeps rising while the gold score peaks and then falls, as a function of \(\sqrt{D_{\mathrm{KL}}}\)."
- **Dimension.** 2, 8, 5 (overloaded paragraph).
- **Severity proposal.** Minor.
- **Problem.**
  - Maximization bias (Theory 3.6) explains why the proxy overstates the gain. It does not imply that the gold score *falls*. That needs the policy to leave the region the reward model was trained on, which is the separate mechanism in the paragraph's second sentence.
  - "Therefore" joins three mechanisms (actor–critic exploitation, distribution shift, maximization bias) to an empirical shape.
  - The specific forms in \(\sqrt{D_{\mathrm{KL}}}\) are Gao et al.'s fits. They were made in a synthetic setup with a gold reward model standing in for humans. Lines 5354 and 5557 state them as general behavior.
- **Fix.**
  - At line 5352, replace "The reward-model score therefore keeps rising while the intended objective first rises and then falls." with "Together these effects predict that the proxy score overstates the true gain and can keep rising after the true objective has stopped improving."
  - Start a new paragraph at "Experiments by Gao et al., 2023 show…", reworded as "In experiments by Gao et al., 2023, with a larger 'gold' reward model standing in for human judgment, the proxy score keeps rising while the gold score first rises and then falls."
  - At line 5354, change "the gold score follows simple functions" to "Gao et al. find that the gold score follows simple functions".
  - Key takeaway: "Optimizing a learned reward overoptimizes. In Gao et al.'s experiments with a gold reward model, the proxy score keeps rising while the gold score peaks and then falls as a function of \(\sqrt{D_{\mathrm{KL}}}\); DPO's implicit reward has been reported to behave the same way."
- **Why it matters.** A first-time reader takes "therefore" as a derivation and the takeaway as a law. Both overstate what the notes and the cited paper establish.

##### [R6-03] External results stated as facts rather than as the authors' claims
- **Location and fix**, as exact replacements:
  - **Line 5376.** "overoptimize it in the same way, with quality deteriorating at higher KL budgets ([Rafailov et al., 2024](#ref-rafailov-2024))" → "overoptimize it in the same way: [Rafailov et al., 2024](#ref-rafailov-2024) report quality deteriorating at higher KL budgets".
  - **Line 5549.** "RLAIF reaches performance comparable to RLHF on summarization and dialogue ([Lee et al., 2024](#ref-lee-2024-rlaif)). Language-model judges show position, verbosity and self-enhancement biases ([Zheng et al., 2023](#ref-zheng-2023-judge))." → "[Lee et al., 2024](#ref-lee-2024-rlaif) report RLAIF performance comparable to RLHF on summarization and dialogue, and [Zheng et al., 2023](#ref-zheng-2023-judge) document position, verbosity and self-enhancement biases in language-model judges."
  - **Line 5814.** "fit an empirical law \(R=-a\exp(H)+b\) … so that exhausting the entropy caps the attainable performance" → "fit an empirical law … and conclude that exhausting the entropy caps the attainable performance".
  - **Line 5842.** "RLVR-trained models beat their base model at pass@1" → "In the settings studied by [Yue et al., 2025](#ref-yue-2025), RLVR-trained models beat their base model at pass@1".
  - **Line 5828.** "so nominally on-policy RL is off-policy ([Yao et al., 2025](#ref-yao-2025))" → "so, as [Yao et al., 2025](#ref-yao-2025) point out, nominally on-policy RL is off-policy".
  - **Line 5840.** "With human labels, a process-supervised reward model beat an outcome-supervised one at selecting among samples on MATH" → "With human labels, [Lightman et al., 2023](#ref-lightman-2023) found a process-supervised reward model better than an outcome-supervised one at selecting among samples on competition math problems".
  - **Line 5838 (focus).** "on math, preference-tuning and red-teaming tasks its authors report speedups of 4x or more over Online DPO and Dr. GRPO" is a benchmark anecdote. The argument needs only that the trajectory-balance loss removes the ratio. Shorten to "its authors report large wall-clock speedups over synchronous baselines", or drop the clause. "Red-teaming" and "MATH" are then no longer undefined jargon.
- **Dimension.** 8, 4.
- **Severity proposal.** Minor.
- **Problem.** DESIGN §5 says external results are written as the authors' claims. These sentences assert the results in the notes' own voice.
- **Why it matters.** A reader should be able to tell established facts from findings reported in one paper.

##### [R6-04] Preprints are not marked anywhere, and one source is cited only as an inline URL
- **Location.** The search `grep -i preprint NOTES` returns nothing, yet DESIGN §5 says "Preprints are marked as such." I printed the reference entry of every `ref-` id cited in lines 5205–5958. The following have an arXiv-only entry (no venue), and the text cites them like refereed work:
  - Shao et al., 2024 (DeepSeekMath, the GRPO source)
  - Bai et al., 2022 (Constitutional AI)
  - Baker et al., 2025
  - Brown et al., 2025 (KLQ: "its authors show is equivalent to a version of PPO")
  - Cui et al., 2025a
  - Cui et al., 2025b (entropy law and mechanism)
  - Zheng et al., 2025 (GSPO)
  - MiniMax, 2025 (CISPO)
  - Kimi Team, 2025
  - Liu et al., 2025b (Dr. GRPO)
  - Guo et al., 2024
  - Pal et al., 2024
  - Gulcehre et al., 2023

  Separately, line 5828 cites "the authors' accompanying blog post ([fengyao.notion.site/off-policy-rl](https://fengyao.notion.site/off-policy-rl))" as a raw inline URL. Every other source is a reference entry (compare "Schulman, J. (2020). Approximating KL divergence. Blog post.").
- **Dimension.** 8.
- **Severity proposal.** Minor.
- **Fix.**
  - Option (a): add "Preprint." to every arXiv-only entry.
  - Option (b): add one sentence to the References preamble, line 7365: "Entries that give only an arXiv identifier are preprints that had not appeared in a refereed venue when these notes were written."
  - For the blog, add a reference entry in the style of Schulman (2020) ("…. Blog post. [link]") and cite it as a link.
- **Why it matters.** E4/E5 rest heavily on 2024–2026 work. Readers need to know which results are unrefereed. The design file promises this marking, but it is not in the notes.

##### [R6-05] Missing connection: E5.4's "when selection is enough" ignores the overoptimization of best-of-n with a learned reward model (E4.2, Theory 3.6)
- **Location.** E5.4, line 5929: "Selection suffices when the reference already succeeds with non-negligible probability. Best-of-n lifts the success probability from \(p\) to \(1-(1-p)^n\)". Also Proposition E5.6 (line 5879).
- **Dimension.** 3.
- **Severity proposal.** Minor.
- **Problem.**
  - E4.2 says best-of-n "exhibits directly" the maximization bias of Theory 3.6.
  - Gao et al.'s best-of-n gold curve (Figure E4.2(b)) is plotted against \(d=\sqrt{D_{\mathrm{KL}}}\), and Proposition E5.6 computes exactly that KL, \(\log n-\tfrac{n-1}{n}\).
  - Yet E5.4 contains no link to E4.2, Figure E4.2 or Theory 3.6. Its verdict on when selection is enough considers only a correct verifier. With a learned reward model, raising \(n\) eventually lowers true quality.
  - Search: the links in lines 5856–5930 are eq-e3-2, eq-e3-7, exponential-tilt-identity, ext-models-3, ext-sequences-3, extension-gflownets-5, prop-e3-14, sec-8, sec-8-3, sec-8-4, sec-erlvr-2, tilt-bayes-reading and references. There is no ext-sequences-2, fig-f11 or maximization-bias.
- **Fix.**
  - After the sentence "For \(n=4\) the divergence is about \(0.64\) nats, for \(n=16\) about \(1.84\).", add: "Its square root is the horizontal axis of the best-of-n curve in [Figure E4.2](#fig-f11). With a learned reward model, selecting the top score also selects its positive errors ([Theory 3.6](#maximization-bias)), and Gao et al. find that beyond some \(n\) the gold score falls ([Section E4.2](#ext-sequences-2))."
  - In "When selection is enough", append: "With a learned reward model instead of a verifier, \(n\) should also stay below the point where overoptimization was observed to set in ([Section E4.2](#ext-sequences-2))."
- **Why it matters.** As it stands, the reader leaves E5.4 thinking that more samples are always better. The notes already contain the counter-evidence two sections earlier.

##### [R6-06] Missing connection: E4.2 lists the actor–critic and offline versions of evaluator exploitation but not the model-based one (E3.1)
- **Location.** E4.2, line 5352: "the optimizer finds the inputs where the evaluator errs in its favor (the actor–critic version is [Section 7.2](#sec-7-2)). … (the offline version is [Section E2.1](#sec-9-2))".
- **Dimension.** 3.
- **Severity proposal.** Minor.
- **Problem.** DESIGN §4 lists the thread "Exploiting evaluator error: TD3 (7.2), offline extrapolation (E2.1), model exploitation (E3.1), reward hacking and overoptimization (E4.2)". The link between E3.1 and E4.2 is absent in both directions.
  - Search: the links in lines 5348–5385 include no `ext-models`.
  - `ext-sequences-2` is linked from outside E4/E5 only at lines 6576 (Appendix A) and 7321 (Appendix C).
  - E3.1 (lines 4883–4950) says that "a planner that maximizes over a learned model selects its favorable errors" but has no link to E4.
- **Fix.** In line 5352 after "(the actor–critic version is [Section 7.2](#sec-7-2)", insert "; the model-based version, a planner selecting favorable model errors, is [Section E3.1](#ext-models-1)". Optionally add to the E3.1 sentence: "…; the same failure against a learned reward is overoptimization ([Section E4.2](#ext-sequences-2))."
- **Why it matters.** It completes a thread the design intends, and it shows reward-model overoptimization as one case of a general failure.

##### [R6-07] Missing connection: Kimi k1.5 and iterative DPO with a reset reference reach the same tilt \(\pi_k e^{r/\eta}\), but neither points to the other
- **Location.**
  - E4.3, line 5533: "Resetting the reference to the previous policy turns iterative DPO into policy mirror descent … gives \(\pi_{k+1}\propto\pi_ke^{r/\beta}\)".
  - E5.1, line 5717: "The maximizer is the tilt \(\pi_{\theta_k}e^{r/\tau}/Z\), the case \(U_k=r\), \(\eta_k=\tau\), \(\beta=0\)".
- **Dimension.** 3.
- **Severity proposal.** Minor.
- **Problem.** These are the two LLM instances of exact PMD with the current iterate as anchor. One fits the tilt from preferences; the other regresses on its log ratio from rewards. The links in line 5717 are ref-kimi-2025, sec-8-2, eq-8-9 and ref-yao-2026-grpo. The links in lines 5531–5533 have no `ext-sequences-3` or Kimi. "Kimi" never appears in E4.
- **Fix.** At line 5717 after "…with the complete output as the action.", add: "It is the same target that iterative DPO reaches when each round resets the reference to the current policy ([Section E4.3](#ext-sequences-4)); there the tilt is fitted from preference pairs, here from rewards."
- **Why it matters.** The design's main thread is "one improvement rule behind many methods". This is the clearest place in E4/E5 to show it, and right now the reader has to notice it alone.

##### [R6-08] Restatement: Proposition E5.3 states and proves in full what Propositions B.9.1–B.9.2 state and prove again
- **Location.**
  - E5.1, line 5711: "**Proposition E5.3 (The k3 penalty: value of one KL direction, gradient of the other).**". Its proof runs from line 5713.
  - Appendix B.9, Propositions B.9.1 (line 7148ff.) and B.9.2 (line 7170ff.).
- **Dimension.** 3.
- **Severity proposal.** Minor.
- **Problem.** The claim, and the proof steps (\(\nabla\widehat D^{\mathrm{ref}}=(1-\rho^{\mathrm{ref}})\nabla\log\pi_\theta\), zero-mean score, change of measure), appear twice almost word for word. The k3 row of the E4 table and Proposition B.9.4 say the same once more. DESIGN §4: "Each idea is stated in full once."
- **Fix.** Keep the statement of Proposition E5.3 in E5.1, since the text cites it four times. Replace its proof with "*Proof.* [Propositions B.9.1](#prop-b-9-1) and [B.9.2](#prop-b-9-2), which also work a numerical example. \(\square\)" Alternatively, keep the short proof here and cut B.9.1–B.9.2 down to a pointer plus Example B.9.3.
- **Why it matters.** Two full copies can drift apart over revisions, and the reader re-reads the same derivation.

##### [R6-09] "Best-of-n" is used in E4.2 before it is defined (in E5.4)
- **Location.** E4.2, line 5352: "the maximization bias of [Theory 3.6](#maximization-bias), which best-of-n exhibits directly". Line 5354: "For both RL and best-of-n ([Section E5.4](#ext-sequences-5))". Figure E4.2(b).
- **Dimension.** 5.
- **Severity proposal.** Minor.
- **Problem.** Best-of-n is defined only at line 5862 ("Best-of-n draws \(n\) outputs from \(\pi_{\mathrm{ref}}(\cdot\mid x)\) and returns the one with the highest reward"), in the next extension. A reader of E4 who has not read E5 cannot follow the maximization-bias argument or Figure E4.2(b).
  - Search: `grep -n -i best-of` gives, before line 5862, only line 4162 (the 8.5 table, which itself points to E5.4) and lines 5352, 5354, 5370, 5588 and 5844.
- **Fix.** At the first use (line 5352), write: "…which best-of-n (draw \(n\) outputs from the reference and keep the highest-scoring one; [Section E5.4](#ext-sequences-5)) exhibits directly."
- **Why it matters.** E4 should be readable before E5, which builds on it.

##### [R6-10] The KL-estimator table comes before anything that motivates a sampled KL
- **Location.** E4 front matter, lines 5232–5242: "**Reference model and sampled KL.** Both extensions anchor the policy to a frozen **reference model** …", followed by the k1/k2/k3 table.
- **Dimension.** 5 (missing motivation, abrupt transition).
- **Severity proposal.** Minor.
- **Problem.**
  - The reader meets three estimators and the automatic-differentiation subtlety before RLHF, the KL penalty (Eq. E4.2), PPO-based RLHF or GRPO has appeared.
  - The paragraph defines the reference model by forward reference to "the model before RL ([Section E4.1](#ext-sequences-1))".
  - The table's only first uses are at line 5344 (k1 in PPO-based RLHF) and line 5676 (k3 in GRPO).
- **Fix.** Move the paragraph "Reference model and sampled KL", the table and the paragraph after it to just before "**PPO-based RLHF.**" (line 5338). At that point the KL penalty has been motivated (line 5269) and bounded (Proposition E4.5), and k1 is used at once. Change its first sentence to "Both extensions anchor the policy to the frozen reference model \(\pi_{\mathrm{ref}}\) above and measure drift by…". The anchor `kl-estimator-table` moves with the table, so its links stay valid. Reword the location phrases: "the [table above](#kl-estimator-table)" (line 5344) becomes "the table just above"; "the [table in the shared setup](#kl-estimator-table)" (line 5676) becomes "the [KL-estimator table of Section E4.1](#kl-estimator-table)"; and "the [estimator table](#kl-estimator-table) of Extension E4" (Proposition B.9.4, line ~7221) can stay as it is.
- **Why it matters.** A student new to LLMs gets the "why" (the penalty in Eq. E4.2) before the "how" (estimating it token by token). The definition then stops depending on a forward reference.

##### [R6-11] Guide-box prerequisites: E4 omits two sections its argument uses; E5's trajectory-balance paragraphs depend on the later Extension E8
- **Location.** E4 guide box, line 5218. E5 guide box, line 5590. E5.3, lines 5838 and 5854.
- **Dimension.** 2, 1.
- **Severity proposal.** Minor.
- **Problem.**
  - (a) E4.2's explanation of overoptimization rests on [Theory 3.6](#maximization-bias) (Section 3.3) and on TD3's evaluator exploitation ([Section 7.2](#sec-7-2), cited twice, at lines 5352 and 5374). Neither section is in the E4 prerequisites, which list 5.1, 5.4, 6.1, 6.5, 7.3, 8.1, Eq. (8.1), 8.5, 3.4 and E2.1.
  - (b) E5.3 "Trajectory balance instead of ratios" (line 5838) says "its residual is zero on every path at the target law, and the paths may come from any sampler with full support". Trajectory balance is defined only in E8.3, which comes later and is not an E5 prerequisite.
    - Search: `grep -n -i 'trajectory balance\|trajectory-balance'` gives, before line 5838, only the Figure 9.5/9.8 node labels (lines 4349–4416).
    - FlowRL (line 5854) likewise relies on E8.5.
- **Fix.**
  - (a) Append to the E4 prerequisites: "; for overoptimization, [Section 3.3](#sec-3-3) ([Theory 3.6](#maximization-bias), maximization bias) and [Section 7.2](#sec-7-2) (TD3)".
  - (b) Append to the E5 prerequisites: "; the trajectory-balance paragraphs of E5.3 assume [Section E8.3](#extension-gflownets-3)". Also open line 5838 with a one-clause gloss: "Trajectory balance ([Section E8.3](#extension-gflownets-3)) fits the forward policy and a log-normalizer by minimizing, on each complete path, the squared residual of the trajectory-balance identity; it needs no ratio: …". This follows E8.3's own wording at line 6402..
- **Why it matters.** DESIGN §3 requires that the prerequisites list every section the text really uses. The E8 dependence is also a hidden ordering constraint between two optional extensions.

##### [R6-12] Theory E4.8 and Theory E5.4 lack the *Why it matters* field
- **Location.** Theory E4.8 (line 5519) and Theory E5.4 (line 5753) have only *Setting*, *Claim* and *Proof*. A script over all 25 theory-shaded blocks finds that, apart from Proposition E8.6 (line 6473, a proposition inside a theory box), only Theory E1.2, Theory E4.8 and Theory E5.4 lack *Why it matters*.
- **Dimension.** 2.
- **Severity proposal.** Minor.
- **Fix.**
  - For E4.8, insert before *Proof*: "*Why it matters.* Most preference datasets record a single label per pair, so the loss keeps pushing the margin up; \(\beta\) then acts only through the length of training, and early stopping or a bounded loss such as IPO's is what keeps the policy near the reference."
  - For E5.4, insert: "*Why it matters.* The per-output average changes which outputs the update favors without changing any reward: long incorrect outputs escape most of their penalty, the length bias that Dr. GRPO and DAPO remove." Then shorten the paragraph after the box, line 5763, to the two fixes.
- **Why it matters.** The frame is uniform elsewhere, and this field tells a first reader whether to stop and read the block.

##### [R6-13] E5.1: the Kimi k1.5 paragraph interrupts GRPO's objective and algorithm, and its fitting step cannot be followed
- **Location.** E5.1, line 5717: "**Anchoring at the current iterate.** … The policy is fitted by squared-error regression on the log ratio of this tilt, and the reported gradient uses the mean of the sampled rewards as the baseline".
- **Dimension.** 1 (topic placement), 5 (step that cannot be followed).
- **Severity proposal.** Minor.
- **Problem.**
  - (a) The paragraph sits between GRPO's objective (Eq. E5.1) and Algorithm E5.1. Kimi k1.5 is not a group-relative clipped update but an alternative objective. Placed there, it separates the objective from the algorithm box that implements it.
  - (b) "squared-error regression on the log ratio of this tilt" does not say what is regressed on what.
- **Fix.**
  - (a) Move the paragraph, under its current bold heading, to after Algorithm E5.1's "**Limits.**" paragraph, or to the end of E5.1, so that it no longer separates Eq. (E5.1) from Algorithm E5.1. The paragraph then stays in E5.1, and the pointers to it remain valid: Key takeaway 3 (line 5935), the 8.5 table row (line 4161) and the Appendix A \(\tau\) row (line 6572). Do not move it into E5.2: Kimi is not a variant of the group-relative update.
  - (b) Replace the vague clause using the identity of [Proposition E4.6](#prop-e3-11) with \(\pi_{\theta_k}\) as reference: "Since the tilt satisfies \(r=\tau\log(\pi^*/\pi_{\theta_k})+\tau\log Z\), the policy is fitted by minimizing the squared residual \(\bigl(r(x,z)-\tau\log Z(x)-\tau\log\tfrac{\pi_\theta(z\mid x)}{\pi_{\theta_k}(z\mid x)}\bigr)^2\) on sampled outputs, with \(\tau\log Z\) estimated from the sampled rewards". The author should check this against the paper's equation. Then continue: "the reported gradient uses the mean of the sampled rewards as the baseline…".
- **Why it matters.** The reader keeps GRPO's objective and algorithm together, and sees the Kimi update as a concrete fitting step rather than a phrase.

##### [R6-14] E5.2 table: CISPO's mechanism lives only in a table cell that uses an undefined "stop-gradient"; DAPO's row has no pointer; "Later work" is inaccurate for RLOO
- **Location.** E5.2, line 5795: "Clips the importance weight under a stop-gradient, so no token update is dropped". Line 5793 (DAPO): "Decoupled bounds, \(\epsilon_{\mathrm{high}}>\epsilon_{\mathrm{low}}\)". Line 5787: "Later work changes one design choice of [Algorithm E5.1](#alg-e3-1) at a time".
- **Dimension.** 5, 4.
- **Severity proposal.** Minor.
- **Problem.**
  - "Stop-gradient" appears nowhere else (`grep -n -i 'stop-gradient\|stop gradient'` returns only line 5795).
  - "No token update is dropped" makes sense only if the reader recalls that PPO's clipped samples contribute zero gradient (Section 6.5, line ~2871).
  - CISPO is then never explained by mechanism, although Key takeaway 2 names it.
  - DAPO's decoupled bounds are explained in E5.3 (clip-higher), but the row does not point there.
  - RLOO (Kool 2019; Ahmadian 2024) is not later work than GRPO.
- **Fix.**
  - Add after the table: "CISPO keeps every token's score-function term and only caps its weight: each token contributes \(\operatorname{sg}\bigl[\min(\rho_t,1+\epsilon_{\mathrm{high}})\bigr]\,\widehat u^{\mathrm{rel}}\,\log\pi_\theta(a_t\mid h_t)\), where \(\operatorname{sg}\) (stop-gradient) treats its argument as a constant when differentiating. In PPO's clipped term a token beyond its favorable threshold contributes zero gradient ([Section 6.5](#sec-6-5)); here it still contributes, with a bounded weight." The author should check the exact bound against MiniMax, 2025.
  - In the DAPO row, append "(clip-higher, [Section E5.3](#sec-erlvr-2))".
  - Change line 5787 to "Related recipes differ from [Algorithm E5.1](#alg-e3-1) in one design choice at a time…".
- **Why it matters.** DESIGN and the brief require each variant to be explained by its mechanism rather than listed by name. CISPO is the one variant in the table that is not.

##### [R6-15] E5.3's "Outcome and process rewards" paragraph is not covered by the section title or by any guide-box question
- **Location.** E5.3, line 5840: "**Outcome and process rewards.** An outcome reward model (ORM) scores a complete solution, and a process reward model (PRM) scores each intermediate step." The heading at line 5812 is "Entropy collapse, off-policy rollouts, and what RLVR changes".
- **Dimension.** 1 (organization), 2 (guide box), 5 (abrupt transition).
- **Severity proposal.** Minor. The content is kept on purpose (DESIGN §5, sources of process labels); only its placement is at issue.
- **Problem.**
  - The paragraph sits between "Trajectory balance instead of ratios" and "Sharpening or expanding". Neither is about credit assignment.
  - It answers the forward pointer in E5.1 Limits ("process rewards ([Section E5.3](#sec-erlvr-2)) refine it"), yet no guide-box question announces it.
- **Fix.** Either move the paragraph to directly after E5.1 "**Limits.**" (line 5743) and point the Limits sentence to it, or keep it in E5.3 and do both of the following:
  - add "and how do process rewards refine outcome-only credit?" to guide-box question 3;
  - rename E5.3 "Entropy collapse, off-policy rollouts, process rewards, and what RLVR changes".
- **Why it matters.** The reader is told where to find process rewards and meets them where the argument needs them, not between two unrelated topics.

##### [R6-16] E4.3: the argument's flow and paragraph load
- **Location.**
  - (a) The order is "Offline versus online preference data" (line 5513) → Theory E4.8 (line 5517) → IPO (line 5529) → "Online, or iterative, DPO restores…" (line 5531).
  - (b) Line 5533: "Suppose that round \(k\) uses \(\pi_k\) as the reference, that the preferences follow …, that the compared pairs connect …, that the loss is its population version …, that the policy family is unrestricted, and that the round is solved exactly."
  - (c) Line 5551, "**Value-based routes.**": four methods in one paragraph of about 200 words. It includes "KLQ … that its authors show is equivalent to a version of PPO in a specific sense".
- **Dimension.** 5 (abrupt transition, overloaded paragraph), 4.
- **Severity proposal.** Minor.
- **Problem.**
  - (a) The offline → online argument is cut by a theory block about deterministic labels. That block belongs with the gradient paragraph (line 5488), which already forward-references it ("no finite margin is stationary … ([Theory E4.8](#theory-e3-13))").
  - (b) This is one of the design's central threads (iterative DPO = PMD), but its six conditions are packed into one sentence.
  - (c) "In a specific sense" tells the reader nothing.
- **Fix.**
  - (a) Move Theory E4.8 and the IPO sentence after it to directly after the "**The gradient.**" paragraph, before "**Likelihood displacement.**". The offline/online paragraph then flows straight into "Online, or iterative, DPO…".
  - (b) Rewrite as "Resetting the reference to the previous policy turns iterative DPO into policy mirror descent under these conditions:", followed by a numbered list (i)–(vi), then "The loss then fixes…". Optionally make it a numbered Proposition, since the 8.5 table cites it.
  - (c) Make the value-based routes a four-item bulleted list, one method per item. For KLQ, either state the sense in one clause (from the paper) or shorten to "an action-value method for online RLHF that its authors relate to a version of PPO".
- **Why it matters.** A first-time reader can follow the offline-to-online argument without a detour, and can check the conditions of the PMD equivalence one at a time.

##### [R6-17] Frame wording: an E4 takeaway and guide-box question, and an E5 loop-stage label, do not match the text
- **Location.**
  - E4 Key takeaway 6, line 5560: "IPO, KTO, SimPO and online DPO each change one design choice of DPO."
  - E4 guide-box question 4, line 5216: "how does iterative DPO relate to policy mirror descent and to value-based alternatives?"
  - E5 Loop stages, line 5590: "improvement rule (group-relative baseline)".
- **Dimension.** 2.
- **Severity proposal.** Minor.
- **Problem.**
  - The body says "*Most* DPO variants change one design choice" (line 5535). The table shows KTO changing both labels and loss shape, and SimPO changing three things: the implicit reward (length-normalized), the reference (dropped) and the margin (added).
  - The value-based routes paragraph does not relate *iterative DPO* to value-based methods; it presents them as a separate route.
  - Per the Preface's common loop (lines 119–120), a baseline that replaces a critic changes stage 2, evaluation information. The improvement rule, PPO's clipped surrogate, is unchanged.
- **Fix.**
  - Takeaway: "IPO, KTO, SimPO and online DPO change design choices of DPO (the loss shape, the labels, the implicit reward, or the data source), most of them only one."
  - Question: "…and how does iterative DPO relate to policy mirror descent, and what value-based alternatives replace the preference loss?"
  - Loop stage: "evaluation information (a group-relative score replaces the critic)".
- **Why it matters.** Each guide-box question should be answered as asked. Each loop-stage label should match the Preface's definitions, which the reader uses to compare methods (Section 9.3).

##### [R6-18] Notation: entropy is written as plain \(H\); the constant \(a\) clashes with the action; several local symbols are missing from Appendix A
- **Location.**
  - E5.3, line 5814: "fit an empirical law \(R=-a\exp(H)+b\) between entropy \(H\)".
  - Line 5819: "H(\pi_{k+1}\mid s)-H(\pi_k\mid s)\approx…".
  - SimPO margin \(\gamma_{\mathrm m}\) (line 5544).
  - Gao fit coefficients \(\alpha_{\mathrm{bon}},\beta_{\mathrm{bon}},\alpha_{\mathrm{RL}},\beta_{\mathrm{RL}}\) (line 5357).
  - \(\pi_{\mathrm{learner}}(a,\theta)\) (line 5831).
- **Dimension.** 6 (notation).
- **Severity proposal.** Minor.
- **Problem.**
  - "Notation at a glance" defines entropy as \(\mathcal H\), and Appendix A says explicitly "\(H\): imagination horizon or chunk length; the entropy is \(\mathcal H\)".
  - In the same paragraph, \(a\) is both a fit constant and the action, as in "\(\pi_k(a\mid s)\)".
  - \(\gamma_{\mathrm m}\) reuses the discount letter, and the Gao \(\alpha,\beta\) reuse the step size and the KL weight. None is in Appendix A; the Gao \(\beta\) is disambiguated only in the text.
  - \(\pi(a,\theta)\) departs from the \(\pi_\theta(a\mid h)\) used everywhere else.
- **Fix.**
  - Write \(\mathcal H\) in lines 5814 and 5819, and in the law: \(R=-a\exp(\mathcal H)+b\), adding "with fitted constants \(a,b>0\) (here \(a\) is not an action)".
  - Add to Appendix A: in the \(\alpha\) and \(\beta\) rows, "\(\alpha_{\mathrm{bon}},\beta_{\mathrm{bon}},\alpha_{\mathrm{RL}},\beta_{\mathrm{RL}}\): fit coefficients of the overoptimization curves ([Section E4.2](#ext-sequences-2))". Add a \(\gamma\) row: "\(\gamma_{\mathrm m}\): SimPO's target margin ([Section E4.3](#ext-sequences-4))".
  - Write \(\pi^{\mathrm{learner}}_\theta(a\mid h)\) and \(\pi^{\mathrm{sampler}}_\theta(a\mid h)\) in the truncated-weight display.
- **Why it matters.** The notes promise that overloaded symbols are listed in Appendix A. Plain \(H\) in particular contradicts an explicit statement there.

##### [R6-19] The binary-verifier best-of-n "tilt with a prompt-dependent temperature" is stated but not written out, and it is not linked to the pass@K passage that uses the same map
- **Location.** E5.4, line 5905: "This is again a tilt, of the binary verdict with a prompt-dependent temperature". E5.3, lines 5844–5852 (pass@\(K\); the exact-tilt map \(p\mapsto pe^{1/\beta}/(pe^{1/\beta}+1-p)\)).
- **Dimension.** 3, 5.
- **Severity proposal.** Minor.
- **Problem.**
  - The temperature is asserted but not given. Re-derived: the ratio of best-of-n weights for correct and incorrect outputs is \(e^{1/\eta_n(p)}=\dfrac{1-(1-p)^n}{p\,(1-p)^{n-1}}\), which depends on \(p\).
  - Line 5844 states that pass@\(K\) is best-of-\(K\) and points forward to E5.4. Line 5905 is that same quantity (pass@\(n\)), and it does not point back to the pass@\(K\) comparison of best-of-n with an exact tilt in line 5849.
- **Fix.** At the end of line 5905, add: "Its temperature is \(\eta_n(p)\) with \(e^{1/\eta_n(p)}=\bigl[1-(1-p)^n\bigr]/\bigl[p(1-p)^{n-1}\bigr]\), which tends to \(n\) on hard prompts (\(p\to0\)), and its success probability is pass@\(n\), compared with an exact tilt in [Section E5.3](#sec-erlvr-2)." (Re-derived: as \(p\to0\) the ratio tends to \(n\); as \(p\to1\) with \(n\ge2\) it grows without bound.)
- **Why it matters.** It turns an unsupported remark into a checkable statement, and it closes the pass@K = best-of-K thread in both directions.

##### [R6-20] The point "an LM judge is a learned evaluator" is restated four times, and the AI-feedback paragraph sits in the DPO section
- **Location.** Line 5376: "A language-model judge or rubric used where no checker exists is again a learned evaluator." Line 5531: "if that judge is a reward model or a language model, the overoptimization risk of Section E4.2 returns". Line 5545 (table cell). Line 5549: "A language-model judge is therefore a learned evaluator, and the overoptimization and hacking of Section E4.2 apply to it in full." Key takeaway 7.
- **Dimension.** 3, 1.
- **Severity proposal.** Minor (low priority).
- **Problem.** The "**AI feedback.**" paragraph (RLAIF, Constitutional AI, judge biases) concerns the feedback source, which is E4.1's stage 1 or E4.2's evaluator, not DPO. Its conclusion is already stated at line 5376.
- **Fix.** Move the AI-feedback paragraph into E4.2, directly after the sentence at line 5376, and cut its last sentence there. In E4.3, keep the short pointer at line 5531 and the table cell. This does not add or remove any method; DESIGN §4 keeps RLAIF and CAI out of lineage figures only.
- **Why it matters.** It states the idea once, where the evaluator is discussed, and keeps E4.3 focused on fitting from pairs.

##### [R6-21] A bare name-drop: "ReST and RAFT are variants of it"
- **Location.** E5.4, line 5927: "ReST ([Gulcehre et al., 2023](#ref-gulcehre-2023)) and RAFT ([Dong et al., 2023](#ref-dong-2023)) are variants of it."
- **Dimension.** 4.
- **Severity proposal.** Minor (low priority).
- **Problem.** Neither method is described or used again. The case-sensitive `grep -n 'ReST\|RAFT'` finds only line 5927 and the two reference entries (lines 7519, 7583), and DESIGN §4 keeps both out of the lineage figures.
- **Fix.** Either delete the sentence and its two references (check that nothing else cites them), or replace it with one clause per method saying what it changes, for example "ReST alternates a sampling phase with several filtered fine-tuning phases at rising reward thresholds; RAFT keeps the top-ranked sample of each group". The author should check both against the papers.
- **Why it matters.** The user's focus rule targets exactly this kind of mention.

##### [R6-22] No continuation of Example A or Example B in E4 or E5
- **Location.** E4 and E5 as a whole. Example A and B continuations appear in E2, E3, E6 and E7 (lines 4768, 4937, 5102, 5963, 6089, 6115) but not in E1, E4, E5 or E8.
- **Dimension.** 2.
- **Severity proposal.** Minor (low priority; the orchestrator should weigh it against E1 and E8, which have the same gap).
- **Problem.** DESIGN §3 lists the running examples as part of every chapter's frame. E5.1 "Limits" (line 5743, "Outcome-only utility gives every token in an output the same score, so credit assignment stays coarse") is a natural place: Example A is a two-decision credit-assignment task.
- **Fix.** Add a short continuation at E5.1 Limits: "**Example A (continued).** Score each episode of [Example A](#example-a) only by its total reward and use a group-relative score: the go decision at \(s_0\) and the try decision at \(s_1\) receive the same weight, whereas GAE ([Section 5.4](#sec-5-4)) credits them separately." The author should give the numbers from the example's values.
- **Why it matters.** It ties the coarse-credit limit of outcome rewards to an example the reader has already worked by hand.

##### [R6-23] Layout (PDF pp. 141–154)
- **Location and problems.**
  - **p. 141–142:** the preference-family table (line 5539) is split. DPO and IPO are on p. 141; KTO, SimPO and online DPO are on p. 142.
  - **p. 148–149:** the E5.2 variants table (line 5789) is split, with only the header and the GRPO row at the foot of p. 148.
  - **p. 153:** the "Further reading" heading of E5 is orphaned at the foot of the page (y ≈ 738–748), and its list is on p. 154.
  - **p. 143:** a gap of about 110 pt after the E5 opener (the text ends at y ≈ 629), because the guide box moved to p. 144.
  - **p. 147:** a stray "." appears on its own line under step 1.4.2 inside the Algorithm E5.1 box.
- **Dimension.** 9.
- **Severity proposal.** Minor.
- **Fix.**
  - Add `page-break-inside: avoid` to these tables, or force a break before them.
  - Keep the "Further reading" heading with its list.
  - Check the Markdown after step 1.4.2 (lines 5736–5739) for an empty list item or trailing whitespace that renders as a bullet. Several other pages also have lone "." text blocks; the layout reviewer should check whether this is systematic in depth-3 algorithm lists.
- **Why it matters.** A split comparison table is hard to read, and the stray mark looks like a missing step.

---

#### Challenges to decisions

None.

---

#### Checked and fine

- **Optionality (Dim 1).** The main chapters (lines 233–4489) link into E4/E5 only through forward pointers or the accepted 8.5 extension rows and the Ch 9 lineage: lines 2037, 2352, 3686, 3702, 3712, 3730, 4105, 4157–4170 and 4353. No main-chapter argument depends on E4/E5.
- **E5 builds on E4.** This is stated in the E5 guide box (prerequisite "Extension E4"), in the E5 opener ("The setting is that of Definition E4.1"), and in the conceptual map (E4 -.-> E5).
- **E4 guide box.** Questions 1–3 are answered: Definition E4.1; Eq. (E4.2) with Propositions E4.4 and E4.5; E4.2 and the reward-hacking paragraph. Question 4 is answered (lines 5398–5551), with the wording caveat in R6-17.
- **E5 guide box.** Questions 1–4 are answered: Proposition E5.2; Theories E5.4 and E5.5 with the E5.2 table and the Kimi paragraph; E5.3; E5.4 "When selection is enough".
- **Algorithm cards and boxes.** The DPO and GRPO cards have all fields. Sections without a card (E4.1, E4.2, E5.2–E5.4) match comparable non-card sections elsewhere (8.1, E2.1, E3.1). Algorithm E5.1 cites "step 1.4" correctly.
- **Checked by hand, all correct:**
  - Example E4.7: \(\Delta=\log\tfrac83\), \(\sigma=\tfrac8{11}\), gradient weight \(\tfrac3{11}\).
  - Figure E5.1: \(\bar u=1/3\), \(s=\sqrt2/3\approx0.47\), scores \(+1.41/-0.71\).
  - Theory E5.5: \(1/s=2\) at \(p=1/2\); \(8/\sqrt7\approx3.02\) and \(\sqrt7\approx2.65\) at \(p=1/8\).
  - Gao peaks: \(d=\alpha/(2\beta)\) and \(d=e^{\alpha/\beta-1}\).
  - Proposition E5.6: \(\int_0^1nw^{n-1}\log w\,dw=-1/n\); KL \(\approx0.64\) at \(n=4\) and \(\approx1.84\) at \(n=16\).
  - Proposition E4.5 bound (Jensen on \(\log Z_r\)).
  - Proposition E5.2 factor \((M-1)/M\).
  - Proposition E5.3 gradient \((1-\rho^{\mathrm{ref}})\nabla\log\pi\).
  - Proposition E5.7 acceptance rate and its lower bound.
  - Exact-tilt pass@K map.
  - Clip-higher \(0.01\to0.012\).
  - First-order entropy change \(-\alpha\operatorname{Cov}(\log\pi,\pi A)\), and \(-\alpha\operatorname{Cov}(\log\pi,A)\) for NPG.
  - DPO gradient sign and weight.
- **KL estimator table.** k1, k2 and k3 have the stated value and gradient properties, consistent with Appendix B.9.
- **DESIGN §4 threads whose endpoints in my range link correctly:**
  - RLHF optimum ↔ tilt (Eq. 6.1, Eq. 8.1, 8.5).
  - DPO ↔ AWR and MPO.
  - Iterative DPO ↔ Eq. (8.2).
  - Kimi ↔ 8.1 and Eq. (8.1).
  - Best-of-n ↔ the 6.1 tilt.
  - Rejection-sampling fine-tuning ↔ MPO, AWR and E3.3.
  - Maximization bias ← E4.2.
  - Coverage ← E4.3 (Section 3.4, E2.1).
  - Soft values ← E4.3 value-based routes.
  - pass@K = best-of-K (line 5844).
  - Truncated IS ↔ V-trace (line 5834).
  - The k3-as-baseline link lives in B.9 (control variate ↔ Section 5.2).
- **Excluded methods.** RLAIF/CAI, DPO-Positive, STaR, ProRL and Clip-Cov/KL-Cov appear only in the text, with their mechanisms. A grep over lines 4238–4420 confirms that none appears in the lineage figures, as DESIGN intends.
- **Listed prerequisites are all used.**
  - E4: 5.1 (Eq. 5.1, line 5228); 5.4 (lines 5230, 5338); 6.1 (lines 5294, 5308, 5319); 6.5 (lines 5248, 5338); 7.3 (line 5551); 8.1 (lines 5334, 5336, 5533 via Eq. 8.2); Eq. (8.1) (line 5336); 8.5 (line 5336); 3.4 and E2.1 (line 5513).
  - E5: E4 throughout; 5.2 (line 5648); 6.3 (line 5822); 6.5 (lines 5665, 5741); 3.1 and 3.4 (lines 5834, 5836); 6.1 (lines 5846, 5879, 5925); Ch 8 (lines 5707, 5717, 5923, 5927).
- **Frame present.** Both extensions have an opener that names the inherited bottleneck (E4: "The inherited bottleneck is the evaluator", line 5207; E5: "The new bottleneck is the update", line 5579), a guide box with Loop stages, Key takeaways and Further reading in the common format.
- **E5.2 variants are explained by mechanism in the text** (except CISPO, R6-14): Dr. GRPO (line 5747, Theory E5.4/E5.5, line 5763), DAPO (lines 5763, 5781, 5824), GSPO (line 5808, Eq. E5.2), RLOO (Proposition E5.2, line 5650).
- **Figures.** The captions of Figures E4.1, E4.2 and E5.1 say what to look at, and their labels and numbers agree with the text. Figure E4.2 states that no real data are plotted.
- **Defined on first use.** Token, prompt, contextual bandit, SFT, reward model, verifier, chain-of-thought, pass@\(K\), RLVR, ORM/PRM and dynamic sampling. "Rollout" and "logit" are defined in the main text.

#### What works well

- Proposition E4.4, Proposition E4.6 and the iterative-DPO-as-PMD paragraph reduce RLHF and DPO to the tilt of Section 6.1 with one-line proofs that point back. This is the design's "one improvement rule" thread done well.
- The KL estimator table, with its "expected gradient as a loss" column, together with Proposition E5.3 (value of one direction, gradient of the other), puts the autodiff pitfall exactly where practitioners meet it.
- The GRPO biases are turned into small theorems with worked numbers (Proposition E5.2 as leave-one-out, Theory E5.4 on length, Theory E5.5 on difficulty) rather than left as folklore.
- The pass@\(K\) analysis carefully separates what an exact tilt predicts (the advantage vanishes as \(K\to\infty\)) from what is observed (the base model wins). It is a model of how to compare theory with an empirical claim.
- External recent work is mostly written as the authors' claims ("its authors state", "reports", "All reported gains … are the authors' own").


---

### Appendix R7

#### R7 findings: E6, E7, E8, Appendix A (lines 5959–6596) and Appendix C (lines 7277–7360)

I read the whole range. NOTES means `reinforcement_learning_foundations_and_evolution.md`. Line numbers are NOTES lines. No Major candidates. 17 Minor findings, ranked by importance. No challenges to decisions.

---

#### Minor

##### [R7-01] Appendix A misses several symbols that have more than one meaning
- Location: Appendix A, lines 6559–6591. The table has no row for \(R\), \(w\), \(K\) or \(C\), and the \(\mu\) row has no entry for \(\mu_B\). Definition E8.1, line 6315, says: "Here \(R(x)\) is a terminal-object weight, distinct from the random one-step reward \(R_{t+1}\) of the main text."
- Dimension: 6 (notation consistency with Appendix A)
- Severity proposal: Minor
- Problem: Appendix A says it lists "symbols whose meaning depends on context". Search finds these symbols with clearly different meanings, and none of them is listed:
  - **\(R\)**: the one-step reward \(R_{t+1}\) (Definition 1.1); the reward bound \(R_{\max}\); the GFlowNet object weight \(R(x)\) (E8, 29 uses). The text itself calls the last one "distinct".
  - **\(w\)**: the linear-critic weights (Section 4.1, lines 1492 and 1539, with \(d_w\) listed in Appendix A); the compatible-critic parameters (Section 5.3, line 2112); the NPG solution \(w\) (Proposition 6.12, line 2694); the action weights \(w(s,a)\), \(w_i\), \(\bar w_j\) (Sections 8.3–8.4, E7); a construction node \(w\) (Example E8.2, line 6330).
  - **\(K\)**: grid points per action dimension (Section 4.4, line 1729); the number of PMD iterations (Theory 8.2, line 3647); MuZero's unroll length (E3.3, line 5063); the number of samples in pass@\(K\) and best-of-\(K\) (E5); the number of ODE integration steps (Algorithm E7.1, line 6211).
  - **\(C\)**: the target-refresh period (Section 4.2, lines 1568–1629); candidates per state (Section 8.3, line 3917; E7, line 6195); a hyperparameter (E5.3, line 5834).
  - **\(\mu_B\)**: E8's renormalized backward reference (Remark E8.7, line 6510). This is a further meaning of \(\mu\), whose row lists only exceptions to "behavior policy".
  - **\(\zeta\)**: SAC's log-temperature (lines 3448 and 6976) against the GFlowNet log-normalizer \(\zeta_Z\) (E8.3). This one is weaker because the subscript separates them.
- Fix: add these rows, Latin letters in alphabetical order:
  - `| \(C\) | Target-refresh period in gradient updates (Section 4.2); number of candidate actions per state (MPO, Section 8.3; Remark E7.5); a clipping hyperparameter in Section E5.3 |`
  - `| \(K\) | Grid points per action dimension (Section 4.4); number of PMD iterations (Theory 8.2); MuZero's unroll length (Section E3.3); number of samples in pass@\(K\) and best-of-\(K\) (Extension E5); number of ODE integration steps (Algorithm E7.1) |`
  - `| \(R\), \(R_{t+1}\), \(R_{\max}\), \(R(x)\) | \(R_{t+1}\): random one-step reward (Definition 1.1); \(R_{\max}\): reward bound; \(R(x)\): positive weight of a completed object in a GFlowNet (Definition E8.1); \(\widehat R\), \(\widehat R^\lambda\): regression targets (see "target") |`
  - `| \(w\), \(w(s,a)\), \(w_i\), \(\bar w_j\) | \(w\): weights of a linear critic (Chapter 4) or of the compatible critic (Section 5.3), and the NPG solution (Proposition 6.12); \(w(s,a)\), \(w_i\), \(\bar w_j\): action weights of MPO, AWR and weighted flow matching (Sections 8.3–8.4, Extension E7); a construction node in Example E8.2; \(z_w\): preferred output in DPO |`
  - In the \(\mu\) row, append: "\(\mu_B\): the backward policy renormalized over children, the reference of the local tilt in [Remark E8.7](#rem-e6-6)."
  - In the \(\alpha\) row, or a new \(\zeta\) row: "\(\zeta\): SAC's log-temperature, \(\alpha_{\mathrm{ent}}=e^\zeta\) (Appendix B.5); \(\zeta_Z\): GFlowNet log-normalizer (Section E8.3)."
- Why it matters: a student who meets \(w\) or \(K\) in a new chapter, and checks Appendix A as the Notation page tells them to, finds nothing. \(R(x)\) is the clearest case: the text itself says it is a different symbol.
- Evidence of search: `grep -c 'R(x)'` over the Appendix A lines 6557–6592 gives 0. No Appendix A row starts with \(w\), \(K\), \(C\) or \(R\) (row list printed). `\mu_B` occurs only at lines 6506–6513.

##### [R7-02] Preprints are not marked as such
- Location: E8.5, line 6523: "[Zykova-Myzina et al., 2026](#ref-zykova-2026) apply PPO to the control problem". E7.3, line 6258: "[Chen et al. (2025)](#ref-chen-2025-pirl) (\(\pi\)RL) apply PPO with two likelihood devices". Reference entries: "Zykova-Myzina … (2026). Proximal policy optimization for amortized discrete sampling. [arXiv:2606.15793]" and "Chen, K., et al. (2025). \(\pi_{\mathrm{RL}}\) … [arXiv:2510.25889]".
- Dimension: 8
- Severity proposal: Minor
- Problem: DESIGN §5 says "Preprints are marked as such". In my range, Ent-PPO and πRL are arXiv-only, with no venue. Ent-PPO carries a whole paragraph, a Key takeaway, a row of the Section 8.5 table and a node of Figure 9.8. Nothing in the text or the reference entries says they are preprints. Only the missing venue hints at it.
- Fix: in the text, write "Zykova-Myzina et al. (2026, preprint) apply PPO …" and "Chen et al. (2025, preprint) …". Alternatively, append " Preprint." to each arXiv-only reference entry. Either choice should then be applied to every arXiv-only entry in the bibliography. About 23 entries carry only an arXiv identifier, with no venue and no "Published at" note, for example Kimi Team 2025, Zheng et al. 2025 (GSPO) and Cui et al. 2025a/b.
- Why it matters: students should know which results have not been peer reviewed. This matters most for Ent-PPO, which the notes use as the bridge between GFlowNets and PMD.
- Evidence of search: `grep -n -i 'preprint'` over NOTES returns nothing. `grep -i 'arxiv\|unreviewed\|not peer'` over the body (lines 1–7360) also returns nothing.

##### [R7-03] "Relative trajectory balance" is named four times but never defined
- Location: E7.3, line 6247: "fine-tune a diffusion prior to a reward-weighted posterior with relative trajectory balance". E7 Key takeaway, line 6268: "a GFlowNet objective can fit such a tilt (relative trajectory balance)". E8.5, line 6529: "Relative trajectory balance applies the same idea to diffusion priors". Figure 9.8 node `RTB["Relative trajectory balance (2024)"]`.
- Dimension: 5 (term never defined) and 7 (DESIGN §4: lineage nodes "appear only for methods treated in the text")
- Severity proposal: Minor
- Problem: the reader is never told what is "relative" about it. A one-line definition follows directly from E8.3's \(\ell_{\mathrm{TB}}\). For a posterior \(\propto p_{\mathrm{prior}}(x)\,r(x)\), the residual is \(\zeta_Z+\log P_{F,\theta}(\tau)-\log p_{\mathrm{prior}}(\tau)-\log r(x)\). That is, trajectory balance with the prior's path probability in place of \(R\,P_B\).
- Fix: after "with relative trajectory balance" at line 6247, insert: "Relative trajectory balance is the trajectory-balance residual of [Section E8.3](#extension-gflownets-3) with the prior's denoising-path probability and the weight in place of \(P_B\) and \(R\): it regresses \(\zeta_Z+\log P_{F,\theta}(\tau)-\log p_{\mathrm{prior}}(\tau)-\log r(x)\) to zero, so the fitted sampler is the prior tilted by \(r\)."
- Why it matters: the method is a lineage node and appears in a Key takeaway. A student cannot connect it to TB without this sentence.
- Evidence of search: `grep -n -i 'relative trajectory balance'` returns only lines 4409 (figure node), 4416 (caption), 6247, 6268 and 6529. None of them defines it.

##### [R7-04] Proposition E8.6 sits in a Theory box without the required fields
- Location: E8.4, line 6471: `<div class="theory">` followed by "**Proposition E8.6 (Soft values equal log flows).**"
- Dimension: 2 (frame)
- Severity proposal: Minor
- Problem: a script over all `<div class="theory">` blocks shows this is the only box whose heading is not "Theory". It is also the only box without *Setting* and *Why it matters*. Other incomplete boxes, such as E1.2, E4.8 and E5.4, are a separate question. Every other Proposition in the extensions (E4.4–E7.4, E8.4) is plain text, not boxed.
- Fix (either):
  - (a) Remove the `<div class="theory">`/`</div>` wrapper, so that the block matches Proposition E8.4.
  - (b) Keep the box and complete it. *Setting.* "The control problem \(\mathcal J_{\mathrm G}\) of Theory E8.5 on a finite DAG, unit temperature, \(\gamma=1\)." *Why it matters.* "Log flows are soft values, so detailed balance is a soft TD condition and trajectory balance a Monte Carlo one (below)."
- Why it matters: the Conventions paragraph promises a uniform frame. A boxed "Proposition" breaks the rule that boxes are Theory blocks a first reading may skim.

##### [R7-05] Guide-box prerequisites and Extension-overview bullets leave out sections the text uses
- Location:
  - E7 guide, line 6089: "[Eq. (8.1)](#eq-8-9) (the generic step, for the notation of E7.1 and E7.3)". Section 8.1 is not listed, yet line 6245 uses "the current policy tilted as in the policy mirror descent step, [Eq. (8.2)](#eq-8-1)".
  - E7.1, line 6105: "its normalizer is given in [Appendix B.8](#appendix-b-8)". Algorithm E7.1's Input, line 6211, also relies on B.8 for unnormalized weights. B.8 is not listed.
  - E7.3, line 6247: "an exponentiated critic learned by IQL". IQL has no link and Section E2.2 is not listed.
  - E8 guide, line 6297. E8.4, line 6498, uses "the k2 estimator of [Proposition B.9.4](#prop-b-9-4)", which is not listed.
  - E6 guide, line 5976. Remark E6.3, line 6047, relies on [Appendix B.3](#appendix-b-3), which is not listed.
  - Extensions overview, line 4499: "Extension E6 … Builds on Chapters 3, 4, 7 and 8." It does not mention that E6's guide box needs Section E2.1 for step 4. The E8 bullet does say "Section E2.3 is cited only for exploration". Line 4500 (E7) omits Example B (Section 4.4), which Remark E7.1 and Figure E7.1 use.
- Dimension: 2 (prerequisites) and 1 (dependencies stated)
- Severity proposal: Minor
- Problem: DESIGN §3 says Prerequisites list "every section the text really uses". E7 already sets the pattern for cited-only material: "The ODE transport conditions are only cited, from Appendix B.10."
- Fix:
  - E7 prerequisites, after "[Eq. (8.1)](#eq-8-9) (…)": add "; [Section 8.1](#sec-8-2) (the PMD step, for E7.3)". Change the last sentence to "The ODE transport conditions are only cited, from [Appendix B.10](#appendix-b-10), and the tilt normalizer from [Appendix B.8](#appendix-b-8)."
  - Line 6247: change "learned by IQL" to "learned by IQL ([Section E2.2](#sec-9-3))".
  - E8 prerequisites: append "[Proposition B.9.4](#prop-b-9-4) (k2 estimator) is cited only for the KL reading of the TB loss."
  - E6 prerequisites: append "[Appendix B.3](#appendix-b-3) is cited only for timeouts in Remark E6.3."
  - Line 4499: append "; [Section E2.1](#sec-9-2) is cited only for the behavior-cloning-regularized actor update."
  - Line 4500: add "and on [Example B](#example-b) ([Section 4.4](#sec-4-4))".
- Why it matters: a reader who uses the extensions out of order relies on these lists to know what to read first.

##### [R7-06] Two Key takeaways drop the conditions the text states
- Location:
  - E7 Key takeaways, line 6265: "The optimum is the mean velocity, not the mean action, so both modes of a bimodal target survive." The text, lines 6115, 6129 and 6189, says this holds "under the transport conditions" of Appendix B.10.
  - E8 Key takeaways, line 6537: "Maximizing \(\mathcal J_{\mathrm G}=\log Z-D_{\mathrm{KL}}(P_F\,\|\,p^*)\) recovers the target". Theory E8.5, line 6461, adds "when the policy family can represent it and optimization attains the optimum".
- Dimension: 2 (Key takeaway no stronger than text)
- Severity proposal: Minor
- Fix:
  - Line 6265: "…so, under the transport conditions of [Appendix B.10](#appendix-b-10), both modes of a bimodal target survive."
  - Line 6537: "Maximizing \(\mathcal J_{\mathrm G}=\log Z-D_{\mathrm{KL}}(P_F\,\|\,p^*)\) recovers the target when the forward-policy family can represent it: …"
- Why it matters: takeaways are what students memorize. Without the conditions, they overstate what flow matching and GFlowNet training guarantee.

##### [R7-07] E7.3 uses diffusion vocabulary that the notes never define ("score", "denoising chain", "SDE", "two-layer MDP")
- Location: E7.3, line 6245: "[Psenka et al., 2024] relate a diffusion policy's score to the action gradient of a learned \(Q\)-function". Also "reweighted score matching". Table row (iii), line 6240: "per-step Gaussian likelihoods of the denoising chain". Line 6258: "Flow-SDE converts the ODE to an SDE and formulates a two-layer MDP".
- Dimension: 5 (term used before defined, ambiguous symbol)
- Severity proposal: Minor
- Problem: elsewhere the notes define "score" as the parameter score \(\psi_\theta=\nabla_\theta\log\pi_\theta\) (Section 5.1 "score-function estimator", line 1845; Appendix A \(\psi\) row). In diffusion models the "score" is the action gradient \(\nabla_a\log\pi(a\mid s)\). Line 6245 uses the word in the second sense with no warning, so a reader trained on Chapter 5 will misread it. E7 defines flow matching carefully (primer), but never says what a diffusion policy's "denoising chain" is. Line 6249 partly explains it ("treating each denoising step as a Gaussian action"). "Two-layer MDP" is never explained.
- Fix:
  - At the start of E7.3, add one sentence: "A diffusion policy generates an action by a chain of \(K\) stochastic denoising steps, each a Gaussian draw whose mean is computed by a network from the current noisy action; its *score* is the action gradient \(\nabla_a\log\pi(a\mid s)\), not the parameter score \(\psi_\theta\) of [Section 5.1](#sec-5-1)."
  - At line 6258, drop "and formulates a two-layer MDP", or replace it with "so that each denoising step becomes a Gaussian action, as in DPPO".
- Why it matters: "score" means something different here than in Chapters 5–6. Routes (ii) and (iii) cannot be understood without knowing what the denoising chain is.

##### [R7-08] \(\pi_0\) (a model name) clashes with \(\pi_0\) (the initial policy) and has no source
- Location: E7.3, line 6258: "Vision–language–action (VLA) models such as \(\pi_0\) and \(\pi_{0.5}\) generate actions with a flow-matching head"
- Dimension: 5 (ambiguous symbol) and 8 (external claim without source)
- Severity proposal: Minor
- Problem: throughout the notes, \(\pi_0\) is the initial policy (Algorithm 2.2, line 827; Eq. at line 3580). Here the same typeset symbol names a product model. The claim that π0/π0.5 use a flow-matching head is also not attributed to any reference. `grep 'ref-black\|Physical Intelligence'` returns nothing.
- Fix: write the names in roman text, "VLA models such as π0 and π0.5 (model names, not policy iterates)". Attribute the architecture claim to the πRL paper, already cited: "which, as [Chen et al., 2025] describe, generate actions with a flow-matching head". Alternatively, add the π0 paper to the references.
- Why it matters: a reader who scans the formula \(\pi_0\) will expect the initial policy.

##### [R7-09] VLA paragraph: benchmark numbers, an inaccurate summary sentence, and nonstandard citation format
- Location: E7.3, lines 6258–6260: "average success rising from 57.6% to 97.6% for \(\pi_0\) and from 77.1% to 98.3% for \(\pi_{0.5}\) after RL with Flow-Noise" and "All of these results come from the authors' own simulated benchmarks, not from an independent comparison."
- Dimension: 4 (benchmark anecdote) and 8 (wording, format)
- Severity proposal: Minor
- Problem:
  - (a) DESIGN §5 removed benchmark anecdotes. These four percentages serve no later argument: the takeaway at line 6269 keeps only "rests on route (iii) and is evaluated on simulated benchmarks".
  - (b) LIBERO and ALOHA are public benchmarks, not "the authors' own". The intended point is that the results are the authors' own experiments.
  - (c) "[Chen et al. (2025)]" and "[Lyu et al. (2026)]" are the only two citations in the notes written in the "(year)" format. The other 289 use "Name et al., year".
- Fix: replace the last sentence of line 6258 with "They report large gains in success rate on the LIBERO benchmark for few-shot fine-tuned models." Replace the last sentence of line 6260 with "Both results are the authors' own experiments on simulated benchmarks, not independent comparisons." Change the citations to "[Chen et al., 2025]" and "[Lyu et al., 2026]".
- Why it matters: the paragraph's job is to say which route these methods use. The numbers and the variant names distract from that, and the summary sentence misstates where the evidence comes from.
- Evidence of search: `grep -o '\[[A-Z][^]]* ([0-9]\{4\})\](#ref-'` matches only lines 6258 and 6260.

##### [R7-10] E8.4 "Detailed balance as a soft TD error" packs too much into one paragraph, and its last sentence is garbled
- Location: E8.4, line 6502: "Detailed balance is thus the one-step, bootstrapped end and trajectory balance the Monte Carlo end, which learns no flow except the scalar \(\zeta_Z\), of the trade-off of [Section 3.2]"
- Dimension: 5 (overloaded paragraph, unfollowable sentence)
- Severity proposal: Minor
- Problem: one paragraph makes four separate moves:
  - it defines the edge reward;
  - it shows that the log DB residual is minus a TD residual, with the terminal-bootstrap caveat;
  - it shows the telescoping to TB;
  - it places DB and TB in the TD–MC trade-off.

  The final sentence puts a relative clause between "end" and "of the trade-off", which makes it hard to parse. The math is correct. I re-derived both the sign relation and the telescoping, with \(\zeta_Z=\log F(s_{\mathrm{root}})\).
- Fix: split after "…instead of being zeroed by \(1-d\)." Start a new paragraph with "Summing the detailed-balance residuals…". Replace the last sentence with: "Detailed balance is therefore the one-step, bootstrapped end of the trade-off of [Section 3.2](#sec-3-2), and trajectory balance its Monte Carlo end, which learns no state flow, only the scalar \(\zeta_Z\). Losses summed over sub-paths lie in between."
- Why it matters: this paragraph carries one of the DESIGN §4 threads (DB as soft TD error). In its current form a first-time reader is likely to give up on it.

##### [R7-11] Ambiguous "This" in the E6 opener
- Location: E6, line 5965: "a one-step critic evaluates a different policy. This changes the execution rule, not the update rule of the base method."
- Dimension: 5 (ambiguous reference)
- Severity proposal: Minor
- Problem: the nearest antecedent of "This" is "a one-step critic evaluates a different policy", but the intended antecedent is chunking.
- Fix: "Chunking changes the execution rule, not the update rule of the base method."
- Why it matters: the sentence states the main design principle of the extension.

##### [R7-12] Missing link: E8.5's per-step credit from a potential is GAE-as-shaping (Section 5.4)
- Location: E8.5, line 6521: "A potential that scores partial objects, such as the energy of a partly built molecule, gives credit at every step of a long construction"
- Dimension: 3 (missing connection)
- Severity proposal: Minor
- Problem: Section 5.4, "**GAE as reward shaping.**" (line 2177), shows that each GAE residual is the reward plus a potential-based shaping term with \(\Phi=V_{\phi_k}\). The point is the same: a potential turns a terminal-only reward into per-step credit. Ent-PPO, in the next paragraph, also estimates its soft advantage with GAE. DESIGN §4 lists both GAE (5.4) and GFlowNets (E8.5) on the shaping thread. The E8.5 paragraph links only Remark 2.10.
- Fix: after "…gives credit at every step of a long construction", insert "(as the learned value does in GAE, which is shaping with \(\Phi=V\), [Section 5.4](#sec-5-4))".
- Why it matters: it shows that forward-looking GFlowNets and GAE use the same mechanism, and it explains why Ent-PPO's GAE helps on long constructions.
- Evidence of search: in E8 (lines 6283–6550), `sec-5-4` occurs once, in the guide box ("GAE, for Ent-PPO"). The shaping paragraph, line 6521, links only `rem-2-7a` and `ref-pan-2023`.

##### [R7-13] Missing back-pointer: Ent-PPO paragraph ↔ Section 8.5 table row
- Location: E8.5, line 6523: "In the ingredients of [Eq. (8.1)](#eq-8-9), the utility is \(U_k=\tilde A\), the proximal weight is \(\eta_k=1\) with \(\beta=0\)"
- Dimension: 3
- Severity proposal: Minor
- Problem: the Section 8.5 table (line 4164) has a "GFlowNet trained by Ent-PPO" row, which links to E8.5, and the list after it, line 4170, discusses Ent-PPO's clipping. E8.5 never points back to them. DESIGN §4 names "GFlowNets are covered through Ent-PPO" as part of the PMD thread. E7.1 does link to Section 8.5 (line 6105), so E8 is inconsistent with it.
- Fix: append to that sentence: "; the [table of Section 8.5](#kl-direction-table) places this choice beside PPO and SAC."
- Why it matters: it closes the PMD thread in both directions, and the student sees Ent-PPO beside SAC (the same full soft step) and PPO (the same clipping).
- Evidence of search: `sec-8-5` and `kl-direction-table` do not occur in lines 6283–6550.

##### [R7-14] E7 continues Example B without the "Example B (continued)" label
- Location: E7.1, Remark E7.1, line 6115: "which is zero for the two-peak target of [Example B](#example-b)". Figure E7.1 caption, line 6137: "as in Example B". Remark E7.5, line 6195: "The MPO candidates of [Section 8.3] are an example, with \(C=3\) … \(\bar w=(0.4,0.2,0.4)\)", which reuses the numbers of "Example B (continued)" in Section 8.3.
- Dimension: 2 (running examples)
- Severity proposal: Minor
- Problem: the Conventions paragraph (line 179) says "later uses begin 'Example A (continued)'". E7 is the extension that uses Example B most, and it never uses the label. `grep 'Example [AB] (continued)'` finds none in E4–E8. E6 and E8 have no natural use and need none.
- Fix: before "Direct action regression…" in Remark E7.1, or as a separate paragraph after Remark E7.5, add "**Example B (continued): the MPO candidates as flow-matching endpoints.**". Move the numeric sentence of Remark E7.5 (\(C=3\), \(3\bar w=(1.2,0.6,1.2)\)) under that label.
- Why it matters: the label lets a student follow Example B from Section 4.4 through SAC and MPO to the flow actor that finally keeps both peaks. That is the payoff of the running example.

##### [R7-15] Figure E7.1 panel (b) uses \(X_u\) for the generated path, which the text calls \(Y_u\)
- Location: Figure E7.1 panel (b) annotation, "integrate \(dX_u/du=v^*(u,X_u)\)" (`figures/src/F16_flow_matching.py`, line 55). The text calls the generated path \(Y_u\) (Setup, line 6145: "\(\frac{dY_u}{du}=v_\theta(u,Y_u;s)\)") and keeps \(X_u\) for the straight training interpolation.
- Dimension: 7
- Severity proposal: Minor
- Problem: Limit 2 (line 6226) depends on telling the two apart: "generated paths need not follow the straight training lines". The panel gives the generated paths the training-path symbol.
- Fix: change the panel-(b) label to `integrate $dY_u/du=v^*(u,Y_u)$`. Optionally relabel the y-axis of panel (b) "action position \(y_u\)".
- Why it matters: the figure's main point is the contrast between the straight lines of panel (a) and the curved ODE paths of panel (b).

##### [R7-16] Appendix C: a term used before its definition, and a few missing pointers
- Location:
  - C.2, line 7316: "| The value function explains little of the return variance | Critic underfits; reward scale; wrong boundary masks | Explained variance of the \(\lambda\)-return targets |". Explained variance is defined only in C.3, line 7340: "\(\mathrm{EV}:=1-\operatorname{Var}(\widehat R^\lambda-V_\phi)/\operatorname{Var}(\widehat R^\lambda)\)".
  - In the same row, the only C.2 row with no chapter link, the causes have no pointer.
  - C.2 first row, line 7311: "Maximization bias and bootstrapping feedback ([Section 4.1](#sec-4-1-3), [Section 4.3](#sec-4-3))". It does not link Theory 3.6, where maximization bias is stated.
  - C.3, line 7339: "it is not the fraction of samples whose clipped actor term has zero gradient, because the flat region also depends on the advantage sign". This rests on Section 6.5, line 2871, which is not linked.
- Dimension: 3 and 5
- Severity proposal: Minor
- Fix:
  - Line 7316, Check cell: "Explained variance ([C.3](#appendix-c-3)) of the \(\lambda\)-return targets; …". Causes cell: "Critic underfits; reward scale; wrong boundary masks ([Section 5.4](#gae-boundary-convention))".
  - Line 7311: "Maximization bias ([Theory 3.6](#maximization-bias)) and bootstrapping feedback (…)".
  - Line 7339: "…because the flat region also depends on the advantage sign ([Section 6.5](#sec-6-5))".
- Why it matters: Appendix C is meant to send a debugging student to the chapter that explains each symptom. A term used before its definition in a lookup table is especially confusing.

##### [R7-17] Layout: the E7.3 routes table is split across pages, and there is a blank gap before E7
- Location: PDF p. 161, where only the header and route (i) of the E7.3 table fit at the bottom of the page and routes (ii)–(iv) continue on p. 162. PDF p. 157, where about a quarter of the page is blank after E6's Further reading.
- Dimension: 9
- Severity proposal: Minor
- Problem: the four-route table is a comparison. With route (i) separated from (ii)–(iv), it cannot be read at a glance. The p. 157 gap appears because the E7 heading, opener and guide box are kept together.
- Fix: force a page break before "#### E7.3 Routes to RL with generative actors", or wrap the table in a no-break container. The p. 157 gap is acceptable if extensions are meant to start on a fresh page. If not, allow the E7 opener to start on p. 157.
- Why it matters: the reader compares routes row by row.

---

#### Challenges to decisions

None.

---

#### Checked and fine

- Dimension 1, optionality: main-chapter links into E6–E8 occur only in Section 8.2 (pointer to E7, lines 3827 and 3831), the Section 8.5 table rows (line 4164), Ch 9 figures and tables (4353–4444), and the Extensions overview. None is a dependency.
- E8 builds on E4: stated in the E8 guide box ("[Extension E4] (the RLHF optimum)"), the opener (Eq. (E4.3)), the conceptual map (E4 -.-> E8) and the overview bullet (line 4501). E8's "no later chapter depends on this extension" is true.
- Guide-box questions: each one is answered.
  - E6: Q1 Definition E6.1; Q2 Proposition E6.2; Q3 Proposition E6.2 and line 6026; Q4 Remark E6.4.
  - E7: Q1 E7.1 and Definition E7.2; Q2 Remark E7.1 and the primer; Q3 E7.2 Limits; Q4 the E7.3 table and the "Maximum-entropy targets" paragraph.
  - E8: Q1 E8.1 (1/3 vs 2/3); Q2 Example E8.2 and E8.2; Q3 E8.3 and E8.4; Q4 Theory E8.5, the RLHF paragraph and the shaping paragraph; Q5 the Ent-PPO paragraph.
- The algorithm cards of E6, E7 and E8 have all six fields (origin, Fixes, Idea, Data, Cost, Knobs). The algorithm boxes use hierarchical steps, and E6 is cited as "step 4 of Algorithm E6.1".
- DESIGN §4 threads, at the endpoints in my range:
  - coverage → E6 card (`#coverage-condition`);
  - soft values → E8.4 (links Section 7.3 and Proposition 7.4);
  - TB as REINFORCE with baseline (links Section 5.2 and Proposition 5.3);
  - DB as soft TD error (Eq. (3.2), Eq. (3.4));
  - shaping → E8.5 (Remark 2.10);
  - Ent-PPO in Eq. (8.1) terms;
  - flow ↔ AWR (E7.1 links Section 8.4 and Section 8.5);
  - C.4 → Theory 3.6 (maximization bias in model selection);
  - chunks ↔ SMDP options (Remark E6.4, kept on purpose) is present.
- Math spot checks (all correct):
  - Example E7.3 (\(X_u=-0.1\), \(a-X_0=-1.5\));
  - the Figure E7.1 velocity \(v^*=(\tanh(ux/(1-u)^2)-x)/(1-u)\), re-derived from the posterior of \(A\);
  - Example E8.2 and its table (flows 1/2, 1/2, 2, 3; \(P_F\) 1/6, 1/6, 2/3), which agree with Figure E8.1;
  - the proof of Proposition E8.4;
  - Theory E8.5 (\(\mathcal J_{\mathrm G}=\log Z-\mathrm{KL}\));
  - Proposition E8.6, by induction;
  - TB gradient = KL gradient, \(\delta=\zeta_Z-G\), \(\zeta_Z^*=\mathbb E[G]\), and k2 = \(\tfrac12\delta^2\);
  - DB residual = −TD residual, with telescoping to TB;
  - shaping invariance with \(\gamma=1\), \(\Phi(x)=0\), and the root shift \(-\Phi(s_{\mathrm{root}})\);
  - the Ent-PPO identity \(\mathbb E_\pi[Q-\log\pi]=\mathbb E_\pi[\tilde A]-\mathrm{KL}(\pi\|\pi_{\mathrm{old}})+\)const;
  - Remark E8.7 as Eq. (8.1) with \(\eta_k=0\), \(\beta=1\), \(\pi_{\mathrm{ref}}=\mu_B\);
  - the RLHF/TB identity giving the DPO reparameterization;
  - the Remark E7.5 estimator identity, whose numbers (0.4, 0.2, 0.4) match the Section 8.3 table.
- Appendix A spot checks, all accurate: κ (Huber in QR-DQN, line 4569); ℓ₂ (Cramér, line 4546); M (essential supremum, Theory E2.2, line 4749); c (Theory 8.3 multiplier, line 3676); d (Gao KL distance, line 5354); z (eigenvalue in B.1, line 6714); μ (start distribution in the Theory 8.2 proof, line 3631); h (token history in B.9, line 7150); and the u, v, x, U, F, G and δ rows for E6–E8.
- External-claim wording in my range is in "authors report/propose" form: Ma et al., Dong et al., Psenka et al., Venkatraman et al. ("the authors report state-of-the-art…"), Ent-PPO ablations, Niu et al., FlowRL ("The authors report average gains…"), Hu et al., and Q-chunking ("makes this argument"). C.2's "were reported unreliable" is also in that form.
- C.4 stays within scope: there are no OPE estimators, only the Section 3.4 importance-weighted return with a coverage caveat.
- Figure E8.1 numbers and arrows agree with the text, and the caption says what to look at.

#### What works well

- E8 is a strong piece of the connective design. One control problem (Theory E8.5) yields TB as REINFORCE with a learned baseline, DB as a soft TD error, the local tilt in Eq. (8.1) terms, shaping invariance, Ent-PPO, and the RLHF/DPO identity. Each is derived in a line or two, with links back to the main chapter that owns the idea.
- E6's chunk critic is presented as an execution-rule question, not a new algorithm. Proposition E6.2 explains exactly why no importance ratio is needed (route (b) of Proposition 3.8), and Remark E6.4 ties it to SMDP Q-learning.
- E7's flow-matching primer and Figure E7.1 turn "a mean velocity is not a mean action" into something a student can see and verify. The four-route table organizes recent work by the interface each route needs.
- Appendix C.2 is a useful symptom → mechanism → check → response map. Its new rows for chunk critics, flow fine-tuning and GFlowNet coverage each point to the developing section.
- Appendix A is detailed and accurate where it has entries, including the role of \(q\) reversed in B.9 and the two senses of \(k\).


---

### Appendix R8

#### R8 findings: Appendix B (NOTES 6597–7276), reader and consistency review

I read the whole range, B.1–B.10. I checked inbound and outbound links for every B anchor by grep across NOTES. I did not re-derive the mathematics; I spot-checked the B.3.2 and B.9.3 numbers only. No Major findings.

#### Minor

##### [R8-1] B.8 restates Eq. (8.8) and Proposition 8.10 in full and links neither
- Location: B.8, NOTES 7068: "The ideal fitting target discussed in [Section 8.4](#sec-8-4) can be defined at the population level before considering AWR's practical weights." Also NOTES 7088: "**Proposition B.8.2 (Projecting the normalized target is weighted maximum likelihood).**"
- Dimension: 3 connections
- Severity proposal: Minor
- Problem:
  - Definition B.8.1 defines \(Z_{\mu,\widehat A}\), \(w\) and \(\widetilde\pi\) again. Eq. (8.8) (NOTES 4073–4081) already defines exactly these, including "assumed finite and positive" and the cancellation of the state-only baseline.
  - Proposition B.8.2 is Proposition 8.10 (NOTES 3972, "Target-to-actor KL is weighted maximum likelihood") with \(\pi_{\mathrm b}=\mu\). NOTES 3981 says so itself: "AWR uses the same identity with the behavior policy \(\mu\) as \(\pi_{\mathrm b}\) ([Section 8.4](#sec-8-4), [Appendix B.8](#appendix-b-8))."
  - B.8 never links back. Grep of NOTES 7062–7141 for `eq-new-awr-target`, `prop-8-9` and `eq-8-5` returns nothing.
- Fix:
  - Open B.8 with: "Let \(\widetilde\pi\) be the ideal AWR target of [Eq. (8.8)](#eq-new-awr-target), with normalizer \(Z_{\mu,\widehat A}\) and weight \(w:=e^{\widehat A/\eta}/Z_{\mu,\widehat A}\). In measure form, \(\widetilde\pi(da\mid s)=w(s,a)\mu(da\mid s)\), which covers discrete and continuous actions alike. Replay and offline datasets supply samples from \(\nu(ds)\mu(da\mid s)\) without a conditional density estimate."
  - Replace Proposition B.8.2 and its proof with: "By [Proposition 8.10](#prop-8-9) with \(\pi_{\mathrm b}=\mu\), projecting \(\widetilde\pi\) is weighted maximum likelihood with weights \(w\), provided target and actor densities are taken relative to the same base measure and the KL and log-likelihood expectations are finite."
  - Renumber the rest of B.8.
- Why it matters: the reader meets the same target and the same identity twice, under different numbers. Nothing tells them that B.8 adds only the measure-theoretic setting.

##### [R8-2] B.5.2 repeats the temperature loss of Section 7.3 but does not give the derivation that 7.3 promises
- Location: B.5, Remark B.5.2, NOTES 6964: "Automatic adjustment starts from a minimum expected-entropy constraint ([Haarnoja et al., 2018b](#ref-haarnoja-2018b))." Also NOTES 6976: "The multiplier is nonnegative and is minimized in the dual update."
- Dimension: 3 connections / 5 first-time reader
- Severity proposal: Minor
- Problem:
  - Section 7.3 (NOTES 3442–3448) already states the following: the average-entropy constraint, the loss \(\mathbb E[-\alpha_{\mathrm{ent}}(\log\pi+\mathcal H_{\mathrm{target}})]\) with \(\log\pi\) stopped, and the "raises … when entropy falls below" rule.
  - It then says "[Appendix B.5] **derives** this loss".
  - B.5.2 restates all three: the constraint, the loss in the form \(\alpha(\overline{\mathcal H}_k-\mathcal H_{\mathrm{target}})\), and the "If sampled entropy is below the target … temperature increases" sentence. It never writes the Lagrangian that would derive the loss.
  - "The multiplier … is minimized" is also garbled: the loss is minimized *over* the multiplier.
- Fix: replace the first paragraph and the first sentence of the second paragraph with:
  > "Section 7.3 states the temperature loss; this remark gives its origin. Treat the average-entropy requirement \(\overline{\mathcal H}(\pi)\ge\mathcal H_{\mathrm{target}}\) as a constraint with multiplier \(\alpha_{\mathrm{ent}}\ge0\). The Lagrangian adds \(\alpha_{\mathrm{ent}}(\overline{\mathcal H}(\pi)-\mathcal H_{\mathrm{target}})\) to the return objective. With the actor frozen at \(\pi_k\), the dual step minimizes this term over \(\alpha_{\mathrm{ent}}\ge0\), which is the loss of Section 7.3: [display \(\overline{\mathcal H}_k\), \(L^{\mathrm{temp}}_k\)]. To keep the multiplier strictly positive, parameterize …"
  
  Then drop the sentence "If sampled entropy is below the target, … If it is above the target, temperature decreases." It is already in 7.3.
- Why it matters: the reader who follows 7.3's pointer to see why the loss has this form finds the same statement again, not its derivation.

##### [R8-3] Appendix B's "Supports" table lists the wrong section for B.4 and leaves out most users of B.9
- Location: Appendix B intro table, NOTES 6606: "| [B.4](#appendix-b-4) | [Section 5.1](#sec-5-1), [6.2](#sec-6-2)–[6.5](#sec-6-5) |". Also NOTES 6611: "| [B.9](#appendix-b-9) | [Section E5.1](#ext-sequences-3) |"
- Dimension: 2 / 3
- Severity proposal: Minor
- Problem:
  - B.4 is never cited from Section 5.1 (NOTES 1794–1927). Grep for `appendix-b-4` gives hits at 2303 (Remark 5.7, Section 5.4), 2521, 2680–2814, 2930, 3597 and 5808, and none in 5.1. Remark B.4.1 itself points to Remark 5.7.
  - B.9 is also cited from the E4 opener's estimator table (5242, `kl-estimator-family`), E8.4 (6498, `prop-b-9-4`) and Appendix C.3 (7338).
- Fix:
  - Change the B.4 row to "[Section 5.4](#sec-5-4) ([Remark 5.7](#state-weighting-convention)), [6.2](#sec-6-2)–[6.5](#sec-6-5)".
  - Change the B.9 row to "[Section E5.1](#ext-sequences-3); the estimator table of [Extension E4](#ext-sequences); [Appendix C.3](#appendix-c-3)".
- Why it matters: the table is how a reader finds which chapter a B subsection serves. A reader coming from 5.1 looks for support that is not there, and a PPO reader (C.3) is not told that B.9 is for them.

##### [R8-4] Irregular label "Definition B.4.1a", and a one-sentence Remark B.4.1
- Location: B.4, NOTES 6818: "**Remark B.4.1 (State weighting of practical surrogates).** Practical losses can use different state weights even when their action-probability ratios are correct". Also NOTES 6822: "**Definition B.4.1a (Sampling weights and the complete-episode surrogate).**"
- Dimension: 2 (numbering)
- Severity proposal: Minor
- Problem:
  - DESIGN §3 says definitions, propositions and remarks share one counter. "B.4.1a" is the only lettered label in the notes; grep for `B\.4\.1a` finds only this line.
  - Remark B.4.1 is a single sentence that only points to Remark 5.7. No link anywhere targets `rem-b-4-1`.
- Fix:
  - Turn Remark B.4.1 into an unlabeled lead sentence of B.4: "Practical losses can use different state weights even when their action-probability ratios are correct, so their expected update generally differs from \(\nabla J\) ([Remark 5.7](#state-weighting-convention)); this subsection gives the discounted estimator and two implementation details."
  - Rename "Definition B.4.1a" to "Definition B.4.1". The later numbers B.4.2–B.4.5 stay as they are.
- Why it matters: it is the only break in the numbering scheme, and it suggests that a result was inserted late.

##### [R8-5] 8.4 and Remark B.8.3 disagree on what estimating the AWR normalizer requires
- Location: Section 8.4 Limits, NOTES 4130: "Estimating it needs several recorded actions at the same state, which continuous-state data rarely contain". Compare Remark B.8.3, NOTES 7115: "Another is to regress the observed quantities \(\exp(\widehat A(s_j,a_j)/\eta)\) directly on \(s_j\)."
- Dimension: 3 / 5
- Severity proposal: Minor
- Problem: the main text says the normalizer *needs* repeated actions at the same state. The appendix gives two estimators that need no repeated actions: a behavior model, or regression across states. They rely on generalization across related states instead. A careful reader sees a contradiction.
- Fix: in 8.4 item 1, replace that sentence with: "Estimating it from one state's records alone needs several recorded actions at that state, which continuous-state data rarely contain; [Remark B.8.3](#rem-b-8-3) estimates it instead by generalizing across related states."
- Why it matters: it states the real obstacle correctly (repeated actions or generalization), and it links the only place that answers "so how would one estimate it?".

##### [R8-6] Missing connection: Proposition B.6.1's \(2\varepsilon_Q\) loss and the approximate-policy-iteration bound (Theory 2.14)
- Location: B.6, NOTES 7013: "so \(m(s)\ge\varepsilon_{\mathrm{fit}}(s)+2\varepsilon_Q\) at every state is sufficient to retain the ordinary improvement guarantee."
- Dimension: 3 connections
- Severity proposal: Minor
- Problem:
  - Both results rest on the same step: improving on an evaluation that is off by \(\varepsilon\) in sup-norm can cost \(2\varepsilon\) per state. Theory 2.14 (NOTES 845ff.) writes this as \(c=2\gamma\varepsilon\) with a \(V\)-error. B.6.1 writes it as \(2\varepsilon_Q\) with a \(Q\)-error.
  - Neither points to the other. Grep for `theory-2-11` gives hits at 412, 582, 692, 819, 845, 901 and 6566, and none in 8.2 (3736–3846) or B.6.
- Fix: add after the proof of B.6.1: "The \(2\varepsilon_Q\) term is the one-step cost of improving on an \(\varepsilon_Q\)-accurate critic: the action-value form of the \(2\gamma\varepsilon\) step in the proof of [Theory 2.14](#theory-2-11), where repeated greedy steps compound it into \(2\gamma\varepsilon/(1-\gamma)^2\)."
- Why it matters: it ties Chapter 8's projection-line guarantee back to the Part I result the reader already knows. It also shows that B.6 is a one-step bound, not a convergence result.

##### [R8-7] Unlinked "as stipulated in the main text"
- Location: B.5, Proposition B.5.1, NOTES 6950: "terminal states contribute no further entropy, as stipulated in the main text."
- Dimension: 5 (ambiguous reference)
- Severity proposal: Minor
- Problem:
  - The stipulation is in Section 7.3, NOTES 3283: "By convention the terminal state has zero soft value and zero entropy". It matters for continuous actions. Without it, the single dummy action of Definition 1.3's absorbing state would be a point mass, whose differential entropy is \(-\infty\).
  - The appendix gives no link.
- Fix: "terminal states contribute no further entropy, by the convention of [Section 7.3](#sec-7-3)."
- Why it matters: a reader checking the proposition's hypotheses has to search for the convention.

##### [R8-8] Remark B.9.5 has no inbound link, and C.3 links to the wrong item for the role mapping
- Location: B.9, NOTES 7245: "**Remark B.9.5 (Monitoring PPO's KL with k3).** … The old policy then plays the role of the sampling distribution \(p\), the candidate that of \(q\)". Also C.3, NOTES 7338: "(the k3 estimator of [Appendix B.9](#kl-estimator-family))"
- Dimension: 3
- Severity proposal: Minor
- Problem:
  - Grep finds no link to `rem-b-9-5` anywhere.
  - C.3's link to B.9.4 lands on the reference-KL setting, where \(p=\pi_\theta\) and \(q=\pi_{\mathrm{ref}}\). The direction swap that PPO needs (old policy as \(p\), so k3 estimates the old-to-new KL) is stated only in B.9.5.
- Fix: in C.3, change the link target to `#rem-b-9-5`, with text "[Remark B.9.5](#rem-b-9-5)".
- Why it matters: a PPO user who follows the link sees the opposite KL direction first and may misread which KL is being monitored.

##### [R8-9] 8.4 overstates what B.8 does with the Jensen bias
- Location: Section 8.4 Limits, NOTES 4134: "[Appendix B.8](#appendix-b-8) derives the population projection, quantifies the Jensen bias, and separates these effects."
- Dimension: 5 / claim strength
- Severity proposal: Minor
- Problem: B.8 gives one two-action example (Example B.8.6, \(\cosh1\approx1.543\)). It gives no general size of the bias.
- Fix: replace "quantifies the Jensen bias" with "illustrates the Jensen bias with a two-action example ([Example B.8.6](#ex-b-8-6))".
- Why it matters: a reader expects a bound and finds an example.

##### [R8-10] The intro's scoping of \(\pi_k\) "In B.4 and B.5" is misleading
- Location: Appendix B intro, NOTES 6599: "In B.4 and B.5, \(\pi_k:=\pi_{\theta_k}\) denotes the policy frozen at iteration \(k\)."
- Dimension: 5
- Severity proposal: Minor
- Problem:
  - Notation at a glance already defines \(\pi_k:=\pi_{\theta_k}\) "from Chapter 5 on".
  - B.7 (\(\pi_k\)), B.8.3 and B.9 (\(\theta_k\)) use the same convention. Limiting it to "B.4 and B.5" suggests that \(\pi_k\) means something else in B.6–B.9.
- Fix: "As in the main text from Chapter 5 on, \(\pi_k:=\pi_{\theta_k}\) is the policy frozen at iteration \(k\)." Or delete the sentence.
- Why it matters: it avoids a false signal that the notation is overloaded.

##### [R8-11] (low) Appendix A points \(c_{t+1}\) to the appendix although Section 5.4 defines it
- Location: Appendix A, NOTES 6575: "\(c_{t+1}\): recursion-continuation mask of GAE ([Definition B.3.1](#def-b-3-1))."
- Dimension: 3 / 5
- Severity proposal: Minor
- Problem: the mask is defined and used in the main text (Eq. (5.4), NOTES 2218 and 2224: "The recursion mask \(c_{t+1}\) is \(0\) at a true termination, …"). Definition B.3.1 is its expanded table.
- Fix: "\(c_{t+1}\): recursion-continuation mask of GAE ([Eq. (5.4)](#eq-5-4); table in [Definition B.3.1](#def-b-3-1))."
- Why it matters: a main-line reader is not sent into an appendix for a symbol of a main-line equation.

#### Challenges to decisions
None.

#### Checked and fine
- Every B.1–B.10 subsection has inbound links from the chapter it supports: B.1 from 4.1 (1455, 1524, 1546, 1550) and 9.1; B.2 from 5.1 and 5.2; B.3 from 5.4; B.4 from 5.4, 6.2–6.5 and E5.2; B.5 from 7.3; B.6 from 8.2, 8.3 and 9.1; B.7 from 8.3; B.8 from 8.3, 8.4, 3.3 (Example B.8.6) and E7; B.9 from E4, E5.1, E8.4 and C.3; B.10 from E7.
- Every subsection points back to its chapter: B.1 → 4.1, B.2 → 5.1 and Theory 5.4, B.3 → Eq. (5.3) and (5.4), B.4 → 6.2–6.5, B.5 → 7.3, B.6 → 8.2, B.7 → 8.3, B.8 → 8.4, B.9 → E5.1 and E4, B.10 → E7 Proposition E7.4.
- The intro states what B holds, and its table gives each subsection's purpose. Labels are subsection-scoped and regular, except R8-4.
- Symbols \(D_\nu\), \(\Pi_\nu\), \(\Phi\) (4.1), \(\chi_{t+1}\), \(\varsigma_m\), \(\mathbf x^{(m)}\) and \(\mathcal L_{\mathrm{WCFM}}\) (E7, 6156) are defined before use or locally.
- The masks in B.3 agree with the main-text description at 2224, and Example B.3.2's advantages and critic targets recompute correctly. B.9's two-token KL (0.1927) recomputes.
- The k3-as-control-variate link to the 5.2 baseline is stated once, at 7239. This is the intended DESIGN §4 link and is not duplicated elsewhere (grep "control variate").
- The Jensen-bias link to Theory 3.6 runs through 8.4 item 3 and 3.3 (1291) and is present.
- 6.5 → C.3 → B.9 forms a chain for KL monitoring. Only the C.3 target needs adjusting (R8-8).
- The conjugate-gradient iteration is stated only in B.4.4. Algorithm 6.1 cites it and does not restate it.

#### What works well
- Each B subsection opens by naming the chapter claim it supports. The intro table gives a clean map of the appendix.
- Example B.3.2 (cutting a rollout) is a worked case. It shows both mistakes, a timeout treated as termination and a recursion that is not cut, with the numbers each mistake gives.
- B.9 is titled after its lesson ("value identities are not gradient identities"). The two-token example ties all three estimators to the two gradient formulas.
- Assumptions are stated where they are used, and their limits are said plainly. Examples: "These uniform error bounds are assumptions, not quantities certified by a small training loss" (B.6), and the boundary cases after B.7.1.


---

### Appendix M1

#### M1: Mathematics review (Dim 6), Chapters 1–4 (NOTES 233–1762) and Appendix B intro + B.1 (6597–6715)

Scope: every definition, equation, proposition, lemma, Theory block, proof, and worked number in the range, re-derived by hand. Example A, the DP iterates, the λ-return identity, the maximization-bias constant, and the value-iteration guarantee were also checked numerically (scripts in /private/tmp/claude-501/s/230814336534/scratchpad/m1/). The rendered PDF pages 15–20, 25, 29, 31–32, 34–35 and 175–176 were inspected at 80 dpi.

**Result: no mathematical error found in the range. No Major candidates.** Seven Minor items follow, ranked by importance.

---

##### [M1-01] The value-iteration greedy-policy guarantee is loose by a factor of about γ/(1−γ)
- Location: §2.4, after Algorithm 2.1, NOTES 713–717: "a policy \(\pi\) greedy for \(V_K\) satisfies … \|V^\pi-V^*\|_\infty\le\frac{2\gamma\,\epsilon_{\mathrm{tol}}}{1-\gamma}."
- Dimension: 6
- Severity proposal: Minor
- Problem: The bound is correct, because it follows from Corollary 2.8(b) with ε = ε_tol. But the stop test gives a much stronger guarantee, and the algorithm is designed around that test. V_K = T*V_{K−1} and π is greedy for V_K, so T^πV_K = T*V_K. Then
  ‖V^π − V_K‖ ≤ ‖T^πV^π − T^πV_K‖ + ‖T*V_K − T*V_{K−1}‖ ≤ γ‖V^π − V_K‖ + γ‖V_K − V_{K−1}‖.
  This gives ‖V^π − V_K‖ ≤ (γ/(1−γ))‖V_K − V_{K−1}‖ ≤ ε_tol. Together with Corollary 2.8(a), ‖V^π − V*‖ ≤ 2ε_tol (Puterman, Thm 6.3.1, gives the same result). The stated bound is 2γε_tol/(1−γ), which is 18ε_tol at γ = 0.9 and 198ε_tol at γ = 0.99, so it understates the guarantee by a factor of about 1/(1−γ). A numerical check confirms the sharper bound: on 3,000 random MDPs (γ ∈ {0.5, 0.9, 0.99}), the largest observed ‖V^π − V*‖/ε_tol was 0.75.
- Fix: Replace NOTES 713–717 with:
  "By [Corollary 2.8](#cor-2-6a)(a), the stop test guarantees \(\|V_K-V^*\|_\infty\le\epsilon_{\mathrm{tol}}\). A policy \(\pi\) greedy for \(V_K\) is also within \(2\epsilon_{\mathrm{tol}}\) of optimal. Since \(\mathcal T^\pi V_K=\mathcal T^*V_K\) and \(V_K=\mathcal T^*V_{K-1}\), the contraction gives \(\|V^\pi-V_K\|_\infty\le\gamma\|V^\pi-V_K\|_\infty+\gamma\|V_K-V_{K-1}\|_\infty\), so \(\|V^\pi-V_K\|_\infty\le\epsilon_{\mathrm{tol}}\), and the triangle inequality gives
  \[\|V^\pi-V^*\|_\infty\le2\epsilon_{\mathrm{tol}}.\]
  [Corollary 2.8](#cor-2-6a)(b) alone, which knows only the table error, would give the weaker \(2\gamma\epsilon_{\mathrm{tol}}/(1-\gamma)\)."
  Keep the sentence at NOTES 692 ("One greedy step thus loses a factor …"). It concerns an arbitrary table V with known error ε, and it stays correct.
- Why it matters: The current text says value iteration's output policy can be about 200ε_tol from optimal at γ = 0.99. The true guarantee is 2ε_tol. A reader who sets ε_tol from the displayed bound will run far more sweeps than needed. The reader may also take the 1/(1−γ) loss as inherent to value iteration, when it is inherent only to greedy steps on a table whose error is known only in norm.

##### [M1-02] A Key takeaway drops the step-size condition from Q-learning convergence
- Location: Chapter 3 Key takeaways, NOTES 1385: "Q-learning converges to \(Q^*\) under infinite visitation, yet its greedy maximum over noisy estimates biases targets upward."
- Dimension: 6 (claim stronger than its theorem) / 2
- Severity proposal: Minor
- Problem: Theory 3.5 (NOTES 1249) needs two things: every pair updated infinitely often, and Robbins–Monro step sizes. The §9.1 table (NOTES 4229) and the Further reading entry (NOTES 1392) both list the two conditions. The takeaway gives only visitation. With a constant step size, tabular Q-learning does not converge almost surely; it keeps fluctuating.
- Fix: "…Q-learning converges to \(Q^*\) when every pair is updated infinitely often with Robbins–Monro step sizes, yet its greedy maximum over noisy estimates biases targets upward."
- Why it matters: Readers review from the takeaways, and practical DQN uses constant learning rates. The step-size condition is one of the assumptions that practice gives up (§9.1), so leaving it out of the summary hides it.

##### [M1-03] A Key takeaway gives an incomplete reason why tabular TD(0) converges
- Location: Chapter 3 Key takeaways, NOTES 1383: "Tabular TD(0) converges even though its target uses an inaccurate estimate, because the sampled target has the exact Bellman backup as its mean and decaying steps average out the noise."
- Dimension: 6 / 5
- Severity proposal: Minor
- Problem: The mean of the target is \((\mathcal T^\pi\widehat V)(s)\), the backup of the current wrong table. That alone does not give convergence. Convergence comes from \(\mathcal T^\pi\) being a sup-norm γ-contraction with fixed point V^π, which is the argument cited in Theory 3.3's proof (NOTES 1073). The off-policy linear TD of Theory 4.3 also uses targets whose conditional mean is a Bellman backup, and it diverges because the composed map no longer contracts. The takeaway as written suggests that an unbiased backup plus decaying steps is enough, and Chapter 4 shows that it is not.
- Fix: "Tabular TD(0) converges even though its target uses an inaccurate estimate: the sampled target has mean \(\mathcal T^\pi\widehat V\), the backup of a \(\gamma\)-contraction whose fixed point is \(V^\pi\), and Robbins–Monro steps average out the noise."
- Why it matters: The contraction is what links Theory 3.3 to the deadly triad of §4.1. Naming it in the takeaway prepares the reader to see why function approximation breaks the guarantee.

##### [M1-04] The "Soft maxima" paragraph credits part (i) to convexity, but its proof uses a different argument
- Location: §3.3, "Soft maxima", NOTES 1291: "Part (i) uses only the convexity of the maximum, so it extends to smooth maxima such as the soft value \(\eta\log\sum_a e^{\widehat Q(s,a)/\eta}\)".
- Dimension: 6
- Severity proposal: Minor
- Problem: The proof of Theory 3.6(i) (NOTES 1287) uses the pointwise bound max ≥ each entry, not convexity. Applied to log-sum-exp, that argument gives only E[LSE] ≥ max_a Q_true, which is a weaker comparison and not the natural one. The extension the text means is Jensen's inequality for a convex function: E[η log Σ e^{Q̂/η}] ≥ η log Σ e^{Q_true/η}, so the soft value of noisy estimates overestimates the soft value of the error-free values. The claim is true, but the paragraph neither says what the soft value is compared with nor which argument carries over.
- Fix: "Part (i) is also Jensen's inequality for the convex function \(\max_a\), so it extends to every convex smooth maximum: \(\mathbb E\bigl[\eta\log\sum_ae^{\widehat Q(s,a)/\eta}\bigr]\ge\eta\log\sum_ae^{Q_{\mathrm{true}}(s,a)/\eta}\), the soft value used in later chapters overestimates the soft value of the error-free action values." Keep the last sentence (Section 8.4, Example B.8.6) as it is.
- Why it matters: A careful reader who tries to carry the given proof over to the soft value gets the wrong comparison. The corrected sentence is the form that §8.4 and B.8 rely on.

##### [M1-05] Symbols with several meanings in Chapters 1–4 are missing from Appendix A
- Location and evidence. `grep -n '\\Pi\b' NOTES` finds Π only at NOTES 491–496 (policy class) and as Π_ν from NOTES 1503 on (projection). The Appendix A table (NOTES 6561–6591) has no row for Π, e, or a Dirac δ (a grep of the table rows for `\Pi` and `e` returns 0).
  - Π: the class of all admissible policies (Definition 2.3, NOTES 491) and the projection Π_ν (Theory 4.2, NOTES 1503; B.1).
  - e: the eligibility trace \(e_t(s)\) (NOTES 1145), estimation errors \(e_a\) (Theory 3.6, NOTES 1269), the Bellman residual \(e_\phi(s)\) (B.1, NOTES 6625), and Euler's number in "factor-\(e\) reduction" (NOTES 632, 892).
  - δ: Example A writes "\(p_0=\delta_{s_0}\)" (NOTES 364, 483), a point mass. The δ row of Appendix A lists only residuals and bounds.
  - x: in Theory 4.2's Setting (NOTES 1483), \(x(s)^\top\) is the feature row and, in the same sentence, \(\|x\|_\nu:=(x^\top D_\nu x)^{1/2}\) uses x as a generic vector. B.1 (NOTES 6672–6678) does the same with \(x,y\). The x row of Appendix A lists only the feature-row meaning in this range.
  - c: the shift constant of Lemma 2.6(b) (NOTES 568), \(c:=2\gamma\varepsilon\) in Theory 2.14 (NOTES 861), and the GLIE constant of Theory 3.5 (NOTES 1251). Appendix A's c row gives only Theory 8.3's multiplier, which implies a single meaning.
  - π as the number: "\(\sigma_e/\sqrt\pi\)" (Theory 3.6, NOTES 1277–1287; also Theory 7.2 and Figure 7.1) sits in chapters where π is the policy.
- Dimension: 6 (notation)
- Severity proposal: Minor
- Fix:
  - (a) Change Example A to "Start in state \(s_0\) (so \(p_0(s_0)=1\))" at NOTES 364, and "because \(p_0(s_0)=1\)" at NOTES 483.
  - (b) In Theory 4.2's Setting, write the norm with a different letter: "\(\|v\|_\nu:=(v^\top D_\nu v)^{1/2}\)". B.1 can keep x and y if one phrase is added there: "for vectors \(x,y\in\mathbb R^{|\mathcal S|}\)".
  - (c) Add two rows to Appendix A:
    - "\(\Pi\), \(\Pi_\nu\): class of admissible (history-dependent) policies in [Definition 2.3](#def-2-3); \(\nu\)-weighted projection onto the feature span ([Theory 4.2](#theory-4-2))."
    - "\(e\): eligibility trace \(e_t(s)\) ([Section 3.2](#sec-3-2)); estimate error \(e_a\) ([Theory 3.6](#theory-3-6)); Bellman residual \(e_\phi\) ([Appendix B.1](#appendix-b-1)); Euler's number in 'factor-\(e\)'."
  - (d) In the c row, add "local constants in [Lemma 2.6](#lem-2-5a), [Theory 2.14](#theory-2-11) and [Theory 3.5](#theory-3-5)".
  - (e) At the first \(\sqrt\pi\) (Theory 3.6(ii)), write "\(\sigma_e/\sqrt{\pi}\approx0.56\,\sigma_e\) (here \(\pi\) is the number \(3.14\ldots\))".
- Why it matters: The notes promise that Appendix A lists every symbol with several meanings. A reader who meets Π_ν, or \(\|x\|_\nu\) next to \(x(s)\), and looks the symbol up finds nothing. "\(\sqrt\pi\)" in a policy chapter will make some first-time readers stop and wonder which π is meant.

##### [M1-06] The residual-gradient sentence does not say what the one-sample gradient is biased for
- Location: §4.1, after Definition 4.1, NOTES 1455: "With stochastic transitions its one-sample gradient is biased unless two independent next states are drawn ([Appendix B.1](#appendix-b-1))."
- Dimension: 6 / 5
- Severity proposal: Minor
- Problem: Proposition B.1.1 shows that the one-sample residual gradient is an unbiased gradient of the full squared-residual loss. It is biased only as a gradient of the MSBE, because the difference is a conditional covariance. The sentence names no objective, so it reads as if the method has no well-defined target. Also, with a stochastic policy the second draw must be a whole transition (action included), not only a next state; B.1 says "two conditionally independent transition draws".
- Fix: "With stochastic transitions, its one-sample gradient is an unbiased gradient of the expected squared residual, which equals the mean squared Bellman error plus a conditional variance ([Proposition B.1.1](#prop-b-1-1)); an unbiased gradient of the Bellman error alone needs two independent transitions from the same state ([Remark B.1.2](#rem-b-1-2))."
- Why it matters: This is the reader's first contact with the double-sampling problem. Stating what is biased and why prepares the reader for B.1 and for the semi-gradient choice made in every later critic.

##### [M1-07] In B.1, the residual equals the Bellman operator form only if the terminal value is zero
- Location: Appendix B.1, NOTES 6628: "Here \(e_\phi(s)=(\mathcal T^\pi V_\phi)(s)-V_\phi(s)\) is the Bellman residual".
- Dimension: 6
- Severity proposal: Minor
- Problem: \(Y_\phi\) masks the continuation with \(1-d'\). The operator of Eq. (2.3) has no mask; it uses \(\gamma V(s')\) with the absorbing terminal state as an ordinary state. The two agree only if \(V_\phi(\text{terminal})=0\), and a function approximator need not output zero there. Chapter 3 enforces this convention ("value zero at termination", NOTES 1040), but B.1 is stated for a general differentiable \(V_\phi\).
- Fix: "Here, with the terminal value taken as zero, \(e_\phi(s)=(\mathcal T^\pi V_\phi)(s)-V_\phi(s)\) is the Bellman residual".
- Why it matters: This is a small exactness gap in an appendix that exists to be exact. It costs four words to close.

---

#### Checked and fine
- Definition 1.1–1.4, Eq. (1.1)–(1.2), the trajectory prefix law (§1.2), and J(π) = Σ p_0 V^π.
- Remark 1.5: the geometric-stopping reading and the effective horizon (ten steps at γ = 0.9). The Ch 1 takeaway "geometric stopping time with mean 1/(1−γ)" is correct (number of rewards received, P(T ≥ j+1) = γ^j).
- Example A, all numbers: V^π(s_1) = 1, Q^π(s_0, go) = 0.9, V^π(s_0) = J = 0.95, A^π(s_0, go) = −0.05, V*(s_1) = 2, V*(s_0) = 1.8. Figure 1.2 labels (checked in the SVG text) match the text.
- Example A DP table: evaluation (0.5, 1) → (0.95, 1); value iteration (1, 2) → (1.8, 2) (recomputed).
- Example A MC: return 4 w.p. 1/4 at s_1, mean 1. TD: return from s_0 is 3.6 w.p. 1/4, mean 0.9, one-step target 0.9. SARSA, Q-learning and Expected SARSA targets (0 or 1.8; 1.8; 0.9). Importance sampling: ratios 0 and 2, mean 2 = V^{π_try}(s_1).
- Definition 2.1, the A^π mean-zero identity, A* ≤ 0 with equality exactly at the maximizers.
- Proposition 2.2 proof (Markov property and stationarity).
- Definition 2.5 / Eq. (2.3)–(2.4), r_π and P_π.
- Lemma 2.6(a)–(c), including the Neumann-series proof.
- Proposition 2.7: both contractions, the Banach argument, and "at most about 1/(1−γ) sweeps per factor e" (since ln(1/γ) ≥ 1−γ).
- Corollary 2.8(a) and (b): both derivations re-done. Algorithm 2.1's stop test gives ‖V_K − V*‖ ≤ ε_tol.
- Theory 2.9: the induction V^π_n ≤ (T*)^n 0 over history-dependent policies, greedy-for-W attains W, no circularity with Proposition 2.4.
- Remark 2.10: Q'* = Q* − Φ (substitution re-done), Q'^π = Q^π − Φ, V'^π = V^π − Φ, the telescoping to −Φ(S_0), and the role of Φ(terminal) = 0 (keeps the absorbing self-loop reward-free).
- Proposition 2.12 and Eq. (2.6).
- Proposition 2.13: strict improvement when not greedy, no repeated policy, stops at a fixed point of T*.
- Theory 2.14: every step of the chain re-derived (−γε, −2γε, c/(1−γ), Δ_{k+1} ≤ γP_{π*}Δ_k + c/(1−γ)). The final constant 2γε/(1−γ)² and "≈ 2×10⁴ at γ = 0.99" (= 19,800) are correct.
- Cost claims: O(|S|²|A|) per value-iteration sweep, O(|S|³) for exact evaluation.
- Proposition 3.2 and its finite-action proof.
- First-visit versus every-visit MC (unbiased versus biased but consistent).
- Eq. (3.2), the TD(0) update, Theory 3.3 (statement, conditions, citation scope).
- n-step target and recursion Eq. (3.3), including early termination.
- λ-return. Figure 3.1 weights 0.2/0.16/0.128 with remainder 0.512 (SVG checked). Proposition 3.4 and its three-line derivation (re-derived, and checked numerically on a random terminating episode).
- Forward and backward TD(λ) equivalence derivation. The λ = 1 every-visit-MC remark.
- Algorithm 3.2.
- Eq. (3.5) targets.
- Theory 3.5, including the GLIE example ε = c/n_t(s) with 0 < c < 1 (as in Singh et al. 2000).
- Theory 3.6(i)–(ii): E|e_1 − e_2| = 2σ_e/√π, giving σ_e/√π ≈ 0.564σ_e (Monte Carlo: 0.565).
- Definition 3.7, Proposition 3.8(a)–(c) and its proof, Example 3.9.
- Trajectory-wise and per-decision ratio products (indices checked).
- Retrace target (matches Munos et al. 2016: c_ℓ = λ min(1, ρ_ℓ), expected TD error, the j = t term is Expected SARSA).
- V-trace v_t (matches Espeholt et al. 2018). The fixed point is the value of the policy ∝ min(ρ̄μ, π), with ρ̄ ≥ c̄, and c̄ affects only speed.
- Eq. (4.1) semi-gradient. Definition 4.1 (tabular reduction to Q-learning). FQI display.
- Theory 4.2: the equivalence ḡ(w) = 0 ⇔ Φw = Π_ν T^πΦw (needs Φ full rank and ν > 0, both stated), Π_ν's formula, the contraction under stationarity, Eq. (4.3) with 1/√(1−γ²).
- Theory 4.3: δ_k = (2γ−1)w_k, the growth factor 1 + α(2γ−1) > 1 for γ > 1/2. B.1 step 5 gives K = 2γ − 1 for D_ν = diag(1, 0) and Φ = (1, 2)ᵀ.
- "What changes off-policy" paragraph (ratio-corrected mean update of T^π under the behavior ν).
- DQN target Eq. (4.4), loss, Polyak rule, Algorithm 4.1 (warm-up and refresh bookkeeping).
- Theory 4.4 (conditional-independence proof) and the Double DQN target. Algorithm 4.2.
- Example B: r(±1) = 0, r(0) = −1. Grid size K^{d_a}.
- Appendix B.1:
  - Proposition B.1.1 (variance identity).
  - Remark B.1.2 (product of conditional means versus mean of product; the difference is a covariance).
  - The semi-gradient sign.
  - Remark B.1.3 steps 1–5: the Jensen step, the contraction, uᵀKu ≤ (γ−1)‖y‖², negative definiteness ⇒ Re(eig) < 0 ⇒ the ODE is stable, the Pythagorean error bound and its rearrangement to Eq. (4.3), and |1 + αz| > 1 when Re z > 0.
- Notation in the range otherwise agrees with "Notation at a glance" and Appendix A (α_k/α_u/α, ε versus ϵ_tol, d_{t+1}, d_w, d_a, ν, D, φ, φ̄, τ_target, Φ as potential/features, μ, ρ, ρ̄, c̄, δ^Q/δ^V).
- Typesetting: display versus inline is used appropriately. Long derivations use `aligned`. The rendered pages show no overflowing display in the range (Theory 2.14's chain, the Remark 2.10 display, V-trace, B.1 steps 2–4 all fit). Only cosmetic: an inline norm in Theory 2.14's Setting breaks across a line (PDF p. 19).

#### What works well
- Every proof in Part I is complete and self-contained, and uses only Lemma 2.6 and Proposition 2.7. Theory 2.9 handles history-dependent policies properly instead of assuming stationarity. Remark 2.10's one-line substitution proof is clean and correct.
- Example A is used with exact, re-checkable numbers at every stage (DP, MC, TD, IS, SARSA, Q-learning, Expected SARSA), and they agree across all appearances and with Figure 1.2.
- The λ-return section gives a full, correct derivation of the residual form and of forward/backward equivalence. The termination mask is handled consistently (Eq. (3.2)–(3.4), the truncation convention).
- The linear-TD treatment (Theory 4.2/4.3 with B.1) is rigorous and compact. It proves the projected fixed point, the 1/√(1−γ²) bound, the negative-definite mean dynamics, and the off-policy eigenvalue mechanism, all tied to the same two-state example.
- Claims cited rather than proved (Theory 3.3, 3.5, Retrace, V-trace) are stated with their conditions and no more strongly than the sources.


---

### Appendix M2

#### M2 — Mathematics review (Dim 6), Chapters 5–6 (NOTES 1763–2979) and Appendix B.2–B.4 (6718–6936)

Method: I read the whole range line by line. I re-derived every displayed identity, proof and worked number by hand. I then checked the numbers again in `/private/tmp/claude-501/s/230814336534/scratchpad/m2_check.py`, which covers the Example A gradients and surrogate, the baseline variance table, the NPG ratio, the tilt values, the B.3.2 rollout, the KL second-order expansion, the Gaussian KL formula, and the tabular-softmax NPG/PMD identity on a random MDP. I also stress-tested the TRPO bound, Eq. (6.6), with its stated constant and KL direction, on 3,000 random MDPs and policy pairs (`m2_trpo.py`). The minimum slack was +2.8e-5, so no violation was found. To check layout, I rendered PDF pages 41–66 and 176–181 and inspected the pages that carry figures and long derivations. No text extends past x ≈ 578 pt on a 612 pt page, and no page has a vertical gap larger than 60 pt.

**Result: no mathematical errors in this range.** No claim is stronger than its proof or citation in a way that adding a condition would not fix. The findings below are all Minor.

---

#### Major

None.

---

#### Minor (ranked)

##### [M2-1] Unsupported claim that the practical update "need not be the gradient of any objective"
- Location: Remark 5.7 (State-weighting convention), §5.4, NOTES line 2301: "In general it need not be the gradient of any objective."
- Dimension: 6 (claim stronger than its support) / 8
- Severity proposal: Minor
- Problem: The surrounding text proves two things. The update is parallel to ∇J when the state weightings are proportional, and it equals (1−γ)∇J under occupancy sampling. Nothing in the notes proves or cites the stronger claim that the γ^t-dropped update is in general not a gradient field. The claim is true: Nota and Thomas (2020), "Is the policy gradient a gradient?", AAMAS, show that this update is not the gradient of any function. But here it stands without proof or source. A search for `Nota` and for `gradient of any objective` in NOTES finds only this line, and the reference list has no Nota entry.
- Fix (either option):
  - (a) Add the citation: "In general it need not be the gradient of any objective ([Nota and Thomas, 2020](#ref-nota-2020))." Add a reference entry in the house format: Nota, C. and Thomas, P. S. (2020). Is the policy gradient a gradient? In *Proceedings of the 19th International Conference on Autonomous Agents and MultiAgent Systems (AAMAS)*. arXiv:1906.07073.
  - (b) Weaken it to what the text shows: "In general its state weighting is neither the occupancy nor proportional to it, so it is not \(\nabla_\theta J\) up to scale."
- Why it matters: Students will repeat this striking statement. As written, it is a bare assertion inside a block that otherwise derives everything it says.

##### [M2-2] A long inline derivation breaks across lines in the middle of an argument (typesetting)
- Location: §5.1, "The score-function estimator", NOTES line 1855: "because \(\mathbb E[\psi_t\mid\text{history up to }S_t]=\sum_a\pi_\theta(a\mid S_t)\nabla_\theta\log\pi_\theta(a\mid S_t)=\sum_a\nabla_\theta\pi_\theta(a\mid S_t)=\nabla_\theta1=0\)"
- Dimension: 6 (typesetting: inline versus display) / 9
- Severity proposal: Minor
- Problem: On PDF p. 43 this four-term chain is set inline. The line break falls inside \(\pi_\theta(a\mid\) / \(S_t)\), so one conditional probability is split across two lines. The design file (§6) asks for display math for derivations.
- Fix: End the sentence at "The score has zero mean given the history up to \(S_t\):" and display the chain:
  ```
  \[
  \mathbb E[\psi_t\mid\text{history up to }S_t]
  =\sum_a\pi_\theta(a\mid S_t)\nabla_\theta\log\pi_\theta(a\mid S_t)
  =\sum_a\nabla_\theta\pi_\theta(a\mid S_t)=\nabla_\theta 1=0
  \]
  ```
  Then continue: "(the identity behind [Proposition 5.3](#prop-5-4)), so its product with any earlier reward …"
- Why it matters: This is the step that makes causality work. It is the first time the reader meets the zero-mean score, and the identity is reused in Proposition 5.3, Proposition 6.6 and Definition 6.7.

##### [M2-3] The proof of Theory 5.6 conditions only on \(S_{t+\ell}\) and is silent on the random segment length
- Location: Theory 5.6, §5.4, NOTES lines 2261–2271: "so every later term of [Eq. (5.3)] has zero conditional mean given \((S_t,A_t)\)."
- Dimension: 6 (a step that is correct but not fully justified)
- Severity proposal: Minor
- Problem: In Eq. (5.3) the upper limit \(L_t\) is random, because true termination ends the segment. So a later term is really \((\gamma\lambda)^\ell\delta_{t+\ell,k}\mathbf 1\{\ell<L_t\}\). The conclusion holds because two facts combine. First, the event \(\{\ell<L_t\}\) (no termination, timeout or cutoff before \(t+\ell\)) is decided by the history up to \(S_{t+\ell}\). Second, by the Markov property, \(\mathbb E[\delta_{t+\ell,k}\mid\text{history up to }S_{t+\ell}]=\mathbb E[\delta_{t+\ell,k}\mid S_{t+\ell}]=0\). The tower property then gives zero mean given \((S_t,A_t)\). The proof only displays the conditional mean given \(S_{t+\ell}\), so a careful reader cannot see why the random truncation does no harm.
- Fix: Replace the last sentence of the proof with: "Whether \(\delta_{t+\ell,k}\) belongs to the segment is decided by the history up to \(S_{t+\ell}\), and by the Markov property the display also holds given that history. The tower property therefore gives every later term of [Eq. (5.3)](#eq-5-3) zero conditional mean given \((S_t,A_t)\). \(\square\)"
- Why it matters: PhD readers who check the proof will see the gap at once. It is also exactly where termination, timeouts and cutoffs enter the unbiasedness argument, which Appendix B.3 then makes operational.

##### [M2-4] "True KL" is ambiguous: the line search checks the exact KL averaged over the batch, not a population KL
- Location: four places.
  - NPG card, NOTES 2555: "nothing checks the true KL or the improvement of the step."
  - NPG Limits, NOTES 2728: "verifies both the true average KL and the surrogate by a backtracking line search."
  - TRPO card, NOTES 2737: "a backtracking line search on the true KL and the surrogate."
  - Ch. 6 Key takeaways, NOTES 2964: "backtracks on the true KL and the surrogate."
- Dimension: 6 (claim strength) / 5
- Severity proposal: Minor
- Problem: In Algorithm 6.2, step 1.4.2, what is verified is the exact KL (not its quadratic model) averaged over the B sampled states, plus the empirical surrogate. TRPO's own Limits paragraph (2819) says correctly that this is "average old-to-new divergence at sampled states". A reader who has just seen Theory 6.13 can take "true KL" to mean the population or worst-case quantity in the bound. That reading makes the takeaway stronger than the algorithm.
- Fix: Replace "true KL" with "exact batch-average KL" in all four places. At 2728, for example: "verifies both the exact (not quadratic-model) KL averaged over the batch states and the empirical surrogate by a backtracking line search."
- Why it matters: Losing the guarantee between Theory 6.13 and practical TRPO is a central lesson of §6.4. The wording should not blur it.

##### [M2-5] Irregular label "Definition B.4.1a"
- Location: Appendix B.4, NOTES line 6822: "**Definition B.4.1a (Sampling weights and the complete-episode surrogate).**"
- Dimension: 6 (notation) / 2
- Severity proposal: Minor
- Problem: This is the only lettered label in NOTES. `grep -n -o '\*\*[A-Z][a-z]* [A-Z]\?[0-9.]*[0-9][a-z] '` returns only this line. Appendix B's intro (6599) states the scheme "Proposition B.6.1 is the first labeled result of B.6", and design §3 says numbers are generated from position. "B.4.1a" breaks both.
- Fix: Renumber in sequence: Remark B.4.1, Definition B.4.2, Proposition B.4.3, Remark B.4.4, Remark B.4.5, Remark B.4.6. Then regenerate the visible labels with the numbering script. The anchors can stay.
- Why it matters: A reader who meets "B.4.1a" will wonder whether a numbered item is missing.

##### [M2-6] Appendix A's row for ψ omits where the score is first defined
- Location: Appendix A, row "\(P_\theta\), \(\psi\)", NOTES 6583: "\(\psi_\theta\): score vector \(\nabla_\theta\log\pi_\theta\) ([Section 5.3](#sec-5-3), [Section 6.3](#sec-6-3))"
- Dimension: 6 (notation)
- Severity proposal: Minor
- Problem: The score first appears as \(\psi_t:=\nabla_\theta\log\pi_\theta(A_t\mid S_t)\) in §5.1 (NOTES 1855). Later uses are \(\psi_\theta(s,a)\) in 5.3 and 6.3 and \(\psi_i\) in Algorithm 6.1 and B.4. The row lists neither the time-indexed form nor §5.1.
- Fix: Change the row text to "\(\psi_t\), \(\psi_\theta(s,a)\), \(\psi_i\): score vector \(\nabla_\theta\log\pi_\theta\) at time \(t\), at a state–action pair, or at batch item \(i\) ([Section 5.1](#pg-log-derivative), [Section 5.3](#sec-5-3), [Section 6.3](#sec-6-3)); …"
- Why it matters: The score is the main object of Part III. A reader who looks up ψ should land on its definition.

---

#### Challenges to decisions

None from the mathematics of this range.

---

#### Checked and fine

- §5.1 Example A: \(J=1-p_{go}+1.8p_{go}p_{try}\), its partial derivatives, and the values −0.1 and 0.9 at the uniform policy are correct. The threshold \(p_{try}>1/1.8\) is correct.
- Definition 5.1 is correct. In Example A, \(\omega(s_0)=0.1\) and \(\omega(s_1)=0.09p_{go}\), and the move from 0.045 to 0.09 is correct.
- Stopping reading: \(\Pr(T_\gamma=t)=(1-\gamma)\gamma^t\) and \(\mathbb E[T_\gamma+1]=1/(1-\gamma)\) are correct.
- Gaussian score \(\sigma^{-2}(a-\mu_\theta)\nabla\mu_\theta\) is correct.
- Eq. (5.1) is correct line by line: the score-function identity, the causality step (earlier rewards are measurable before \(S_t\)), the regrouping \(\sum_{j\ge t}\gamma^jR_{j+1}=\gamma^tG_t\), and the tower/Markov step.
- Eq. (5.2) and its proof are correct, including the occupancy grouping and the \(1/(1-\gamma)\) factor. Prop 5.2's conditions are stated and point to B.2.
- The §5.1 Example A check of Eq. (5.2) is correct: \(1.8p_{go}\) and \(1.8p_{try}-1\).
- Proposition 5.3 (baseline invariance) and its proof are correct.
- §5.2 baseline table: means 0.5 = \(2p(1-p)\), second moments 1 and 0.75, variances 0.75 and 0.5, and \(\partial J/\partial z=0.225\) are all correct (script verified).
- Theory 5.4's claim is exactly as strong as its proof in Remark B.2.2 ("can", shown by an example).
- Proposition 5.5 is correct. The claim that the actor contributions are unbiased with an exact critic and parameters fixed over an episode is correct.
- Compatible function approximation matches Sutton et al. (2000, Thm 2). The normalized ω is a positive rescaling of their unnormalized \(d^\pi\), so the stationarity condition is unchanged. Compatibility implies a critic affine in w, which justifies "(a minimizer, for a critic linear in w)".
- GAE is correct: the n-step advantage identity, Eq. (5.3) as a truncated geometric average with its weights, the stopping-law reading \(\Pr(N_\lambda>\ell)=\lambda^\ell\), and the reading as the (γλ)-discounted return of the shaped reward with Φ = V. The backward recursion and Eq. (5.4) masks are correct.
- Theory 5.6 is correct (see M2-3 for a rigor note). The Example A continuation is correct: \(\delta_0=-0.05\), \(\delta_1=3\), \(\widehat A_0=-0.05+2.7\lambda\), \(\widehat R_0=0.9+2.7\lambda\), 2.65 and 3.6 at λ = 1, and conditional mean \(-0.05=A^\pi(s_0,\mathrm{go})\).
- Remark 5.7 is correct: the update is parallel under proportional weights and equals (1−γ)∇J under occupancy sampling.
- Proposition 6.2 is correct: the identity Eq. (6.2), uniqueness, the maximal value η log Z, and the conditions (Z finite, q ≪ q_ref). The Example A tilt values 0.731 and 0.881 are correct.
- Proposition 6.4 is correct in all three lines, including the telescoping under bounded values. The reading as shaping with Φ = V^π is correct: \(V'^\pi=0\), \(Q'^\pi=A^\pi\).
- Definition 6.5, the importance-sampling form, Proposition 6.6 and its proof are correct.
- The §6.2 Example A surrogate expansion is correct, including the missing cross term \(1.8\Delta p_{go}\Delta p_{try}\) and the values 0.08 vs 0.098.
- Empirical surrogate Eq. (6.4) is correct, and its gradient at θ_k equals the batch policy gradient.
- §6.3 softmax saturation numbers are correct: 0.225, 0.00891, ratio 25.3. Figure 6.1 agrees with them and with \(F^{-1}\nabla J=20=2/(1-\gamma)\).
- Definition 6.7 is correct: F is the covariance of the score.
- Proposition 6.8 is correct: both KL directions agree to second order (expansions re-derived and checked numerically). The Hessian of the batch-average KL is \(\widehat F^{KL}_k\).
- Proposition 6.9 is correct: the Cauchy–Schwarz solution Eq. (6.5) and its maximal value.
- Remark 6.10 is correct: the transformation rules and the mapped-back Euclidean step \(MM^\top\nabla J\).
- Proposition 6.11 is correct: \(w^\star=(1-\gamma)F^{-1}\nabla J\) via the normal equations. Regressing on Q or on A gives the same w.
- Proposition 6.12 is correct: the block Fisher, \(\partial J/\partial\theta(s,a)=\omega\pi A/(1-\gamma)\), the null space of constants (softmax has full support), and \(\eta_k=(1-\gamma)/\alpha\). Verified numerically on a random 3×3 MDP (error 1.7e-7).
- Algorithm 6.1's normalization is correct: ĝ estimates (1−γ)∇J, so the step is (1−γ) times the NPG step. Remark B.4.5 is correct: 2α vs 20α, and \(\eta_k=1/\alpha\).
- Theory 6.13 is correct: the constant \(4A_{\max}\gamma/(1-\gamma)^2\), max over states of the old-to-new KL, with \(A_{\max}\) the old policy's advantage, all as in Schulman et al. (2015, Thm 1 and Eq. 9). The Pinsker step is correct. A numerical stress test found no violation.
- TRPO's quadratic model and the damped scaling \(\sqrt{2\delta/(x^\top(\widehat F+\kappa I)x)}\) are consistent with Eq. (6.5) on the damped matrix. Line-search acceptance matches the paper. The Limits statement that the guarantee is lost is correct.
- Proposition 6.14 (clipped per-sample form) and its proof are correct. Example 6.15 is correct. Figure 6.2's shading, flat regions and "gradient kept" labels agree with the text.
- The PPO adaptive-KL rule is correct: the constants 1.5 and 2, the old-to-new direction, and that the paper found it worse than clipping. The value loss and the combined loss signs are correct. The entropy identity \(\mathcal H=\log\mathrm{vol}(\mathcal A)-D_{KL}(P\Vert\mathrm{Unif})\) is correct.
- Remark B.2.1 states the right interchange and integrability conditions. Remark B.2.2's example is correct.
- Definition B.3.1's mask table is consistent with §3.2's time-limit convention and with Eq. (5.4).
- Example B.3.2 is correct in every number: δ = 1.8, 0.7, 2.85, 1.3; Â = 2.115, 0.7, 3.435, 1.3; targets 3.115, 2.7, 3.935, 2.8; the error cases −2.0 → target 0, 2.24575, and −0.5 (script verified).
- Proposition B.3.3 is correct: the summation by parts was re-derived and the weights sum to 1.
- Proposition B.4.2 is correct: the complete-episode discounted surrogate has expectation L − J and an unbiased gradient at θ_k. The truncation caveat is correct. The PPO reweighting \(B\gamma^t/N_{ep}\) is correct.
- Remark B.4.3 is correct: one joint ratio, Jacobians cancel for a shared invertible transform, and hard clipping is excluded.
- Remark B.4.4 is correct: the CG recurrences, termination in at most n_θ steps, the empirical-Fisher product \(\tfrac1B\Psi^\top(\Psi v)\), the KL Hessian–vector product, and the categorical and diagonal-Gaussian KL formulas (Gaussian checked by Monte Carlo).
- Notation is consistent with Notation at a glance and Appendix A: ω (not d), ρ (candidate over old), π_k := π_{θ_k}, ε := ε_clip locally, adaptive-KL β and d_targ, d̄, β_bt, κ, M, ϱ, and η as temperature or inverse step size. The only gap is M2-6.
- Layout: no overflow on pp. 41–66 or 176–181. Long derivations use `aligned`. Figures 5.1, 6.1 and 6.2 are readable and agree with the text.

#### What works well

- Example A is used as a single hand-checkable thread. The exact gradient (5.1), the policy-gradient theorem check, the baseline variance table, the surrogate's missing cross term, the NPG saturation and its invariant 20, and the GAE conditional mean all reproduce the same numbers. This lets a student verify each new identity against the last.
- The normalization is handled carefully: the 1/(1−γ) of the occupancy, the (1−γ) in Algorithm 6.1 and Proposition 6.11, Remark 5.7, and B.4.2/B.4.5. Each place states which weighting it uses, and the numbers agree (20α vs 2α, η_k = (1−γ)/α vs 1/α).
- Claims are graded honestly. Theory 6.13's constants and KL direction are exact, and the text says plainly that practical TRPO and PPO lose the guarantee. Theory 5.4 claims only "can bias", which is what its example proves.
- Appendix B.3 makes truncation versus termination concrete. The two-mask table and the worked rollout show the effect of each wrong choice, with numbers.
- Proofs are short and complete: the tilt identity in one line, the Cauchy–Schwarz derivation of Eq. (6.5), the null-space argument in Proposition 6.12, and summation by parts for GAE.


---

### Appendix M3

#### M3 — Mathematics review, Chapters 7–8 (NOTES 2980–4196) and Appendix B.5–B.8 (6937–7143)

Scope: every equation, proof, and worked number in the range was re-derived by hand. Numbers were also checked in python (scripts in `/private/tmp/claude-501/s/230814336534/scratchpad/m3/`: `fig71.py`, `kl.py`, and inline checks). I found **no Major candidate**: no wrong statement, no wrong derivation step, and no worked number that changes a conclusion. The findings below are local fixes, ranked by importance.

---

##### [M3-01] B.7 never shows the convexity and monotonicity that Section 8.3 cites it for
- Location: Section 8.3, "KL-constrained target construction", NOTES line 3913: "found by a one-dimensional convex minimization ([Appendix B.7](#appendix-b-7)). A smaller budget gives a larger \(\eta\) and a gentler tilt." Appendix B.7, line 7042: "Under finite exponential moments, differentiation under the expectations, and strong duality, its derivative is".
- Dimension: 6 (math), 3 (pointer to a place that lacks the claim)
- Severity proposal: Minor
- Problem: Section 8.3 says the temperature comes from a *convex* one-dimensional minimization and that a smaller budget gives a larger \(\eta\), and it points to B.7 for both. B.7 proves neither. It gives only \(\mathcal G_k'\). Grep for "convex" between lines 7020 and 7065 finds nothing, and B.7 says nothing about how the KL depends on \(\eta\). Both facts follow in one line. Write \(Z_\eta(s)=\mathbb E_{\pi_k}e^{\widehat Q/\eta}\). Then \(\tfrac{d}{d\eta}[\eta\log Z_\eta]=\log Z_\eta-\mathbb E_{\widetilde\pi_{k+1,\eta}}[\widehat Q]/\eta=-D_{\mathrm{KL}}(\widetilde\pi_{k+1,\eta}\|\pi_k)\). Differentiating again gives \(\mathcal G_k''(\eta)=\eta^{-3}\,\mathbb E_{S\sim\nu}\operatorname{Var}_{A\sim\widetilde\pi_{k+1,\eta}(\cdot\mid S)}[\widehat Q^{\pi_k}(S,A)]\ge0\). A finite-difference check on a random 4-state, 6-action instance agrees to 8 digits: 0.542817 against 0.542817. A second point: the derivative formula does not need strong duality. Strong duality is needed only for the last step, that the minimizer of \(\mathcal G_k\) solves Eq. (8.5).
- Fix: change line 7042 to "Under finite exponential moments and differentiation under the expectations, its derivative is". After "…so an interior minimizer of \(\mathcal G_k\) meets the KL budget." add: "Differentiating once more, \(\mathcal G_k''(\eta)=\eta^{-3}\,\mathbb E_{S\sim\nu}\operatorname{Var}_{A\sim\widetilde\pi_{k+1,\eta}(\cdot\mid S)}\bigl[\widehat Q^{\pi_k}(S,A)\bigr]\ge0\). So \(\mathcal G_k\) is convex, and the average KL of the target decreases as \(\eta\) grows: a smaller budget gives a larger temperature. Under strong duality, this minimizer gives the solution of [Eq. (8.5)](#eq-new-mpo-estep)." In the proof, replace "Differentiating \(\mathcal G_k\) under the expectations gives the displayed derivative" with "Since \(\tfrac{d}{d\eta}\bigl[\eta\log\mathbb E_{\pi_k}e^{\widehat Q/\eta}\bigr]=\log\mathbb E_{\pi_k}e^{\widehat Q/\eta}-\mathbb E_{\widetilde\pi_{k+1,\eta}}[\widehat Q]/\eta=-D_{\mathrm{KL}}(\widetilde\pi_{k+1,\eta}\,\|\,\pi_k)\), differentiating under \(\mathbb E_{S\sim\nu}\) gives the displayed derivative".
- Why it matters: the reader is sent to B.7 to see why the temperature search is a well-posed convex problem and why tightening the budget raises \(\eta\). Neither reason is there.
- Evidence of search: `grep -n 'convex'` restricted to lines 3850–4200 and 7020–7065 returns only line 3913.

##### [M3-02] The proof of Theory 8.2(iii) already gives the O(1/k) rate that (iv) calls "cited, not proved"
- Location: Theory 8.2, NOTES line 3652: "(iv) The rates are cited, not proved here." The bound at line 3647: "\((1-\gamma)\sum_{k<K}\frac{V^{\pi^*}(\mu)-V^{\pi_k}(\mu)}{\eta_k}\le D_0+\frac{2\Lambda R_{\max}}{1-\gamma}\)".
- Dimension: 6, 3
- Severity proposal: Minor
- Problem: with a constant \(\eta_k=\eta\), the bound in the (iii) proof and monotonicity give \(V^{\pi^*}(\mu)-V^{\pi_{K-1}}(\mu)\le\dfrac{\eta D_0+2R_{\max}/(1-\gamma)}{(1-\gamma)K}\). That is exactly the sublinear rate of (iv). It also yields the constants that Section 9.1 (line 4234) lists: dependence on \(1/(1-\gamma)\) and on \(D_0\le\log|\mathcal A|\) for a uniform \(\pi_0\), with no dependence on the number of states. The notes prove this rate and then say they do not.
- Fix: replace line 3652 with "(iv) For a constant \(\eta_k=\eta\), the last display of (iii) and monotonicity give \(V^{\pi^*}(\mu)-V^{\pi_{K-1}}(\mu)\le\bigl(\eta D_0+2R_{\max}/(1-\gamma)\bigr)/\bigl((1-\gamma)K\bigr)\), the \(O(1/k)\) rate, with \(D_0\le\log|\mathcal A|\) for a uniform \(\pi_0\). The linear rate under geometrically growing steps is cited, not proved here. \(\square\)" To match, change the opening of claim (iv) at line 3623 from "(iv) Rates, as cited: with a constant step the suboptimality decays as \(O(1/k)\)" to "(iv) Rates: with a constant step the suboptimality decays as \(O(1/k)\) (proved below; also …)", keeping the citations.
- Why it matters: the student sees that the cited rate is a one-line corollary of a proof already read. This also grounds the constants claimed in Section 9.1.

##### [M3-03] Definition 8.5's "only slows training toward the same optimum" conflicts with the converse in Theory 8.2(iii)
- Location: Definition 8.5, NOTES line 3710: "Tightening a proximal control therefore only slows training toward the same optimum, whereas a regularizer trains the policy toward a different target however long training runs."
- Dimension: 6 (claim stronger than proof), 3 (missing link)
- Severity proposal: Minor
- Problem: Theory 8.2(iii), line 3621, proves that "steps that shrink fast enough for the sum to converge stop short of optimal." So a proximal weight \(\eta_k\) that grows fast enough, meaning \(\sum_k1/\eta_k<\infty\), does change where training ends, even though the optimal policy is still a fixed point. Definition 8.5 states the unconditional version and does not link to the condition. The key takeaway at line 4176 ("limits a step without changing the optimum") is fine, because it speaks of the optimum, not of where training ends.
- Fix: "Tightening a proximal control therefore only slows training toward the same optimum, as long as the steps \(1/\eta_k\) are not summable ([Theory 8.2](#theory-8-4)(iii)); a regularizer, by contrast, trains the policy toward a different target however long training runs."
- Why it matters: without the condition, a reader may think any proximal schedule is harmless. The notes' own theorem shows a fast-shrinking step schedule is not.

##### [M3-04] The Figure 8.1 caption gives the pre-truncation scale as the "standard deviation" of the forward fit
- Location: Figure 8.1 caption, NOTES line 3750: "covers both peaks by sitting between them (mean 0, standard deviation 1.32)".
- Dimension: 7 (number does not match what the figure shows), 6
- Severity proposal: Minor
- Problem: the family is a Gaussian truncated to \([-2,2]\). Refitting the forward-KL fit gives parent parameters \(m=0\), \(\sigma=1.316\). The fitted truncated density, which is the curve drawn, has standard deviation **0.986**. That value is below even the uniform law's \(2/\sqrt3\approx1.155\), so 1.32 cannot be the spread of the plotted curve. A reader who checks the plot or computes the spread will find a mismatch. The reverse fit's 0.11 is unaffected, because truncation is negligible near 0.98: the actual standard deviation is 0.114.
- Source of the number: `figures/src/F9_kl_directions.py`, line 23, prints `sd=%.3f` of `np.exp(f.x[1])`, the parent scale. The SVG itself prints no 1.32, so only the caption needs changing.
- Fix: "(mean 0; parent-Gaussian scale \(\sigma=1.32\) before truncation, standard deviation 0.99 after)". Or write "scale 1.32" in both places and state that the scales are those of the untruncated Gaussian.
- Why it matters: captions should state numbers the reader can check against the curve.

##### [M3-05] "Only with modes near the bounds" contradicts Theory 8.8, which places interior modes at ±1
- Location: Section 8.2, after Theory 8.8, NOTES line 3794: "The squashed Gaussian can thus be bimodal but only with modes near the bounds, whereas the truncated Gaussian above always has a single mode".
- Dimension: 6 (statement stronger than the theorem)
- Severity proposal: Minor
- Problem: Theory 8.8 shows that \(\sigma^2=\tfrac12\ln3\) gives modes exactly at \(\pm1\). These are interior points, half-way to the bounds \(\pm2\), though with only a 1.3% dip. My check agrees: \(x^*=0.5493\), \(a=\pm1.000\), ratio 1.0131. The theorem's own *Why it matters* says correctly that "*pronounced* modes exist only near the action bounds". Line 3794 drops "pronounced", and the sentence becomes false.
- Fix: "The squashed Gaussian can thus be bimodal, but its modes are pronounced only near the bounds, whereas the truncated Gaussian above always has a single mode".
- Why it matters: the sentence as written contradicts the theorem directly above it.

##### [M3-06] Notation at a glance is ambiguous about which slot of Eq. (8.1) α_ent fills
- Location: Notation at a glance, NOTES line 225: "\(\alpha_{\mathrm{ent}}\) | SAC's entropy temperature (the role \(\eta\) plays in PMD and MPO)".
- Dimension: 6 (notation consistency)
- Severity proposal: Minor
- Problem: Chapter 8 puts SAC's temperature in the **regularizer** slot of Eq. (8.1). Line 3702 says "With no proximal term (\(\eta_k=0\)) this is the tilt of \(\pi_{\mathrm{ref}}\) at temperature \(\beta\). A uniform \(\pi_{\mathrm{ref}}\) with soft action values gives SAC's target". Line 3857 says "Eq. (8.4) with \(\eta_k=0\)". The SAC row of the 8.5 table (line 4152) gives "Proximal: None" and puts the temperature under "Regularizer". In PMD and MPO, \(\eta\) is the **proximal** weight anchored at \(\pi_k\). So α_ent shares the tilt-temperature role of Proposition 6.2's \(\eta\) (line 3305, "\(\eta=\alpha_{\mathrm{ent}}\)"), and at that level the glossary row is literally true. It does not share the role of PMD's or MPO's \(\eta\) in Eq. (8.1). A reader who uses the glossary will place SAC in the wrong column of Eq. (8.1). That is the distinction Definition 8.5 insists on.
- Fix: "SAC's entropy temperature: the tilt temperature \(\eta\) of [Proposition 6.2](#prop-6-2) with a uniform reference; in [Eq. (8.1)](#eq-8-9) it is the regularizer weight \(\beta\), not the proximal weight \(\eta_k\)".
- Why it matters: the proximal-versus-regularizer distinction is a main idea of Chapter 8, and the glossary blurs it.

##### [M3-07] Two Chapter 7 key takeaways are stated more strongly than the text supports
- Location: Chapter 7 Key takeaways. Line 3496: "SAC's reparameterized gradient has lower variance than the score function". Line 3494: "The twin minimum is pessimistic by half the mean absolute disagreement of the critics' errors".
- Dimension: 2 (takeaway strength), 6
- Severity proposal: Minor
- Problem: (1) The text at line 3411 says only that the score-function form "*typically* has much higher variance". That is not a theorem, and it can fail, for example with a rough critic or a good baseline. (2) The "half the mean absolute disagreement" identity is Theory 7.2(a), which holds for an action "chosen independently of the critic errors". At the actor-selected action, part (b) gives only an inequality.
- Fix: (1) "SAC's reparameterized gradient typically has lower variance than the score function, …". (2) "At an action chosen independently of the critics' errors, the twin minimum is pessimistic by half the mean absolute disagreement of those errors; at the selected action, it protects to the extent that critic 2's errors are independent of critic 1's ([Theory 7.2](#theory-7-2)); …".
- Why it matters: a takeaway is what students remember. It should carry the condition under which it holds.

##### [M3-08] Truncated-Gaussian sketch: "as in the proof of Theory 8.11" does not explain why the fit matches moments
- Location: Section 8.3, NOTES line 4027: "The truncated Gaussian has density proportional to \(\exp(c_1a+c_2a^2)\) on \([-2,2]\), so its fit matches the weighted moments \((0,0.8)\), as in the proof of [Theory 8.11](#theory-8-10)."
- Dimension: 5 (step that cannot be followed)
- Severity proposal: Minor
- Problem: the proof of Theory 8.11 sets the derivatives of the explicit Gaussian log likelihood to zero. That argument does not carry over to a truncated density with a \(c\)-dependent normalizer. The step that does carry over is that maximum likelihood in an exponential family matches the expected sufficient statistics, here \(a\) and \(a^2\). The rest of the sketch is correct: the uniform second moment on \([-2,2]\) is \(4/3\), and \(\partial\mathbb E[a^2]/\partial c_2=\operatorname{Var}(a^2)>0\).
- Fix: replace "as in the proof of Theory 8.11" with "because maximum weighted likelihood in an exponential family matches the weighted means of its sufficient statistics, here \(a\) and \(a^2\) (the Gaussian case is [Theory 8.11](#theory-8-10))".
- Why it matters: the reader is told to repeat an argument that does not apply as written.

##### [M3-09] Theory 8.2(iii) proof: overloaded paragraphs, and long inline formulas that break across lines
- Location: Theory 8.2 proof (iii), NOTES lines 3638 and 3650. Line 3638: "with \(D_k:=\mathbb E_{S\sim\omega^*}D_{\mathrm{KL}}(\pi^*(\cdot\mid S)\,\|\,\pi_k(\cdot\mid S))\)". Line 3650: "every action keeps probability at least \(\pi_0(a\mid s)e^{-2R_{\max}\sum_k1/\eta_k/(1-\gamma)}>0\)".
- Dimension: 6 (typesetting), 5 (overloaded paragraph)
- Severity proposal: Minor
- Problem: in the PDF, \(D_k:=\) ends one line and its definition starts the next (p. 80). On p. 81, "\(\pi_0(a\mid\)" / "\(s)e^{\ldots}\)" and "\(\pi_k(a\mid\)" / "\(s)Q^*(s,a)\)" wrap mid-formula. The superscript \(-2R_{\max}\sum_k1/\eta_k/(1-\gamma)\) has a nested slash and is hard to read. The paragraph at line 3650 holds three separate arguments: the rate bound, the conclusion for every state, and the converse.
- Fix: display \(D_k\) on its own line. Split line 3650 after "…gives every state." Start a new paragraph, "*Converse.*", with a display:
  \[
  \pi_k(a\mid s)\ \ge\ \pi_0(a\mid s)\exp\Bigl(-\frac{2R_{\max}}{1-\gamma}\sum_{j}\frac1{\eta_j}\Bigr)>0,
  \qquad
  V^{\pi_k}(s)\le\sum_{a'}\pi_k(a'\mid s)Q^*(s,a')\le V^*(s)-\pi_k(a\mid s)\Delta .
  \]
  Write the second display with `aligned` if the two parts do not fit on one line.
- Why it matters: this proof is the main new derivation in Chapter 8. Formulas that break across lines and a paragraph with three arguments make it hard to check.

##### [M3-10] Lan (2023) is described differently in Theory 8.2(iv) and in the Chapter 9 further reading (wording audit only)
- Location: Theory 8.2(iv), NOTES line 3623: "(Xiao, 2022; Lan proves linear rates for regularized and perturbed variants)". Chapter 9 further reading, line 4483: "(linear rates: [Xiao, 2022](#ref-xiao-2022); [Lan, 2023](#ref-lan-2023))".
- Dimension: 8 (external claims), 3 (consistency)
- Severity proposal: Minor
- Problem: one passage limits Lan's linear rates to regularized and perturbed variants. The other cites Lan for linear rates without qualification. The two passages credit the same source with different results. This was a wording check only. I read Lan's abstract (arXiv:2102.00135), which claims linear convergence "with either strongly convex or general convex regularizers", but not the theorem statements. So I cannot tell which of the two wordings is the more precise one. A note on the brief's mention of "Zhan": NOTES cites no Zhan paper. `grep -nw Zhan` returns nothing; a non-word grep matches only "Zhang" author names.
- Fix: keep line 3623, the hedged version, and make line 4483 match it, which cannot overstate the source: "(linear rates: [Xiao, 2022](#ref-xiao-2022); for regularized and perturbed variants, [Lan, 2023](#ref-lan-2023))". If the author confirms that Lan's theorems give the linear rate for the unregularized case, loosen line 3623 instead.
- Why it matters: the same source should not be credited with different results in two places.

##### [M3-11] The policy-family table in Section 8.2 starts on p. 85 with only its header and one row (layout)
- Location: Section 8.2, "Optimizer interfaces", NOTES line 3833, table "| Policy representation / training construction | Training interface | Main benefit | Main cost |".
- Dimension: 9
- Severity proposal: Minor
- Problem: in the PDF, p. 85 ends with the header and the "Full categorical over joint actions" row, and the remaining six rows go to p. 86. Similarly, p. 92 ends about a quarter-page early because the 8.5 table starts on p. 93. The 8.5 table is long enough that a split is unavoidable, and its header repeats, which is acceptable.
- Fix: insert `<div style="break-before: page"></div>` before the policy-family table, or keep it together with `break-inside: avoid`, so the table is not orphaned.
- Why it matters: the reader has to turn the page to compare rows of a seven-row table.

---

#### Checked and fine
- Prop 7.1 (DPG): the recursion and the unrolling to \(\frac1{1-\gamma}\mathbb E_{\omega}\) are correct. The transposed-Jacobian shapes are consistent.
- Example B pathwise step: \(r'(\pm0.5)=\pm1.5\); the actor stalls at 0.
- Theory 7.2(a): \(\min=\tfrac12(x+y)-\tfrac12|x-y|\). The shortfall is \(\sigma_e/\sqrt\pi\approx0.564\), with equality iff \(e_1=e_2\) a.s.
- Theory 7.2(b): \(a^*\) depends only on \(e_1\), so \(\mathbb E[e_2(a^*)]=0\). The third inequality needs no independence.
- Figure 7.1 numbers by simulation (2×10⁵ runs): single critic at N=50 gives 2.249 against \(\sqrt{2\ln50}=2.797\); twin minimum gives −0.280 at N=2 and −0.006 at N=50; −0.565 at N=1.
- Definition 7.3 and the soft Bellman equations: consistent with Eq. (7.6) (the next state's entropy enters through \(-\alpha\log\pi\)), and \(\gamma\)-contraction holds under bounded entropy.
- Prop 7.4: \(\mathbb E_\pi[Q-\alpha\log\pi]=\alpha\log Z-\alpha\,\mathrm{KL}(\pi\|\pi_{\mathrm{soft}})\).
- Prop 7.5: \(V^{\pi_k}\le\mathcal T^{\pi'}_{\mathrm{soft}}V^{\pi_k}\), monotone iteration, and the margin \(\alpha\,\mathrm{KL}(\pi_k\|\pi_{\mathrm{soft},k})\). The notes' "bounded entropy" condition generalizes Haarnoja's finite-action Lemma 2, and the proof given covers it.
- Figure 7.2: peak-to-valley ratios \(e^{1/0.3}=28.0\) and \(e^{10}=2.2\times10^4\). The squashed-Gaussian modes at ±1 for \(\sigma^2=\tfrac12\ln3\) and the 1.3% excess are correct.
- SAC soft value within \(\alpha\log|\mathcal A|\) of \(\max Q\); the reparameterization identity Eq. (7.7) and its \(\sigma\to0\) limit; Eq. (7.8) equals \(\alpha\,\mathrm{KL}\) minus a constant.
- Squashed-Gaussian log density, and the stable identity \(\log(1-\tanh^2x)=2(\log2-x-\mathrm{softplus}(-2x))\).
- Remark 7.6 (joint scaling); the temperature loss sign and direction (7.3.3 and B.5.2). The \(e^{\zeta}\) factor is the correct gradient of the stated loss.
- Eq. (8.1) as written; Prop 8.1 via Eq. (6.2); the iterated form; Example A: \(4^k/(4^k+1)\) gives 0.5, 0.8, 0.94, 0.98.
- "Why mirror descent": \(\partial J/\partial\pi(a|s)=\omega Q/(1-\gamma)\). The NPG mapping \(\eta_k=(1-\gamma)/\alpha\) matches Prop 6.12 (line 2700), and \(\eta_k=1/\alpha\) for Algorithm 6.1 matches Remark B.4.5.
- Theory 8.2(i)–(iii): the three-point identity, the performance-difference step with Eq. (6.3)'s normalization, the \((1-\gamma)\omega^*\) occupancy lower bound, the constant \(2\Lambda R_{\max}/(1-\gamma)\), the per-step log-probability change \(\le2R_{\max}/((1-\gamma)\eta_k)\), and the converse inequality.
- Theory 8.3: stationarity, uniqueness of \(c\), and the limits in \(\eta'\).
- Prop 8.4: exponents \(\eta/(\eta+\beta)\) and \(\beta/(\eta+\beta)\), and temperature \(\eta+\beta\).
- Prop 8.6: equality and Jensen bound. Definition 8.5: the optimum is a fixed point of the proximal step.
- Example B KL fits, reproduced numerically: target \(\mathbb E r=-0.0525\); forward fit (parent \(\sigma\)) 1.316 with \(\mathbb E r=-1.070\); reverse fit mean 0.980, s.d. 0.114, \(\mathbb E r=-0.0510\), KL 0.705 (\(\approx0.70\alpha\) of soft value); mixture \(\mathbb E r=-0.0553\); squashed-Gaussian reverse fits sit on one peak at α=0.1 and 0.3 and are centered at α=1.
- Theory 8.8: density formula, the log-concavity criterion, uniqueness of the positive root, and the numbers (σ²=1: a=±1.915, ratio 1.921; σ²=2: a=±1.9987, ratio 13.66; \(\tfrac43 3^{-1/4}=1.0131\)).
- Prop 8.9, and the link to Prop 2.12's premise.
- MPO: Eq. (8.5)→(8.6); the M-step KL direction (old-to-new constraint, as in MPO); sampled weights 0.4/0.2/0.4; Prop 8.10; Theory 8.11 (concavity in natural parameters); \(\sigma_G^2=0.8\); mixture −1.180 against Gaussian −1.307 (by hand).
- One-step Retrace is the Expected-SARSA backup.
- AWR: Eq. (8.8) reduces to PMD when μ=π_k, and to the Prop 8.4 tilt when μ is fixed; the effect of the dropped normalizer; Remark 8.12 limits; the Jensen bias fades as \(e^{\sigma^2/(2\eta^2)}\to1\).
- B.5.1 integrability and normalizability; divergence of the normalizer on \(\mathbb R^{d_a}\).
- B.6.1: the bound \(m-\varepsilon_{\mathrm{fit}}-2\varepsilon_Q\).
- B.7: dual value and \(\mathcal G'\) (finite difference matches).
- B.8.2 and B.8.4 identities; baseline shift changes state weights; Example B.8.6 \(\cosh1=1.543\).
- 8.5 table, main-line rows (PI, NPG, TRPO, PPO, SAC, MPO, AWR, IQL): they agree with Sections 6.3–8.4 and with Eq. (8.1)'s slots. Extension rows were checked only where they carry a formula: iterative DPO \(\eta_k=\beta\), Kimi \(\eta_k=\tau\), and best-of-n \(\beta=1/(n-1)\) (consistent with Prop E5.6, line 5879). The other extension rows were not checked against E2–E8.
- Notation: μ, x, c, Z, \(\mathcal G_k\), \(\varepsilon_Q\), \(\varepsilon_{\mathrm{fit}}\), \(\epsilon_{\mathrm{KL}}\), \(\epsilon_{\mathrm{proj}}\), and \(\beta\) are all listed in Appendix A with these contexts. Local symbols (Λ, \(D_k\), \(g_k\), ς, \(c_{1,2}\), \(m(s)\)) are defined beside their use.
- Layout: no text or display exceeds the right margin on PDF pp. 66–93 or 181–184 (max x₁ ≤ 578.2 pt on every page). Pages inspected visually: 74, 75, 78 (Eq. (8.1) fits with its tag), 80, 81, 85, 89, 92, 93, 94, 182, 183.

#### What works well
- Every worked number in Chapters 7–8 reproduces to the stated precision: the Figure 7.1 simulation, the forward/reverse/mixture KL fits, the squashed-Gaussian modes, and the MPO candidate arithmetic. Example B carries the projection-line argument concretely.
- The full proofs of Theory 8.2(ii)–(iii) are correct, self-contained, and short. They include the converse showing that summable steps stop short of optimal, which is rarely given in lecture notes.
- Theory 7.2 separates the independently-chosen-action case (an exact identity) from the selection case (an inequality) and states clearly that both are idealizations for TD3.
- Prop 7.4 and Prop 8.4 reduce to the single tilt identity, Eq. (6.2), so SAC, PMD, MPO, and AWR are visibly one calculation with different reference and temperature.
- Appendix B.6–B.8 state their hypotheses explicitly, such as uniform error bounds, finite exponential moments, and support conditions, and say what they do not certify.


---

### Appendix M4

#### M4 findings: Mathematics (Dim 6), NOTES lines 4197–5204

Scope: Chapter 9 (all of it, with Section 9.1 checked row by row against the cited results), Extensions E1 (distributional), E2 (offline RL, exploration) and E3 (model-based). Everything in range was read in full. Numerical checks: `/private/tmp/claude-501/s/230814336534/scratchpad/m4scripts/checks.py` (all pass; output summarized under "Checked and fine"). Primary sources opened: Bellemare–Dabney–Munos 2017 (arXiv 1707.06887), Dabney et al. 2018a (arXiv 1710.10044), Grill et al. 2020 (arXiv 2007.12509), Xiao 2022 (arXiv 2201.07443), DreamerV2 (arXiv 2010.02193). Not verified: the Gumbel MuZero sentence (line 5065) may omit the guarantee's condition (correctly evaluated action values), but the PDF could not be fetched, so I do not report it; it is for the Dim 8 reviewer.

**Major candidates: none.** All equations, proofs and worked numbers in this range re-derive correctly, and I checked each one twice. The findings below are all Minor: conditions that are missing or loosely worded, one misleading summary sentence, one inaccurate description of DreamerV2/V3, and notation gaps.

---

#### Minor

##### [M4-1] E1 control setting: the "greedy rule" sentence is ambiguous and the tie condition is missing
- Location: Extension E1, Theory E1.2, NOTES line 4615: "The distributions themselves need not converge even when the greedy rule does". Also Definition E1.1, line 4536: "the return distribution \(Z\) of a policy that is greedy in its own mean satisfies the Bellman optimality equation in distribution".
- Dimension: 6
- Severity proposal: Minor. The sentence has a true reading, Bellemare et al.'s own: "While the mean of \(Z_k\) converges exponentially quickly to \(Q^*\), its distribution need not be as well-behaved". One added condition (ties among optimal actions) makes it exact, so the brief's rule makes this Minor, not Major.
- Problem: "The greedy rule" can be read in two ways:
  - **As the greedy values converging.** Then the sentence is true.
  - **As the greedy policy settling.** Then it is false. Bellemare et al. (2017), Theorem 1, show that with finite \(\mathcal S,\mathcal A\) the iterates converge uniformly to the *set* of (nonstationary) optimal return distributions. With a unique optimal policy, the greedy action stops changing after finitely many iterations (their Lemma 5). The iteration is then \(\mathcal T^{\pi^*}\), a \(\gamma\)-contraction, so the distributions converge. The non-convergence examples (their Propositions 2–3, and Proposition 4 in the appendix) need several optimal actions among which the greedy choice keeps switching.

  The same tie issue makes Definition E1.1's control equation ambiguous. If two optimal actions have different return laws, "\(A^*\in\arg\max\)" without a selection rule gives different right-hand sides.
- Fix:
  - Line 4615: replace the sentence with "The means converge to \(Q^*\), but the distributions need not converge when several actions are optimal, because the greedy choice among them can keep switching ([Bellemare et al., 2017](#ref-bellemare-2017)); with a unique optimal policy they converge to \(Z^{\pi^*}\)."
  - Definition E1.1: replace the sentence before the display with "For control, let \(\pi\) be greedy in its own mean, that is, \(\pi(\cdot\mid s')\) puts all its mass on maximizers of \(\mathbb E[Z(s',\cdot)]\). Its return distribution \(Z\) satisfies the Bellman optimality equation in distribution:"
  - In the display, replace "\(A^*\in\arg\max_{a'}\mathbb E[Z(S',a')]\)" with "\(A^*\sim\pi(\cdot\mid S')\)".
- Why it matters: Under the natural reading the sentence gets the mechanism backwards. The instability comes from ties among optimal actions, and that is exactly the case that matters when the learned distribution is used for risk-sensitive decisions.
- Evidence: Bellemare et al. 2017 PDF (arXiv 1707.06887), Section 3.4: Theorem 1, Propositions 1–3, and the sentence quoted above.

##### [M4-1b] "Not a contraction in any metric" and the \(\bar d_p\) contraction are stated without conditions
- Location: Theory E1.2 item 1, NOTES line 4611: "The distributional optimality (control) operator is not a contraction in any metric". Also Key takeaway, line 4633: "the control operator is not a contraction in any metric".
- Dimension: 6
- Severity proposal: Minor
- Problem: The phrase is the authors' headline, but it cannot hold universally. In an MDP with one action per state, control equals evaluation, which contracts. The authors' argument is an example plus an extension to "any metric which separates \(Z\) and \(\mathcal TZ\)", so the result is "in general not". Separately, the \(\bar d_p\) contraction of \(\mathcal T^\pi\) is proved for \(1\le p\le\infty\) under bounded moments (their Lemma 3), and the notes do not state the range.
- Fix:
  - Item 1: "… is a \(\gamma\)-contraction in \(\bar d_p\) for every \(1\le p\le\infty\) (returns with bounded moments). The distributional optimality (control) operator is in general not a contraction in any metric that separates distributions ([Bellemare et al., 2017](#ref-bellemare-2017)), although …"
  - Takeaway: "… but the control operator is in general not a contraction; only the means …"
- Why it matters: It states the claim exactly as strong as its source.
- Evidence: Bellemare et al. 2017 PDF: "Using a more technically involved argument, we can extend this result to any metric which separates Z and T Z"; Lemma 3 and the following text ("for 1 ≤ p ≤ ∞").

##### [M4-2] "A projection that is not matched to the metric need not give a contraction" is misleading for QR-DQN
- Location: Extension E1, paragraph after Theory E1.2, NOTES line 4619: "A projection that is not matched to the metric need not give a contraction".
- Dimension: 6
- Severity proposal: Minor
- Problem: The paragraph suggests a simple rule: the projection that minimizes a metric pairs with that metric. QR-DQN breaks this rule. \(\Pi_{W_1}\) minimizes \(W_1\), yet \(\Pi_{W_1}\mathcal T^\pi\) is shown to contract only in \(\bar d_\infty\). Dabney et al. (2018a, appendix Lemma 5) show that it is *in general not even a non-expansion* in \(\bar d_p\) for \(p<\infty\), including \(p=1\). Convergence in every \(\bar d_p\) then follows only from \(\bar d_p\le\bar d_\infty\). Taken with "Only \(W_1\) … matter[s] for the two losses", a reader will infer a \(W_1\)-contraction that does not exist.
- Fix: replace the last sentence of the paragraph with: "The metric need not be the one the projection minimizes: \(\Pi_{W_1}\) minimizes \(W_1\), yet \(\Pi_{W_1}\mathcal T^\pi\) contracts only in \(\bar d_\infty\) and is in general not even a non-expansion in \(\bar d_p\) for \(p<\infty\) ([Dabney et al., 2018a](#ref-dabney-2018)); convergence in every \(\bar d_p\) follows from \(\bar d_p\le\bar d_\infty\). A projection with no such compatible metric need not give a contraction at all ([Remark 2.11](#rem-2-8))."
- Why it matters: It is the one place where the notes' analogy with Theory 4.2 (a projection paired with its own norm) fails, and the failure is the instructive part.
- Evidence: Dabney et al. 2018a PDF: Proposition 2 (\(\bar d_\infty\)); "Interestingly, the contraction property does not directly hold for \(p<\infty\); see Lemma 5"; and appendix Lemma 5.

##### [M4-3] DreamerV2/V3 KL balancing is described as weighting "the two directions of the KL", and the "plain bound of DreamerV1" carries a V2 term
- Location: Section E3.4, NOTES line 5117: "DreamerV2 and V3 weight the two directions of the KL unequally, and V3 clips it below at one nat". Same paragraph: "The display is the plain bound of DreamerV1".
- Dimension: 6
- Severity proposal: Minor
- Problem: KL balancing keeps a single direction, \(D_{\mathrm{KL}}(q\Vert p)\). It splits that one term into \(\alpha\,D_{\mathrm{KL}}(\mathrm{sg}(q)\Vert p)+(1-\alpha)\,D_{\mathrm{KL}}(q\Vert\mathrm{sg}(p))\), with stop-gradients. The unequal weights fall on the gradient sent to the prior and the gradient sent to the posterior, not on \(D_{\mathrm{KL}}(q\Vert p)\) versus \(D_{\mathrm{KL}}(p\Vert q)\). The notes elsewhere stress KL direction (Theory 8.3, Remark E3.2), so a reader will take "two directions" literally. Also, the displayed \(\mathcal L_{\mathrm{WM}}\) contains \(-\log p_\psi(\chi_t\mid h_t,z_t)\). Definition E3.3 (line 5089) says the continuation head was "added in DreamerV2 and V3", so the display is not DreamerV1's plain bound.
- Fix: "The display is DreamerV1's bound with the continuation term of DreamerV2 added. DreamerV2 and V3 keep the same KL but weight unequally the gradient it sends to the prior and the gradient it sends to the posterior (KL balancing, via stop-gradients), and V3 clips it below at one nat ([Hafner et al., 2023](#ref-hafner-2023))."
- Why it matters: The current wording teaches the wrong mechanism and contradicts the definition five lines above.
- Evidence: DreamerV2 PDF (arXiv 2010.02193), "KL balancing" paragraph: "we minimize the KL loss faster with respect to the prior than the representations by using different learning rates, α = 0.8 for the prior and 1 − α for the approximate posterior. We implement this technique as shown in Algorithm 2". Algorithm 2 applies stop-gradients to one argument of the same KL. The χ-term inconsistency is internal to the notes (lines 5089 and 5112).

##### [M4-4] The intrinsic bonus "changes the optimal policy": stronger than Remark 2.10 and stronger than true
- Location: Section E2.3, NOTES line 4842: "it changes the optimal policy, deliberately".
- Dimension: 6 (claim strength), 3 (consistency with Remark 2.10)
- Severity proposal: Minor
- Problem: A reward that is not potential-based *can* change the optimal policy but need not. Remark 2.10 (line 6 of the remark) says it correctly: "An arbitrary bonus can change which policy is optimal". A bonus that happens to favor the already optimal states leaves the optimal policy unchanged.
- Fix: "…so, unlike potential-based shaping, it can change the optimal policy, and is meant to: it pays for reaching rarely visited states…"
- Why it matters: It keeps the two passages consistent and the claim exactly as strong as the argument behind it.

##### [M4-5] Section 9.1 summarizes Theory E2.3 as "the exponential cost of undirected exploration"
- Location: Section 9.1, NOTES line 4224: "the exponential cost of undirected exploration ([Section E2.3](#sec-9-4))".
- Dimension: 6 (claim strength)
- Severity proposal: Minor
- Problem: Theory E2.3 proves the \(2^n\) wait only for *fixed independent uniform* behavior on one chain, and its *Why it matters* states explicitly that this is "not a lower bound for every learning strategy". The 9.1 summary reads as a general theorem about all undirected exploration, for example \(\epsilon\)-greedy Q-learning. That is not proved here.
- Fix: "…the exponential wait of uniform random behavior on a chain ([Theory E2.3](#theory-9-8))…"
- Why it matters: Section 9.1 exists to say exactly what is guaranteed. Its summary should not be stronger than the result it cites.

##### [M4-7] Notation: several overloads in E1–E3 are missing from Appendix A, and one clashes with Notation at a glance
- Location: E1–E3, with exact occurrences:
  - \(\lambda_N\), Remark E3.2, line 5023: "\lambda_ND_{\mathrm{KL}}". The subscript \(N\) is never defined: lines 4163 and 5032 say only that \(\lambda_N\) "shrinks as simulations accumulate".
  - \(N\): C51/QR-DQN atom count (line 4550, "fixes \(N=51\) atoms"); ensemble size (line 4684, "\(N\) critics"); visit count \(N(s,a)\) (line 4976).
  - \(S\), DreamerV3, line 5180: "divided by \(\max(1,S)\), where \(S\) is a running estimate".
  - \(m\): \(m_l\) (C51 projected target, line 4555), \(m_\tau\) (expectile, Theory E2.2), next to \(m_\theta\) (deterministic actor).
  - \(q\): \(q_{\phi,i}\) (QR-DQN quantiles, line 4562) and \(q_\psi\) (Dreamer posterior, line 5094).
  - \(\tau\) and \(u\) in E1: bare \(\tau\) (line 4562, "\(|\tau-\mathbf 1\{Z<q\}|\)"), and \(u\) as the quantile level in \(W_p\) (line 4546) but as the residual in \(\ell^\kappa_\tau(u)\) (line 4568).
- Dimension: 6 (notation)
- Severity proposal: Minor
- Problem: Notation at a glance (line 210) reserves \(\lambda\) for the trace parameter and \(S\) for the state random variable. Appendix A has no row for \(\lambda\), \(N\), \(m\) or \(S\). Its \(q\) row covers only \(q\) and \(q_{\mathrm{ref}}\). Its \(\tau\) row lists \(\tau_i\) but not the bare quantile level \(\tau\) of E1. Its \(u\) row lists "argument of the quantile, Huber, and expectile losses" but not the integration level in \(W_p\). The worst clash is \(S\) in DreamerV3, where the same paragraph also uses states.
- Evidence of search: `sed -n '188,230p;6557,6592p' NOTES | grep -c` returned 0 for "| \(N", "\(S\)", "q_{\phi", "q_\psi" and "N(s,a)". "\lambda" matched only the trace row of Notation at a glance (line 210), and "\(m" only \(m_\theta\) in the \(\mu\) row.
- Fix:
  - Rename DreamerV3's scale: "divided by \(\max(1,\widehat S_R)\), where \(\widehat S_R\) is a running estimate of the 5th-to-95th-percentile range of the \(\lambda\)-returns".
  - In Remark E3.2, write "where \(\lambda_N\) weights the KL term and shrinks with the node's visit count \(N=\sum_bN(s,b)\)".
  - In E1, keep \(u\), since \(\omega\) is the occupancy, and extend Appendix A's \(u\) row with "quantile level in the \(p\)-Wasserstein integral ([Extension E1](#extension-distributional))".
  - Add to Appendix A:
    - "\(\lambda\), \(\lambda_N\) | \(\lambda\): trace parameter (Notation at a glance); \(\lambda_N\): weight of the KL term that AlphaZero's visit counts approximately solve ([Remark E3.2](#rem-e2-2))"
    - "\(N\), \(N(s,a)\), \(N_{\mathrm{sim}}\) | number of atoms or quantiles ([Extension E1](#extension-distributional)); ensemble size ([Section E2.1](#sec-9-2)); visit count of an edge and simulations per move in tree search ([Section E3.3](#ext-models-3))"
    - "\(m_l\), \(m_\tau\), \(m_\theta\) | C51's projected target; the \(\tau\)-expectile ([Theory E2.2](#theory-9-7)); the deterministic actor"
  - Extend the \(q\) row with "\(q_{\phi,i}\): QR-DQN quantile outputs; \(q_\psi\): Dreamer's posterior latent", and the \(\tau\) row with "bare \(\tau\): a generic quantile level in Extension E1".
- Why it matters: The notes promise that Appendix A lists every symbol with several meanings. A reader who meets \(S\) as a scale or \(\lambda_N\) as a KL weight will look there and find nothing.

##### [M4-8] Typesetting: the two metrics that Theory E1.2 relies on are defined inline in a dense paragraph
- Location: Extension E1, "Distances between return distributions", NOTES line 4546: "\(W_p(F,G):=\bigl(\int_0^1|F^{-1}(u)-G^{-1}(u)|^p\,du\bigr)^{1/p}\)".
- Dimension: 6 (typesetting)
- Severity proposal: Minor (low)
- Problem: Two integral definitions with outer exponents sit inline in one five-clause paragraph (PDF p. 113). Theory E1.2 and the Key takeaways depend on both definitions.
- Fix: Move both definitions into one aligned display:
  `\[\begin{aligned}W_p(F,G)&:=\Bigl(\int_0^1|F^{-1}(u)-G^{-1}(u)|^p\,du\Bigr)^{1/p},\\ \ell_2(F,G)&:=\Bigl(\int_{\mathbb R}(F(x)-G(x))^2\,dx\Bigr)^{1/2},\end{aligned}\]`
  Keep the sentences about \(\bar d_p\) and the Cramér projection after the display.
- Why it matters: These are the definitions a reader will come back to when reading the contraction results.

##### [M4-9] (Dim 9 cross-check) Stray ". " at the start of continuation lines in level-3 algorithm steps
- Location: NOTES lines 5046–5047 (Algorithm E3.1 steps 1.1.1–1.1.2) and 5179–5180 (Algorithm E3.2 steps 1.5.1–1.5.2). Algorithm E3.1 step 1.1.1 (PDF p. 128: "\(\widetilde P_\theta(\cdot\mid\) / . \(s)\)") and step 1.1.2. Algorithm E3.2 steps 1.5.1 and 1.5.2 (PDF p. 132: "a pathwise / . gradient", "continuous / . actions alike").
- Dimension: 9
- Severity proposal: Minor
- Problem: In the rendered PDF, each wrapped line of a three-level step begins with a stray ". ". I did not investigate the cause; it may be the stylesheet that generates the hierarchical step numbers, in which case it would affect every level-3 step, and the layout reviewer should confirm. Also seen in passing: the MuZero-versus-AlphaZero table (NOTES lines 5058–5063) splits across PDF pp. 128–129, with the "Training unroll" row alone on p. 129.
- Fix: Locate the source of the generated ". " in the export stylesheet and make continuation lines of level-3 steps use a hanging indent without generated text. Keep the MuZero table on one page, for example with `break-inside: avoid` on the table.
- Why it matters: It reads as a punctuation error inside the algorithm boxes.

---

#### Challenges to decisions

None.

---

#### Checked and fine

Tags: **[R]** re-derived or numerically checked by me; **[S]** checked against an opened source; **[N]** consistent with the notes' own cited sections but source not opened (Dim 8 is wording-only).

- [R] 9.1, Bellman contraction row: matches Eq. (2.5) and the \(\gamma^k\) bound (lines 617–630).
- [R] 9.1, tabular Q-learning row: assumptions match Theory 3.5 (finite MDP, \(\gamma<1\), Robbins–Monro steps for every pair, infinitely many updates).
- [R] 9.1, linear TD row: matches Theory 4.2 (ergodic on-policy \(\nu\), independent features, Robbins–Monro steps, Eqs. (4.2)–(4.3)).
- [R] 9.1, policy improvement row: matches Eq. (2.6) and Proposition 7.5's soft premise.
- [R] 9.1, PG theorem row: the \(1/(1-\gamma)\) factor and normalized occupancy match Eq. (5.2).
- [R] 9.1, performance difference and TRPO row: matches Eq. (6.3) (lines 2431–2440) and Eq. (6.6) (\(4A_{\max}\gamma/(1-\gamma)^2\), KL(old‖new), max over states).
- [R] 9.1, PMD row, O(1/k) part: re-derived from the summed inequality in the proof of Theory 8.2(iii) with constant \(\eta\): gap \(\le[\eta D_0+2R_{\max}/(1-\gamma)]/((1-\gamma)K)\). Here \(D_0\le\log|\mathcal A|\) for a uniform \(\pi_0\), and the bound does not depend on \(|\mathcal S|\).
- [S] 9.1, PMD row, linear part: Xiao 2022, Theorem 10 gives rate \(1-1/\vartheta_\rho\) with \(\vartheta_\rho\ge1/(1-\gamma)\). The rate is therefore at least \(\gamma\), with equality when the mismatch coefficient is 1, so "at rate \(\gamma\) in the most favorable case" is exact.
- [R] 9.3: "GRPO with one gradient step per batch has ratio one, so its clipping is inactive" is correct at \(\theta=\theta_k\).
- [R] E1, C51 projection formula: mass and mean are preserved inside the support (numeric check), and cross-entropy = KL(m‖p_φ) + constant. [N] It is the Cramér projection (Rowland, not opened).
- [R] E1, quantile loss: derivative \(\Pr(Z<q)-\tau\); the IQN \(1/\kappa\) limit gives the quantile loss as \(\kappa\to0\). [S] The midpoint levels and the double-sum loss match Dabney 2018a.
- [R] E1, κ-drift: for \(\tau=0.9\) on \(N(0,1)\), the Huber-quantile minimizer is 1.282 (κ→0, the quantile), 0.994 (κ=1) and 0.862 (κ=10, near the 0.9-expectile). So "moves toward an expectile" holds.
- [S] E1, Theory E1.2 item 2: Dabney Proposition 2 (\(\bar d_\infty\)). [N] Item 3 (√γ, Rowland) and the biased sample-Wasserstein gradients.
- [R] E2.2, Theory E2.2 proof: FOC, monotonicity in τ, \(m_\tau\le M\), and the ε-argument for \(m_\tau\to M\) are all correct.
- [R] E2.2, Example A: \(m_\tau=2\tau\) gives 1, 1.4, 1.8 (numerical root); Section 3.4 does use uniform behavior at \(s_1\).
- [R] E2.2: log-mean-exp \(=\max_q\mathbb E_qQ-\eta\mathrm{KL}(q\Vert\mu)\), with limits mean (η→∞) and in-support max (η→0).
- [N] E2.2: the IQL losses (target critic in the AWR weights) and the knobs 0.7/0.9 (Kostrikov, not opened).
- [R] E2.3, Theory E2.3: (i) mean \(2^n\). (ii) Q-learning succeeds by episode \(n+1\); simulated for n∈{1,2,3,5,8}, γ∈{0.3,0.9,1}, 200 seeds each, worst case exactly \(n+1\). This includes γ<1, where an untried wrong action can outrank a tried correct one but still fails only once.
- [R] E2.3: the max/min = mean ± half-disagreement identity appears in Theory 3.6(ii) (line 1280) and Theory 7.2(a).
- [R] E2.1, Figure E2.1: spurious peak at \(a\approx0.82\), true value ≈ −0.67, critic within 0.004 of the truth on the data (from `figures/src/F7_offline_extrapolation.py`).
- [R] E3.1, Theory E3.1: identity, convexity bound, \(\delta=\gamma\varepsilon R_{\max}/(1-\gamma)^2\), the \(2\delta\) consequence and the \(\varepsilon_r/(1-\gamma)\) add-on. On 300 random MDPs the observed ratios to the bound were ≤ 0.13 (values) and ≤ 0.05 (planning loss).
- [R] E3.1: the MOPO reading (penalty ≥ |discrepancy| along the model's trajectory gives a lower bound) follows from the unrolled identity.
- [R] E3.1, Example A model error: threshold \(1/3.6\approx0.28\), \(\Pr(\hat p=0)=1/8\), expected loss 0.1.
- [R] E3.3, Figure E3.1: PUCT scores 0.558, 0.737, 0.547 (from `figures/src/F14_mcts_puct.py`). [S] Eq. (E3.1) and the UCT bonus match Grill Eqs. (1) and (13).
- [N] E3.3, Eq. (E3.2): the AlphaZero loss form.
- [R][S] E3.3, Remark E3.2: \(y=\lambda_NP_\theta/(c-\bar Q)\) matches Grill Eqs. (7)–(8) and a numeric optimizer (error 2e−6); the KL direction is reversed relative to PMD; \(\lambda_N\) decreases with N (Grill remark).
- [N] E3.3: \(\epsilon_{\mathrm{root}}=0.25\), 800 simulations, MuZero n=10 and K=5.
- [R] E3.4, Eq. (E3.3): the λ-return equals \(V+\) GAE with the χ mask (numeric, error 2e−16); the index convention is consistent with Section 3.2.
- [N] E3.4: DreamerV3's \(\max(1,S)\) percentile scaling, the target copy and the critic regularizer.
- Typesetting: displays render and fit the page on PDF pp. 97–98, 112–115, 118–120 and 124–132. No math overflow was found. Coverage is partial: p. 99 and pp. 100–111 (lineage figures, 9.3 tables, mostly other reviewers' scope) and pp. 116–117, 121–123 were not viewed.

#### What works well

- Section 9.1 is an accurate one-table audit. Every row's assumptions and statement match the result it cites, and the "what practice gives up" column states exactly where each guarantee stops applying.
- Theory E2.2 is a model of a claim scoped to its proof: a scalar claim, a separate *Reading* labeled as a single-backup interpretation, and an explicit "not a convergence result".
- The worked numbers (Example A for the expectile and for model error, the PUCT scores, the Figure E2.1 values) are reproducible from the text and the figure scripts.
- Theory E3.1 ties the simulation lemma to the performance difference and to MOPO's penalty through the same unrolled identity, so one derivation serves three purposes.
- E1 separates what is proved (the projected evaluation operators) from what is not (control, function approximation, why C51 helps), and states the C51/HL-Gauss evidence as the authors' suggestion.


---

### Appendix M5

#### M5 findings: Mathematics (Dim 6), E4–E8 and Appendix B.9–B.10

Reviewer M5. Range: NOTES lines 5205–6552 (E4 RLHF/DPO, E5 RLVR/GRPO, E6 action chunks, E7 flow policies, E8 GFlowNets) and 7144–7276 (B.9, B.10), all read in full. Every display, proof and worked number in the range was re-derived by hand. Numbers were also checked in python (`/private/tmp/claude-501/s/230814336534/scratchpad/m5/chk.py`). PDF pages 133–171 and 185–187 were checked for overflow by script: no word extends past x = 578 of 612 pt. Pages 133, 135, 146, 151, 168, 185 and 186 were also checked by eye.

**No mathematical error was found that changes a stated result.** The six findings below are Minor under the brief's severity rule. M5-1 is the most important: it is a claim stated more strongly than its proof, and the fix is to add a condition. It is ranked first because it sits in a table that readers will copy into practice.

---

#### Minor

##### [M5-1] The KL-estimator gradients hold for each history, not for the sequence-level KL that the text sets up
- **Location.** There are four places.
  - E4, "Reference model and sampled KL", line 5232: "measure drift by \(D_{\mathrm{KL}}(\pi_\theta\,\|\,\pi_{\mathrm{ref}})\). This is an expectation under the policy's own samples, so in practice it is estimated token by token". The table then follows (lines 5236–5240): k2 "The gradient of \(D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\mathrm{ref}})\)" and k3 "The gradient of the opposite direction, \(D_{\mathrm{KL}}(\pi_{\mathrm{ref}}\Vert\pi_\theta)\)".
  - Proposition E5.3, line 5711: "With the sampled tokens held fixed, however, its expected gradient is that of the opposite direction, \(D_{\mathrm{KL}}(\pi_{\mathrm{ref}}\,\|\,\pi_\theta)\)."
  - E5 Key takeaways, line 5934: "GRPO's k3 penalty has the value of one KL direction but the gradient of the other".
  - B.9, after Example B.9.3, line 7209: "although the histories themselves still come from the old rollout."
- **Dimension.** 6 (also 3).
- **Severity proposal.** Minor: the missing condition is easy to add. It is the top-ranked Minor, close to Major, because as written the table's gradient column is false at sequence level for outputs longer than one token.
- **Problem (re-derivation).** Appendix B.9 proves every row at one fixed history \(h\) (Propositions B.9.2 and B.9.4 say "at a fixed history"), and those proofs are correct. The E4 paragraph, however, introduces \(D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\mathrm{ref}})\) as the KL of the whole output, estimated "token by token". The table and Proposition E5.3 then state the gradient column without the per-history condition. Two cases follow.
  - **Values are fine.** By the chain rule, the sum over tokens of k1 or of k3 is unbiased for the sequence-level KL.
  - **Gradients are not.** The gradient of the sequence-level KL is \(\nabla_\theta D_{\mathrm{KL}}(\pi_\theta(\cdot\mid x)\Vert\pi_{\mathrm{ref}}(\cdot\mid x))=\mathbb E\bigl[\sum_t\nabla\log\pi_\theta(a_t\mid h_t)\sum_{t'\ge t}\log\tfrac{\pi_\theta}{\pi_{\mathrm{ref}}}(a_{t'}\mid h_{t'})\bigr]\). A per-token k2 loss with sampled tokens held fixed keeps only the terms with \(t'=t\). It gives \(\sum_t\mathbb E_{h_t}\nabla_\theta D_{\mathrm{KL}}(\pi_\theta(\cdot\mid h_t)\Vert\pi_{\mathrm{ref}}(\cdot\mid h_t))\) with the distribution of histories held fixed. That drops the effect of \(\theta\) on which histories occur.
  - **k3 has the same problem.** The per-token k3 loss gives \(-\sum_t\mathbb E_{h_t\sim\pi_\theta}\mathbb E_{a\sim\pi_{\mathrm{ref}}(\cdot\mid h_t)}\nabla\log\pi_\theta\). The gradient of the sequence-level \(D_{\mathrm{KL}}(\pi_{\mathrm{ref}}\Vert\pi_\theta)\) needs \(h_t\sim\pi_{\mathrm{ref}}\) instead.
  - **Minimal counterexample.** Take two tokens with tabular logits. At the root, \(\pi_\theta=\pi_{\mathrm{ref}}=(\tfrac12,\tfrac12)\). After token 0 the two policies agree. After token 1 their KL is \(c>0\). The sequence KL is \(p_1c\), so its derivative in the root logit is \(c/4\). The per-token k2 loss has derivative \(0\) in that logit, because the log ratio at the root is zero.
  - **Python check.** On a random 2-step instance (in `chk.py`), the per-token k2 gradient (−0.0244 at the root) differs from the sequence-KL gradient (−0.0258). The per-token k3 gradient differs from the sequence reverse-KL gradient at the second-step logits (e.g. −0.0218 vs −0.0206).
  - **k1 in the reward is exact.** With returns-to-go, k1 inside the reward gives exactly the sequence-level gradient. That is the real advantage of the PPO-RLHF placement, and the notes do not state it.
  - **The gradient claim also needs \(\theta=\theta_k\).** The value part of Proposition E5.3 says "at \(\theta=\theta_k\)", but the gradient sentence does not. With \(n_{\mathrm{grad}}>1\), \(\theta\ne\theta_k\), and \(\mathbb E_{\pi_{\theta_k}}[(1-\rho^{\mathrm{ref}}_\theta)\nabla\log\pi_\theta]\) is then not a KL gradient. B.9.2 states this condition correctly ("At the collection parameters").
- **Fix.**
  1. Rename the table's last column header to: "Expected gradient as a loss (sampled token and its history held fixed, at \(\theta=\theta_k\))".
  2. After the table, add: "The rows hold at each history \(h\), for the per-token KL \(D_{\mathrm{KL}}(\pi_\theta(\cdot\mid h)\Vert\pi_{\mathrm{ref}}(\cdot\mid h))\). Summed over the tokens of an output, k1 and k3 remain unbiased for the sequence-level KL, but a k2 or k3 loss differentiates only the per-token KLs at the sampled histories: it drops the effect of \(\theta\) on which histories occur. k1 placed in the reward keeps that effect through the returns of later tokens, and so yields the gradient of the sequence-level KL. So does k2 applied to the log ratio of the whole output, which is the form trajectory balance takes ([Section E8.4](#extension-gflownets-4))."
  3. In Proposition E5.3, replace "With the sampled tokens held fixed, however, its expected gradient is that of the opposite direction, \(D_{\mathrm{KL}}(\pi_{\mathrm{ref}}\,\|\,\pi_\theta)\)." with "With the sampled tokens held fixed, however, its expected gradient at \(\theta=\theta_k\) is, at each history, that of the opposite direction, \(D_{\mathrm{KL}}(\pi_{\mathrm{ref}}(\cdot\mid h)\,\|\,\pi_\theta(\cdot\mid h))\), averaged over the histories that \(\pi_{\theta_k}\) visits."
  4. In B.9, after Example B.9.3, replace the last sentence with: "Directly summing the categorical KL gives its exact conditional value and gradient at each sampled history. Neither that sum nor any per-token estimator differentiates the distribution of histories, which the sequence-level KL also depends on ([estimator table](#kl-estimator-table))."
- **Why it matters.** The table is a practical guide to "where an estimator may be placed". A reader will conclude that a per-token k2 loss is equivalent to the PPO-RLHF reward penalty for the KL of the whole output. That holds only for one-token outputs. The fix also gives the reader the actual reason why k1 belongs in the reward.
- **Evidence of search.** `grep -n 'sequence-level\|per-history\|history distribution\|histories themselves'` finds only GSPO's "sequence-level ratios" (5798, 5947) and the B.9.3 remark at 7209. No passage states that the per-token gradient omits the history term.

##### [M5-2] An E5 Key takeaway is stronger than the text it summarizes
- **Location.** E5 Key takeaways, line 5938: "not that the base model wins; that reversal reflects diversity lost in training". The text at line 5854 says: "A likely cause is diversity lost during training".
- **Dimension.** 2 and 6.
- **Severity proposal.** Minor.
- **Problem.** The text offers diversity loss as a likely explanation, which neither the tilt argument nor a citation establishes. The takeaway states it as fact.
- **Fix.** Replace "that reversal reflects diversity lost in training" with "that reversal is likely due to diversity lost in training".
- **Why it matters.** A student would carry away an unproven causal claim as established.

##### [M5-3] Theory E4.8's Claim contains a sentence its proof does not cover
- **Location.** Theory E4.8, line 5523: "It still sets how fast \(\Delta_\theta\) grows under finitely many steps."
- **Dimension.** 6 (also 2: the block has no *Why it matters* field).
- **Severity proposal.** Minor.
- **Problem.** The proof (line 5525) shows only that the loss decreases strictly to 0 with no finite minimizer. Nothing is proved about the growth rate of \(\Delta_\theta\) under gradient steps. The statement is a heuristic based on the gradient weight \(\beta\sigma(-\beta\Delta_\theta)\) on line 5484. The block also lacks the *Why it matters* field that the Theory-block frame requires.
- **Fix.**
  - Delete the sentence from the *Claim*.
  - Add the field: "*Why it matters.* Only early stopping or a finite step budget keeps DPO near \(\pi_{\mathrm{ref}}\) on deterministic labels; \(\beta\) then acts through the gradient weight \(\beta\,\sigma(-\beta\Delta_\theta)\) of the DPO gradient above, which sets how fast the margin grows, not where it stops."
- **Why it matters.** A Theory block should claim exactly what it proves. The moved sentence still tells the reader the practical consequence.

##### [M5-4] "Zero residual at the target law" leaves out the backward policy
- **Location.**
  - E8.3, line 6415: "so it is zero on every complete path at the target law, and zero residual on every path yields the target law."
  - The same phrase appears in E5.3, line 5838: "its residual is zero on every path at the target law".
- **Dimension.** 6.
- **Severity proposal.** Minor.
- **Problem.** On a DAG, many forward policies have the terminal law \(R/Z\). Definition E8.1 itself says the choice of \(P_B\) "changes only which forward policy realizes the target". The TB residual is zero on every path only when \(P_F(\tau)=p^*(\tau)=R(x)P_B(\tau\mid x)/Z\), the *path* law paired with the fixed \(P_B\), and \(\zeta_Z=\log Z\). A forward policy with the right terminal marginal but a different path law has nonzero residuals. The converse sentence ("zero residual on every path yields the target law") is correct.
- **Fix.**
  - At line 6415, replace "so it is zero on every complete path at the target law" with "so it is zero on every complete path exactly when \(P_{F,\theta}\) is the forward policy that [Proposition E8.4](#prop-e6-4) pairs with the fixed \(P_B\) (path law \(p^*\) of [Theory E8.5](#theory-e6-5)) and \(\zeta_Z=\log Z\)".
  - At line 5838, replace "at the target law" with "at the target".
- **Why it matters.** A reader who reads "target law" as the terminal law \(R/Z\) will expect every terminal-correct sampler to have zero loss. On a DAG that is false, and it is exactly the multi-path subtlety that Example E8.2 sets up.

##### [M5-5] The flow-matching primer claims more than the transport conditions of B.10 give
- **Location.** E7.1 primer, line 6129: "integrating \(v^*\) from fresh noise reproduces the law of \(X_u\) at every \(u\), so the sample at \(u=1\) follows \(\widetilde\pi\). For the two-peak target of Example B this recovers both peaks".
- **Dimension.** 6.
- **Severity proposal.** Minor.
- **Problem.** Remark B.10.1 (line 7269) assumes Lipschitz and growth conditions only on \([0,b]\) with \(b<1\). It gives equal marginals for \(u<1\) and recovers the endpoint only "in the limit \(u\uparrow1\)". For point-mass endpoints, such as the \(A=\pm1\) of Figure E7.1, the field is singular at \(u=1\). The figure's own formula \(v^*=(\tanh(ux/(1-u)^2)-x)/(1-u)\) shows this.
- **Fix.** Replace the sentence with: "Under the transport conditions of [Appendix B.10](#appendix-b-10), integrating \(v^*\) from fresh noise reproduces the law of \(X_u\) at every \(u<1\), and the samples converge to \(\widetilde\pi\) as \(u\uparrow1\) (for point-mass targets, such as the two peaks of Example B, the field becomes singular at \(u=1\), so the endpoint is reached only in this limit)."
- **Why it matters.** As written, the primer contradicts B.10.1 and Limit 3 of E7.2 (line 6227). A student checking the figure's formula at \(u=1\) would find a division by zero with no explanation.

##### [M5-6] E5.3 uses plain \(H\) for entropy, which Appendix A rules out; other overloaded capitals are not listed
- **Location.** E5.3, line 5814: "fit an empirical law \(R=-a\exp(H)+b\) between entropy \(H\) and downstream performance \(R\)". Line 5819: "\(H(\pi_{k+1}\mid s)-H(\pi_k\mid s)\approx\)".
- **Dimension.** 6 (notation).
- **Severity proposal.** Minor.
- **Problem.**
  - Appendix A (line 6579) says "\(H\): imagination horizon or chunk length; the entropy is \(\mathcal H\)". The Notation table (line 223) uses \(\mathcal H\), and every other passage does too (lines 2363, 2925, 3254).
  - In the same paragraph, \(R\) (elsewhere the reward random variable) and \(a\) (elsewhere an action) are reused as a performance score and a fit constant. The constant \(a\) sits one line above a display in which \(a\) is an action.
  - Separately, \(C\) and \(K\) each have several meanings in the notes and are not in Appendix A:
    - \(C\): DQN refresh period (line 1603), MPO candidate count (lines 3917 and 6195), and the truncation cap at line 5834;
    - \(K\): grid points (line 1729), MuZero unroll (line 5063), pass@\(K\), and the ODE steps of Algorithm E7.1.
- **Fix.**
  - Line 5814: "fit an empirical law \(\mathrm{Perf}=-c_1\exp(\mathcal H)+c_2\) between policy entropy \(\mathcal H\) and downstream performance".
  - Line 5819: write \(\mathcal H(\pi_{k+1}(\cdot\mid s))-\mathcal H(\pi_k(\cdot\mid s))\).
  - Add rows for \(C\) and \(K\) to Appendix A, or rename the cap at line 5834 to \(c_{\max}\) and the ODE step count to \(n_{\mathrm{ODE}}\).
- **Why it matters.** Appendix A promises that \(H\) is never entropy. A reader who has learned \(R\) and \(a\) as reward and action has to re-parse the one quantitative statement about entropy collapse.

##### [M5-7] Missing connection: the GFlowNet objective on the RLHF target is the RLHF objective divided by β
- **Location.** E8.5, "The RLHF optimum as a GFlowNet target", line 6527: "GFlowNet training reduces to the control problem of [Theory E8.5](#theory-e6-5) with terminal reward \(\log R\) and no edge reward." Also Theory E8.5, line 6461, whose proof does not cite the tilt identity.
- **Dimension.** 3 (with a check under 6).
- **Severity proposal.** Minor.
- **Problem (re-derivation).** With \(R(z)=\pi_{\mathrm{ref}}(z\mid x)e^{r_\varphi/\beta}\) and \(P_B\equiv1\), the objective is \(\mathcal J_{\mathrm G}(\pi_\theta)=\mathbb E_{\pi_\theta}[\log\pi_{\mathrm{ref}}+r_\varphi/\beta-\log\pi_\theta]=\tfrac1\beta\bigl(\mathbb E_{\pi_\theta}[r_\varphi]-\beta D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\mathrm{ref}})\bigr)\). That is exactly [Eq. (E4.2)](#eq-e3-2) divided by \(\beta\). Theory E8.5 is then [Eq. (6.2)](#eq-6-2) of Proposition 6.2 with \(\eta=\beta\), which gives a second proof of Proposition E4.4. Two consequences follow, and neither is stated:
  - on-policy TB on this target is REINFORCE on the RLHF objective, with the learned baseline \(\beta\zeta_Z\);
  - GFlowNet training and the RLHF RL stage share the objective, not only the optimum.
  
  The paragraph links only the TB identity to the DPO reparameterization.
- **Fix.** After "...is the DPO reparameterization of [Proposition E4.6](#prop-e3-11).", add: "The objectives coincide as well: with this \(R\), \(\mathcal J_{\mathrm G}(\pi_\theta)\) is [Eq. (E4.2)](#eq-e3-2) divided by \(\beta\), and [Theory E8.5](#theory-e6-5) is [Eq. (6.2)](#eq-6-2) with \(\eta=\beta\), so on-policy trajectory balance on this target is REINFORCE on the RLHF objective with the learned baseline \(\beta\zeta_Z\)." Optionally, in the proof of Theory E8.5, add "(the identity [Eq. (6.2)](#eq-6-2) on paths, at unit temperature)".
- **Why it matters.** This identity is what makes FlowRL's comparison with GRPO and PPO meaningful. Without it, a reader may think the GFlowNet route optimizes a different criterion with the same optimum.
- **Evidence of search.** `grep -n 'eq-6-2'` finds citations only at lines 3575 and 3704 (Chapter 8). `awk 'NR>=6283 && NR<=6550 && /E4\.2|eq-e3-2/'` finds nothing, so E8 never links Eq. (6.2) or Eq. (E4.2).

---

#### Challenges to decisions
None.

---

#### Checked and fine
- **Proposition E4.4 and Eq. (E4.3).** The tilt is correct, and the normalizer is finite on the finite output set.
- **Eq. (E4.4) and Proposition E4.5.** The bound \(D_{\mathrm{KL}}=\mathbb E_{\pi^*}[r]/\beta-\log Z_r\le(r_{\max}-\mathbb E_{\pi_{\mathrm{ref}}}r)/\beta\) is correct, by Jensen's inequality, and agrees with Proposition 8.6.
- **k1 as a PPO-RLHF reward.** Its score-function gradient is \(-\beta\nabla\)KL, and it has zero expected gradient as a loss.
- **Gao et al. fitted forms.** The peaks at \(\alpha_{\mathrm{bon}}/(2\beta_{\mathrm{bon}})\) and \(e^{\alpha_{\mathrm{RL}}/\beta_{\mathrm{RL}}-1}\) are correct, as are \(R(0)=0\) and the figure script's forms.
- **DPO.**
  - Proposition E4.6 and its converse are correct.
  - \(Z_r\) cancels, and the chain is correct.
  - Gradient: \(-\beta\sigma(\hat r_l-\hat r_w)[\nabla\log\pi(z_w)-\nabla\log\pi(z_l)]\) is correct.
  - Example E4.7: \(\Delta=\log\frac83\), probability \(8/11\), weight \(3/11\). All correct.
- **Theory E4.8.** The first two sentences of the Claim and the proof are correct (see M5-3 for the third). The IPO target \(1/(2\beta)\) and the KTO and SimPO rows match the cited forms.
- **Iterative DPO as PMD.** The conditions are complete: a population loss under Bradley–Terry, a connected comparison graph, an unrestricted family and an exact solve. Under them the result is \(\pi_{k+1}\propto\pi_ke^{r/\beta}\), which is Eq. (8.2) with \(\eta_k=\beta\).
- **GRPO Definition E5.1 and Figure E5.1.** Mean \(1/3\), \(s=\sqrt2/3\approx0.471\), scores \(\sqrt2\) and \(-1/\sqrt2\) (population standard deviation, as in the figure script).
- **Proposition E5.2.** The leave-one-out factor \((M-1)/M\) is correct. The text rightly excludes the division by the standard deviation from the baseline argument.
- **Eq. (E5.1).** Matches the DeepSeekMath form. The k3 value equals the KL at \(\theta_k\), with common support.
- **Proposition E5.3 and B.9.1–B.9.4 (at a fixed history and at \(\theta_k\)).** The derivations are correct.
- **Example B.9.3 and the numbers after B.9.4.**
  - Derivatives: \(0.3000\) and \(0.2218\).
  - KLs: \(0.1927\) and \(0.2231\).
  - Means: \(0.1927, 0.1723, 0.1927\).
  - Variances: \(0.3075, 0.0153, 0.0382\).
  
  All verified in python.
- **Remark B.9.5.** k3 for PPO monitoring estimates KL(old‖new). Correct.
- **Theory E5.4.** Token weights \(\hat u/T\); example \(-0.1\) vs \(-0.01\). Correct.
- **Theory E5.5.** \(\sqrt{(1-p)/p}\); \(\sqrt7\approx2.65\), \(8/\sqrt7\approx3.02\), and 2 at \(p=1/2\). Correct.
- **Kimi k1.5.** The maximizer \(\pi_{\theta_k}e^{r/\tau}/Z\) is correct, and so is the mapping to \(U_k=r,\eta_k=\tau,\beta=0\).
- **GSPO.** Eq. (E5.2) is correct, and the joint ratio \(\bar\rho^{T}\) is correct.
- **Cui et al. entropy covariance.** The forms for plain PG and NPG are correct, and so is the role of the extra factor \(\pi\).
- **Clip-higher.** \(0.01\to0.012\) is correct.
- **Truncated importance weight.** The formula matches the cited form.
- **pass@\(K\).** \(1-(1-p)^K\) equals the success probability of best-of-\(K\) with the verifier, and it is monotone in \(p\). The binary tilt \(p\mapsto pe^{1/\beta}/(pe^{1/\beta}+1-p)>p\) is correct, and its pass@\(K\) gain vanishes as \(K\to\infty\). No sample-based pass@k estimator appears in the notes; the population formula is all that is used.
- **Best-of-n, Eq. (E5.3).** \(n\pi_{\mathrm{ref}}G^{n-1}\), normalizer \(1/n\), temperature \(1/(n-1)\). Correct.
- **Best-of-n KL.** \(\log n-(n-1)/n\), with \(\int_0^1 nw^{n-1}\log w\,dw=-1/n\). Values 0.636 (\(n=4\)) and 1.835 (\(n=16\)). The upper-bound remark is consistent with Beirami et al.
- **Binary-verifier best-of-n.** The law is correct, and so is the Bernoulli-KL statement. It is a tilt with a prompt-dependent temperature, and it lies below the continuous bound (e.g. \(p=0.5,n=4\): 0.459 < 0.636).
- **Proposition E5.7 (rejection sampling).** Exactness, the rate \(Z_re^{-r_{\max}/\beta}\), monotonicity in \(\beta\), the floor \(\pi_{\mathrm{ref}}(r=r_{\max})\), the identity with AWR weights, and the limit \(p\) as \(\beta\to0\). All correct.
- **Proposition E6.2 and Eq. (E6.1).** The chunk target is unbiased given an exact continuation, and no ratio is needed. Remark E6.3's edge cases and the SMDP Q-learning reading in E6.4, with a max in place of the average, are correct.
- **Remark E7.1.** The mean action is 0 for Example B under a symmetric \(\mu\); the reward \(-(a^2-1)^2\) is symmetric.
- **Figure E7.1 formula.** \(E[A\mid x]=\tanh(ux/(1-u)^2)\) and \(v^*=(E[A\mid x]-x)/(1-u)\). Correct.
- **Example E7.3.** \(X_u=-0.1\) and target \(-1.5\). Correct.
- **Remark E7.5.** \(3\bar w=(1.2,0.6,1.2)\) is correct, as is the identity between the two estimators.
- **Proposition E7.4 and B.10.**
  - The reweighting identity is correct.
  - So is the least-squares decomposition, with the cross term vanishing after conditioning on \((S,u,X_u)\).
  - Transport conditions: \(X_u\to A\) in \(L^2\).
  - The singularity argument (a Lipschitz inverse preserves absolute continuity) is correct.
- **Flow policy optimization.** The ratio \(\exp(\hat L(\theta_{\mathrm{old}})-\hat L(\theta))\) is correct.
- **Example E8.2 and Figure E8.1.** Path masses \((1,1,2)\) give terminal probabilities \((1/2,1/2)\). Flows \(F(u)=F(v)=\tfrac12\), \(F(w)=2\), \(F(\mathrm{root})=3\). Forward probabilities \(1/6,1/6,2/3\). All correct.
- **Detailed balance to the flow recursion, and Proposition E8.4.** The trajectory-balance identity, \(F(\mathrm{root})=Z\), and \(p_\top=R/Z\) are proved correctly.
- **Theory E8.5.** \(\mathcal J_{\mathrm G}=\log Z-D_{\mathrm{KL}}(P_F\Vert p^*)\) is correct, and so is the remark that \(\gamma=1\) is valid on a finite DAG.
- **Proposition E8.6.** \(V_{\mathrm G}=\log F\), and the optimal \(P_F^*\) equals the DB forward policy. Correct.
- **Gradient of trajectory balance.**
  - Residual: \(\delta=\log(P_F/p^*)+\zeta_Z-\log Z\), and \(\tfrac12\nabla\ell=\delta\nabla\log P_F\), whose expectation is \(\nabla\)KL. Correct.
  - REINFORCE with baseline \(\zeta_Z\): correct, and the optimal \(\zeta_Z=\mathbb E G\).
  - At \(\zeta_Z=\log Z\), half the loss is k2 of the full-path log ratio. Correct.
- **Detailed balance as a soft TD error.** The sign is right, the residuals telescope to the TB residual with \(\zeta_Z=\log F(\mathrm{root})\), and the Eq. (3.4) link at \(\gamma\lambda=1\) is correct.
- **Remark E8.7.** The local tilt with reference \(\mu_B\) is correct. It is the target line of Eq. (8.1) with \(\eta=0\) and \(\beta=1\), which I checked against Eq. (8.1) at line 3533.
- **Shaping in E8.5.** \(Q-\Phi(s)\) and \(V-\Phi(s)\) are correct, \(P_F\) and \(R/Z\) are unchanged, and \(\mathcal J_{\mathrm G}\) shifts by \(-\Phi(s_{\mathrm{root}})\).
- **Ent-PPO.** The objectives match up to a term independent of \(\pi\) (with \(\tilde A=Q-\log\pi_{\mathrm{old}}-V\)). \(U_k=\tilde A\) with \(\eta_k=1\) gives \(\pi\propto\exp Q\), the soft policy-iteration step. Correct.
- **RLHF target as a GFlowNet.** \(Z=Z_r(x)\), the TB identity gives the DPO reparameterization, and the zero-residual reading \(\beta\log(\pi_\theta/\pi_{\mathrm{ref}})=r-\beta\zeta_Z\) is correct.
- **Notation.** The uses of \(\beta\) (with Gao's fit \(\beta\)'s flagged in the text), \(\tau\) (Kimi), \(x\) (prompt / flow position / object / prompt), \(u\), \(Z\), \(F\), \(G\), \(\delta\), \(\rho^{\mathrm{ref}}\), \(\varepsilon_A\), \(\epsilon:=\epsilon_{\mathrm{clip}}\), \(M\) and \(U\) all match Appendix A.
- **PDF pages 133–171 and 185–187.** No math overflows the right margin. Displays are aligned, and the long ones use `aligned`.

#### What works well
- B.9 is a model of careful mathematics. It separates value identities from gradient identities, proves each one at a stated history and parameter, and checks the result with a two-token example whose numbers are all correct.
- The E8 chain is exact and tightly linked: DB, then TB, then KL form, then soft values equal log flows, then REINFORCE with a baseline, then soft TD, then shaping, then Ent-PPO and the RLHF target. Every identity holds as stated, with the multi-path correction kept explicit.
- The best-of-n treatment is unusually honest. It states the continuous idealization, cites the finite-set upper bound, and works out the tie case for a binary verifier as a different tilt with its own KL.
- The claims about DPO and iterative DPO list their conditions in full: a connected comparison graph, a population loss, an unrestricted family and an exact solve. The reduction to policy mirror descent is therefore correct as stated.
- Worked numbers (GRPO scores, difficulty weights, DPO 8/11, flow-matching item, GFlowNet flows) are all correct and small enough to check by hand.


---

### Appendix F

#### Reviewer F: figures, tables and lineage (Dimension 7)

Scope covered: all 16 matplotlib SVGs (each generating script read, and every number that the text or a caption quotes was recomputed from the script logic with numpy/scipy); all 11 mermaid diagrams (the conceptual map, Figures 9.1–9.8, E3.2, E4.1); all 29 Markdown tables, with the 8.5 and 9.3 tables checked row by row against their sections and the algorithm cards; lineage years checked against the References; rendered PDF pages with figures (pp. 3–4, 8, 10, 25, 37, 49, 57, 64, 71, 74, 83, 99–108, 118, 127, 131, 135, 137, 145, 159, 165), with lineage edges cropped at 200–250 dpi.

No Major candidates. Every recomputed number agrees with the text. The findings are rendering, lineage-rule consistency, and caption or label fixes.

---

#### Minor findings (ranked by importance)

##### [F1] Five "borrowed component" (dotted) lineage edges print as solid lines in the PDF
- Location: 9.2, Figure 9.5 (NOTES 4346, 4347, 4350) and Figure 9.7 (NOTES 4388, 4389). Source: `PPO["PPO (2017)"] -.->|"clipped surrogate"| GRPO`; `PMD[...] -.->|"KL to the current iterate"| KIMI`; `TB -.->|"TB loss"| FLRL`; `PPO["PPO (2017)"] -.->|"clipped surrogate"| PGR`; `AWR["AWR (2019)"] -.->|"exponential weights"| EWFM`.
- Dimension: 7 (and 9)
- Severity proposal: Minor (high priority)
- Problem: These five edges are dotted in the source. In the rendered PDF (p. 104, p. 106; checked in 250-dpi crops) they print as solid lines, and each one crosses another edge with a line hop. Dotted edges that do not cross anything (soft action values, off-policy TB loss, critic action gradient, soft target, and all of Figures 9.2, 9.3, 9.4 and 9.8) do print dotted. `get_drawings()` reports no dash attribute on any path, so the dotted edges are drawn as short segments and the hopped paths lose them. The PDF therefore tells the reader that GRPO, Kimi k1.5, FlowRL, the DPPO/ReinFlow/πRL/FPO group and energy-weighted flow matching "build on" PPO, PMD, TB and AWR. The text says these are borrowed components. On p. 106 the solid PPO line also runs into the Q-chunking arrow, so it seems to feed Q-chunking.
- Fix:
  - Force the dash on these links with mermaid `linkStyle <index> stroke-dasharray:3 3` for each of the five edges, or reorder the node declarations so the dotted edges do not cross (for example, declare PPO, PMD and TB last in Figure 9.5).
  - Re-export, then confirm visually on pp. 104 and 106.
- Why it matters: Section 9.2 defines the solid/dotted distinction as the whole content of the lineage figures. A reader of the printed notes gets the opposite relation for five edges.

##### [F2] Several solid arrows disagree with the "Fixes" line of the method's own card
- Location: 9.2 opener (NOTES 4240): "Where a method has a card, the card names the failure." Mismatches:
  - GRPO card (5600): "**Fixes:** PPO's value network, which for language models is as large as the policy." Figure 9.5 has a solid `RLHF --> GRPO` and only a dotted `PPO -.-> GRPO`.
  - IQL card (4709): "**Fixes:** BCQ, BEAR and CQL query or penalize unseen actions." Figure 9.4 has IQL's only solid parent as fitted Q-iteration, and its caption (4324) says the offline methods "fan out from fitted Q-iteration, because each repairs the same failure".
  - SAC card (3226): "**Fixes:** the unlearned action spread of DDPG and TD3". Figure 9.3 links TD3 to SAC only by a dotted "clipped double Q" edge.
  - GAE card (2139): "**Fixes:** TD advantages' critic bias and Monte Carlo advantages' noise." Figure 9.2 has GAE as a parentless node.
  - Weighted CFM card (6095): "**Fixes:** unimodal Gaussian actors and reward-blind diffusion policies ([Chi et al., 2023])". In Figure 9.7, energy-weighted flow matching has no edge from "ACT, Diffusion Policy".
- Dimension: 7
- Severity proposal: Minor
- Problem: DESIGN §4 defines a solid arrow as "builds on, usually by repairing a failure", and the 9.2 opener ties that failure to the card. For the five methods above, the predecessor that the card names is not the solid parent in the figure.
- Fix (smallest set):
  - Fig 9.5: make `PPO --> GRPO` solid, labeled "drops the critic", and keep `RLHF --> GRPO`.
  - Fig 9.4: add solid `CQL --> IQL` and `BCQ --> IQL`, or rewrite the IQL "Fixes" line as "Fixes: support constraints and pessimism (E2.1) still query the critic at generated actions", which is the failure the FQI fan-out shows. Either way, change the caption to "...fan out from fitted Q-iteration; IQL then repairs the remaining failure of BCQ, BEAR and CQL, querying the critic at generated actions."
  - Fig 9.3: make `TD3 --> SAC` solid, labeled "learned action spread", and move "clipped double Q" into the caption.
  - Fig 9.2: add `AC --> GAE` (solid). REINFORCE could also be a parent.
  - Fig 9.7: add `CHUNK --> EWFM`, or drop Chi et al. from the weighted-CFM card's Fixes line.
- Why it matters: Section 9.1's guide-box question "Which method repaired which predecessor's failure?" is answered by these figures. Where figure and card disagree, the reader cannot tell which to trust.

##### [F3] Conceptual map: missing extension-to-extension dependencies, and attachment semantics unstated
- Location: Preface, conceptual map (NOTES 143–152). Caption (155): "a dotted arrow between two extensions means that the second builds on the first."
- Dimension: 7 (and 1)
- Severity proposal: Minor
- Problem: The map draws only E4→E5 and E4→E8, but the guide boxes list more:
  - E3's prerequisites (4877) end "tree search also uses the UCB idea of [Section E2.3]".
  - E8's prerequisites (6297) list "[Section E2.3](#sec-9-4) (exploration)" without qualification.
  - E4 and E6 use E2.1 for parts only.
  
  By the caption's own rule, E2 -.-> E3 and E2 -.-> E8 are missing. The chapter-to-extension arrows also do not show when an extension becomes readable. E3 hangs off Chapter 2, yet its guide box needs Sections 5.4, 6.2, 7.1, 8.2 and Eq. (8.1). E2 hangs off Chapter 3, yet it needs Chapter 7 and Section 8.4.
- Fix:
  - Add `E2 -.-> E3` and `E2 -.-> E8`.
  - Append to the caption: "The arrow marks the chapter an extension extends most directly, not when it can be read: an extension assumes every section listed in its guide box (E3, for example, also uses Chapters 5–8)."
- Why it matters: A student who uses the map as a reading route would open E3 after Chapter 2 and meet GAE, pathwise gradients and Eq. (8.1) undefined.

##### [F4] Figure 7.1 caption: "grows more slowly than the bound √(2 ln N)" is inaccurate and unsourced
- Location: 7.2, Figure 7.1 caption (NOTES 3193): "overestimates by an amount that grows more slowly than the bound \(\sqrt{2\ln N}\) (measured 2.25 at \(N=50\)".
- Dimension: 7 (and 6)
- Severity proposal: Minor
- Problem:
  - I re-ran the script logic (seed 0, 10^5 runs). The single-critic bias is 0.566, 1.163, 1.536, 1.868, 2.247 at N = 2, 5, 10, 20, 50; √(2 ln N) is 1.177, 1.794, 2.146, 2.448, 2.797.
  - From N=2 to N=50 the measured bias rises by 1.68 and the bound by 1.62. Over the plotted range the bias does not grow more slowly than the bound. Asymptotically E[max] ~ √(2 ln N), so the ratio tends to 1.
  - What is true: the bias stays below the bound.
  - The bound itself appears nowhere else in the notes (`grep -n 'sqrt{2\\ln' NOTES` returns only line 3193) and is not plotted.
- Fix: Replace with "overestimates by an amount that grows with \(N\) but stays below the standard Gaussian bound \(\mathbb E[\max_a e_a]\le\sqrt{2\ln N}\) (measured 2.25 at \(N=50\), against \(\sqrt{2\ln 50}\approx2.80\)); at \(N=2\) it is \(1/\sqrt\pi\approx0.56\), the value of [Theory 3.6](#maximization-bias)(ii)." The last clause adds a missing link: the N=2 point, 0.566, is exactly Theory 3.6(ii).
- Why it matters: The caption states a comparison that the plotted data do not show. The N=2 value is also a natural check against Theory 3.6 that is never pointed out.

##### [F5] Section 8.5: the table says GRPO's k3 penalty has the reversed-KL gradient, but the "KL direction" list omits GRPO
- Location: 8.5 table, GRPO/DAPO row (NOTES 4160): "GRPO: \(\beta\) times the k3 penalty to the frozen reference, whose expected gradient is that of the reversed KL". The list below (4168): "- **KL direction.** TRPO's budget reverses PMD's KL argument order. So does AlphaZero's search target".
- Dimension: 7 (and 3)
- Severity proposal: Minor
- Problem: Eq. (8.1)'s regularizer is \(D_{\mathrm{KL}}(q\Vert\pi_{\mathrm{ref}})\). Proposition E5.3 shows that the k3 penalty's expected gradient is that of \(D_{\mathrm{KL}}(\pi_{\mathrm{ref}}\Vert\pi_\theta)\), the opposite order. GRPO therefore departs from Eq. (8.1) in KL direction too, but the list says only TRPO and AlphaZero do. The table and its summary list disagree.
- Fix: Append to the KL-direction bullet: "GRPO's k3 penalty also does in its gradient: its value estimates the actor-to-reference KL, but its expected gradient is that of the reference-to-actor KL ([Proposition E5.3](#prop-e3-8))."
- Why it matters: The list is the reader's summary of which methods depart from the generic step. Leaving GRPO out understates a departure that E5.1 proves.

##### [F6] Figure 9.7: three node names never occur in the text, and one dotted label misdescribes DPMD
- Location: 9.2, Figure 9.7 (NOTES 4382, 4390, 4391): `DDPG ... -.->|"critic action gradient"| QSM["Q-score matching (2024)"]`; `SAC ... -.->|"soft target"| MAXD["DPMD, MaxEntDP (2025)"]`. Caption (4394): "FPO is flow policy optimization, DPMD diffusion policy mirror descent, and MaxEntDP the maximum-entropy diffusion policy."
- Dimension: 7 (and 5)
- Severity proposal: Minor
- Problem:
  - In the body outside Ch 9, `grep -c` finds 0 hits each for "Q-score", "DPMD", "MaxEntDP" and "FPO". E7.3 (NOTES 6245) cites these works only by author: "[Ma et al., 2025] ... diffusion policy mirror descent", "[Dong et al., 2025] use a diffusion policy in the maximum-entropy objective", "[Psenka et al., 2024] relate a diffusion policy's score...". A reader cannot match the node "Q-score matching" to any passage.
  - The DPMD/MaxEntDP node also has a single borrowed edge "soft target" from SAC. The same paragraph says DPMD's target is "the current policy tilted as in the policy mirror descent step", not SAC's soft target.
- Fix:
  - In E7.3 (NOTES 6245), name the methods: "...build from it diffusion policy mirror descent (DPMD) and soft diffusion actor-critic..."; "[Dong et al., 2025] (MaxEntDP) use..."; "[Psenka et al., 2024] (Q-score matching) relate...".
  - In Figure 9.7, relabel the edge "soft target (MaxEntDP); DPMD uses the PMD tilt", or add `PMD -.->|"mirror-descent target"| MAXD` with a repeated PMD node, as other figures do.
- Why it matters: Lineage nodes should lead the reader back to the section that treats the method (DESIGN §4: nodes only for methods treated in the text).

##### [F7] Figure 9.6: the PILCO → PETS → MBPO chain is not supported by the text, and the caption omits PILCO
- Location: 9.2, Figure 9.6 (NOTES 4364–4365): `PILCO["PILCO (2011)"] --> PETS["PETS (2018)"] --> MBPO`. Caption (4370): "The chains are Dyna and the model-ensemble methods PETS and MBPO".
- Dimension: 7
- Severity proposal: Minor
- Problem:
  - Outside Ch 9, PILCO, PETS and MBPO appear only in the E3.2 table (4956–4958), the E3 takeaways (5190) and Further reading (5197). They sit in three different "use" rows: gradients through the model, decision-time planning, and data augmentation.
  - No sentence says that PETS builds on PILCO or that MBPO builds on PETS (`grep -n 'PETS\|MBPO\|PILCO' NOTES`). The solid arrows therefore assert a "builds on" relation that the notes never state.
  - The caption names PETS and MBPO but not PILCO.
- Fix: Either
  - add one sentence to E3.2, after the table: "PETS replaced PILCO's single Gaussian-process model with an ensemble of probabilistic networks, and MBPO reused that ensemble for short branched rollouts in a Dyna-style learner"; or
  - make the PILCO→PETS and PETS→MBPO edges dotted, labeled "probabilistic model" and "model ensemble".
  
  In both cases, change the caption to "...Dyna and the probabilistic-model methods PILCO, PETS and MBPO...".
- Why it matters: An arrow is a claim, and this one has no support a student can find.

##### [F8] Figure 9.1: Rainbow is drawn from the grouped node "C51, QR-DQN"
- Location: 9.2, Figure 9.1 (NOTES 4257–4259): `DQN --> DIST["C51 (2017), QR-DQN (2018)"]`, `DIST --> RB`. Caption (4262): "Rainbow combines Double DQN, the distributional methods, and further DQN extensions."
- Dimension: 7
- Severity proposal: Minor
- Problem: Rainbow (Hessel et al., 2018) integrates C51's categorical distributional loss, not quantile regression. Through the grouped node, the arrow says Rainbow builds on QR-DQN as well. The body supports only "the distributional loss" (4621, 4484).
- Fix: Split the node, `DQN --> C51["C51 (2017)"] --> QR["QR-DQN (2018)"]`, with `C51 --> RB`. Alternatively keep the group and change the caption to "...Rainbow combines Double DQN, C51's categorical loss, and further DQN extensions."
- Why it matters: This is a small factual overstatement in a figure meant to record lineage exactly.

##### [F9] Figure E4.1: the caption speaks of Stages 0–2, but no node carries a stage label
- Location: E4.1, Figure E4.1 caption (NOTES 5265): "Stage 0 gives the starting policy... Stage 1 fits the reward model... Stage 2 optimizes the policy". Mermaid source (5256–5262) has no stage labels.
- Dimension: 7
- Severity proposal: Minor
- Problem: The text (5248) and the caption use stage numbers, but the diagram's nodes are "SFT model", "Human comparisons", "Reward model" and "RL stage". The reader has to work out which boxes form Stage 1 (comparisons plus reward model).
- Fix: Relabel the nodes `SFT["Stage 0: SFT model<br/>(starting policy and reference)"]`, `RM["Stage 1: reward model"]` (with comparisons feeding it) and `RL["Stage 2: RL<br/>maximize reward minus KL penalty"]`.
- Why it matters: Caption and figure should use the same handles.

##### [F10] Figure E3.2: no edge shows that the actor's loss uses the critic, and the third box color is unexplained
- Location: E3.4, Figure E3.2 (NOTES 5136–5155) and caption (5157): "train the critic by regressing on \(\lambda\)-returns and the actor by its own loss with the model frozen. Warm boxes hold real experience; cool boxes exist only inside imagination. The world model and the actor are used in both."
- Dimension: 7
- Severity proposal: Minor
- Problem:
  - Algorithm E3.2 step 1.5 maximizes imagined λ-returns, which bootstrap from \(V_\phi\) (Eq. (E3.3)). DreamerV3 also uses \(\widehat R^\lambda_t-V_\phi\) as the advantage. The figure draws Critic and Actor as two independent sinks of "Imagined rollouts", so the critic seems not to affect the actor. Yet the text says the figure shows "which loss trains which module" (5130).
  - The world model and actor boxes are in mermaid's default lavender. The caption names only the warm and cool classes.
- Fix:
  - Add `CRI -.->|"values for the λ-returns"| ACT`.
  - Give WM and ACT an explicit third class, and say in the caption: "Lavender boxes (world model, actor) are used in both."
- Why it matters: It shows the dependency that makes Dreamer an actor–critic method, and it removes the guesswork about the colors.

##### [F11] Figure 4.1: "target y" leaves the target-network box, which receives only s′
- Location: 4.2, Figure 4.1 (script `F19_dqn_flow.py`: arrow from target \(Q_{\bar\phi}\) to "squared TD error" labeled "target \(y\)"; the minibatch arrow labeled \((s,a,r,d)\) goes to the TD-error box). Caption (NOTES 1643): "Minibatch targets \(y\) are computed with the delayed target network \(Q_{\bar\phi}\) (black dashed arrow: the next states \(s'\)..."
- Dimension: 7
- Severity proposal: Minor
- Problem: \(y=r+\gamma(1-d)\max_{a'}Q_{\bar\phi}(s',a')\) (Eq. (4.4)) needs \(r\) and \(d\), and the figure routes those only to the loss box. Read literally, the target network outputs \(y\) without seeing the reward.
- Fix: Relabel the edge \(\max_{a'}Q_{\bar\phi}(s',a')\), and in the caption write "...the target network supplies \(\max_{a'}Q_{\bar\phi}(s',a')\) at the next states \(s'\) (black dashed arrow), which is combined with \(r\) and \(d\) into the target \(y\) of [Eq. (4.4)](#eq-4-4)...".
- Why it matters: For a first-time reader this diagram fixes what the target network does. It should match Eq. (4.4) exactly.

##### [F12] Captions that describe what is drawn but give no takeaway
- Location and proposed added sentence:
  - Figure 1.2 (NOTES 379), "Circles are decision states, the diamond is the reward draw...". Add: "Compare the two \(Q\)-values on 'go': under the uniform policy going is worth \(0.9<1\), under the optimal one \(1.8>1\), so the worth of an action depends on the policy that follows it."
  - Figure 3.1 (1112), "Open circles are states, filled dots are actions...". Add: "From left to right the targets use fewer observed rewards and lean more on \(\widehat V\): less sampling variance, more dependence on the estimate; TD(\(\lambda\)) blends them."
  - Figure 9.3 (4302), "The DQN node repeats the one in Figure 9.1, so that the link into DDPG stays within its figure." Add first: "Two lines meet in SAC: the deterministic pathwise line DPG → DDPG → TD3, which inherits DQN's replay and target network, and the maximum-entropy line through soft Q-learning."
  - Figure 9.6 (4370), "The chains are Dyna and the model-ensemble methods PETS and MBPO...". Add: "Each chain corresponds to one use of a model in Section E3.2: augmenting replay, learning a latent model to imagine in, and planning at decision time."
- Dimension: 7
- Severity proposal: Minor
- Problem: DESIGN-style captions elsewhere state what to look at (6.1, 6.2, 7.1, 8.1, E2.1, E5.1 do it well). These four list the encoding only.
- Why it matters: A student reading from the PDF scans figures and captions first.

##### [F13] Figure E8.1 shows flows \(F\) one subsection before flows are defined
- Location: E8.1, Example E8.2 and Figure E8.1 caption (NOTES 6338): "Blue: the flows \(F\) that satisfy the recursion \(F(s)=\sum_vP_B(s\mid v)F(v)\) with \(F(x)=R(x)\)". Flows are defined in Definition E8.3 (6348), in E8.2.
- Dimension: 7 (and 5)
- Severity proposal: Minor
- Problem: The figure appears with the problem statement of Example E8.2, but its blue numbers are the solution, which Example E8.2 (continued) derives after Definition E8.3. A first-time reader meets "flow" undefined.
- Fix: Add to the caption: "Flows are defined in [Definition E8.3](#def-e6-3); [Example E8.2 (continued)](#extension-gflownets-2) derives these numbers."
- Why it matters: It avoids an undefined term and tells the reader that the solution is shown ahead of the derivation.

##### [F14] Table 8.5: the "Methods of the optional extensions" divider sits below the IQL row, which is also an extension method
- Location: 8.5 table (NOTES 4155–4156): IQL row "IQL ([Section E2.2](#sec-9-3))", then "| **Methods of the optional extensions** | | | | |".
- Dimension: 7
- Severity proposal: Minor
- Problem: The divider tells the reader that everything above it is main line. The lead-in sentence (4142) has to add "and the IQL row (E2)" to undo that.
- Fix: Move the IQL row below the divider, as its first row. Alternatively rename the divider "**Methods of Extensions E3–E5 and E8**" and mark the IQL row "(optional, E2.2)".
- Why it matters: The table is the frame for Chapter 8. The main-line/extension split should be visible at a glance.

##### [F15] Layout around figures: half-empty pages and a split table (for the Dim 9 reviewer; deduplicate)
- Location: PDF p. 3; pp. 99–105 (Figures 9.1–9.6); p. 131 (Figure E3.2); data-regime table split over pp. 107–108.
- Dimension: 9
- Severity proposal: Minor
- Problem:
  - Content ends at y≈360 of 792 pt on p. 3, because the conceptual map is pushed to p. 4.
  - Content ends at y = 362, 449, 429, 432, 464, 550 and 285 on pp. 99–105: seven consecutive pages each 30–65% blank, one lineage figure per page.
  - p. 131 ends at y≈559.
  - The 9.3 data-regime table starts at the foot of p. 107 with only its header and first row.
- Fix:
  - Render Figures 9.1, 9.3 and 9.6 left-to-right, or lower `rankSpacing`, so that two compact lineage figures share a page; Figure 9.6 is short enough to share with 9.5 or 9.3.
  - Render E3.2 left-to-right.
  - Keep the data-regime table together, for example with `break-inside: avoid` on that table.
- Why it matters: Seven nearly half-blank pages in the synthesis chapter break reading flow.

##### [F16] Figure 7.1: the right-margin labels collide with the curves
- Location: 7.2, Figure 7.1 (PDF p. 71; script `F10_twin_critic.py` label at `(57, res[0.0][-1] - 0.02)`).
- Dimension: 7 / 9
- Severity proposal: Minor
- Problem:
  - The blue label "twin min, independent errors" starts on the end of the blue curve and overlaps it.
  - The black label's \(\mathbb E[\max_a\widehat Q_1(a)]\) renders with the subscript \(a\) stacked under "max" in a cramped text line.
- Fix: Start the three labels at x≈62 instead of 57, and write the black label as "single critic at its own choice, \(\mathbb E[\widehat Q_1(a^\ast)]\)", matching Theory 7.2's notation.
- Why it matters: Legibility, and consistency with \(a^\ast\) in Theory 7.2.

---

#### Challenges to decisions

None. The lineage rules of DESIGN §4 are sound. The findings above (F1, F2, F6, F7, F8) concern places where the figures do not follow those rules, not the rules themselves.

---

#### Checked and fine

- Fig 1.1: the timeline and labels match Def 1.1; "reward that follows \(A_0\) is \(R_1\)".
- Fig 1.2 (Example A): \(V^\pi(s_0)=0.95\), \(V^*(s_0)=1.8\), \(V^\pi(s_1)=1\), \(V^*(s_1)=2\); edge Q-values 1/1, 0.9/1.8, 0/0, 2/2, all re-derived. The Example A tables at NOTES 366–371 and 594–597 are also correct.
- Fig 3.1: TD(λ) weights 0.2, 0.16, 0.128 and the rest λ³ = 0.512 sum to 1 and match \((1-\lambda)\lambda^{n-1}\) for a four-step episode.
- Fig 4.1: replay/target data flow matches Algorithm 4.1, apart from F11.
- Fig 5.1(a): weights \((\gamma\lambda)^\ell\), γ = 0.99, λ ∈ {0, 0.5, 0.9, 0.95, 1}, as stated. Panel (b) is labeled schematic, which is consistent with the "exact critic ⇒ unbiased" paragraph.
- Fig 6.1: \(0.9p(1-p)\) gives 0.225 and 0.00891 (ratio 25.25 ≈ 25.3). \(F^{-1}\nabla J=20=2/(1-\gamma)\), with Fisher \(0.045\,p(1-p)\) from occupancy \(0.1\cdot0.9\cdot0.5\).
- Fig 6.2: the curves are exactly \(\min\{\rho A,\mathrm{clip}(\rho,0.8,1.2)A\}\). The shaded flat regions and the "gradient kept on the unfavorable side" annotations are correct for both signs of \(A\).
- Fig 7.1: all quoted numbers reproduce (seed 0): 2.25 at N=50, −0.28 at N=2, −0.01 at N=50, −0.564 at N=1 \(=-1/\sqrt\pi\). Text and Theory 7.2 agree.
- Fig 7.2: peak-to-valley ratio 28.0 at α = 0.3 and 2.2×10⁴ at α = 0.1. The tanh-Gaussian with σ² = ½ ln 3 has modes at ±1 and its mode-to-center ratio is 1.013, matching "1.3%".
- Fig 8.1: forward fit mean 0, sd 1.32, E[r] = −1.07; reverse fit 0.98, 0.114, −0.051; mixture −0.055; target −0.052. The reverse-fit soft-value loss is KL = 0.705 ≈ "0.70 α_ent". Mass-covering and mode-seeking are drawn as described.
- Fig E2.1: argmax \(\widehat Q\) at a = 0.8175 (≈0.82), true value −0.668 (≈−0.67). The CQL-style argmax is a = 0. Consistent with Example 3.9.
- Fig E3.1: PUCT scores 0.558, 0.737, 0.547 → 0.56, 0.74, 0.55, so \(a_2\) is selected. The formula matches Eq. (E3.1).
- Fig E4.2: the peaks at \(d=e^{\alpha/\beta-1}=4.48\) (RL) and \(d=\alpha/(2\beta)=5\) (best-of-n) match the text's derivative conditions. Figure and caption both say it is schematic with no data.
- Fig E5.1: mean 1/3, \(s_u=\sqrt2/3\) (1/M normalization), scores +1.414 and −0.707, all-equal scores 0. Matches Def E5.1.
- Fig E7.1: \(v^*(u,x)=(\tanh(ux/(1-u)^2)-x)/(1-u)\) re-derived from the posterior of \(A=\pm1\). The regression-to-mean cross at 0 is correct.
- Fig E8.1: flows 1/2, 1/2, 2, 3, \(P_F\) = 1/6, 1/6, 2/3 and \(P_B\) = 1/2, 1/2, 1 agree with Def E8.3, Prop E8.4 and the Example E8.2 (continued) table.
- Every figure is cited in the text at or before its position (18 SVG/mermaid figures plus the conceptual map), and every SVG in `figures/` is used.
- Lineage years agree with the References for every node, including Dreamer 2020–25 (Hafner 2023 entry notes *Nature* 2025), MaxEnt RL 2008 (the SAC card cites Ziebart 2008), FlowRL 2026, FPO 2026, Ent-PPO 2026, and PMD analyses 2021–23 (Agarwal 2021 – Lan 2023).
- None of the excluded methods (RLAIF, Constitutional AI, DPO-Positive, STaR/ReST/RAFT, ProRL, Clip-Cov/KL-Cov, forward-looking GFlowNets, Lyu et al. 2026) appears as a node.
- Every lineage node is treated outside Ch 9, except the naming issue in F6. AlphaGo, World models and RWR appear only in a card's Fixes line, which is thin but adequate.
- Table 8.5 rows were checked against their sections: PI, NPG, TRPO, PPO, SAC, MPO (both budgets), AWR, IQL, RLHF (k1 in the reward), DPO, iterative DPO, GRPO/DAPO, Kimi (Eq. (8.1) with \(U_k=r,\eta_k=\tau\)), best-of-n (temperature 1/(n−1), Prop E5.6), AlphaZero (Remark E3.2), Ent-PPO. Apart from F5 and F14 they are consistent.
- Section 9.3 tables:
  - The data-regime row of each carded method matches the card's Data line.
  - The "three notes" are consistent with the rows.
  - The design-space rows match Sections 3.3–8.4 and E2–E5 (MPO's one-step Expected-SARSA critic, AWR's return baseline, TRPO's line search).
  - The count "last five rows (IQL and the four below it)" is correct, and E1, E6, E7 and E8 indeed have no rows.
- The 9.1 guarantees table: the "first three rows value estimation" count is correct; the PMD row matches Section 8.1.
- Other tables: the counts "DPO and four variants" (E4.3) and "six recipes" (E5.2) are correct. The baseline table (5.2), MPO weights 0.4/0.2/0.4, the k-estimator table, the MuZero vs AlphaZero table, and C.3's k3 old-to-new KL (samples from \(\pi_k\), ratio \(\pi_\theta/\pi_k\)) are all consistent. No empty cell lacks a reason: only corner and divider cells are empty.
- Fig 9.2 caption's rule ("an arrow leaves the PMD node only for a method that names the step as its basis") is followed: only Kimi.

#### What works well

- The plotted numbers are reproducible from scripts that print them, and every caption number checks out. Figures 6.1, 7.1, 7.2, 8.1 and E5.1 turn a theorem or worked example into a picture whose caption states the takeaway.
- Example A and Example B recur in the figures (1.2, 6.1, 7.2, 8.1, E7.1). Each figure carries a running example one step further.
- Splitting the lineage into eight family figures, with repeated nodes named in each caption, keeps each graph readable. The dotted "borrowed component" edges carry labels that say what was borrowed.
- The 8.5 table organizes the many improvement rules around one equation, and its column headers name the Eq. (8.1) ingredients directly.
- The schematic figures (5.1b, E4.2, E2.1) are labeled as schematic or illustrative in both the figure and the caption.


---

### Appendix L

#### Findings L: Layout of the rendered PDF (Dimension 9)

Scope: all 202 pages of `reinforcement_learning_foundations_and_evolution.pdf`. I ran an automated triage over every page with pymupdf: bottom whitespace, large internal gaps, content outside the margins, raw or failed math, red error text, table splits with header repetition, figure sizes and font sizes, and headings orphaned at a page bottom. The per-page output is in `/private/tmp/claude-501/s/230814336534/scratchpad/layout/triage.csv`. Columns: blank share, text outside the margin, raw math, figures and their smallest font, tables, and split tables. I then looked at about 90 rendered pages: every flagged page, every figure page (1.1–E8.1, the conceptual map, and Lineage Figures 9.1–9.8), the split and wide tables, and a spread of other pages from every Part, the extensions, the appendices and the references.

PDF page numbers are physical (1-based). NOTES line numbers refer to the .md file.

---

##### [L1] The lineage section (9.2) leaves seven pages in a row 29–65% blank, about 3.2 pages of white space
- Location: Section 9.2 "Lineage of the methods", NOTES lines 4238–4420 (`<div class="figure compact">` ×5, `tall` ×1, plain ×2). Quote: "The lineage is drawn as eight small figures, one per family". PDF pp. 99–105.
- Dimension: 9 (also 7)
- Severity proposal: Minor. It is a layout fix, but it is the most visible layout defect in the document.
- Problem:
  - Each lineage figure sits alone on its page, and the rest of the page is empty. Blank share of the text height: p. 99 55% (only the 9.2 intro paragraph), p. 100 43% (Fig. 9.1), p. 101 46% (9.2), p. 102 45% (9.3), p. 103 41% (9.4), p. 104 29% (9.5), p. 105 65% (9.6).
  - The CSS comment on `.figure.compact` says "cap the height so two fit on a page", but no two figures share a page.
  - Measured block heights (diagram + caption, pt): 9.1 ≈ 420, 9.2 ≈ 400, 9.3 ≈ 403, 9.4 ≈ 434, 9.5 ≈ 520, 9.6 ≈ 256, 9.7 ≈ 623, 9.8 ≈ 390. Usable text height is about 736 pt.
  - Figures 9.1 (node text 7.6 pt) and 9.3 (9.4 pt) are already scaled down to the 5.2 in cap. Cutting their `rankSpacing` alone would only enlarge their text, not shorten them, until their natural height drops below the cap.
- Fix (plan; only consecutive figures can share a page without renumbering):
  1. 9.1 onto p. 99, under the intro paragraph (about 400 pt free; 9.1 needs about 420 pt plus the figure margin, so it must lose about 35 pt). Set `rankSpacing` from 26 to about 10. Widen `wrappingWidth` so that "Dynamic programming (1957)", "Fitted Q-iteration (2005)" and "Double Q-learning (2010)" stay on one line. Lower the `.figure.compact` cap from 5.2 in to about 4.6 in. With the spacing removed, 9.1 then renders at about 9 pt instead of 7.6 pt.
  2. 9.2 + 9.3 on one page: they need about 95 pt removed in total. Use `rankSpacing` about 10 in both (4 and 5 rank gaps) and the lower cap. This is borderline, so verify it.
  3. 9.4 alone, as now.
  4. 9.5 + 9.6 on one page: they need about 70 pt removed. In 9.5 (LR) set `nodeSpacing` from 22 to about 12, which controls the vertical gaps in LR. In 9.6 set `rankSpacing` to about 10.
  5. 9.7 alone, as now. 9.8 stays as it is, followed by the 9.3 text.
  6. Expected result: the section takes about 6 pages instead of 9 (99–107). Re-render to confirm. If pairing 9.2 + 9.3 fails, the saving is about 2 pages.
- Why it matters: A student reading the PDF meets three or four half-empty pages exactly where the lineage is meant to be compared at a glance. Pairing related families on one page also helps that comparison.

##### [L2] Five dotted ("borrowed component") arrows in Figures 9.5 and 9.7 render as solid lines, which breaks the figures' stated rule
- Location: Section 9.2. Rule at NOTES 4240: "a dotted arrow marks a borrowed component". The affected edges are dotted in the source:
  - NOTES 4346 `PPO["PPO (2017)"] -.->|"clipped surrogate"| GRPO`
  - 4347 `PMD[...] -.->|"KL to the current iterate"| KIMI`
  - 4350 `TB -.->|"TB loss"| FLRL`
  - 4388 `PPO["PPO (2017)"] -.->|"clipped surrogate"| PGR`
  - 4389 `AWR["AWR (2019)"] -.->|"exponential weights"| EWFM`

  PDF p. 104 (Fig. 9.5) and p. 106 (Fig. 9.7).
- Dimension: 9 / 7
- Severity proposal: Minor
- Problem: In the PDF these five edges are solid lines. I checked at 300 dpi: "KL to the current iterate" is solid, while "soft action values" in the same figure is dotted. The mermaid blocks contain no `linkStyle` or `classDef` lines that could explain this. Probable cause (a hypothesis, not tested): all five are the edges that cross another edge and get a line-jump arc. Every dotted edge without a crossing renders dotted, for example "soft action values", "off-policy TB loss", "critic action gradient", "soft target", and PPO→Ent-PPO "clipped surrogate" in Fig. 9.8. The same relation (PPO's clipped surrogate borrowed) is therefore drawn dotted in Fig. 9.8 but solid in 9.5 and 9.7. Under the stated rule, a reader would take GRPO, Kimi k1.5, FlowRL, the DPPO group and energy-weighted flow matching to "build on" PPO, PMD, TB and AWR, not to borrow a component from them.
- Fix: Do either of the following, then re-render and check the five edges.
  - Force the dash pattern on these edges with `linkStyle <index> stroke-dasharray: 3 3;`. The index is the 0-based edge order in each mermaid block.
  - Re-order or re-route the nodes so that these edges no longer cross, for example by placing PMD and PPO next to their targets in 9.5.
- Why it matters: The lineage figures encode "builds on" and "borrows" only by line style (DESIGN §4: "A dotted arrow means a borrowed component"). A wrong line style silently tells the reader the wrong relation.
- Note for the orchestrator: this defect exists only in the PDF. The source is correct, so a review of the figures from the .md source will report these edges as fine.

##### [L3] Third-level algorithm step labels are broken: the label's final period wraps onto the next line and collides with the next label
- Location: Every algorithm box with third-level steps (20 steps in 6 boxes):
  - Algorithm 6.2 (TRPO), NOTES 2813–2814: "1. Scale to the budget".
  - Algorithm 7.1 (DDPG), 3098–3102: "1. Sample a minibatch \(\mathcal B_k\) from \(\mathcal D\)."
  - Algorithm 7.3 (SAC), 3463–3468.
  - Algorithm E3.1, 5046–5048: "1. Initialize a tree at \(s\)".
  - Algorithm E3.2, 5179–5180.
  - Algorithm E5.1, 5736–5737.

  The CSS rule is NOTES line 21: `.algorithm ol > li::before { content: counters(step, ".") "."; position: absolute; left: -2.4em; width: 2.1em; ...}`. PDF pp. 62, 68, 76, 128, 132, 147.
- Dimension: 9 (also 2: the "step 2.3" citation convention)
- Severity proposal: Minor
- Problem: "1.2.1." is wider than the 2.1em label box, so the label wraps. The number "1.2.1" prints without its period, and the period drops to the next line. Measured on p. 68, Algorithm 7.1: "1.2.1" at x = 95–116 and a lone "." at x = 113–116 one line lower, repeated for 1.2.2–1.2.5. Where the step text wraps, each continuation line starts with a stray "." (p. 68: ". constant.", ". τ_target θ"; p. 62: ". surrogate satisfies"; p. 128: ". s) := (1 − ε_root)…", ". is reached; expand it"). Where it does not wrap, the dot overprints the next step's number. The text cites these labels: Algorithm 7.2, NOTES 3210, says "Replace step 1.2.2".
- Fix (CSS not tested by me; re-render to confirm): change the CSS (NOTES lines 19–22), for example:
  ```css
  .algorithm ol > li::before { white-space: nowrap; }
  .algorithm ol ol ol { padding-left: 3.2em; }
  .algorithm ol ol ol > li::before { left: -3.2em; width: 2.9em; }
  ```
- Why it matters: The algorithm boxes are the reference a student implements from, and the text cites steps by these numbers. Stray periods at line starts look like a bullet or a typo and make the hierarchy harder to read.

##### [L4] Two section headings are orphaned at the bottom of a page
- Location:
  - (a) Section 5.1, NOTES 1794 "#### 5.1 Gradient of expected return for a stochastic policy". It is the last line of PDF p. 41 (y = 728–740); p. 42 starts with "Example A (continued). Return depends both on the action chosen now".
  - (b) Section E8.1, NOTES 6311 "#### E8.1 The reward-proportional sampling target". It is the last line of p. 164 (y = 711–724); p. 165 starts with Definition E8.1.
- Dimension: 9
- Severity proposal: Minor
- Problem: The CSS has `h1…h5 { break-after: avoid }`. In both cases, though, the heading is followed by an anchor on its own line (`<a id="sec-5-1-1"></a>`, `<a id="def-e6-1"></a>`). That anchor becomes an empty paragraph, and Chrome breaks the page after it. The same heading + anchor pattern recurs throughout the notes, so any re-flow can create new orphans.
- Fix (not tested by me; re-render to confirm). Do either of the following.
  - Add one CSS rule: `p:has(> a[id]:only-child) { break-before: avoid; break-after: avoid; margin: 0; }`.
  - Move each anchor onto the start of the following paragraph, as in `<a id="sec-5-1-1"></a>**Example A (continued).** …`.
- Why it matters: A heading stranded at the bottom of a page separates the section title from its content, which is a classic print defect.

##### [L5] Seven short tables split across pages, five of them with a single stranded row
- Location (the header row does repeat in every case, through `thead {display: table-header-group}`):
  - (a) Section 8.2 policy-family table, NOTES 3833 "| Policy representation / training construction | Training interface |". p. 85 has the header and 1 row; p. 86 has 6 rows.
  - (b) Section 9.1 theory table, NOTES 4226 "| Result | Assumptions | Statement | What practice gives up |". p. 97 has 1 row (Bellman contraction), p. 98 has 5, and p. 99 has 1 (Policy mirror descent). Pages 97, 98 and 99 all carry the header, and p. 99 then ends at 46% (see L1).
  - (c) E3.3 AlphaZero/MuZero table, NOTES 5058 "| | AlphaZero | MuZero |". p. 128 has 3 rows; p. 129 has 1 row (Training unroll).
  - (d) E4.3 preference-family table, NOTES 5539 "| Method | Objective (minimized, per pair or example) |". p. 141 has 2 rows; p. 142 has 3.
  - (e) E5.2 variants table, NOTES 5789 "| Method | Ratio level | Normalization | Clipping | KL to reference |". p. 148 has 1 row (GRPO); p. 149 has 5.
  - (f) E7.3 routes table, NOTES 6236 "| Route | What is optimized | What it needs | Main cost or risk |". p. 161 has 1 row (route i); p. 162 has 3.
  - (g) Appendix B subsection map, NOTES 6601 "| Subsection | Supports | Proves |". p. 174 has 8 rows; p. 175 has 2.
- Dimension: 9
- Severity proposal: Minor
- Problem: Only `tr {break-inside: avoid}` is set, so short comparison tables break wherever the page ends. Tables (e) and (f) are read row against row: "The table compares six recipes", "the table places the generative-actor methods on the same footing". Splitting off the first row defeats that. Table (b) runs over three pages for 7 rows.
- Fix. Keeping a table whole costs white space on the page it leaves. Estimated cost per table:
  - (a) and (e): wrap in `<div style="break-inside: avoid">…</div>` (or a `.keep` class). This is cheap: p. 85 would end at about 74% and p. 148 at about 83%. Recommended.
  - (c) MuZero (p. 128 would end at about 64%) and (f) routes (p. 161 at about 68%): wrapping trades a split for a gap of about 32–36%. Recommended only if the author prefers whole comparison tables. Otherwise leave them, since the header repeats.
  - (d) and (g): leave as they are. Each has 2 or more rows on both sides, and wrapping (g) would leave p. 174 ending at about 61%.
  - (b): the table is taller than a page, so it cannot be kept whole. First shorten the long Result cells so that the table fits on two pages. The main candidate is "Policy mirror descent (Section 8.1; the tabular natural policy gradient, Section 6.3, is the same step)": move the parenthetical into the Statement cell or the paragraph above. Then put `<div style="break-before: page"></div>` before the table, so it spans exactly pp. 98–99 and the lone Policy mirror descent row on p. 99 disappears. This leaves p. 97 ending at about 77%. Re-render to confirm.
  - The long tables (Notation pp. 6–7, Section 8.5 pp. 93–95, Section 9.3 pp. 109–110, Appendix A pp. 171–174, C.1 pp. 188–190) must split. They do so cleanly with repeated headers and need no change.
- Why it matters: A comparison table is read across rows. A stranded first or last row forces a page turn in the middle of the comparison.

##### [L6] Preface: more than half of PDF p. 3 is blank because the conceptual map cannot fit below the text
- Location: Preface, NOTES 126–130: "**Conceptual map.** The [map below](#fig-conceptual-map) follows the bottleneck list above." followed by `<div class="figure">`. PDF p. 3 is 55% blank; the map fills p. 4.
- Dimension: 9
- Severity proposal: Minor
- Problem: The map with its caption is about 620 pt tall (TB, 9 chapter ranks), and p. 3 has about 400 pt free. `break-inside: avoid` therefore pushes the map to p. 4. This is the third physical page, so a first-time reader sees the gap immediately. Moving the map only one paragraph later would not help: p. 3 would still be about 38% blank.
- Fix (choose one, then re-render):
  - (i) Fill p. 3 with text. Move the figure block (NOTES 128 to its closing `</div>`) so that it follows the paragraphs "One improvement rule behind many methods", "Scope" and "Prerequisites and reading route", which together are about 380 pt. Those paragraphs then fill p. 3, and the map starts p. 4. Change "the map below" to "the map in this Preface".
  - (ii) Shrink the map to about 400 pt including its caption. Drop the italic second line of each chapter node: those bottleneck labels repeat the numbered bottleneck list directly above. Then set `rankSpacing` from 18 to about 8. This keeps the position but removes information from the figure, so (i) is preferred.
- Why it matters: A half-empty page at the very start of the notes looks like a rendering error, and the reader cannot tell whether content is missing.

##### [L7] Figure E3.2 (world-model training loop) renders at 6.7 pt, the smallest text of any figure, and its page is 28% blank
- Location: E3.4, NOTES 5134 `<div class="figure tall">` (`flowchart TB`, fontSize 13px, `rankSpacing 26`). The text before it is NOTES 5130 "[Figure E3.2](#fig-f15) shows the loop of [Algorithm E3.2](#alg-e2-2) and which loss trains which module." PDF p. 131 holds the figure and is 28% blank below it, because Algorithm E3.2 is pushed to p. 132. The page before, p. 130, is 19% blank.
- Dimension: 9
- Severity proposal: Minor
- Problem: Every edge carries a two-line label ("sequences: / world-model loss only", "posterior states / as start points", "critic loss: / return regression"). These make the TB diagram so tall that the `tall` cap (6.5 in) scales it down. The text comes out at 6.7 pt for node and edge labels, against 7.6–9.8 pt in all other mermaid figures (9.1 is the next smallest at 7.6 pt; E4.1 is 8.3 pt) and 8–9 pt in the matplotlib plots. The diagram uses only the left half of the text width.
- Fix: Shorten the edge labels to one line each ("world-model loss", "start states", "return regression", "model frozen") and set `rankSpacing` to about 14, so that the diagram fits under the cap at about 9 pt. Alternatively, use `flowchart LR` for the main chain (Environment → Replay → World model → Imagined rollouts → Critic/Actor) with the "acts in" edge returning below. Re-render.
- Why it matters: At 6.7 pt the edge labels, which say which loss trains which module (the figure's whole point, as the text states), are hard to read in print.

##### [L8] Figure 6.2(b): a dotted guide line runs through the label "gradient kept (also for ρ>1+ε_clip: the unfavorable side)"
- Location: Section 6.5, Figure 6.2 (PPO clipped objective), panel (b). PDF p. 64. Source: `figures/src/F2_ppo_clip.py` line 41: `ax.text(1.88, -0.66, 'gradient kept\n(also for $\\rho>1+\\epsilon_{\\mathrm{clip}}$:\nthe unfavorable side)', ha='right', ...`.
- Dimension: 9 / 7
- Severity proposal: Minor
- Problem: At 250 dpi, the vertical dotted line at ρ = 1 + ε_clip passes through the words "(also" and "the" of this right-aligned three-line label.
- Fix: Change to `ha='left'` at x ≈ 1.25, so the label starts right of the 1 + ε_clip line, or move it up to y ≈ −0.35 with a shorter second line. Then rerun `make_all.sh`.
- Why it matters: This label explains the asymmetry that the figure is there to show (the gradient is kept on the unfavorable side), and the strike-through makes it harder to read.

---

#### Checked and fine
- Raw or failed math: 0 pages contain `\(`, `\)`, `\[`, `\]`, `\frac`, `\mathbb`, `\mathcal`, `\text{`, `$$`, "ParseError" or "KaTeX" in extracted text. There is no red (error-colored) text on any page.
- Math overflow: no text span on any of the 202 pages extends past x = 578 pt (the right margin at 612 − 34). The widest display lines (for example p. 58, the KL expansion, x = 66–546) fit. The very wide "drawings" reported by pymupdf are KaTeX's clipped stretchy-SVG elements (hats, radicals), not visible overflow.
- Equation tags: for all 57 tags, the nearest content on the same row ends at least 27 pt before the tag (minimum at Eq. (8.1), p. 78). No tag collides with its equation.
- Long tables (Notation, Section 8.5, Section 9.3, Appendix A, Appendix C.1) split only between rows, and the header row repeats on every continuation page (checked: 6→7, 93→94→95, 109→110, 171→172→173→174, 188→189→190).
- Matplotlib figures (16 SVGs: 1.1, 1.2, 3.1, 4.1, 5.1, 6.1, 6.2, 7.1, 7.2, 8.1, E2.1, E3.1, E4.2, E5.1, E7.1, E8.1) render at 1:1 scale, with text at 8–9 pt per `style.py`. I checked all of them at 70–80 dpi, and Figs. 5.1, 6.2, 7.1 and E7.1 also at 150–250 dpi. Apart from L8, no label is clipped or overlapping, and each caption sits directly below its figure.
- Mermaid diagrams: the conceptual map (8.1 pt), E4.1 (8.3 pt) and Figures 9.1–9.8 (7.6–9.8 pt) are legible, and no node is cut off. Figures 9.5 and 9.7 have several edge crossings, but the line-jump arcs keep every edge traceable at 300 dpi.
- No figure is separated from its caption (all 27 figure blocks keep figure and caption on one page).
- Intended page breaks before Part II, Part III and Synthesis (NOTES 907, 1759, 4191) leave the expected end-of-part white space on pp. 20, 40 and 96. These are not defects.
- Moderate gaps (16–29%) caused by keep-together algorithm or guide boxes (pp. 23, 91, 117, 126, 143, 154, 160) are an acceptable cost of keeping boxes whole. Only L6 and L7 cross into distracting territory.
- Algorithm boxes with first- and second-level steps (1., 1.1.) render correctly. Only the third level is affected (L3).
- References pages (191–202): consistent hanging indent, no overflow, and the last page ends normally.

#### What works well
- The keep-together rules for algorithm boxes and figures work: no algorithm box and no figure is split across pages anywhere in 202 pages.
- Repeated table headers (`thead` as `table-header-group`) make the long multi-page tables (8.5, 9.3, Appendix A, C.1) usable in print.
- Math rendering is clean throughout. There are no failed spans, the `aligned` derivations line up, and nothing overflows the margin.
- The matplotlib figures share one consistent print style (Latin Modern text, 8–9 pt, the same palette) that matches the body font.


---

### Appendix S

#### Structural review (reviewer S)

Scope: Parts, chapters, extensions, appendices and sections (####/#####). The question was whether anything should be added, discarded, split, merged, reordered or moved. DESIGN_DECISIONS.md was treated as binding.

What was read:
- Skeleton: every heading.
- In full: the Preface (91–187); every chapter opener and guide box; the Part intros; the "Optional extensions" overview (4490–4505); Appendix C (7277–7360); the Appendix B opener and table; E5.3 (5812–5857).
- With long lines truncated by `cut`: 4.4, 6.1, 7.4, 8.2, 8.5, 9.1 and 9.3.
- Openers and guide boxes of all eight extensions; E3.1–E3.2.
- Key takeaways of every chapter and of E1–E7.
- Paragraph starts only: Ch 2 (plus the Algorithm 2.1 stop test and the openings of Proposition 2.4 and Theory 2.9), 3.4, Ch 5, E4 and E5.
- One scripted pass listing every link from one extension to another (4507–6552).
- **Limit:** inside the extensions, split, merge and reorder were judged from headings, openers, guide boxes and takeaways only. Most extension bodies were not read in full.

#### Verdict by operation

| Operation | Major | Minor | Notes |
|---|---|---|---|
| Add a substantial topic | 0 | 0 | No main-line prerequisite is missing (see "Checked and fine") |
| Discard a section or block | 0 | 0 | No block was found that serves no part of the argument. Main line: from what was read. Extensions: from openers and takeaways |
| Split a section or chapter | 0 | 0 | |
| Merge sections | 0 | 0 | The tables in 7.4, 8.2, 8.5 and 9.3 compare along different axes, so they are not redundant |
| Reorder sections or chapters | 0 | 0 | Judged at the level of headings, openers and the dependencies that were checked (Ch 2, Ch 6, Ch 8). No dependency runs backwards |
| Move a section or paragraph | 0 | 0 | Moving the TBA paragraph from E5.3 to E8.5 was considered and kept only as an alternative fix in S1 |
| Frame or connection fixes found on the way | 0 | 2 | S1: E5 and E7 use E8 without declaring it. S2: Chapter 9's last guide question is answered only by a pointer |

**Major candidates: none.** No Part, chapter or section-level change is warranted.

---

##### [S1] E5 and E7 use E8 material, but neither guide box declares E8
- Location:
  - E5.3, line 5838: "**Trajectory balance instead of ratios.** Trajectory balance needs no ratio".
  - E7.3, line 6247: "a tilt of a diffusion policy can also be fitted by a GFlowNet objective". Also E7's takeaway at 6268 and guide question 4 at 6087 ("how do maximum-entropy and GFlowNet targets fit in?").
  - E5's guide-box prerequisites at 5590; E7's at 6089.
- Dimension: 2 chapter frame / 3 connections
- Severity proposal: Minor
- Problem:
  - DESIGN §2 says "Each extension's guide box lists its full prerequisites", and §3 says it lists "every section the text really uses".
  - **E5.** The 5838 paragraph argues from properties of trajectory balance: "its residual is zero on every path at the target law", and paths may come "from any sampler with full support". It then presents TBA as a learner that minimizes that loss. Trajectory balance is developed only in E8.3, which comes after E5. E5's guide box names E4 and main-line sections, but not E8.
  - **E7.** Its guide box likewise omits E8, although one of its four guide questions is partly answered by E8.
  - The overview (4492) allows "optional cross-references in their text". Most links between extensions are one-sentence pointers of that kind. The scripted pass found 21 directed pairs, for example E1→E3.4, E3→E6, E4→E5.4, E6→Remark E7.1 and E5→E8.5 at 5923, and those are fine.
  - 5838 is a paragraph whose argument rests on an undefined loss, and E7's guide question depends on E8. Those two are uses, not pointers.
- Fix (primary; no text moves):
  - Add to E5's guide-box prerequisites: "[Section E8.3](#extension-gflownets-3) (trajectory balance), optional, for the paragraph on trajectory balance in E5.3".
  - Add to E7's guide-box prerequisites: "[Extension E8](#extension-gflownets), optional, for the GFlowNet remark of E7.3".
  - Effort: about 5 minutes.
  - Alternative: move TBA's description to E8.5's "GFlowNets for language models" paragraph, and leave a one-sentence pointer in E5.3. This is not recommended as the primary fix. Figure 9.5 places TBA in the sequence-policy lineage (RLHF → TBA), and the paragraph compares TBA with Online DPO and Dr. GRPO, so it belongs in E5's context. DESIGN §4 wants a pointer where an idea is borrowed.
  - Optional consistency fix: the overview bullets for E4 and E8 name their links to E2.1 and E2.3, but the bullets for E3 (4496) and E6 (4499) do not name theirs. E3's guide box declares E2.3 (UCB, 4877); E6's declares E2.1 (step 4 of Algorithm E6.1, 5976). Appending these clauses would make the bullets uniform.
- Why it matters: The guide box is the reader's contract for an optional extension. Without these entries, a reader who follows E4 → E5 meets a GFlowNet loss that has not been defined.
- Evidence of search:
  - `grep -n -i 'trajectory balance'`: the only prose hit before E8 is 5838. The other hits are the Chapter 9 lineage figures (4349, 4405–4416).
  - Links from E5 into E8: 5838 (E8.3) and 5923 (an E8.5 pointer). Line 5854 in E5.3 has no E8 dependency (checked by reading 5812–5857).

##### [S2] Chapter 9's fourth guide question is answered only by a pointer to Appendix C.1, which covers only part of it
- Location: Chapter 9 guide box, line 4214: "How should a combination of choices that no method occupies be checked before it is trusted as a design?" The answer is at 9.3, line 4471: "Combinations of column entries that no row occupies are candidate designs, and each should be audited with the six checks". Takeaway 4 says the same.
- Dimension: 2 chapter frame
- Severity proposal: Minor (a one-sentence fix; a Chapter 9 reviewer may already have it)
- Problem:
  - The six checks of C.1 (7283–7304: data source, frozen quantities, gradients, schedule, fitting versus evidence, remaining approximation) audit what one update does.
  - Trusting a new design also needs the evaluation protocol of C.4. C.4 draws this line itself: "The audit of C.1 ... concern[s] what one update does. Evaluation asks how well the resulting policy acts."
  - A reader of Chapter 9 therefore gets a pointer rather than an answer, and the pointer covers half of it.
- Fix: Keep C.1 in the appendix; the layout is decided (DESIGN §2). Replace the sentence at 4471 with: "Combinations of column entries that no row occupies are candidate designs. Before one is trusted, audit each update with the six questions of [Appendix C.1](#appendix-c-1) (data source, frozen quantities, gradients, schedule, fitting versus evidence, remaining approximation), and compare it with existing methods under the evaluation protocol of [Appendix C.4](#sec-9-5)." Adjust takeaway 4 to match.
- Why it matters: DESIGN §3 requires every guide-box question to be answered in the text. This is the only Chapter 9 question whose answer lies entirely in an appendix.

---

#### Challenges to decisions

None. Two decided items were considered, and in both cases the decision holds up:
- **Exploration only in optional E2.3.** The main line covers ε-greedy (3.3, line 1219), coverage (3.4), entropy and noise as exploration (7.4 table), and points to E2 from 3.4's close (1378) and from the end of 8.2 (3843). The main line's question is whether evidence exists for an update (coverage), and that is treated there. Directed exploration is a separate subject, and regret theory is out of scope.
- **8.2 relies on Proposition 8.10, which sits in 8.3.** This is kept on purpose (DESIGN §5). 8.2 states the result in words where it uses it (3742).

#### Checked and fine

Notation: (F) = read in full; (C) = read with long lines truncated; (O) = from headings, openers, guide boxes and takeaways only.

- (O) **Three Parts plus synthesis plus extensions.** Each Part intro states what the next Part inherits. Part III's intro previews its three update routes (score-function, pathwise, target-fitting), which match Chapters 5–6, 7 and 8.
- (O, plus targeted reads) **Ch 2 order.**
  - 2.3 names policy evaluation, PI and VI, and points to their boxes.
  - Algorithm 2.1 sits in 2.4 because its stop test is justified "By Corollary 2.8" (line 713).
  - Theory 2.9 sits in 2.4 because its setting uses Proposition 2.7, and Proposition 2.4's "Idea" says the full proof is inside Theory 2.9.
  - Moving either one back would break that dependency.
- (O) **3.4 in Ch 3.** It runs 82 lines up to the takeaways. Its route (b) needs Q-learning from 3.3. The guide boxes of Ch 4, Ch 7 and Ch 9 list it as a prerequisite. Its placement is decided (DESIGN §2).
- (C) **4.4 as Part II's last section** (17 lines plus Example B). It hands the continuous-action bottleneck forward, and Example B is introduced where that problem first appears.
- (O) **Order 5.1 → 5.4.** Remark 5.7 (state weighting) at the end of 5.4 is right: it is stated for losses that use GAE's \(\widehat A_{t,k}\), and 5.1 points forward to it (1924).
- (C) **6.1 placement** (71 lines). 6.3 (Proposition 6.12) and SAC in 7.3 use the tilt before Ch 8, so it cannot move to Ch 8. The guide boxes of Ch 7, Ch 8, E4, E5, E7 and E8 cite it. Its own skip note for a first reading handles the fact that 6.2, 6.4 and 6.5 need only Definition 6.1.
- (O) **Order 6.2 → 6.5.** The measure comes first, then its effect on return, then NPG, then TRPO (which uses 6.2 and 6.3), then PPO.
- (C) **7.4** (14 lines to the takeaways). This is the first point where both gradient routes exist. Its table (what the critic must supply) does not duplicate 8.2's (what the actor family must offer) or 9.3's (loop stages).
- (C) **8.2** (111 lines). The policy-families and optimizer-interfaces block is the natural home of the projection line. E6, E7 and the couplings in 9.3 cite it.
- (C) **8.5 and 9.3.** Their tables index methods by different axes: the ingredients of Eq. (8.1) versus the loop stages and data regime. The extension rows are decided. No merge.
- (C) **9.1** (16 lines). A summary table of results proved in the chapters belongs in the synthesis.
- (C) **9.3 data regimes** as the synthesis home of the regime table. This is decided (DESIGN §2).
- (O) **E2 pairs offline RL with exploration.** The opener (4650) frames the two as converse coverage problems. The pairing is decided.
- (F) **E3.2** (14 lines). It is a roadmap table that organizes E3.3–E3.4. Merging it into E3.1 would bury the roadmap.
- (O) **E4/E5 split; E5.4 stays in E5.**
  - E4.2 glosses best-of-n in place (5352: "choosing the output with the highest proxy score ... which best-of-n exhibits directly").
  - E5.4 uses E5.1's utility \(u\) (5862).
  - E5.3 links pass@K to E5.4's best-of-K (5844).
  - Moving E5.4 into E4 would create new forward references.
- (O) **KL-estimator material** is stated once with pointers: the table in E4's shared setup, Proposition E5.3 in E5.1, and the derivations in B.9.
- (O) The "Value-based routes" paragraph closing E4.3 (5551) is one paragraph with pointers. Not a misplaced section.
- (F, C) **Appendices.** In Appendix B (opener table), each subsection supports one named section. Appendix C (C.1–C.4) holds checklists and protocols that belong outside the chapters, and C.4 holds evaluation by decision.
- (O) **No substantial topic to add.** Each candidate below is either present or out of scope:
  - exploration basics: present (1219);
  - behavior cloning: present (4068, 4105);
  - planning and MCTS: present (E3);
  - POMDPs, MARL and HRL: out of scope per the Preface; IL beyond BC, OPE, regret and the math primer: out of scope per DESIGN §1;
  - constrained or safe RL: not a prerequisite for the main line, not proposed.

#### What works well

- **The bottleneck chain is the real skeleton.** Each chapter opener names the limitation it inherits, and the hand-offs are explicit: 4.4 → Ch 5, the end of Ch 5 → Ch 6, and the openers of Ch 7 and Ch 8.
- **Chapter 8 is organized around Eq. (8.1).** 8.1 covers the target line and 8.2 the projection line, then MPO and AWR use both, and 8.5 tabulates everything. The structure makes the chapter's thesis visible.
- **Guide boxes go down to the section, including optional uses.** Examples are "needed only for step 4" in E6 and "for the table of 8.5" in Ch 8. The two gaps in S1 are exceptions to an otherwise careful practice.
- **The synthesis chapter does work, not just recap.** Its guarantees table names what practice gives up, and its regime table gives one taxonomy for every card's "Data" field.
