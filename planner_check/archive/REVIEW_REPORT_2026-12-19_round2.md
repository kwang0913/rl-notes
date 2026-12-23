# Review report: `reinforcement_learning_foundations_and_evolution.md`

Reviewed 2026-12-19 against `planner_check/DESIGN_DECISIONS.md`. The findings were drafted without the archived previous report (`planner_check/archive/REVIEW_REPORT_2026-12-19_round1.md`) and then checked against it and against the previous revision commit (6acc98c). Section 6 lists where they touch that round's changes; three proposals were revised so that none undoes a change the previous round made on purpose.

**How the review was done.**
- **Reading.** Every line of the 8,279-line source was read by one of twelve slice reviewers: front matter + Ch 1–2, Ch 3–4, Ch 5, Ch 6, Ch 7, Ch 8, Ch 9 + E1, E2–E3, E4, E5, E6–E8, and the Appendices.
- **Cross-cutting passes.** A main-line and connections reviewer read every opener, guide box, takeaway list and Further-reading list, plus the Ch 8 frame and Section 9.3. It also grep-checked every thread listed in DESIGN §4. A references reviewer audited all 181 entries and all 407 in-text labels, and checked 15 claims about 2023–2026 work against the papers.
- **Mathematics.** Reviewers re-derived the derivations and worked numbers, and checked doubtful ones in Python. I re-ran the Major finding myself by exact enumeration.
- **Scripts.** `fullcheck.py` reports 615 anchors, 2,357 links, 0 broken, 0 uncited of 181 references, and 0 unreferenced of 57 equation tags. `labelcheck.py` reports 0 mismatches. `katex_check.js` reports 5,058 spans and 0 errors.
- **Layout.** I scanned all 209 PDF pages: page contact sheets, an unclipped text-overflow scan, a check for unrendered TeX, and close views of every page with a large gap.

Line numbers below ("md N") refer to the Markdown source as reviewed. Two edits were made afterwards: the Part I page break (m42) and the deletion of the companion-notes sentence at the head of the References. To find a line in the current file: md 1–253 unchanged; md 254–7548 → add 5; md 7549–7550 no longer exist; md 7551 and above → add 3.

---

## 1. Verdict

**A major revision is needed: yes, but only in the narrow sense of this report's definition, and not a structural one.** One mathematical error counts as Major (M1). E5.1 states that dividing GRPO's centered scores by the group standard deviation "acts as a per-prompt rescaling of the step". That is true only for binary utilities. E5 explicitly allows reward-model scores, and with graded scores the expected update changes direction *within* a prompt. The key takeaway repeats the claim.

Nothing else meets the Major bar:
- the Part/chapter structure is sound;
- the bottleneck chain carries from Chapter 1 to Chapter 8 at every boundary;
- Chapter 8 is organized section by section around Eq. (8.1);
- the extensions are truly optional;
- every other re-derived result is correct.

The next round should therefore be a **targeted correction round, not a rewrite**. Fix M1, which takes two sentences plus one takeaway. Then work through the ranked Minor list. Its top tier is precision: missing hypotheses, a few mis-scoped claims, and four framing sentences that misplace SAC's and AWR's tilt anchor. After that come prerequisite and takeaway fixes, missing cross-links, Appendix A rows, reference-format consistency, and five layout gaps. One decision is challenged: the stated reason for keeping \(A^*\) in Section 2.1 (C1). Once M1 is fixed, the notes are ready to distribute; the Minor fixes improve them but do not block distribution.

---

## 2. Checks per dimension

| # | Dimension | Status | Evidence |
|---|---|---|---|
| 1 | Main line and organization | **Partly met** | **Chain:** each opener picks up the previous close: md 264→432, 924→955, 1418→1443, 1787→1811, 2368→2384, 3016→3045, 3566→3582. The Preface list (md 113–119) and the map labels match the openers. **Placement:** 3.4, 4.4, A2C, compatible FA and Ch 9 sit in the right Part. **Ch 8:** each section names the line and the ingredients of Eq. (8.1) it instantiates (md 3630, 3824, 4008, 4067, 4182), and 8.5 lists the departures. **Extensions:** every main-text link into an extension is a labelled optional pointer or an 8.5 table row; no main-line argument depends on one. The extensions list (md 4611–4622) matches every extension's guide box. **Gaps:** four framing sentences misplace the tilt anchor (m1); three hand-offs are missing: 4.4→Ch 5, the Part III intro, Ch 8→Ch 9 (m25); one map arrow, E2→E3, contradicts its own rule (m41). |
| 2 | Consistency within chapters | **Partly met** | **Frame present:** every chapter and extension has an opener, a guide box with questions, prerequisites and loop stages, Key takeaways and Further reading. All 25 cards have all six fields. All 24 Theory blocks have Setting/Claim/Why it matters/Proof. Cited algorithm steps exist and say what is claimed. **Gaps:** two guide questions are not answered (baseline "why", process rewards "how"; m27). Prerequisite lists miss sections the text uses in Ch 5, 7, 9 and E2, E3, E4, E7 (m28). Takeaways are stronger than the text in Ch 6, 7, E4, E5, E6 (m29, M1). RLHF has no card, Algorithm E4.1 is never cited, the MC card has no box, and Theory E2.2 has an extra field (m30). |
| 3 | Connections across sections | **Partly met** | **In place:** every DESIGN §4 thread reaches its hub. The tilt is proved once (Eq. (6.2)) and every reuse points to it. Coverage, maximization bias, the deadly triad and V-trace are pointer-only. **Exception:** 6.4 (TRPO) never points to Theory 8.3. **Missing (verified by grep):** 17 further links (m35). **Full restatements:** three (m36). |
| 4 | Main-line focus | **Met** | No color-only comparisons with other fields, no publication history. Benchmark sentences (md 1760, 3175, 3537, 4746–4748) are scoped as the authors' evidence and each serves a mechanism or a lineage edge. Variants are named only where later used or listed in the lineage. |
| 5 | First-time reader | **Partly met** | Chapters define terms at first use (bootstrapping, greedy, GLIE, stitching, expectile, ply…). **Gaps:** some terms are used before they are defined: the soft Bellman operator, the distributional optimality operator, "sample Wasserstein loss", ∘, SGD, "external timeout" (m31). The Preface bottleneck list uses undefined jargon, and the reading route points newcomers to Eq. (8.1) before its ingredients exist (m26). One ambiguous "so does" (m6). E7.3 leaves its routes and then returns to them (m32). |
| 6 | Mathematics | **Partly met** | **Re-derived and correct:** Ch 2's contraction, PI and approximate-PI bounds; TD(λ) identities; Theory 3.6; linear-TD constants (\(1/\sqrt{1-\gamma^2}\), \(\mathbf K=2\gamma-1\)); the PG theorem and Example A partials; GAE identities; the performance difference; Eq. (6.6) on 3,000 random MDPs; NPG = PMD with \(\eta_k=(1-\gamma)/\alpha\); the PPO case analysis; DPG; soft Bellman and Prop 7.4–7.5; the tanh Jacobian; the temperature-loss sign; Theory 8.2 (i)–(iv); Prop 8.4 exponents; the MPO dual; AWR; the C51 projection; the quantile loss; the simulation lemma; expectile limits; DPO and the \(Z_r\) cancellation; best-of-n KL; Prop E5.2; the k1/k2/k3 gradients; Theory E8.5; TB-as-REINFORCE; all of B.1–B.10; every worked number and figure script. **One error:** M1. **Missing hypotheses:** m3–m5, m14, m15. **Wrong reasons for correct results:** m8, m9. **Missing short proofs:** m23. **Notation:** Appendix A misses about a dozen overloaded symbols (m37). **Typesetting:** KaTeX 0 errors; no display overflows the page (dimension 9). |
| 7 | Figures, tables, lineage | **Partly met** | **Scripts match:** every figure checked against its `figures/src` script (Figs 1.1–1.2, 3.1, 4.1, 5.1, 6.1–6.2, 7.1–7.2, 8.1, E2.1, E3.1, E4.2, E5.1, E7.1, E8.1). **Lineage:** all 75 lineage nodes are treated in the text, each node year matches its reference entry, and repeated nodes are named in their captions. **Gaps:** one solid edge carries a borrowed-component label (DQN→DDPG); the Fig 9.6 caption leaves PlaNet unclassified; the map arrow E2→E3 (m41); the 8.5 table puts MPO's projection budget in the \(\eta_k\) column (m11); the E5.2 table's DAPO and GSPO cells (m19, m20); a wrong causal clause in the Fig 6.2 caption (m9); year labels for IQL and Dreamer (m39). |
| 8 | External claims and references | **Partly met** | **Verified:** 15 claims about 2023–2026 work match their sources, with no wrong attribution. All 135 arXiv IDs resolve to the cited title. All 407 in-text labels match their entries. The "et al." rule and the a/b suffixes are exact. Preprints are marked. **Overstated or misattributed:** six claims, among them the DreamerV1 continuation head, Cui et al.'s entropy law without its scope, Yao et al. "slightly", and E4 findings stated as fact (m38). **Format:** six entries break the venue-year convention (m39); initials, page ranges, PMLR volumes, issue numbers, RSS and workshop styles and missing links are inconsistent (m40). |
| 9 | Layout (209-page PDF) | **Partly met** | **Clean:** 0 KaTeX errors; no unrendered TeX in the PDF text; no glyph beyond the right margin on any page (unclipped text scan); every mermaid diagram legible at print size, including the lineage figures (pp. 104–110) and the conceptual map (p. 4). Long tables (Notation, 8.5, 9.1, 9.3, C.2) repeat their header across pages. **Gaps:** half-page blanks on pp. 106, 108, 110, 138, 145; the last row of the 9.3 method table orphaned on p. 114; Part I not starting a page (p. 7); punctuation at the start of a line after inline math (pp. 51, 185) (m42). **Note:** DESIGN §1 says 202 pages; the PDF beside the notes has 209. |

---

## 3. Findings

### 3.1 Major

**M1. Dividing by the group standard deviation is a per-prompt rescaling only for binary scores** (dimension 6; E5.1, E5.2, E5 takeaways)

- **Location.**
  - E5.1, md 5826: "Dividing by \(s_{u,i}\), which does depend on the scored output, is not covered by this argument; it acts as a per-prompt rescaling of the step."
  - E5.2, md 5921: "the division by the standard deviation reweights prompts and produces a difficulty bias".
  - Key takeaway, md 6121: "The divisions by length and by standard deviation are biases: they reweight tokens by \(1/T\) and prompts by difficulty."
- **Problem.** E5's own setup (md 5790) allows "a reward-model score \(r_\varphi(x_i,z_{i,g})\) or a verifier's verdict". The claim holds only for verdicts.
  - **Binary scores.** Given the number of correct outputs, the centered update's conditional mean is a positive multiple of \(\nabla p\). Standardizing therefore only rescales each prompt's expected step.
  - **Graded scores.** The standardized weight \((u-\bar u)/s\) is a nonlinear function of the scores. At \(M=2\) it is just \(\operatorname{sign}(u_1-u_2)\), a rank transform.
  - **Exact enumeration** (verified for this report). Three outputs with \(u\in\{0,1,10\}\), a uniform softmax, and \(M=2\) give the expected standardized update \((-0.444,\,0,\,0.444)\). The true gradient is \(\propto(-11,-8,19)\). The \(u=1\) output gets no push, although the true gradient lowers it. The cosine with the true gradient is 0.91 at \(M=2\), 0.95 at \(M=3\) and 0.98 at \(M=4\).
  - **Binary check.** For binary scores the same enumeration gives an exact positive multiple of the true gradient at every \(M\) (ratios 2, 4.24 and 6.48 at \(M=2,3,4\) for a four-output example). Theory E5.5 is correctly scoped to binary utilities in its *Setting*; the defect is the three unscoped sentences above.
- **Why it matters.** E5 teaches which GRPO choices are biases and why. A reader who trains on reward-model scores, the RLHF setting of E4, would conclude that standardization only reweights prompts. In fact it also changes which outputs are pushed up within a prompt.
- **Proposed change.**
  - md 5826, replace the last sentence: "Dividing by \(s_{u,i}\), which depends on every score in the group, is not covered by this argument. For binary utilities \(s_{u,i}\) is a function of the number of correct outputs alone, so each prompt's expected step stays a positive multiple of its gradient and the effect is the reweighting of prompts in [Theory E5.5](#theory-e3-10); for graded scores, such as a reward model's, it also changes the direction within a prompt, because an output's expected weight becomes a nonlinear function of its score (at \(M=2\) the relative score is the sign of \(u_{i,1}-u_{i,2}\))."
  - md 5921: "…and the division by the standard deviation reweights prompts, producing a difficulty bias (and, for graded scores, also distorts the direction within a prompt)."
  - md 6121: "…they reweight tokens by \(1/T\) and, for binary scores, prompts by difficulty; for graded scores the standard deviation also changes the direction within a prompt."

### 3.2 Minor

The findings are ranked by importance in six tiers. Exact replacement text is given where the fix is a sentence.

#### Tier 1: precision of claims and mathematics

**m1. Four framing sentences misplace the anchor of the tilt (SAC, AWR)** (dimensions 1, 5, 6)
- **Location.**
  - Preface, md 148: "Policy iteration, the natural policy gradient, TRPO, PPO, MPO, and SAC are limits, instances, or approximations of one improvement step: the greedy step of policy iteration, softened by a KL penalty that keeps the new policy close to the old one."
  - Part III intro, md 1805: "an exponential tilt of the old policy ([Section 6.1]) … MPO and AWR".
  - Ch 8 opener, md 3582: "constructing an ideal improved distribution (an exponential tilt of the old policy)".
  - 8.1, md 3630: "…policy iteration, natural-gradient methods, TRPO, PPO, and SAC as separate designs, but each realizes or approximates one update rule…", that is, PMD.
- **Problem.** SAC has no proximal term. Its target is the tilt of a *fixed uniform reference*: Prop 8.4 with \(\eta_k=0\) (md 3793), and the 8.5 SAC row "Proximal: None" (md 4253). AWR tilts the behavior policy (md 3819, 4169, 4255). Definition 8.5 then teaches that a regularizer and a proximal term differ in exactly this way. The design keeps SAC inside the PMD thread (DESIGN §4), and that is right, but as the fixed-reference variant.
- **Why it matters.** These are the reader's first and recurring statements of the central thread. They install the very confusion that Definition 8.5 and Ch 8's second guide question must later undo. One reviewer rated this Major. It is Minor here because the fix is four sentences and Chapter 8's body states the distinction correctly.
- **Proposed change.**
  - md 148: "Policy iteration, the natural policy gradient, TRPO, PPO, and MPO are limits, instances, or approximations of one improvement step: the greedy step of policy iteration, softened by a KL penalty that keeps the new policy close to the old one. SAC softens the greedy step by a KL penalty toward a fixed uniform reference instead (its entropy bonus); the generic step of Chapter 8 covers both."
  - md 1805: "an exponential tilt of a reference policy (the old actor in MPO, the behavior policy in AWR)".
  - md 3582: "constructing an ideal improved distribution (an exponential tilt of the old policy or of a fixed reference)".
  - md 3630: "…present policy iteration, natural-gradient methods, TRPO and PPO as separate designs, but each realizes or approximates one update rule, previewed in [Section 6.1](#pmd-tilt-preview) and stated, for the natural gradient, in [Section 6.3](#pmd-tilt-step); SAC realizes its fixed-reference variant ([Proposition 8.4](#prop-8-6) with \(\eta_k=0\))."

**m2. Expected SARSA also queries actions by route (c)** (dimensions 3, 5, 6; 3.4)
- **Location.** md 1361: "One-step Q-learning and Expected SARSA use route (b) for their targets, and the maximization in Q-learning also queries actions by route (c)". Takeaway md 1428: "…a queried action (the maximization inside the Q-learning target; relies on generalization, so needs coverage)."
- **Problem.** Route (c) is defined as evaluating a learned function at an action not stored with that state. Expected SARSA's continuation \(\sum_{a'}\pi(a'\mid s')\widehat Q(s',a')\) evaluates \(\widehat Q\) at every action \(\pi\) takes at \(s'\); unless \(\pi=\mu\), the data do not contain those actions. The notes themselves call SAC's target "a sampled Expected SARSA continuation" (md 3455), and the definition's own example of route (c) is "an action proposed by a learned actor".
- **Why it matters.** The takeaway teaches that off-policy Expected SARSA, on which SAC and MPO build, needs no coverage.
- **Proposed change.**
  - md 1361: "One-step Q-learning and Expected SARSA use route (b) for their targets, and both also query next actions by route (c): Q-learning at the maximizing action, Expected SARSA at every action that \(\pi\) takes at \(s'\) (only with \(\pi=\mu\) are these actions the data contain). This is why replay still needs coverage ([Section 4.2](#sec-4-2))."
  - md 1428: "…or a queried action (the next actions inside those targets, maximized or averaged under \(\pi\); relies on generalization, so needs coverage)."

**m3. Proposition 6.2 needs \(\mathbb E_{q^*}|U|<\infty\) for densities** (dimension 6; 6.1)
- **Location.** md 2437: "Assume \(Z\) is finite and positive; for finite actions and finite utilities this holds automatically."
- **Problem.** For densities, a finite \(Z\) is not enough. Take \(q_{\mathrm{ref}}(a)=c\,e^{-a}/(1+a)^2\) on \([0,\infty)\), \(U(a)=a\), \(\eta=1\).
  - Then \(Z=c<\infty\) and \(q^*=(1+a)^{-2}\).
  - But \(\mathbb E_{q^*}[U]=\infty\), so the objective at \(q^*\) is \(\infty-\infty\).
  - The supremum \(\eta\log Z\) is approached but not attained, so "unique maximizer" fails.
  SAC, MPO and AWR reuse this proposition for continuous actions.
- **Proposed change.** "Assume \(Z\) is finite and positive and \(\mathbb E_{q^*}[|U|]\) is finite; for finite actions and finite utilities both hold automatically."

**m4. Linear-TD convergence omits Tsitsiklis–Van Roy's step-size conditions** (dimensions 6, 8; 4.1, B.1, 9.1)
- **Location.** md 1551: "TD converges almost surely under Robbins–Monro step sizes ([Tsitsiklis and Van Roy, 1997])". The same wording is at md 6910 (B.1 step 3) and in the 9.1 row at md 4336.
- **Problem.** The cited theorem also requires the step sizes to be positive, nonincreasing and predetermined (their Assumption 4). The claim is stronger than its citation.
- **Proposed change.** "TD converges almost surely when the step sizes are positive, nonincreasing, fixed in advance, and satisfy the Robbins–Monro conditions ([Tsitsiklis and Van Roy, 1997](#ref-tsitsiklis-1997))". Mirror this in B.1 step 3 and the 9.1 row ("…; nonincreasing Robbins–Monro steps").

**m5. Occupancy-sampling claims need their condition** (dimension 6; 6.2, Algorithm 6.1, B.4.5)
- **Location.**
  - md 2529: "The batch mean of \(\rho\,\widehat A\) over stored steps, [Eq. (6.4)] below, estimates the expectation in this display".
  - Algorithm 6.1 step 1.2, md 2778: "With states drawn from the occupancy, for example by ending each rollout with probability \(1-\gamma\) after every step…, \(\widehat g_k\) estimates \((1-\gamma)\nabla J(\theta_k)\)", together with step 1.1, "collect a batch of \(B\) decision steps".
- **Problem.**
  - (a) md 2529 holds only when the stored states are drawn from \(\omega^\pi_\gamma\). Two paragraphs later (md 2578), and in Remark 5.7 and B.4, the notes say the practical losses average stored steps equally, which is a different weighting.
  - (b) In an episodic task, \(\omega^\pi_\gamma\) puts mass on the absorbing terminal state (md 1875). If the \(B\) items are *decision* steps, terminal draws are discarded, and the batch mean estimates \((1-\gamma)\nabla J/(1-\omega(\text{terminal}))\). In Example A that is a factor 1/0.145 ≈ 6.9. The "(1−γ) times the NPG step" statement of step 1.5 and B.4.5 holds only if terminal draws count as zero-score batch items, or for continuing tasks.
- **Proposed change.**
  - md 2529: "When the stored states are drawn from \(\omega_\gamma^\pi\) (step 1.2 of [Algorithm 6.1](#alg-6-1)), the batch mean of \(\rho\,\widehat A\), [Eq. (6.4)](#eq-6-4) below, estimates the expectation in this display; …"
  - md 2778, after "…after every step ([Definition 5.1](#def-5-1))": "and counting a draw that lands in the terminal state as a batch item with zero score".

**m6. Two precision slips in SAC (Section 7.3)** (dimensions 5, 6)
- **Location and problem.**
  - Prop 7.5, md 3403: "…meets the premise with margin \(\alpha_{\mathrm{ent}}D_{\mathrm{KL}}(\pi_k\|\pi_{\mathrm{soft},k})\ge0\), and so does any fitted actor whose objective does not fall below that of \(\pi_k\) at any state." "So does" reads as "with that same margin". A fitted actor meets the premise only with some margin \(\ge0\).
  - 7.3.3, md 3455: "If \(\pi_k\) were the soft target of a single critic \(Q_{\phi_k}\), …this mean [is] the soft value…". The mean is over the bracket of Eq. (7.6), which contains the *target* critics' minimum, not \(Q_{\phi_k}\).
- **Proposed change.**
  - md 3403: "…\(\ge0\). A fitted actor \(\pi'\) also meets the premise if, at every state, its objective \(\mathbb E_{A\sim\pi'}[Q^{\pi_k}_{\mathrm{soft}}(s,A)-\alpha_{\mathrm{ent}}\log\pi'(A\mid s)]\) is at least \(V^{\pi_k}_{\mathrm{soft}}(s)\); its margin may be zero."
  - md 3455: "If the minimum were replaced by a single critic \(Q\) and \(\pi_k\) were the soft target of that \(Q\), [Proposition 7.4](#prop-7-4) would make this mean the soft value \(\alpha_{\mathrm{ent}}\log\int_{\mathcal A}e^{Q(s',a')/\alpha_{\mathrm{ent}}}da'\)…".

**m7. "Unbiased" at \(\lambda=1\) means gradient-unbiased, not advantage-unbiased** (dimensions 5, 6; 5.4)
- **Location.** md 2210: "the Monte Carlo return minus the baseline \(V_{\phi_k}(s_t)\), unbiased because the critic then enters only as a baseline". GAE card, md 2196: "biased unless \(\lambda=1\)…".
- **Problem.** The conditional mean is \(Q^{\pi_k}-V_{\phi_k}\ne A^{\pi_k}\). Only the policy gradient is unbiased (Prop 5.3), whereas Theory 5.6 (md 2303) uses "unbiased" for the advantage.
- **Proposed change.**
  - md 2210: "…the Monte Carlo return minus the baseline \(V_{\phi_k}(s_t)\). Its conditional mean \(Q^{\pi_k}(s_t,a_t)-V_{\phi_k}(s_t)\) differs from the advantage only by a state-dependent term, so the policy-gradient estimate stays unbiased ([Proposition 5.3](#prop-5-4)), but high in variance."
  - Card: "gradient biased unless".

**m8. Wrong reason given for the bias of every-visit Monte Carlo** (dimension 6; 3.1)
- **Location.** md 995: "those samples are dependent, so the average is biased for finitely many episodes but still consistent."
- **Problem.** Each every-visit return is unbiased, by the strong Markov property. The bias comes from the random visit count being correlated with the returns, which makes the estimate a ratio of sums. Example: a self-loop with probability \(p=0.5\), reward 1 per loop and \(\gamma=1\) has \(V=1\). The one-episode every-visit mean is \(V/2=0.5\); first-visit gives 1.0.
- **Proposed change.** "…each such return is unbiased, but the number of visits per episode is random and correlated with the returns, so the pooled average, a ratio of sums, is biased for finitely many episodes but still consistent."

**m9. The Fig 6.2 caption gives the wrong mechanism** (dimension 7; 6.5)
- **Location.** md 2942: "on the unfavorable side the gradient is kept, so clipping does not force \(\rho\) back inside the interval".
- **Problem.** On the unfavorable side, the kept gradient does push \(\rho\) toward the interval. Nothing pulls \(\rho\) back because of the *flat* region on the favorable side, as Example 6.15 (md 2952) says correctly.
- **Proposed change.** "…beyond its favorable threshold the objective is flat and gives no gradient, so nothing pulls \(\rho\) back toward the interval from \(1-\epsilon_{\mathrm{clip}}\) to \(1+\epsilon_{\mathrm{clip}}\); on the unfavorable side the ordinary gradient is kept."

**m10. The MPO card and "Relation to REPS" call MPO's constraint per-state** (dimensions 2, 8; 8.3)
- **Location.**
  - md 3946: REPS "bounds the KL divergence of the joint state–action distribution, not of the policy at each state".
  - md 3956: "the E-step is its per-state counterpart".
  - md 3949: "two dual variables".
- **Problem.** Eq. (8.5) bounds \(\mathbb E_{S\sim\nu}D_{\mathrm{KL}}(q\|\pi_k)\) with one shared \(\eta\) (B.7 confirms this). Abdolmaleki et al. (2018a, §3) describe the difference from REPS as optimizing the conditional with \(\mu(s)\) fixed. Algorithm 8.1 step 1.5 itself uses separate mean and covariance multipliers.
- **Proposed change.**
  - md 3946: "…bounds the KL divergence of the joint state–action distribution, so its update also reweights states; MPO bounds only the conditional action distributions, averaged over replay states."
  - md 3956: "…the E-step is its counterpart for the conditional action distributions, with the state distribution held at \(\nu\)."
  - md 3949: "**Cost:** many action samples per state; a temperature plus projection multipliers (one each for mean and covariance when that budget is split)."

**m11. The 8.5 table puts MPO's projection budget in the proximal column and never names \(\nu\)** (dimensions 2, 7; 8.5)
- **Location.** MPO row, md 4254, column "Proximal control \(\eta_k\)": "Old-to-new projection budget: \(D_{\mathrm{KL}}(\pi_k\Vert\pi_\theta)\) at most \(\epsilon_{\mathrm{proj}}\)". Table lead, md 4243.
- **Problem.** The text puts \(\epsilon_{\mathrm{proj}}\) on the projection line: md 4067, and md 4270 in the departures list. The target-line budget is \(\epsilon_{\mathrm{KL}}\). The ingredient \(\nu\) of Eq. (8.1) appears in no row.
- **Proposed change.**
  - Proximal cell: "Target-to-old budget: \(D_{\mathrm{KL}}(q\Vert\pi_k)\) at most \(\epsilon_{\mathrm{KL}}\)".
  - Projection cell: "Weighted maximum likelihood, target-to-actor \(D_{\mathrm{KL}}(\widetilde\pi_{k+1}\Vert\pi_\theta)\), under an old-to-new budget \(D_{\mathrm{KL}}(\pi_k\Vert\pi_\theta)\le\epsilon_{\mathrm{proj}}\) (a departure, below)".
  - md 4243, add: "The state distribution \(\nu\) of each projection is the data the method trains on; [Section 8.2](#sec-8-1) lists it for the main-line methods and the data-regime table of [Section 9.3](#data-regimes) for all of them."

**m12. AlphaZero's target is said to *be* the rational reweighting** (dimension 8; 8.5)
- **Location.** md 4269: "So does AlphaZero's search target, which is the rational reweighting of Theory 8.3 rather than an exponential tilt."
- **Problem.** Remark E3.2 (md 5157) and the table row (md 4264) say "approximately solves", following Grill et al. (2020).
- **Proposed change.** "So does AlphaZero's search, whose visit distribution approximately solves the old-to-new problem of [Theory 8.3](#theory-8-5), a rational reweighting rather than an exponential tilt ([Remark E3.2](#rem-e2-2))."

**m13. The 9.1 policy-improvement row cites a proof line and blames the actor for evaluation error** (dimensions 2, 6)
- **Location.** md 4337: "\(V^{\pi'}\ge V^\pi\) at every state ([Eq. (2.6)])" and "an actor fitted on average over states may violate both".
- **Proposed change.**
  - Statement cell: "\(V^{\pi'}\ge V^\pi\) at every state ([Proposition 2.12](#prop-2-9); soft: [Proposition 7.5](#prop-7-5))".
  - Last cell: "Exact evaluation (a critic replaces \(Q^\pi\)) and statewise improvement (an actor fitted on average over states may violate it); [Appendix B.6](#appendix-b-6) bounds the resulting loss".

**m14. The proof of Proposition 3.4 covers only \(\lambda<1\), but \(\lambda=1\) is used** (dimension 6; 3.2)
- **Location.** Prop 3.4 and its proof, md 1160–1181. The \(\lambda=1\) case is used at md 1200, in Algorithm 3.2 and in E8.4 (md 6697).
- **Proposed change.**
  - Statement: insert "for \(0\le\lambda\le1\)".
  - Proof, before "Unrolling…": "For \(\lambda=1\), with \(g_t^{\lambda=1}:=g_t\) on a terminating episode, the last line holds directly because \(g_t=r_{t+1}+\gamma(1-d_{t+1})g_{t+1}\)."

**m15. State \(\gamma<1\) for the occupancy form of the PG theorem** (dimension 6; 5.1)
- **Location.** md 1928: "Its occupancy form, which also covers the infinite-horizon limit, is".
- **Problem.** At \(\gamma=1\), allowed for bounded episodes, \(\omega\)'s factor \(1-\gamma\) vanishes and Eq. (5.2) is undefined.
- **Proposed change.** "For \(\gamma<1\), its occupancy form, which also covers the infinite-horizon limit, is".

**m16. Remark 5.7 says Chapter 7's losses use advantage estimates** (dimension 6)
- **Location.** md 2353: "The practical losses of Chapter 6 and Chapter 7, which use advantage estimates such as \(\widehat A_{t,k}\), …".
- **Proposed change.** "…which weight actions by advantage estimates such as \(\widehat A_{t,k}\) ([Chapter 6](#sec-6)) or by a learned critic's action values ([Chapter 7](#sec-7)), …".

**m17. Theory 2.14's proof claims to use "only Lemma 2.6"** (dimension 6)
- **Location.** md 897: "it uses only [Lemma 2.6]. … let \(\pi^*\) be an optimal deterministic stationary policy ([Theory 2.9])".
- **Proposed change.** "…besides the monotonicity and constant shift of [Lemma 2.6](#lem-2-5a), it uses only the fixed points of [Proposition 2.7](#prop-2-6) and an optimal policy from [Theory 2.9](#theory-2-7)."

**m18. The batch-TD pointer overstates what Theory E3.1 covers** (dimension 6; 3.2)
- **Location.** md 1119: "the optional [Section E3.1] bound on errors of values computed in a learned model also describes this model-free estimate."
- **Problem.** Theory E3.1 assumes shared expected rewards (md 5025). Batch TD's maximum-likelihood model also estimates rewards, which adds \(\varepsilon_r/(1-\gamma)\).
- **Proposed change.** "…the optional [Section E3.1](#ext-models-1) bound covers the part of this estimate's error that comes from the estimated transitions; an estimated reward with sup-error \(\varepsilon_r\) adds at most \(\varepsilon_r/(1-\gamma)\)."

**m19. GSPO keeps the \(1/T\) token weighting that Theory E5.4 calls a length bias** (dimensions 3, 6, 7; E5.2)
- **Location.** The table cell at md 5976: "One term per output; standardized advantage". The GSPO paragraph at md 5992.
- **Problem.** \(\nabla_\theta\bar\rho=\bar\rho\,\tfrac1T\sum_t\nabla\log\pi_\theta(a_t\mid h_t)\), so each token of an unclipped output gets weight \(\widehat u/T\). That is exactly Theory E5.4's length weighting, and GSPO's own gradient (Zheng et al., §4.2) carries the \(1/|y_i|\) factor. Read next to Theory E5.4, the table suggests that GSPO avoids the bias.
- **Proposed change.**
  - Cell: "One term per output, whose gradient weights each token by \(\widehat u^{\mathrm{rel}}_{i,g}/T_{i,g}\) as GRPO's does; standardized advantage".
  - Append to md 5992: "Since \(\nabla_\theta\bar\rho_{i,g}=\bar\rho_{i,g}\tfrac1{T_{i,g}}\sum_t\nabla_\theta\log\pi_\theta(a_t\mid h_t)\), an unclipped output gives each of its tokens weight \(\bar\rho_{i,g}\widehat u^{\mathrm{rel}}_{i,g}/T_{i,g}\), the per-output length normalization of [Theory E5.4](#theory-e3-9), which GSPO therefore keeps."

**m20. DAPO averages over the tokens of each group, not of the batch** (dimensions 7, 8; E5.2)
- **Location.** md 5939: "average over all tokens in the batch rather than within each output ([Yu et al., 2025])". Table, md 5975: "Over all tokens of the batch".
- **Problem.** DAPO's Eq. (12) divides by \(\sum_{i=1}^G|o_i|\), the tokens of one group. The notes describe CISPO's identical choice correctly (md 5996).
- **Proposed change.**
  - md 5939: "…or average over all tokens of a group rather than within each output ([Yu et al., 2025](#ref-yu-2025-dapo)), which equalizes weights within each prompt's group (implementations often average over the whole batch)."
  - Table: "Over all tokens of the group".

**m21. Theory E4.8 and Proposition E4.5 look contradictory** (dimensions 3, 5; E4.3)
- **Location.** md 5654: "so at the infimum \(\beta\) does not bound the distance to \(\pi_{\mathrm{ref}}\)". Prop E4.5 bounds the KL of the optimum by \((r_{\max}-\mathbb E_{\mathrm{ref}}r)/\beta\).
- **Proposed change.** Append to E4.8's *Why it matters*: "This does not contradict [Proposition E4.5](#prop-e3-5): a deterministic label is a Bradley–Terry probability of \(1\), which needs \(r(x,z_w)-r(x,z_l)=\infty\), so the bounded-reward hypothesis fails and [Eq. (E4.4)](#eq-e3-4) is vacuous."

**m22. Compounding of reset tilts is never stated (iterative DPO, Kimi k1.5, ProRL)** (dimensions 3, 6; E4.3, E5.1, E5.3)
- **Location.**
  - md 5700: "With the SFT reference kept fixed, the same exact solve returns the same tilt \(\pi^*\) in every round."
  - Kimi paragraph, md 5959.
  - md 6040: "In the other direction, ProRL reports…".
- **Problem.** By the iterated form of 8.1 (md 3654), \(K\) exact rounds with resets give \(\pi_K\propto\pi_{\mathrm{ref}}e^{Kr/\beta}\), the fixed-reference optimum with weight \(\beta/K\). So the KL bound of Eq. (E4.4) grows linearly in \(K\), and the iterates concentrate on the top-reward outputs. Neither E4.3 nor E5 says this, and neither links Definition 8.5. ProRL's "fails at every tested \(K\)" is also what strong sharpening predicts when \(p\ll1/K\): at \(p=10^{-4}\) the base pass@256 is ≈0.025, while one exact tilt at \(\beta=0.1\) succeeds with probability ≈0.69.
- **Proposed change.**
  - After md 5700: "The two choices differ as a proximal term and a regularizer do ([Definition 8.5](#proximal-vs-regularizer)). With resets, \(K\) exact rounds give \(\pi_K\propto\pi_{\mathrm{ref}}e^{Kr/\beta}\), the fixed-reference optimum with weight \(\beta/K\): the bound [Eq. (E4.4)](#eq-e3-4) on the KL to the SFT model grows linearly in \(K\), and with a learned judge only the number of rounds limits the overoptimization of [Section E4.2](#ext-sequences-2)."
  - Append to md 5959: "Over iterations the anchors compound: by the iterated form of [Section 8.1](#sec-8-2), \(k\) exact steps give \(\pi_k\propto\pi_0e^{kr/\tau}\), a tilt of the initial model whose temperature \(\tau/k\) keeps falling."
  - After the ProRL sentence: "Failing at every tested \(K\) shows expansion only if the base model's success probability is truly zero; for \(p\ll1/K\) the compounded tilt predicts the same pattern."

**m23. Three short proofs are missing although the design asks for full proofs** (dimensions 2, 6)
- **Theory 6.13 (md 2833: "Not reproduced").** A ten-line proof exists from Eq. (6.3) and the matrix notation of 2.3: \(\|\omega'-\omega\|_1\le2\gamma D_{\mathrm{TV}}^{\max}/(1-\gamma)\), then \(|\bar A|\le2D_{\mathrm{TV}}^{\max}A_{\max}\), then Pinsker. It was checked on 2,000 random MDPs. Proposed text:

  > *Proof.* Write \(\omega:=\omega_\gamma^\pi\), \(\omega':=\omega_\gamma^{\pi'}\), \(D_{\mathrm{TV}}(s):=\tfrac12\sum_a|\pi'(a\mid s)-\pi(a\mid s)|\), \(D_{\mathrm{TV}}^{\max}:=\max_sD_{\mathrm{TV}}(s)\). Because \(\mathbb E_{A\sim\pi}[A^\pi(s,A)]=0\), \(\bar A(s):=\mathbb E_{A\sim\pi'}[A^\pi(s,A)]=\sum_a(\pi'-\pi)(a\mid s)A^\pi(s,a)\), so \(|\bar A(s)|\le2D_{\mathrm{TV}}^{\max}A_{\max}\). [Eq. (6.3)](#eq-6-3) and [Definition 6.5](#def-6-5) give \(J(\pi')-L_\pi(\pi')=\tfrac1{1-\gamma}\sum_s(\omega'(s)-\omega(s))\bar A(s)\). From \(\omega^\top=(1-\gamma)p_0^\top(I-\gamma P_\pi)^{-1}\), \(\omega'^\top-\omega^\top=\gamma\,\omega^\top(P_{\pi'}-P_\pi)(I-\gamma P_{\pi'})^{-1}\); each row of \(P_{\pi'}-P_\pi\) has \(\ell_1\) norm at most \(2D_{\mathrm{TV}}^{\max}\), and \((I-\gamma P_{\pi'})^{-1}\) is nonnegative with row sums \(1/(1-\gamma)\), so \(\|\omega'-\omega\|_1\le2\gamma D_{\mathrm{TV}}^{\max}/(1-\gamma)\). Hence \(J(\pi')\ge L_\pi(\pi')-4\gamma A_{\max}(D_{\mathrm{TV}}^{\max})^2/(1-\gamma)^2\), and Pinsker's inequality \(D_{\mathrm{TV}}(s)^2\le\tfrac12D_{\mathrm{KL}}(\pi(\cdot\mid s)\|\pi'(\cdot\mid s))\) gives [Eq. (6.6)](#eq-6-6). \(\square\)

- **Theory E1.2 item 1 (md 4742).** Give the coupling proof:

  > Given \((R,S',A')\), the two images are laws of \(r+\gamma Z_1(s',a')\) and \(r+\gamma Z_2(s',a')\); a shift leaves \(W_p\) unchanged and scaling by \(\gamma\) multiplies it by \(\gamma\); mixing optimal couplings gives \(W_p^p\le\gamma^p\bar d_p^{\,p}\) (a maximum for \(p=\infty\)).

  Keep "not reproduced" for the other items.
- **Proposition B.7.1 (md 7273).** \(\mathcal G_k''\) is asserted, not derived. Add: "Differentiating the tilted mean gives \(\tfrac{d}{d\eta}\mathbb E_{\widetilde\pi_{k+1,\eta}}[\widehat Q]=-\eta^{-2}\operatorname{Var}_{\widetilde\pi_{k+1,\eta}}[\widehat Q]\), so \(\tfrac{d}{d\eta}D_{\mathrm{KL}}(\widetilde\pi_{k+1,\eta}\|\pi_k)=-\eta^{-3}\operatorname{Var}\), which gives \(\mathcal G_k''\)." Also move the inline three-part chain at md 7277 into an `aligned` display.

#### Tier 2: main line, frame, and the first-time reader

**m24. Two operators carry key results before they are defined** (dimension 5)
- **Soft Bellman operator.** md 3346 says "the soft Bellman operator \(\mathcal T^\pi_{\mathrm{soft}}\) of that policy is a γ-contraction" with no definition, and it links Section 2.3 where the equations are Proposition 2.2. Proposed text: "For a fixed policy they are the Bellman equations of [Proposition 2.2](#prop-2-2) with the entropy bonus … added. The **soft Bellman operator** of \(\pi\) is therefore \((\mathcal T^\pi_{\mathrm{soft}}V)(s):=(\mathcal T^\pi V)(s)+\alpha_{\mathrm{ent}}\mathcal H(\pi(\cdot\mid s))\), with \(\mathcal T^\pi\) of [Eq. (2.3)](#eq-2-3)." In the Prop 7.5 proof (md 3405), link [Lemma 2.6](#lem-2-5a)(a) for monotonicity and [Proposition 2.12](#prop-2-9) for the argument.
- **Distributional optimality operator.** Definition E1.1 (md 4655–4661) gives only a fixed-point equation. The operator acting on an arbitrary \(Z\), with the greedy policy recomputed from its input, is never written. That recomputation is exactly why control does not contract, which is guide question 3. Proposed text: "For control, let \(\pi_Z\) be greedy in the mean of \(Z\). The **distributional optimality operator** is \((\mathcal T^*Z)(s,a)\stackrel{D}{=}R+\gamma Z(S',A')\), \(A'\sim\pi_Z(\cdot\mid S')\), so \(\mathcal T^*Z=\mathcal T^{\pi_Z}Z\); a small change of \(Z\) can switch the greedy action and replace a whole next-state distribution, which is why \(\mathcal T^*\), unlike \(\mathcal T^\pi\), need not contract ([Theory E1.2](#theory-e1-2))." Use \(A'\) instead of \(A^*\) (see C1).

**m25. Three hand-offs in the chain are missing** (dimension 1)
- **4.4 → Chapter 5.** md 1775: "Deterministic actor methods use this approach; stochastic policy methods instead learn an action distribution". The Ch 5 opener then "takes the route that Section 4.4 lists last", but REINFORCE has no critic. Proposed text: "Deterministic actor methods use this approach and can learn from replay ([Section 7.1](#sec-7-1)). Stochastic policy methods instead learn an action distribution \(\pi_\theta(\cdot\mid s)\) and improve it by the policy gradient of [Chapter 5](#sec-5), which needs no maximization over actions and, in its basic form, no critic; [Part III](#part-3) takes this route first."
- **Part III intro (md 1805).** It classifies update kinds but never gives the bottleneck order. Append: "Read in order, the chapters follow the Preface's chain: Chapter 5 obtains a gradient without action maximization, Chapter 6 controls the step so that a batch can be reused, Chapter 7 removes the on-policy restriction by training against a Q-critic on replayed data, and Chapter 8 handles a policy family that cannot represent the improvement it is given."
- **Chapter 8 → Chapter 9.** Nothing in 8.5 or in the Ch 8 takeaways (md 4274–4284) points forward. The Ch 9 opener (md 4309) calls the lack of guarantees "the bottleneck this chapter inherits", although Ch 9 does not remove it.
  - Add a final Ch 8 takeaway: "Each guarantee behind these rules assumes exact action values, tabular policies, or statewise improvement; [Chapter 9](#sec-10) collects which survive sampled data, fitted functions and off-policy reuse."
  - Reword md 4309: "The question it takes up from Chapters 2–8 is which guarantees survive the combination of…".

**m26. The Preface is not yet self-explanatory for a newcomer** (dimension 5)
- **Bottleneck list (md 113–121).** It uses "action values", "greedy", "explicit policy", "policy-gradient" and "actor–critic" undefined. "Finite" can read as "finitely many". "These updates" (md 121) has no antecedent.
  - Item 4: "Choosing the best action from learned action values (acting *greedily*) requires a maximization over actions at every decision, which is expensive when actions are continuous; representing the policy directly, as a parameterized action distribution, avoids it ([Chapter 5](#sec-5))."
  - Item 5: "Policy updates of finite (not infinitesimal) size must be controlled…"
  - Item 6: "The policy-gradient updates of Chapters 5–6 can use only data generated by the current policy; off-policy actor–critic methods, which train the policy through a learned action-value function, reuse older data ([Chapter 7](#sec-7))."
  - md 121: "Every method along this chain also consumes data…".
- **Reading route.** md 190 tells newcomers to read Chapters 5–8 "with the generic step [Eq. (8.1)] as the frame". Its ingredients do not exist before 6.1. Proposed text: "**Then:** read Chapters 5–8 in order; [Section 6.1](#sec-6-1) supplies the KL and exponential-tilt tools that later sections reuse, and Chapter 8's generic step, [Eq. (8.1)](#eq-8-9), then reframes Chapters 5–7, with policy mirror descent ([Section 8.1](#sec-8-2)) as its exact case." md 186: "A reader who already knows MDPs, dynamic programming, and DQN can read as follows." Ch 7 needs 4.2–4.3, which that route skims.

**m27. Two guide-box questions are not answered** (dimension 2)
- **Ch 5 (md 1818): "Why does a baseline reduce variance…".** The text says only that it "can" (md 2040). Replace the sentence "It centers action values … to that variance." with: "Because the mean is unchanged, a baseline lowers the variance exactly when it lowers the second moment \(\mathbb E[(G_t-b(S_t))^2\|\psi_t\|^2]\). For a single decision this is minimized by \(b^\star(s)=\mathbb E_{A\sim\pi}[\|\psi(s,A)\|^2Q^{\pi}(s,A)]/\mathbb E_{A\sim\pi}[\|\psi(s,A)\|^2]\), a score-weighted average of action values; \(V^{\pi}(s)\) is the unweighted average, so it is the minimizer only when the score has the same magnitude for every action." At md 2054 add: "Here \(|\psi|=\tfrac12\) for both actions, so the second moment is \((3+(1-b)^2)/4\) and \(b=1\) is the best constant."
- **E5 (md 5763): "how do process rewards refine outcome-only credit".** md 6026 lists only label sources. Insert after the label sources: "In GRPO's process-supervision variant ([Shao et al., 2024](#ref-shao-2024)), the PRM's step scores are standardized over all steps of the group, and each token's advantage is the sum of the standardized scores of the steps that end at or after it. Step scores used as rewards are intermediate rewards in the sense of [Remark 2.10](#rem-2-7a): unless they are differences of a potential, they can change which outputs are optimal, one way a learned process reward is exploited."

**m28. Prerequisite lists miss sections the text uses** (dimension 2; checked by mapping each body link to its section)

| Unit (guide box) | Add |
|---|---|
| Ch 5 (md 1822) | [Section 2.4](#sec-2-4) (existence of a deterministic optimum, for "Why stochastic policies", md 1830) |
| Ch 7 (md 3056) | [Section 4.1](#sec-4-1-3) (frozen-target convention and the deadly triad), [Remark 5.7](#rem-5-3) (state weighting, for averaging over replay states, md 3107) |
| Ch 9 (md 4320) | the results summarized in 9.1 (Sections 2.5, 3.3, 5.1, 6.2–6.4, 7.3), [Section 8.2](#sec-8-6) (policy families, for 9.3), [Appendix C.1](#appendix-c-1) and [C.4](#sec-9-5) (last guide question) |
| E2 (md 4785) | [Section 6.1](#sec-6-1) (the exponential tilt, for E2.2's soft-maximum comparison), [Section 6.5](#sec-6-5) (entropy bonus, md 4967). Loop stages: replace "the evaluation backup" with "evaluation information (an in-sample expectile backup)" |
| E3 (md 5010) | "The worked example of E3.1 uses [Example A](#example-a); its remark on model exploitation points to [Section 7.2](#sec-7-2), and [Section E2.1](#sec-9-2) is cited only for the offline remarks." |
| E4 (md 5364) | [Sections 8.3](#sec-8-3)–[8.4](#sec-8-4) (MPO and AWR, for the contrasts in E4.1 and E4.3) |
| E5 (md 5766) | Loop stages: add "improvement rule (selection among samples; the tilt of the current iterate) and representation and fitting (maximum likelihood on accepted samples; Kimi k1.5's log-ratio regression)" |
| E7 (md 6277) | [Section 8.1](#sec-8-2) (the PMD step, for E7.3, md 6439) |

**m29. Key takeaways stronger than the text** (dimension 2)
- Ch 7, md 3562: "TD3 closes three routes". Also md 3189: "each closes one exploitation route". Theory 7.2 says the protection is partial, and Fig 7.1 shows correlated errors keep most of the bias. Replace "closes" with "narrows" in both places.
- Ch 6, md 3027: "its monotone-improvement bound is lost under the practical replacements". The bound (6.6) still holds; the guarantee is what fails. Write "its monotone-improvement guarantee does not survive the practical replacements."
- E4, md 5733: "Optimizing a learned reward overoptimizes." Write "Optimizing a learned reward can overoptimize it."
- E4, md 5736. The PMD equivalence needs six conditions (md 5693–5698), and the takeaway names two. Write "Under the six conditions of [Section E4.3](#extension-sequences-2-online) (reference reset to the previous policy, Bradley–Terry labels, connected pairs, population loss, unrestricted family, exact solve), iterative DPO is policy mirror descent with \(\eta_k=\beta\); the resets also drop the fixed anchor to the SFT model."
- E6, md 6249: "…depends on \(U\) only through the executed prefix, so a one-step critic evaluates a different policy". The "so" does not follow. Write "The critic must evaluate the execution rule actually used, so a one-step critic evaluates a different policy; since \(Q^\pi(s,U)\) depends on \(U\) only through the executed prefix, the chunk critic should receive that prefix (or \(h=H\))."

**m30. Card, box and Theory-block departures from the frame** (dimension 2)
- **E4.1 RLHF has no algorithm card.** It is an 8.5 row, the root of Figure 9.5, and the predecessor named in the DPO and GRPO "Fixes" fields. Add:

  > **RLHF with PPO** ([Christiano et al., 2017](#ref-christiano-2017); [Ouyang et al., 2022](#ref-ouyang-2022)) — **Fixes:** open-ended outputs have no environment reward, and SFT only imitates. **Idea:** fit a Bradley–Terry reward model to comparisons, then maximize it with PPO under a KL penalty to the SFT model. **Data:** fixed comparisons for the reward model; fresh on-policy samples for RL. **Cost:** reward model plus a critic as large as the policy; the policy exploits reward-model errors ([Section E4.2](#ext-sequences-2)). **Knobs:** \(\beta\), \(\epsilon_{\mathrm{clip}}\) and epochs, reward-model size and data.

  If the author treats E4.1 as background, the alternative is to say so in the Preface conventions (md 202).
- **Algorithm E4.1 (md 5668–5681).**
  - It is never cited in the prose.
  - It precedes the introduction of iterative DPO and the judge.
  - Its iterative variant keeps \(\pi_{\mathrm{ref}}\) frozen, so the reset variant analyzed at md 5691–5700 has no step.
  - "(precomputed once)" is wrong for new pairs.

  Fix: move the box after md 5702 and cite it there. Write "(computed once per pair)". Add step 2.3: "Mirror-descent variant: set \(\pi_{\mathrm{ref}}\leftarrow\pi_\theta\) and recompute the pairs' reference log-probabilities."
- **Monte Carlo card (md 978) has no Algorithm box.** Either add a two-step box, or note in 3.1 that the displayed update (md 990) is the complete loop.
- **Theory E2.2 (md 4882) has an extra *Reading* field.** Merge it into *Why it matters*.
- **E6's opener (md 6149–6153)** runs three paragraphs before the guide box, with forward references. Fold its two bold run-in paragraphs into a short first section after the guide box.
- **Algorithm E7.1 step 1.1 (md 6406)** does not say what \(w\) is under each estimator, so step 1.3 can count the weights twice. Write "…use either estimator of [Remark E7.5](#rem-e5-5) and set \(w\) to its multiplier: \(w=1\) when the index is drawn with probability \(\bar w_j\), \(w=C\bar w_j\) when it is drawn uniformly."

**m31. Terms used without definition** (dimension 5)
- **"external timeout" (md 2261, md 2286).** Write "…at a true termination (including a deadline that is part of the task, [Section 3.2](#time-limit-convention)), at an external timeout followed by a reset (a time limit imposed by the environment interface rather than by the task), or at the collection cutoff."
- **"Sample Wasserstein loss" (md 4735).** Write "A sample Wasserstein loss, \(W_p\) from the prediction to a single sampled target \(r+\gamma Z(s',a')\), has biased gradients: its expectation upper-bounds \(W_p\) to the full target and can have a different minimizer…".
- **∘ (md 2762).** Write "…equals the vector with entries \(\pi_k(a\mid s)A^{\pi_k}(s,a)\)…".
- **SGD (md 2894).** Write "ordinary minibatch stochastic gradient ascent".
- **The KL chain rule** that md 5488 and md 5720 rely on. Insert before "Summed over…": "For an output with histories \(h_1,\ldots,h_T\), the chain rule for KL gives \(D_{\mathrm{KL}}(\pi_\theta(\cdot\mid x)\|\pi_{\mathrm{ref}}(\cdot\mid x))=\mathbb E_{z\sim\pi_\theta}\bigl[\sum_tD_{\mathrm{KL}}(\pi_\theta(\cdot\mid h_t)\|\pi_{\mathrm{ref}}(\cdot\mid h_t))\bigr]\)." Use a display.
- **"pairs" (md 4811)** reads as pairs of critics. Write "…which penalizes state–action pairs whose estimates vary across the ensemble".

**m32. E7.3 leaves its four routes and then returns to them** (dimension 5)
- **Location.** md 6441 ("Beyond these four routes…") precedes the route-(iii) paragraphs at md 6443–6454.
- **Proposed change.** Move the relative-trajectory-balance paragraph to the end of E7.3, and reorder takeaway bullets 5–6 to match.

**m33. The Ch 7 opener misdescribes SAC's actor** (dimensions 1, 5)
- **Location.** md 3045: "DDPG, TD3, and SAC … train an actor to propose the maximizing action in one forward pass."
- **Proposed change.** "…train an actor that proposes high-value actions in one forward pass: the critic's maximizer for DDPG and TD3, a sample from the critic's Boltzmann distribution for SAC."

**m34. The Ch 3 opener does not name Section 3.4** (dimension 2)
- **Location.** md 955.
- **Proposed change.** After "(SARSA, Q-learning).", insert: "[Section 3.4](#sec-3-4) then asks when data generated by another policy can be reused, which depends on whether those data cover the actions the update needs."

#### Tier 3: connections

**m35. Missing cross-links** (dimension 3). Each absence was confirmed by grep. Each fix is one sentence or one link.

| # | Passages that share an idea | Fix (insert at the first location) |
|---|---|---|
| a | 6.4 TRPO's KL direction (md 2837) ↔ Theory 8.3 (a listed PMD-thread endpoint) | "The two directions agree to second order ([Section 6.3](#sec-6-3)); for large steps this one targets a rational rather than an exponential reweighting of \(\pi_k\) ([Theory 8.3](#theory-8-5)), which is why [Section 8.5](#sec-8-5) lists TRPO among the methods that reverse PMD's KL direction." |
| b | Ch 7 off-policy critics (7.1 Limits, md 3173) ↔ deadly triad (4.1; named as the Ch 7 regime's failure in 9.3, md 4549) | "The critic itself combines function approximation, bootstrapping and off-policy replay, the three ingredients of the deadly triad ([Section 4.1](#sec-4-1-3)); replay and Polyak-averaged targets damp this feedback but restore no convergence guarantee ([Section 9.1](#sec-10-1))." |
| c | DPG critic-slope caveat (md 3076) ↔ compatible function approximation (5.3) | After md 3105: "[Silver et al., 2014](#ref-silver-2014) give the deterministic counterpart of the [compatibility condition](#compatible-fa) of [Section 5.3](#sec-5-3)." |
| d | Kimi k1.5's squared residual (E5.1, md 5961) ↔ trajectory balance (E8.3/E8.5, md 6722) | At md 5961: "On the token tree with \(R=\pi_{\theta_k}e^{r/\tau}\), this residual is \(-\tau\) times the trajectory-balance residual of [Section E8.3](#extension-gflownets-3) at \(\zeta_Z=\log Z\), with \(\log Z\) estimated from the sampled rewards rather than learned." Mirror this at md 6722. |
| e | SAC's automatic temperature (B.5.2, md 7179) ↔ MPO's temperature (8.3, md 4008, B.7) ↔ PPO adaptive KL (6.5) | End of B.5.2: "MPO's temperature is the same construction for an average KL budget toward \(\pi_k\) ([Appendix B.7](#appendix-b-7)); PPO's adaptive-KL coefficient ([Section 6.5](#sec-6-5)) tracks a target divergence by a multiplicative rule instead." |
| f | Mode averaging: E6 opener (md 6151) and Remark E7.1 (md 6297) ↔ Theory 8.11 | E6: replace "as the mean action does in [Example B] and [Remark E7.1]" with "as a Gaussian fit to [Example B](#example-b)'s weighted candidates does ([Theory 8.11](#theory-8-10))". E7.1: add "This is the averaging that [Theory 8.11](#theory-8-10) shows for a Gaussian fit." |
| g | "Fitting can consume the ideal margin" (8.2, md 3898) ↔ the margin \(\eta_kD_{\mathrm{KL}}\) of Theory 8.2(i) | "For the PMD target that margin is at least \(\eta_kD_{\mathrm{KL}}(\widetilde\pi_{k+1}\,\Vert\,\pi_k)\) at each state ([Theory 8.2](#theory-8-4)(i)), so a fitting loss smaller than it preserves the improvement." |
| h | IQL's thin-data near-maximum (md 4926) ↔ maximization bias | "…which overestimates where data are thin, the maximization bias of [Theory 3.6](#maximization-bias), so…" |
| i | GSPO's long-output ratio (md 5992) ↔ horizon growth of ratio products (3.4, md 1393) | "(the horizon effect of ratio products in [Section 3.4](#sec-3-4))" |
| j | E7.3's support trade-off (md 6430–6437) ↔ offline RL (E2.1–E2.2) | "Their support entries are the offline trade-off of [Sections E2.1](#sec-9-2)–[E2.2](#sec-9-3): weighted regression cannot propose actions outside the data, whereas a pathwise actor can, so it needs a cloning term, as TD3+BC does." |
| k | 9.3 failure column (md 4549, 4551) ↔ evaluator-exploitation thread | "actors that exploit critic error ([Section 7.2](#sec-7-2))"; "The policy exploits learned-model error ([Section E3.1](#ext-models-1))" |
| l | GAE boundary note (md 2261) ↔ termination vs truncation (3.2) | See m31, "external timeout". |
| m | Q-learning and Expected SARSA targets (md 1236; Theory 3.5 proof) ↔ action-value operators, Eq. (2.4) | md 1236: "; given \((s_t,a_t)\), the Q-learning target has mean \((\mathcal T^*\widehat Q)(s_t,a_t)\) and the Expected-SARSA target \((\mathcal T^\pi\widehat Q)(s_t,a_t)\), the operators of [Eq. (2.4)](#eq-new-q-operators)". Theory 3.5 proof: "As in [Theory 3.3](#theory-3-3), Q-learning is an asynchronous stochastic-approximation iteration for the fixed point of the \(\gamma\)-contraction \(\mathcal T^*\) of [Eq. (2.4)](#eq-new-q-operators)." |
| n | Wrong target: DQN's "correlated samples and moving targets described at the end of Section 4.1" (md 1610) | Change `#sec-4-1-3` (the deadly-triad paragraph) to `#sec-4-1-2` (md 1594, the paragraph actually described). |
| o | Wrong target: E3.4 "Imagination cannot reduce model error ([Appendix C])" (md 5329) | "Imagination cannot reduce model error ([Theory E3.1](#theory-e2-1); [Appendix C.2](#failure-modes) gives the symptom and its check)". |
| p | Circular pair: 6.1 (md 2421) and B.5 (md 7154) cite each other for "differential entropy can be negative"; neither shows it | B.5 first sentence: "…is differential entropy ([Section 6.1](#sec-6-1)); unlike the entropy of a finite distribution it can be negative and depends on the action coordinates: the uniform density on \([0,\tfrac12]\) has entropy \(-\log2\), and doubling every action coordinate adds \(d_a\log2\)." |
| q | Iterative-DPO reset (md 5700) ↔ Definition 8.5 | See m22. |

**m36. Full restatements that should be pointers** (dimension 3)
- **Example A importance sampling, computed twice** (3.1 at md 1028; 3.4 at md 1368–1381). Replace the 3.4 display with: "**Example A (continued): route (a) needs coverage.** The reweighted mean computed after [Proposition 3.2](#prop-3-2) works only because the uniform \(\mu\) sometimes tries; had \(\mu\) never chosen try, no reweighting of its returns could reveal \(\mathbb E[G\mid\mathrm{try}]\)."
- **Fig 6.1's numbers stated three times within about 20 lines** (table md 2616–2623, md 2625, the caption md 2633; and md 2946 restating the Fig 6.2 caption).
  - Delete the two-row table.
  - Drop the last caption sentence.
  - Replace md 2946 with "([Figure 6.2](#fig-f2))" appended to md 2918.
- **E4's AWR (md 5573) and MPO (md 5683) contrasts make the same point twice**, and the AWR one interrupts the DPO derivation. Delete md 5573. Replace the MPO sentence with: "The contrast with MPO and AWR ([Sections 8.3](#sec-8-3)–[8.4](#sec-8-4)) shows what is fitted: they read the tilt forward, building a target \(\propto q_{\mathrm{ref}}e^{U/\eta}\) from a critic or estimated advantages and then fitting it, whereas DPO reads it backward, parameterizing an implicit reward by \(\beta\log(\pi_\theta/\pi_{\mathrm{ref}})\) and fitting its preference likelihood."

#### Tier 4: notation

**m37. Appendix A and "Notation at a glance" miss overloaded symbols** (dimension 6). These are the symbols with several meanings that have no row, or only a partial row. Add or extend rows as follows.

| Symbol | Meanings to list |
|---|---|
| \(g\), \(g_t\), \(\widehat g_k\), \(g_k(s)\) | realized return and multistep targets (3.1–3.2); gradient vector (Prop 6.9) and batch surrogate gradient (Alg 6.1); improvement gap in the proof of Theory 8.2; output index in a GRPO group (E5.1). In B.9, replace \(g_\theta\) (13 uses, md 7349–7417) by the book's score symbol \(\psi_\theta\). |
| \(L\), \(L_t\), \(L_\pi\) | rollout length and remaining residuals (5.4, B.3); population surrogate (Def 6.5); losses \(L_k\), \(L^Q\), \(L^V\), \(L^{\mathrm{temp}}_k\), \(\widehat L^{\mathrm{sur}}\), \(\widehat L^{\mathrm{disc}}\) |
| \(n\), \(n_t(s)\) | \(n\)-step horizon and V-trace segment (3.2, 3.4); visit count (Theory 3.5); best-of-\(n\) (E5.4); also add "dataset size in FQI" to the \(N\) row |
| \(p\), \(p_0\), \(p_{\phi,l}\), \(p_\theta\) | transition kernel; initial distribution; C51 atom probabilities; Wasserstein order in \(W_p\); a prompt's success probability (E5.3–E5.4); actor distribution at a fixed history (B.9); \(p_\top\) (E8) |
| \(s\), \(s_{u,i}\) | state; GRPO's group standard deviation (Def E5.1) |
| \(\pi^*\) | optimal policy (Notation); in E4, E5, E8 the stochastic KL-regularized optimum \(\pi_{\mathrm{ref}}e^{r/\beta}/Z_r\) |
| \(\Delta\) | \(\Delta_k\) (Theory 2.14), \(\Delta\theta\) (6.3), \(\Delta_\theta\) (DPO margin) |
| \(\varsigma\) | reward scale (Remark 7.6); conjugate-gradient step length (B.4) |
| \(\tau\) (bare) | add quantile level (E1) and expectile level (Theory E2.2) to the existing row |
| \(c\) | add the constant shift of Lemma 2.6 and \(c:=2\gamma\varepsilon\) (Theory 2.14 proof), and \(c_1,c_2\) of the truncated Gaussian sketch after Theory 8.11 |
| \(q\), \(w\), \(v\) | add QR-DQN's \(q_{\phi,i}\); E8's child node \(w\); KTO's \(w_D,w_U,w_y\) and \(v(x,z)\) |
| \(\mathcal T^\pi,\mathcal T^*\) | note that E1 applies them to return distributions |
| \(\alpha,\beta\) | add \(\alpha_{\mathrm{RL}},\beta_{\mathrm{RL}},\alpha_{\mathrm{bon}},\beta_{\mathrm{bon}}\) of Gao et al.'s fits, and use the subscripts in the Fig E4.2 caption (md 5524), which now uses bare \(\alpha,\beta\) |

Related local fixes:
- **\(S\).** Rename DreamerV3's scale \(S\) (md 5323) to \(S_{\mathrm{ret}}\), since \(S\) is the state.
- **\(x\) in B.1.3.** Steps 1–2 (md 6879–6886) and Theory 4.2's norm use \(x\) for an arbitrary vector, which collides with the feature rows \(x(s)\). Use \(V,V'\).
- **Leftover disclaimers.** Delete the two disclaimers about symbols the reader never meets: B.4.4's "the GAE mask \(c_{t+1}\)" (md 7101) and the κ row's "GRPO's reference-to-current ratio is \(\rho^{\mathrm{ref}}\), not \(\kappa\)" (md 6764).
- **First-defined cells (Notation at a glance).** For \(\theta,\pi_\theta\) (md 242) write "Section 4.4; general actors from Chapter 5". For \(\eta_k\) (md 250) add "first in Section 6.3".
- **Ent-PPO paragraph (md 6718, row md 4265).** Replace \(\pi_{\mathrm{old}}\), \(Q^{\mathrm{soft}}_{\mathrm{old}}\) and \(\tilde A\) by \(\pi_k\), \(Q^{\pi_k}_{\mathrm{soft}}\) and \(\widehat A^{\mathrm{soft}}_k\); a tilde marks ideal targets in these notes, a hat marks estimates.
- **C.2 check name (md 7497).** Name it as C.3 defines it: "fraction of ratios outside \(1\pm\epsilon_{\mathrm{clip}}\)".

#### Tier 5: external claims and references

**m38. External claims misattributed or stated more strongly than the source** (dimension 8)
- **DreamerV1's continuation head (md 5232, md 5260).** The notes credit DreamerV2. DreamerV1 already predicts the discount on early-termination tasks (Hafner et al. 2020, §3 and App. C; checked in arXiv:1912.01603v3: "In tasks with early termination, the world model also predicts the discount factor from each latent state"). Write "with a continuation head (used by DreamerV1 on tasks with early termination, and by DreamerV2 and V3 throughout)". At md 5260, write "…DreamerV1's bound with the continuation term, which DreamerV1 included only on tasks with early termination and DreamerV2 made standard." This deliberately corrects the md 5260 wording that the previous round introduced (its fix M4-3 was about KL balancing; the continuation attribution was not checked against the paper).
- **Cui et al.'s entropy law (md 6000).** The law is stated without its scope. Write "…in runs without entropy intervention, and conclude that in such runs exhausting the entropy caps performance at \(c_2-c_1\)."
- **Yao et al. (md 6014): "the two assign slightly different token probabilities".** The source says "significantly different". Write "…the two can assign markedly different token probabilities…".
- **E4 findings stated as fact.**
  - md 5530: "…have been reported to overoptimize it in a similar way".
  - md 5536–5538: write each bullet as "[Singhal et al., 2024] report…", "[Sharma et al., 2024] find…", "[Baker et al., 2025] report…".
  - md 5664: "…[Razin et al., 2025] show that it can move…".
  - md 5722: "…motivated by its authors' argument that…".
- **DreamerV3 further reading (md 5344): "via symlog targets…".** Write "…which the authors attribute in part to symlog targets and return normalization."
- **QR-DQN's κ (md 4692).** Dabney et al. report both QR-DQN-0 and QR-DQN-1. Write "[Dabney et al., 2018a](#ref-dabney-2018) report both the plain quantile loss (\(\kappa=0\)) and the Huber version with \(\kappa=1\)". Add "Huber threshold \(\kappa\) for QR-DQN" to the card's Knobs (md 4649).

**m39. Six entries break the venue-year convention** (dimensions 7, 8)
- **The convention.** 41 entries whose arXiv version predates the venue all use the venue year. Six use the arXiv year and write the venue year into the venue name: Beirami (md 7613), Kazemnejad (md 7849), Kostrikov (md 7877), Lambert (md 7889), Lightman (md 7909), Snell (md 8113).
- **Fix.** Relabel them to 2025, 2025, 2022, 2025, 2024 and 2025. Drop the year from the venue, and update the in-text labels: Kostrikov at md 4812, 4836, 4844, 4991; Lightman at md 6026 (twice) and 6137; Snell at md 6093 and 6138; Kazemnejad at md 6026; Beirami at md 6077; Lambert at md 5786.
- **Lineage labels.** Fig 9.4: "IQL (2022)". Fig 9.6 "Dreamer (2020–25)" mixes the 2023 label with the *Nature* year; write "(2020–23)" or relabel the entry.
- **Check.** No new a/b collision arises.

**m40. Reference-format inconsistencies** (dimension 8)
- **Initials.** They are used only for the Bengios (md 6479, 6496, 6738, 6739), whose years already differ. Drop them. Reword DESIGN §6 to "same first-author surname and year take a/b suffixes", which is what Liu/Wang/Zhang 2025a/b already do for different people.
- **Page ranges and PMLR volumes.** Page ranges appear on 21 conference entries only. "PMLR nn" is formatted two ways (md 7737 vs md 7785; Azar vs Tiapkin). Use venue only for conference papers.
- **Journal issues.** Journals: volume(issue), pages. Add 3(1) (Sutton 1988), 8(3–4) (Lin, Watkins–Dayan, Williams 1992) and 49(2–3) (Kearns 2002).
- **RSS.** Zhao 2023: "In *Proceedings of Robotics: Science and Systems*", with doi:10.15607/RSS.2023.XIX.016, to match Chi 2023.
- **Workshops.** Mnih 2013 is "Preprint; presented at…" while Kool 2019, Ward 2019 and Yao 2025 list the workshop as the venue. Pick one style.
- **Links.** Five entries have no link (Bertsekas–Tsitsiklis, Kakade–Langford, Kool, Ng 1999, Watkins 1989). Add OpenReview for Kool, and doi:10.1038/s41586-020-03051-4 for Schrittwieser 2020 (others in *Nature* link a DOI). Pick one rule for JMLR papers.

#### Tier 6: figures and layout

**m41. Lineage and map labels** (dimension 7)
- **Fig 9.3, md 4406: `DQN -->|"replay, target network"| DDPG`.** This solid edge carries a borrowed-component label; the solid-edge rule names the repaired failure, and the caption already states what DDPG inherits. Write `-->|"continuous actions"|`.
- **Fig 9.6 caption, md 4484.** PlaNet is a node but belongs to none of the three uses. Write "planning at decision time (PETS, PlaNet, and tree search from UCT to MuZero)".
- **Conceptual map, md 175 and 182: extension-to-extension arrows.** The previous round (archived F3) added `E2 -.-> E3` under the rule that an arrow marks a dependency listed in a guide box, and also proposed `E2 -.-> E8` and a caption sentence; only the E2→E3 arrow was applied. The map is now half-way between two rules: E3's partial use of E2.3 is drawn, but E8's listed E2.3, E4's and E6's E2.1 and E5's optional E8.3 are not, and the caption still says "builds on". Complete F3 rather than revert it: keep `E2 -.-> E3`, add `E2 -.-> E8` (and `E2 -.-> E4`, `E2 -.-> E6` if the map can hold them), and replace the caption's last clause with "a dotted arrow between two extensions means that the second uses a section of the first, named in its guide box (E5 and E8 build on all of E4)".

**m42. Layout glitches in the rendered PDF** (dimension 9)

| Page | Glitch | Fix |
|---|---|---|
| 106, 108 | About half a page blank after Figures 9.4 and 9.6. The previous round's plan (archived L1) kept 9.4 alone but paired 9.5 with 9.6; that pairing did not happen, because 9.5 (class `tall`, 6.5 in cap) leaves no room for 9.6 | Finish L1 step 4: shrink 9.5 (`nodeSpacing` about 12, or class `compact`) so 9.6 fits under it; the p. 106 gap is the one L1 accepted |
| 110 | About a third of a page blank before the 9.3 data-regime table | Let the "Data regimes" paragraph follow the table, or split the table's "Three notes" so it starts with the table |
| 114 | The 9.3 method table orphans its last row (DPO) on a new page | Shorten cell text in two rows (e.g. GRPO's objective cell) so it fits, or start the table on a new page |
| 138 | Figure E4.1 (RLHF pipeline) pushed to p. 139, leaving half a page blank | Mark it `compact`, or switch it to left-to-right layout (it is tall and narrow) |
| 145 | Algorithm E4.1 pushed to p. 146, leaving a third of a page blank | Resolved if the box moves after md 5702 (m30); otherwise mark it `algorithm long` |
| 7 | Part I follows the Notation table mid-page, while Parts II, III and Synthesis start a page | **Done 2026-12-19:** `---` and `<div style="break-before: page"></div>` inserted before `<a id="part-1"></a>`; a test render starts Part I on p. 8 |
| 51, 185 | A line starts with "," after inline math (md: GAE-as-shaping paragraph, "\(\Phi=V_{\phi_k}\), taken as zero"; B.3 boundary paragraph) | Move the punctuation inside the math (`\(\Phi=V_{\phi_k},\)`), or wrap math plus punctuation in `<span style="white-space:nowrap">` |

Also update DESIGN §1's page count: the current PDF has 209 pages, not 202.

### 3.3 Challenges to decisions

**C1. "The definition of \(A^*\) in 2.1 (E1 uses it)" rests on a false premise** (DESIGN §5, Kept on purpose)
- **Evidence.**
  - E1 never uses the optimal advantage \(A^*=Q^*-V^*\) (md 476).
  - Its only \(A^*\) (md 4658–4660) is a random greedy next action, \(A^*\sim\pi(\cdot\mid S')\), which *clashes* with the 2.1 definition.
  - A grep for `A\^\*`, `A^{*}`, "optimal advantage" and "action gap" finds no other use anywhere in the notes.
- **Reason to revisit.** The recorded reason cannot justify keeping the definition, and the symbol is now overloaded without an Appendix A entry.
- **Proposal.** Rename E1's symbol to \(A'\) with \(\pi_Z\) (m24). Then either keep md 476 for its own teaching value and record that reason, or decide again whether the definition is needed.

No other recorded decision was found wrong. The out-of-scope list, the removals and the "kept on purpose" items were respected throughout. No finding above re-proposes any of them.

---

## 4. What works well (preserve)

- **The bottleneck chain is real, not decorative.** Every opener names what the previous close handed forward, and the Preface list, the map labels, the openers and the 9.3 tables agree. A reader can check the chain at each chapter boundary.
- **Chapter 8 delivers on Eq. (8.1).** Each section names the line and the ingredients it instantiates. Definition 8.5 and Proposition 8.6 make the proximal-versus-regularizer distinction precise. The 8.5 table plus its departures list is one place that answers "which ingredient does each method choose"; its extension rows agree with their sections.
- **The mathematics is correct and checkable.** Apart from M1, every derivation, constant and worked number re-derived. Examples include:
  - the \(2\epsilon_{\mathrm{tol}}\) value-iteration bound;
  - \(1/\sqrt{1-\gamma^2}\) and \(\mathbf K=2\gamma-1\);
  - Eq. (6.6) on random MDPs;
  - the (1−γ) bookkeeping across Prop 6.11/6.12, Algorithm 6.1, B.4.5 and 8.1;
  - Theory 8.2 with explicit constants;
  - the DPO cancellation;
  - TB-as-REINFORCE;
  - B.9's value-versus-gradient separation;
  - every figure against its script.
- **The running examples carry the book.** Example A runs from exact values through IS, the PG theorem (partials −0.1 and 0.9), NPG (\(F^{-1}\nabla J=20\)), GAE, the expectile \(m_\tau=2\tau\) and model error (0.1). Example B runs from DDPG's single peak to the soft target, the squashed-Gaussian dip (1.3%) and MPO's fit (−1.180 vs −1.307). Each continuation adds exactly one contrast.
- **The connective threads work.** The tilt is proved once (Eq. (6.2)) and reused by pointer everywhere. Maximization bias reaches TD3, AWR, best-of-n and C.4. Coverage and Proposition 3.8's three routes are reused precisely in Ch 7, 8.4, 9.3 and E6. Evaluator exploitation is linked in every direction.
- **Claims are scoped honestly.** Convergence results state their conditions (with the exceptions in m3–m5). External results are written as the authors' claims and checked against sources (15 recent claims verified, all 407 citation labels exact). The appendices state precisely where practice departs from theory (C.3's "what it does not reveal" column, B.4.5, B.8).
- **The frame is uniform.** There are 25 complete cards and 24 complete Theory blocks. Algorithm boxes are written as step-numbered diffs of their predecessors (TD3 on DDPG, TRPO on NPG), with correct step citations. The extensions are truly optional, and their prerequisites are stated.

---

## 5. Open questions for the author (not counted as findings)

- **Pass@K estimation (E5.3, C.4).** The plug-in \(1-(1-c/n)^K\) is biased low; the unbiased estimator is \(1-\binom{n-c}{K}/\binom{n}{K}\). Whether a one-line note belongs depends on whether "evaluation statistics" in the out-of-scope list covers metric estimators.
- **Rainbow ablation sentence (md 1760).** It backs the value-based branch of Fig 9.1 and Ch 9's further reading. Keep it if it is meant as mechanism evidence; drop it if it counts as a benchmark anecdote.
- **9.3 data-regime rows.** "Iterative DPO … belongs with the on-policy rows" (md 4555) does not name the row. AlphaZero/MuZero sit under "Model-generated" although they train on real trajectories with search-generated targets.
- **Figure E4.2, panel (b).** Its axis runs to \(d=5\), a KL of 25 nats (\(n\approx e^{26}\)), while E5.4 reads \(n=4\) and \(n=16\) off the same axis. Check the largest \(n\) in Gao et al.'s runs.
- **Algorithm 5.3** is a subroutine (advantages and targets), whereas the Preface says each box states "the complete update loop". Either rename it or qualify the convention.

## 6. Relation to the previous review round

Checked against the archived report and the diff of commit 6acc98c (619 changed lines).

**Revised here so as not to undo a previous-round change.**
- **m41 (conceptual map).** The first draft deleted `E2 -.-> E3`, which the previous round added (F3). Now: complete F3 instead.
- **m36 (restatements).** The first draft removed Proposition E4.5 as a duplicate of Proposition 8.6. The previous round judged that pair a pointer proof, not a restatement, listed it under "what works well", and its relocation of the KL-estimator block (R6-10) leans on Proposition E4.5. That item was dropped.
- **m42 (layout pp. 106, 108).** The first draft moved 9.5 under 9.4, against the pairing plan of L1 (9.4 alone; 9.5 with 9.6). Now: finish L1.

**Deliberately overrides previous-round wording, with evidence.**
- **m38, DreamerV1's continuation head (md 5260).** The previous round wrote "the continuation term of DreamerV2". The DreamerV1 paper already has it on early-termination tasks (quoted in m38).

**Re-edits text the previous round wrote, keeping its intent.**
- **m2.** The takeaway at md 1428 was rewritten last round (R2-M7) so that Q-learning needs coverage. Its new grouping "Expected SARSA … no ratio" implies Expected SARSA needs none; m2 extends the same fix to Expected SARSA.
- **m10.** The MPO card's mechanism wording (B9/R4-12, replacing history) introduced "not of the policy at each state" and "per-state counterpart". m10 keeps the mechanism and corrects "per state" to "averaged over states".
- **m27.** The previous round added the E5 guide question on process rewards (R6-15) but the text still does not answer it. m27 supplies the answer.
- **m24, C1.** The previous round changed E1's display to \(A^*\sim\pi(\cdot\mid S')\) to fix ties (M4), keeping the clash with Section 2.1's \(A^*\). Renaming to \(A'\) keeps that fix.
- **m23.** The previous round stated \(\mathcal G_k''\) in B.7 (M3-01) without deriving it. m23 adds the derivation.
- **m22, m35 d.** They add one sentence each to the Kimi paragraph that the previous round moved and rewrote (R6-13). The added sentences do not change its placement.
- **m37.** The B.4.4 disclaimer predates the previous round, which only moved it. The fix keeps its warning about \(\mathbf r\) and \(\mathbf p\).

**Completes a previous-round fix that was applied only in part.**
- **m11.** B1 moved MPO's projection budget into the departures list but left it in the 8.5 table's \(\eta_k\) column.
- **m28, E7.** B5 asked for Section 8.1; only Eq. (8.1) is listed.
- **m39, m40.** A4 turned "Published at ICLR 2022" into "In *Proceedings of ICLR 2022*" but kept the year inside the venue and the arXiv year in the label, and the two RSS styles remain.

**New, and not touched by the previous round.** M1's claim and wording predate the previous round. That round's math check of E5.1 confirmed only that the standard deviation is excluded from the baseline argument.

No other finding contradicts a previous-round decision. The previous round recorded no challenges to decisions, so C1 reopens nothing it settled.

## 7. Status after the first revision batch (2026-12-19)

**Applied.** C1 (option A, including the Theory 8.2 converse and DESIGN §5), M1, m1–m21, m23, and m35 rows a–k, m, n, o and p. The Ch 7, Ch 6, Ch 8, E5 and E7 guide boxes, and the E5 and E7 bullets of the extensions list, were extended to cover the sections that the new text links.

**Independent change review.** Four reviewers read every changed hunk and grep-checked its impact set across the whole book. Three of them each took a region; the fourth read every summary surface (Preface, guide boxes, takeaways, the 8.5/9.1/9.3 tables, Appendix A, C.2). They re-derived every new mathematical statement: the Theory 6.13 proof, Prop 3.4 at λ=1, the Theory E1.2 coupling proof, the Theory 8.2(i) margin, M1 by exact enumeration, the GSPO token weight, Kimi = τ²·TB loss, the B.7 second derivative and the B.5 entropy example. None found a Major problem. They found 24 Minor follow-ups that the batch itself had introduced or left stale, and all 24 are fixed. Examples:
- a parenthetical in m2 that was too strict;
- step 1.1 of Algorithm 6.1, which conflicted with the new step 1.2;
- "unbiased" in 5.4, which still contradicted m7;
- the antecedent of "it" in the 8.5 lead, and the over-claim "for all of them";
- MPO's budgets in the 8.5 table, written per state;
- the clause about replay in the deadly-triad sentence of 7.1;
- the p = ∞ case of Theory E1.2 and its title;
- the Kimi sentence in E8.5, misplaced and overloading τ;
- the hypothesis named in m21;
- DAPO/CISPO normalization wording;
- the GRPO card's Cost field;
- missing prerequisite entries;
- Appendix A rows for \(A^*\) and \(\varepsilon_r\);
- the DESIGN §5 rationale for \(A^*\).

**Checks after the last edit.** `fullcheck.py` against HEAD: 0 broken links, 0 lost anchors, 0 uncited references, 0 unreferenced equations. `labelcheck.py`: 0 mismatches. `katex_check.js`: 5,170 spans, 0 errors. A test export (`/tmp/rnd/work`) gives 214 pages, with no overflow and no unrendered TeX.

**Layout regressions to fix in the layout step (m42).** The added text shifted the page breaks. New gaps of at least a third of a page, caused by blocks that must not split, appear around pp. 19 (Algorithm 2.2), 66 (Algorithm 6.2), 91 (the 8.2 policy-family table), 173 (the E8 guide box) and 201 (C.3 table). The lineage gaps of the old pp. 106–110 move to pp. 106–113. Fix all of these in one pass after the last text change, then update DESIGN §1's page count and re-export the official PDF.

**Deferred to the next batch.** m22; m24–m34, except the Ch 7, Ch 6 and Ch 8 prerequisite entries done here; m35 rows l and q; m36–m42. When the deferred m28 row for Ch 9 is done, it should also list Section 7.2, which the 9.3 table now links.

## 8. Status after the second revision batch (2026-12-19)

**Applied.** Every remaining finding: m22, m24–m34, m35 rows l and q, m36–m42. Points where the implementation departs from the proposal or goes beyond it:
- **m30, RLHF card.** Named "PPO-based RLHF", as in the 8.5 table and the rest of E4. It credits RLHF to Christiano et al. and the PPO-with-KL form to Ouyang et al. A sentence after the token reward says that the loop is Algorithm 6.3, so the card has no box. The Monte Carlo card got the same kind of note.
- **m30, E6 opener.** The two bold paragraphs now follow the card. The opener keeps the cup scenario and gains one sentence that says what the extension does.
- **m32.** The relative-trajectory-balance paragraph now ends E7.3 under the run-in label "GFlowNet objectives". The takeaways were split to follow the new order: maximum entropy, then VLA, then GFlowNet.
- **m36.** Proposition E4.5 stays, as recorded in §6.
- **m37.** The work went beyond the report's rows. Appendix A also gained the rows \(\mathcal T^\pi\), \(\mathcal T^*\), \(\mathcal T^\pi_{\mathrm{soft}}\), \(\pi^*\) (including Kimi's current-iterate tilt) and \(\varsigma\). The \(g\), \(L\), \(n\), \(p\), \(s\) and \(S\) rows are new. The \(c\), \(k\), \(v\), \(w\), \(\tau\) and \(\psi\) rows were extended, the \(c\) row with the GLIE constant and AlphaZero's normalizer. Figure E4.2 was regenerated with the subscripted Gao coefficients.
- **m39–m40.** The journal issue numbers were also added for the *Nature*, JMLR 6 and *Mathematical Programming* entries, checked against Crossref. DESIGN §6 now states the reference rules as the list follows them, including the DreamerV3 preprint exception and which entries link which kind of page.
- **m42, lineage (L1).** Shrinking Figure 9.5 (sequence policies) until 9.6 fit under it gave 5.2–5.7 pt node text, so this was rejected. Instead the models figure and the sequence figure swapped numbers and places. Models and planning (now 9.5) fits under 9.4, and sequence policies (now 9.6, laid out as before) stands alone. The family order now follows the extensions (E3 before E4–E5). The 9.2 intro and all four links were updated. The lineage takes pp. 105–110, one page fewer.
- **m42, other layout fixes.**
  - Proposition 2.13 now precedes Algorithm 2.2.
  - Figure 4.1 now precedes Algorithm 4.1.
  - Figure E4.1 follows Definition E4.2 and starts a page.
  - Two cells of the 9.3 method table were shortened, so the DPO row no longer orphans.
  - Commas moved inside the math in three places (GAE as shaping, Example B.3.2, the Theory 8.2 proof) so that no line starts with ",".
  - Removing the `---` before Part I removed a blank page 8.

**Independent change review.** Four reviewers read every changed hunk (three by region, one for the summary surfaces) and grep-checked each hunk's impact set. They re-derived:
- the compounding tilts and the linear growth of the KL bound;
- the ProRL numbers (0.0253 and 0.688);
- the KL chain rule, \(\mathcal T^*Z=\mathcal T^{\pi_Z}Z\), and the Cui cap \(c_2-c_1\);
- the baseline minimizer, the soft Bellman operator, the Ent-PPO identity, and the GRPO process-supervision advantage.

They found 2 Major problems, both fixed:
- the baseline sentence claimed that \(V^\pi\) is optimal *only* for equal score magnitudes; it now says "more generally, when \(\|\psi\|^2\) and \(Q\) are uncorrelated";
- the new \(L_t\) row miscounted residuals.

About 40 Minor and Nit follow-ups were all fixed. Examples:
- the E5 half of m27 (process rewards in GRPO, and shaping), which had been missed;
- the E5 ProRL takeaway, which was stronger than the body;
- the reason \(\mathcal T^*\) need not contract;
- the external timeout, now defined once in 3.2;
- \(\pi_0\) instead of \(\pi_{\mathrm{ref}}\) in the reset compounding;
- step 2.1 of Algorithm E4.1, which now says "once per pair and round";
- the guide boxes of Ch 7 (Proposition 2.2), Ch 9 (cards for 9.2–9.3), E4 (reset KL), E5 (Remark 2.10) and E6 (Example B);
- "control operator" renamed in the E1 card and takeaway;
- the conceptual-map caption, which now lists the cross-extension uses that are not drawn.

**Checks after the last edit.** `fullcheck.py` against HEAD: 615 anchors, 2,546 links, 0 broken, 0 lost anchors, 0 uncited references, 0 unreferenced equations. `labelcheck.py`: 0 mismatches. `katex_check.js`: 5,371 spans, 0 errors. A test export (`/tmp/rnd/work`) gives 212 pages, with no overflow and no unrendered TeX.

**Remaining gaps of a third of a page or more.** Each one is a block that must not split, or a planned break:
- p. 104 (0.38) and p. 105 (0.49): Figure 9.1, the gap that L1 accepted;
- p. 110 (0.33): the 9.3 data-regime table, a five-row `keep` table that does not fit under Figure 9.8;
- p. 170 (0.44): the E8 guide box, about 2% taller than the space left after the E8 opener;
- p. 42 (0.33): the end of Chapter 4 before the Part II break.

**PDF.** The official PDF was re-exported from the final text (212 pages), and DESIGN §1's page count was updated.

## 9. Whole-book readability and consistency pass (2026-12-19)

**Scope.** The author asked only whether the book still reads smoothly and has no internal contradictions after the two batches. Math, references and links were out of scope. Six reviewers each read one slice in full (front matter to Ch 3, Ch 4–6, Ch 7–9, E1–E4, E5–E8, Appendices A–C). A seventh compared 26 claims that recur across the book in every place they appear. The snapshot before the pass is `/tmp/pre_flow.md`.

**Result.** No Major findings. About 60 Minor and Nit findings were all applied. Of the 26 recurring claims, 22 agreed everywhere and the other 4 were reconciled. The main fixes:
- **Stale pointers left by batch 2.** "From the table above" in 6.3 pointed to a table that batch 2 had deleted. The proof of Proposition 2.13 used the "stop test" before Algorithm 2.2 defines it. "The tilt" in the Kimi paragraph, and "a different remedy" after ProRL, had lost their antecedents. A sentence in E6 repeated another after the paragraph moves.
- **Statements that contradicted each other.**
  - The E4 opener and the reference-model paragraph said the anchor is always the fixed reference; they now name the reset, DAPO and Kimi exceptions.
  - The 9.3 table's Dreamer cell said "slow target", and its AlphaZero cell said no step control; both now match E3.
  - The 8.5 takeaway said all PPO-derived methods replace the KL by clipping; it now notes that Ent-PPO keeps its KL.
  - Ent-PPO's clipping was called a "trust region" next to the statement that clipping gives no bound.
  - 6.2 said PPO "restricts" the step.
  - "A restricted actor cannot hold both peaks" ignored the mixture shown in the same chapter.
  - The Appendix C opener and the Preface described C differently.
  - "Reversed KL" in the GRPO cell is now named "reference-to-actor".
- **Vocabulary.** The Ch 4–8 guide boxes now use the Preface's five loop-stage names. The Preface conventions admit cards without an algorithm box. The extensions list and the E5, E7 and E8 bullets match their guide boxes.
- **Small items.** Unclear "it" and "this", terms used before definition (LLM, NAF, Boltzmann, SFT, \(\psi_\theta\)), and a few Appendix A rows (\(k\) for policy iteration, \(\rho^{\mathrm{ref}}\), \(\bar c\), \(q\) in Remark B.9.5).

**Checks after the last edit.** `fullcheck.py`: 615 anchors, 2,561 links, 0 broken, 0 lost, 0 uncited. `labelcheck.py`: 0 mismatches. `katex_check.js`: 5,377 spans, 0 errors. Export: 212 pages, no overflow, no unrendered TeX. One cell of the C.3 table was shortened so that the table fits on its page again (it had left 0.44 of p. 200 blank). The official PDF was re-exported.
