# Review report: presentation (2026-12-23, round 4)

- **Text reviewed:** commit e645308 plus the uncommitted presentation edits of the same day (Section 7 of the round 3 report). Line numbers refer to that text, before Figure 8.1 was moved and page breaks were added.
- **Question:** do the notes read as the author's house style intends, and are the shortened statements (openings, takeaways, captions) as careful as the full ones?
- **Readers:** three, each reading one range in full: lines 59-3032, 3033-5350, 5351-7606. The reference list was not read. All are models with related blind spots. Cited papers were not opened, and the mathematics was not re-derived beyond spot checks.
- **Result:** 10 Major, 58 Minor, 9 patterns. (The author was first told 12 Major, from a draft of part 1; its final version counts two of them as Minor.)
- **State:** ALL APPLIED (2026-12-23), checked by readers who had not written the edits. See "How it was applied" at the end.

## Decisions proposed by the moderator

Accept all findings, with these exceptions:
- Part 2, Minor 5: the added words "bounded and" are left out. Convergence needs steps that are not summable, not bounded ones (checked independently the same day). **Reversed later the same day:** Theory 8.2(iii) states bounded steps and a full-support start, so the definition that cites it now states both.
- Part 2, Minor 11: applied to the present wording of the paragraph.
- Part 1, pattern P3, line 1097 ("lets the steps travel any distance"): kept, because it explains the condition better than the replacement.

## Part 1. Preface to Chapter 6

### Verdict

The range reads as written academic text that a research student can learn from. Model and assumptions precede derivations, examples mostly follow results, and numbers in the running example are explained. The main weakness is in the compressed statements: a few takeaways drop a condition that the theorem states, and some cards, openings and captions say more than the text. The second, smaller weakness is prose: several paragraphs carry four or five claims each, and some sentences announce or instruct instead of stating. Major findings use one test: a student who learned only the quoted sentence would apply it where it fails, or cannot carry the passage out.

### Major

**M1. L915 (Chapter 2 takeaway), terminal condition dropped.**
Quote: "Adding \(\gamma\Phi(s')-\Phi(s)\) to the reward shifts every action value by \(-\Phi(s)\) and leaves every advantage and the optimal policies unchanged, so potential-based shaping can densify a sparse reward safely."
Cost: [Remark 2.10] requires a bounded \(\Phi\) that is zero at the terminal state. Without that, shaping can change the optimal policy in episodic tasks, and "safely" hides the condition.
Replace with: "For a bounded potential \(\Phi\) that is zero at the terminal state, adding \(\gamma\Phi(s')-\Phi(s)\) to the reward shifts every action value by \(-\Phi(s)\) and leaves every advantage and the optimal policies unchanged, so potential-based shaping can densify a sparse reward."


**M2. L916 (Chapter 2 takeaway), asymptotic bound stated as holding throughout.**
Quote: "In the worst case, approximate policy iteration with evaluation error at most \(\varepsilon\) in sup-norm is guaranteed only to within \(2\gamma\varepsilon/(1-\gamma)^2\) of optimal, about \(2\times10^4\varepsilon\) at \(\gamma=0.99\)."
Cost: [Theory 2.14] bounds the limit superior. Early iterates can be much further from optimal.
Replace with: "Approximate policy iteration with evaluation error at most \(\varepsilon\) in sup-norm is guaranteed only asymptotically: the limit superior of its loss is at most \(2\gamma\varepsilon/(1-\gamma)^2\), about \(2\times10^4\varepsilon\) at \(\gamma=0.99\)."


### Minor (most useful first)

1. **L1213 (Q-learning card).** "so behavior can explore while the target is optimal". The target is greedy for the current estimate, not optimal (the section then shows its upward bias). Replace with "so behavior can explore while the target is greedy."

2. **L2376.** "Entropy and KL divergence measure and limit a policy change, and the exponential tilt is ... Entropy also enters PPO's bonus and SAC's objective". Entropy does not measure change. Replace the two sentences with: "KL divergence measures a policy change and can be used to limit it, and the exponential tilt is the closed-form solution of a KL-regularized improvement step. Entropy, the companion quantity, enters PPO's bonus and SAC's objective, and [Section 7.3](#sec-7-3), [Chapter 8](#sec-8), and [Extension E4](#ext-sequences) reuse the tilt."

3. **L2209 (Figure 5.1 caption).** "so an intermediate \(\lambda\) usually works best". No measure and no support in the body; (b) is only a sketch. Replace with "so in this sketch the summed error is smallest at an intermediate \(\lambda\)."

4. **L2592 (Figure 6.1 caption), condition missing.** "the plain gradient \(\partial J/\partial z=0.9\,p(1-p)\)". The factor \(0.9\) holds only at \(p_{\mathrm{go}}=\tfrac12\) (L2584), which the caption omits. Replace "At \(s_1\) with logit difference \(z\)" with "At \(s_1\), with \(p_{\mathrm{go}}=\tfrac12\), logit difference \(z\)".

5. **L406 (Chapter 1 takeaway).** "Discounting equals, in expectation, a geometric stopping time with mean \(1/(1-\gamma)\)." A discounting rule cannot equal a time. Replace with "In expectation, the discounted objective equals that of an undiscounted task that ends with probability \(1-\gamma\) after every step, whose length is geometric with mean \(1/(1-\gamma)\)."

6. **L123 (Preface).** "The policy-gradient updates of Chapters 5–6 can use only data generated by the current policy". [Section 3.4](#sec-9-1) (L1351) says these updates "must use route (a) or fresh data", so "only" contradicts it. Replace with "The policy-gradient updates of Chapters 5–6 are computed from a fresh batch of the current policy, since older data would need action ratios and would still have outdated state visitation; off-policy actor–critic methods, which train the policy through a learned action-value function, reuse older data ([Chapter 7](#sec-7))."

7. **L1103.** "the optional [Section E3.1](#ext-models-1) bound covers the part of this estimate's error that comes from the estimated transitions. An estimated reward with sup-error ..." The reader does not know which bound. Replace with "the simulation lemma of the optional [Theory E3.1](#theory-e2-1) bounds the part of this estimate's error that comes from the estimated transitions. An error of at most \(\varepsilon_r\) in the estimated expected reward adds at most \(\varepsilon_r/(1-\gamma)\)."

8. **L913 (takeaway).** "Acting greedily on the exact \(Q^\pi\) never lowers the value at any state, so policy iteration ... stops after finitely many improvements". "Never lowers" alone does not give termination. Replace the bullet up to "at an optimal policy" with "Each greedy step on the exact \(Q^\pi\) lowers the value at no state and raises it somewhere unless the policy is already greedy. A finite MDP has finitely many deterministic policies, so policy iteration with exact evaluation stops after finitely many improvements at an optimal policy".

9. **L1401 (Chapter 3 takeaway), visitation condition only implied.** Quote: "Tabular TD(0) converges even though its target uses an inaccurate estimate: [...] and Robbins–Monro steps average out the noise." Cost: [Theory 3.3] also needs every state to be updated infinitely often. A state that is updated finitely often does not converge. The Q-learning takeaway two lines below keeps the condition. Replace with: "Tabular TD(0), with every state updated infinitely often, converges even though its target uses an inaccurate estimate: the sampled target has mean \(\mathcal T^\pi\widehat V\), the backup of a \(\gamma\)-contraction whose fixed point is \(V^\pi\), and Robbins–Monro steps average out the noise."

10. **L1760 (takeaway).** "With on-policy stationary sampling, linear TD converges to ..." drops fixed-policy evaluation and the step sizes, in a chapter about control. Replace with "For a fixed policy in an ergodic continuing task with on-policy stationary sampling and suitable diminishing step sizes, linear TD converges to the projected Bellman fixed point, within a factor \(1/\sqrt{1-\gamma^2}\) of the best error the features allow."

11. **L1323.** "so the soft value of noisy estimates overestimates the soft value of the error-free action values." The display above is about expectations. Replace with "so on average the soft value of noisy estimates is at least the soft value of the error-free action values."

12. **L2756 (Algorithm 6.1, step 1.2; also L1853), the sampled item is not named.** "ending each rollout with probability \(1-\gamma\) after every step ([Definition 5.1](#def-5-1)) and counting a draw that lands in the terminal state as a batch item with zero score". The reader cannot tell which item of a rollout is the "draw". Replace with "ending each rollout with probability \(1-\gamma\) after every step, keeping the last executed pair ([Definition 5.1](#def-5-1)), and counting a rollout that terminates before that stop as a batch item with zero score". At L1853 replace "therefore samples from \(\omega_\gamma^\pi\)" with "therefore samples from \(\omega_\gamma^\pi\) when the state of the last step is kept".

13. **L2063.** "each batch supports one gradient step ([Chapter 6](#sec-6))". Chapter 6 then gives PPO several epochs on one batch. Replace "one gradient step" with "one plain gradient step", the wording of L2354.

14. **L804 (opening of Section 2.5).** "The fixed point \(Q^\pi\) of [Section 2.4](#sec-2-4) ranks alternatives to the policy that produced it." It states neither the problem nor the result, and "alternatives to the policy" is unclear. Replace with "The action values \(Q^\pi\) of [Section 2.4](#sec-2-4) show which policies improve on \(\pi\): a candidate whose expected \(Q^\pi\) is at least \(V^\pi\) at every state is at least as good as \(\pi\) at every state."

15. **L1404 (takeaway).** Three routes and their conditions sit in one sentence with nested parentheses and a semicolon, so the reader cannot tell which condition belongs to which route. Replace with "An update can use another policy's data in three ways. An action ratio needs coverage. A target conditioned on the stored action, such as the one-step Q-learning or Expected-SARSA target at the stored pair, needs no ratio. The next actions inside those targets, maximized or averaged under \(\pi\), are queried actions: the data constrain their values only where the data cover them, and elsewhere only generalization does."

16. **L2979 (PPO entropy paragraph).** One paragraph holds the bonus's purpose, its KL form, the contrast with SAC, a fixed-point claim and parameter sharing, and "the policy is stationary under this loss" leaves open which policy collected the data. Break before "On a bounded action set" and before "Take a tabular softmax policy", and replace the two sentences starting at "Take a" with: "For a tabular softmax policy with \(c_H>0\) and exact, unstandardized advantages, the expected gradient over the sampled actions vanishes at the collection policy \(\pi\) when \(\pi(\cdot\mid s)\propto e^{Q^\pi(s,\cdot)/c_H}\) at the visited states."

17. **L2584.** "so a fixed step size stalls exactly where the policy is nearly right". \(p(1-p)\) also vanishes where the policy is nearly wrong. Replace with "so a fixed step size stalls when the policy is nearly deterministic, even where it is nearly right."

18. **L2361 (guide box).** "How far can a policy move before estimates made under the collection policy stop being valid". No distance is given, and the text says the bound's coefficient is too conservative to set a step size. Replace with "How does the error of estimates made under the collection policy grow as the policy moves away from it ([Section 6.2](#sec-6-2), [Theory 6.13](#theory-6-13))?"

19. **L1693 (Theory 4.4, "Why it matters").** The first sentence, "The evaluation \(\widehat Q^B(s,a^\star)\) no longer carries the upward selection bias of [Theory 3.6]", restates the Claim. The reader meets the same statement twice. Delete that sentence.

20. **L2934 (Figure 6.2 caption).** "so nothing pulls \(\rho\) back toward the interval". Stronger than the figure shows: it is one sample's term, and Example 6.15 notes that other samples move shared parameters. Replace with "so this sample's term does not pull \(\rho\) back toward the interval".

### Patterns

**P1. Announcements instead of statements** (about 6 to 8 in the range).
- L1871 "Two facts do the work." Delete.
- L2429 "Three facts are worth remembering." Delete.
- L2710 "The exponential tilt of [Proposition 6.2] enters here." Delete, and in the next sentence write "turns the tilt of [Proposition 6.2](#prop-6-2) into a softened policy-iteration step".

**P2. Instructions in "Design choice" paragraphs, where the method should be the subject** (about 3 to 5).
- L1964 "Assume nothing beyond the policy's own probabilities, and replace ..." Replace with "REINFORCE assumes nothing beyond the policy's own probabilities and replaces \(Q^{\pi_\theta}\) by the observed complete return, which is unbiased but noisy."
- L2077 "Trade the unbiased but noisy return for a learned evaluator." Replace with "Actor–critic methods trade the unbiased but noisy return for a learned evaluator."
- L2596 "Measure each step by how far it moves the action distributions, and take ..." Replace with "The natural gradient measures each step by how far it moves the action distributions and takes the steepest-ascent step under that measure."

**P3. Figurative or colloquial phrasing** (about 6 to 10).
- L1097 "The first condition lets the steps travel any distance" -> "The first condition makes the total step length unbounded".
- L1781 "controlled steps (natural gradient, TRPO, PPO) make it safe to follow" -> "natural gradient, TRPO, and PPO control how far each step follows it".
- L2354 "PPO flattens the incentive to move the policy beyond a fixed range" -> "PPO removes each sample's incentive to move its probability ratio beyond a fixed range".

**P4. Passages that carry many separate claims** (about 6). Worst: L2979 (Minor 16); L2016 (break before "Writing", which starts the question of the best baseline); L1404 (Minor 15).

### Rules of STYLE.md that did not help

- "A chapter opens with statements: the problem it takes up and its main result." Chapter 1 (L256) only sets up notation and has no main result; forcing one would add filler.
- "Color is never the only distinction." Figure 5.1(a) separates five curves by shades of one blue with identical markers. It is readable because the curves are ordered as the legend is and lightness survives grayscale, so I did not list it as a finding. The rule could say whether an ordered lightness ramp counts.

### Coverage

- Read in full, in order: lines 59-3032.
- Read elsewhere: Theory E3.1 (about L5021-5046), Definition B.4.1, Proposition B.4.2 and Remark B.4.5, Proposition E5.2 and the text after it, Theory 8.3.
- Figures looked at in the PDF at 80 dpi: conceptual map, 1.1, 1.2, 3.1, 4.1, 5.1, 6.1, 6.2. No unreadable figure or unnamed axis.
- Not checked: a full re-derivation of the mathematics (spot checks of worked numbers only), claims attributed to external papers, references, and page layout beyond the pages rendered for the figures.

## Part 2. Chapters 7-9, Extensions E1-E3

### Verdict

The range reads as written academic text that a graduate reader can learn from. Openings, algorithm boxes and theory blocks are consistent, the derivations can almost all be redone, and the worked examples follow their results. The main weakness is compression in the shortened statements: the Chapter 8 opening contradicts a theorem, two takeaways drop a condition without which they are false, and a few others are stronger or less precise than the text. A secondary weakness is overloaded summary sentences, above all in the Chapter 8 takeaways.

### Major

**M1. L3578, the Chapter 8 opening contradicts Theory 8.8.**
"but a single-bump actor, such as a Gaussian or SAC's squashed Gaussian, cannot hold both"
Cost: Theory 8.8 and the text after it show that the squashed Gaussian can be bimodal, so the reader takes away a false fact and then meets its refutation.
Replace with: "but a Gaussian, which has a single mode, cannot hold both, nor can SAC's squashed Gaussian, whose modes are pronounced only near the action bounds, and the resulting fitting error can consume the improvement."
(The replacement covers the rest of that sentence.)

**M2. L4991, the E2 takeaway omits greedy action choice.**
"whereas Q-learning with optimistic initial values (\(\widehat Q_0\equiv1\)) and step size one succeeds within \(n+1\)"
Cost: Q-learning is off-policy, so with uniform behavior it still waits \(2^n\) episodes; Theory E2.3 (ii) needs greedy actions.
Replace with: "whereas Q-learning that acts greedily with random tie-breaking, from optimistic initial values (\(\widehat Q_0\equiv1\)) and with step size one, succeeds within \(n+1\)."

**M3. L3557, the twin-minimum takeaway omits unbiasedness.**
"The twin minimum is pessimistic by half the mean absolute disagreement of the critics' errors at an action chosen independently of them"
Cost: for biased critics the statement is false, since their mean bias enters too.
Replace with: "For unbiased critics, the twin minimum is pessimistic by half the mean absolute disagreement of the critics' errors at an action chosen independently of them,"
(keep the rest of the sentence).

### Minor

1. **L4282, takeaway is garbled.** "a Gaussian fit to weighted candidates is moment matching: on Example B its mode sits at the worst candidate, a squashed Gaussian's best case at the peaks \(\pm1\) is a 1.3% dip" joins two unrelated facts, and the second cannot be parsed. Replace the bullet with: "- Target-to-actor KL is weighted maximum likelihood, and a Gaussian fit to weighted candidates is moment matching. On Example B the mode of the fitted Gaussian sits at the worst candidate, whereas a two-component mixture can hold both peaks. A zero-mean squashed Gaussian with its modes at \(\pm1\) has only a 1.3% dip between them ([Theory 8.8](#theory-7-7))."

2. **L3831, two numbers for one quantity.** "(about \(\alpha_{\mathrm{ent}}\ln2\) of soft value, here \(0.70\,\alpha_{\mathrm{ent}}\))" leaves the reader unsure which is the value. Replace with: "(here \(0.70\,\alpha_{\mathrm{ent}}\) of soft value, close to the \(\alpha_{\mathrm{ent}}\ln2\) that losing one of two equal peaks costs in entropy)".

3. **L4237, AWR limit overstated.** "That single step cannot combine good actions recorded in different episodes into a better multistep plan." One statewise tilt does change several states at once; what it cannot do is credit an action for a better continuation. Replace with: "That single step scores each action with \(\mu\)'s own continuation, so it cannot credit an action for a better continuation recorded in another episode."

4. **L4310, "None covers all three" can be read too widely.** "which guarantees survive the combination of sampled data, function approximation, and off-policy reuse that deep RL uses in practice. None covers all three." Cost: taken as a claim about all theory, it conflicts with L1562 (gradient-TD and emphatic-TD restore stability off-policy with linear features). Replace the last sentence with: "None of the guarantees listed in [Section 9.1](#sec-10-1) covers all three."

5. **L3799, Definition 8.5 leans on the section's setting.** "Tightening a proximal control therefore only slows training toward the same optimum, as long as the steps \(1/\eta_k\) are not summable ([Theory 8.2](#theory-8-4)(iii))." Cost: inside a definition it can be carried to TRPO or PPO with estimated critics. Replace with: "With exact action values in a finite MDP, tightening a proximal control therefore only slows training toward the same optimum, as long as the steps \(1/\eta_k\) are bounded and not summable ([Theory 8.2](#theory-8-4)(iii))."

6. **L4990, the IQL takeaway leaves out "exact".** "and cannot exceed that action." Cost: the ceiling of [Theory E2.2](#theory-9-7) is for the exact expectile, whereas the Limits paragraph says a learned \(V_\xi\) can overestimate. Replace with: "and, computed exactly, cannot exceed that action's value."

7. **L5334, model bound without its conditions.** "a per-step kernel error \(\varepsilon\) shifts values by at most \(\gamma\varepsilon R_{\max}/(1-\gamma)^2\), and planning loses at most twice that." Theory E3.1 assumes a shared expected reward, and the second part needs an optimal policy of the learned model. Replace with: "with the expected reward known, a per-step kernel error \(\varepsilon\) (in \(\ell_1\)) shifts the value of a fixed policy by at most \(\gamma\varepsilon R_{\max}/(1-\gamma)^2\), and exact planning in the model loses at most twice that."

8. **L5337, search guarantee stronger than Limits.** "Tree search is a policy-improvement operator:" The Limits paragraph says that the visit-count target is only as good as the number of simulations. Replace with: "Tree search acts as an approximate policy-improvement operator:".

9. **L4992, exploration takeaway stronger than E2.3.** "Useful exploration is directed by epistemic uncertainty and coordinated across steps" turns "may require" into a necessity. Replace with: "- Efficient exploration is typically directed by epistemic uncertainty, and reaching distant states may also require coordination across steps; count, novelty, and posterior-sampling methods address these two needs differently."

10. **L4278, takeaway 1 is one very long sentence.** The reader cannot keep the four departures apart. Replace with: "- Nearly every improvement rule of Chapters 2–8, and the extension methods in the table of [Section 8.5](#sec-8-5), is a choice of the ingredients of one generic step, [Eq. (8.1)](#eq-8-9) (a utility, a proximal weight, a fixed-reference regularizer, and a projection), or an approximation of one. The main departures are three. TRPO, AlphaZero and (through its k3 gradient) GRPO reverse the KL direction. MPO adds a trust region to the projection. PPO, PPO-based RLHF, GRPO and DAPO clip the ratio in place of a proximal KL term, whereas Ent-PPO keeps its unit-weight KL and adds clipping."

11. **L5077, the discrepancy is nested inside the identity.** (On the stylecheck list; reported because the direction of the bound is lost, not for length.) Replace with: "For a fixed policy and a model that shares the true expected reward, as in that theorem, unrolling the identity over time writes \(V-\widehat V\), the true minus the model value, as the discounted sum of \(\gamma(P_\pi-\widehat P_\pi)V\) along the model's own trajectory. A reward penalty at least as large as the absolute value of this discrepancy therefore makes the penalized model value a lower bound on \(V\) ([Yu et al., 2020](#ref-yu-2020-mopo))."

12. **L4581, a coupling that names no coupling.** "Each path requires particular operations from the policy family" does not say what is forced. Replace the bullet with: "- **Actor path and policy family.** The actor path restricts the policy family, since each path requires particular operations from it ([Section 8.2](#sec-8-6-2))."

13. **L5112, "Fixes" line misreads.** As written, AlphaGo improved the hand-built evaluations. Replace with: "> - **Fixes:** reliance on hand-built game-tree evaluations, and AlphaGo's reliance on human games and rollouts ([Silver et al., 2016](#ref-silver-2016))."

14. **L4774, "a projected loss" is not defined.** Replace "The networks minimize a projected loss, not a Wasserstein loss: the quantile loss (its Huber-smoothed version only as \(\kappa\to0\)) is unbiased for the 1-Wasserstein projection" with "Neither method minimizes a sample Wasserstein loss: the quantile loss (its Huber-smoothed version only as \(\kappa\to0\)) gives unbiased sample gradients for the 1-Wasserstein projection".

15. **L3827, Section 8.2 opens without its result.** The reader meets Example B and the terms "ideal target" and "policy family" before knowing where the section goes. After the first sentence add: "The general result is that the realized one-step improvement equals the ideal improvement plus the change due to fitting ([Proposition 8.9](#prop-8-2)), so fitting error can consume the gain." Then replace "then measures it in general ([Proposition 8.9](#prop-8-2))" with "then states this decomposition".

16. **L4910, "the maximal value of the exponential tilt".** A tilt is a distribution and has no maximal value. Replace with: "It is the maximal value of the KL-penalized objective that the exponential tilt of [Section 6.1](#exponential-tilt-identity) attains, with \(\mu\) as reference and \(Q(s,\cdot)\) as utility."

17. **L4939, an interpretation written as fact.** "The gap is a case of fitting consuming improvement" is not presented as the source's finding. Replace with: "The gap can be read as a case of fitting consuming improvement ([Section 8.2](#sec-8-1))."

18. **L4206, scope of "With the clipping used in practice".** It can be read as saying that practical AWR is filtered behavior cloning at any \(\eta\). Replace "With the clipping used in practice, every" with "With the clipping used in practice, in the same limit every".

### Patterns

1. **Several claims chained into one summary or closing sentence** (about 10 in the range). Worst: L4278, L4282, L5077. Split at each claim.
2. **A shortened statement drops a condition of its result** (M2, M3 and Minor 5-9). Worst: L4991, L3557, L5334. When editing a takeaway, reread the theorem's Setting.

### Rules of STYLE.md that did not help

- "no colloquial or personifying phrases": applied strictly it would rewrite L3177, "DDPG's actor climbs whatever the critic reports", which states the Chapter 7 mechanism clearly.
- "Do not open sentence after sentence with The, For, If or In.": in Theory 8.8 the openings "For \(\mu=0\)" and "For any \(\mu\)" mark the case distinctions and should stay.

### Coverage

- Read in full: lines 3033-5355, plus the Preface and notation table (112-247) and the stylecheck list. Outside the range, only L1562 and a few anchors were looked up.
- Figures viewed in the PDF: 7.1, 7.2, 8.1, 9.1-9.8, E2.1, E3.1, E3.2. No finding: axes are named and captions agree with the text. The 8.5 table was viewed on its first page only.
- Recomputed by script: the Example A policy iterates, the mode positions and density ratios of Theory 8.8, the PUCT scores of Figure E3.1, the mixture and Gaussian log likelihoods of Section 8.3, and the expected loss of the model-error example.
- Not checked: figure scripts, Monte Carlo and numerical-fit values, citations against their sources, the cited appendices, and the later pages of the 8.5 and 9.3 tables as rendered.

## Part 3. Extensions E4-E8, appendices

### Verdict

The range reads as written academic text and a reader can learn from it. Conditions are mostly stated, proofs can be followed, the figures agree with the text, and the appendices do their reference job. The main weakness is compression: claims are attached to one another by trailing appositives ("..., the X that ..."), and a few long paragraphs carry four or five ideas, so the reader has to reparse. A second, smaller weakness is that some takeaways and one-line lead-ins drop a condition that the full statement carries. Only a handful of places are wrong or lose the reader, and each has a short repair.

### Major

**M1. Line 6220 (E6, "Action generation and execution rule"). False as written.**
"The trajectory factorization of [Section 1.2] assumes one policy query per environment transition. Two separate choices relax it:" The first bullet (action generation) says its internal steps are not environment transitions, so it relaxes nothing. The reader cannot see how flow sampling changes the factorization.
Replace "Two separate choices relax it:" with:
> Two choices about a query are separate, and only the second, the execution rule, relaxes this assumption:

**M2. Line 6216 ("Why RL needs a chunk-aware critic"). Contradicts its own paragraph.**
"The update rule of the base method stays the same, and only the execution rule changes." Two sentences earlier, the actor output and the critic's object change, and the paragraph ends by requiring a new backup.
> The base method keeps its form of actor update, whereas the actor's output, the execution rule and the critic target change.

**M3. Line 6214 (cup example). Missing condition.**
"a chunk that spans the pause and the grasp commits to the whole sequence at once, so no single frame has to decide when the wait ends." Under receding-horizon execution (the card: execute the first \(h\), then replan) this fails when \(h\) is shorter than the pause plus grasp, because a mid-pause frame is queried again.
> In the cup example that opens this extension, a chunk whose executed prefix spans the pause and the grasp commits to both at once, so no frame inside that prefix has to decide when the wait ends.

**M4. Lines 6731 and 6733 ("Detailed balance as a soft TD error"). The reader is lost.**
"With the edge reward X, the edge reward of Theory E8.5 plus the sampled entropy term, the logarithm of the detailed-balance residual, Y, is the negative of ..." Three comma appositives hide which phrase is the subject. Line 6733 has the same shape ("Summing ... telescopes, because ..., to the TB residual ..., and the TD residuals sum to its negative, the Monte Carlo error ...").
Replace the second and third sentences of line 6731 with:
> Define the edge reward \(r(s,v):=\log P_B(s\mid v)-\log P_F(v\mid s)\), which adds the sampled entropy term to the edge reward of [Theory E8.5](#theory-e6-5). The logarithm of the detailed-balance residual is \(\log F(s)+\log P_F(v\mid s)-\log F(v)-\log P_B(s\mid v)\). It is the negative of the one-step residual \(r(s,v)+\log F(v)-\log F(s)\) of [Eq. (3.2)](#eq-3-2) with \(\gamma=1\).

Replace the first sentence of line 6733 with:
> Along a complete path the intermediate \(\log F\) cancel, and \(F(x)=R(x)\). The detailed-balance residuals therefore sum to the TB residual with \(\zeta_Z=\log F(s_{\mathrm{root}})\). The TD residuals sum to its negative, which is the Monte Carlo error of [Eq. (3.4)](#eq-3-3) at \(\gamma\lambda=1\).

**M5. Line 5673. Contradicts Theory E4.8.**
"IPO ... removes the unanchored minimizer". The theory box just above proves that there is no finite minimizer, so there is nothing to remove.
> IPO ([Azar et al., 2024](#ref-azar-2024)) gives the loss a finite minimizer by regressing \(\Delta_\theta\) to the finite target \(1/(2\beta)\) ([comparison below](#pref-family-table)).

### Minor (most useful first)

**1. Lines 5754 and 5571: the DPO offset is dropped.** The reader may think the reward equals the log ratio, although Proposition E4.6 has an offset.
- 5754: "DPO writes the reward as \(\beta\log(\pi/\pi_{\mathrm{ref}})\)" -> "DPO writes the reward, up to a prompt-dependent offset, as \(\beta\log(\pi/\pi_{\mathrm{ref}})\)"
- 5571: "This loses nothing, because every reward has such a form." -> "This loses nothing for the comparisons, because every finite reward has this form up to a prompt-dependent offset, which cancels between two outputs of the same prompt."

**2. Lines 6770 and 6774: two E8 takeaways are stronger than the text.** Detailed balance alone does not give \(R/Z\), and an arbitrary potential can change the target.
- 6770: "Detailed balance implies" -> "Detailed balance with terminal flows \(F(x)=R(x)\) implies"
- 6774: "potential-based shaping leaves its target unchanged" -> "potential-based shaping with \(\Phi=0\) at completed objects leaves its target unchanged"

**3. Line 6498: E7 takeaway lacks two conditions.** "both modes of a bimodal target survive" holds for the exact field integrated exactly (lines 6420, 6458).
> The unrestricted optimum is the mean velocity, not the mean action, so, under the transport conditions of [Appendix B.10](#appendix-b-10) and with exact integration, both modes of a bimodal target survive.

**4. Line 6165: E5 takeaway widens the setting.** The formula at line 6037 is for a tabular softmax policy at one state.
- "For a softmax policy, to first order," -> "For a tabular softmax policy at one state, to first order,"

**5. Line 5501: the mechanism is stated backwards.** "keeps that effect through the returns of later tokens". The effect enters through the return of each token, which contains the later KL terms.
> k1 placed in the reward keeps that effect, because the return at each token includes the k1 terms of all later tokens, and so yields the gradient of the sequence-level KL.

**6. Line 5952: overstatement.** "long incorrect outputs escape most of their penalty". The total weight over the output is still \(\widehat u^{\mathrm{rel}}\); only the per-token weight is diluted.
- "and long incorrect outputs escape most of their penalty" -> "and long incorrect outputs are penalized only weakly per token"

**7. Line 5547: guess written as a law.** "stops tracking it once the proxy itself is optimized" is stronger than line 5517 ("can keep rising").
- "stops tracking it" -> "can stop tracking it"

**8. Line 5541: the TD3 contrast does not parse.** "TD3's actor climbs one critic, but a policy optimized against the minimum selects by the minimum itself. It can therefore exploit ..." The reader cannot tell what "selects by" or "It" refers to.
> TD3's actor, however, climbs a single critic, whereas here the policy is optimized against the minimum itself. The policy can therefore select outputs on which all the models err upward, even when their errors are independent.

**9. Line 6154: the example does not match the description before it.** The loop samples several outputs from the current policy, but STaR keeps one greedy rationale and refits the original model.
> STaR ([Zelikman et al., 2022](#ref-zelikman-2022)) is an early variant: it keeps one greedily decoded rationale per question when its answer is correct, and each round it refits the original model, not the current one, on the kept rationales.

**10. Line 6047: a list item that is not what the list announces.** The lead-in is "Remedies act on the clip bounds or on this covariance", and the third bullet is a report that other remedies failed. Take it out of the list:
> The same study reports that naive entropy bonuses and a reference KL penalty were hyperparameter-sensitive or harmful to performance.

**11. Line 5746: "All reported gains" has no antecedent.** No gain was mentioned.
> Where these papers report gains over PPO, GRPO and preference-optimization baselines, the gains are the authors' own claims.

**12. Lines 6191 and 5353: E4 and E6 open without their main result.** The reader does not know where the extension is heading. Add one sentence to each.
- E6, after the last sentence of 6191: "The main result is that the critic must evaluate the execution rule actually used, and that the resulting multistep target needs no importance correction when the stored actions were fixed at the query state ([Proposition E6.2](#prop-e4-2))."
- E4, after "and direct preference optimization.": "Its main results are that the KL-regularized RLHF optimum is an exponential tilt of the reference ([Proposition E4.4](#prop-e3-4)) and that this identity turns preference pairs into a classification loss on the policy ([Section E4.3](#ext-sequences-4))."

**13. Line 5980: an aside built from undefined objects.** "On the token tree with \(R=\dots\) ... trajectory-balance loss ... at \(\zeta_Z=\log Z\)" uses E8 notation, and line 6762 repeats the whole correspondence. Replace the two sentences from "On the token tree" through "fixed-reference RLHF target." with:
> Up to the factor \(\tau^2\), this is the trajectory-balance loss of the optional [Section E8.3](#extension-gflownets-3), with \(\log Z\) estimated rather than learned; [Section E8.5](#extension-gflownets-5) states the correspondence in full.

**14. Line 7515: a missing premise.** "A flow with a Lipschitz inverse preserves absolute continuity of the base density, so the field must become singular" skips why this matters for point masses.
> A flow map with a Lipschitz inverse keeps an absolutely continuous base law absolutely continuous, so it cannot produce point masses; the field must therefore become singular at \(u=1\).

**15. Line 7392: B.9 opens with a naming sentence, not the problem.**
> A single-sample KL estimator can have the right mean and still give the wrong gradient when the sampled tokens are held fixed. The penalty \(\rho^{\mathrm{ref}}-\log \rho^{\mathrm{ref}}-1\) with \(\rho^{\mathrm{ref}}=\pi_{\mathrm{ref}}/\pi_\theta\), used by GRPO and called k3 in [Proposition B.9.4](#prop-b-9-4), is such a case: its mean is the actor-to-reference KL, but its gradient at the collection parameters is that of the reverse KL.

**16. Line 7190: "\(2\alpha\) rather than \(20\alpha\)" does not say which step gives which.**
> In [Example A](#example-a), where \(\gamma=0.9\), this step moves the logit difference by \(2\alpha\), whereas the NPG iteration moves it by \(20\alpha\).

**17. Line 6476: "The support entries of the first two are the offline trade-off" does not parse.**
- -> "The support risks that the table lists for the first two routes are the two sides of the offline trade-off of the optional [Sections E2.1](#sec-9-2)–[E2.2](#sec-9-3)."

**18. Line 6493: \(x\) changes meaning inside E7.** It is the intermediate flow position elsewhere in E7 (line 6358) and the final sample here; Appendix A lists only the former for E7.
> It regresses \(\zeta_Z+\log P_{F,\theta}(\tau)-\log p_{\mathrm{prior}}(\tau)-\log r(a)\) to zero, where \(a\) is the sample at the end of the denoising path \(\tau\), so the fitted sampler is the prior tilted by \(r\).

**19. Line 5970: "the gradient of \(2\arcsin\sqrt p\) instead of \(p\)"** compares a gradient with a function.
- -> "the gradient of \(2\arcsin\sqrt p\) instead of that of \(p\)"

**20. Line 6281: "contains the same backup"** opens a remark with no antecedent for "same".
- "contains the same backup" -> "contains the backup of the chunk target"

### Patterns

**P1. Trailing appositives and "which" chains that carry the second claim.** About 20 in the range; M4 is the worst. Three more:
- 5847: "The group mean contains the output it scores, the dependence of a baseline on its own sample that [Theory 5.4] warns about" -> "The group mean includes the output that it is subtracted from. This is the dependence of a baseline on its own sample that [Theory 5.4](#theory-5-5) warns about ([Remark B.2.2](#rem-b-2-2))."
- 6126: "This is again a tilt, of the binary verdict with a prompt-dependent temperature" -> "This is again a tilt, with the binary verdict as utility and a prompt-dependent temperature"
- 6727: "and the dropped constant is the baseline invariance of [Proposition 5.3]" -> "and the fact that the constant drops out is the baseline invariance of [Proposition 5.3](#prop-5-4)"

**P2. Paragraphs or sentences with several unrelated ideas.** About 8. Splitting is enough; no rewording is needed.
- 6762 (about 300 words: target, DPO link, objective equivalence, REINFORCE, Kimi). Break before "DPO removes" and before "Kimi k1.5's squared residual".
- 6478 (tilted target, expressiveness, definition of score, three papers). Break before "A diffusion policy's *score*" and before "[Ma et al., 2025]".
- 5481: the parenthetical of exceptions splits "anchor the policy" from "to the frozen reference model". -> "Unless a method says otherwise, this extension and [Extension E5](#ext-rlvr) anchor the policy to the frozen reference model \(\pi_{\mathrm{ref}}\) above and measure drift by \(D_{\mathrm{KL}}(\pi_\theta\,\|\,\pi_{\mathrm{ref}})\). The exceptions are the mirror-descent variant of iterative DPO, and DAPO and Kimi k1.5 in E5."

**P3. Announcements without content.** About 6.
- 6144: delete "Two consequences." (neither remark follows from the proposition as a consequence).
- 5677: "The contrast with MPO and AWR ([Sections 8.3]–[8.4]) shows what is fitted." -> "DPO differs from MPO and AWR ([Sections 8.3](#sec-8-3)–[8.4](#sec-8-4)) in what is fitted."
- 6519: delete "No later chapter depends on this extension." (it is the last one).

### Rules of STYLE.md that did not help

- "No ... colloquial or personifying phrases." Too strict if read literally. "DPO reads it backward" (5571) and "the optimizer finds and exploits its errors" (5353) are clearer than any impersonal rewrite, and I would keep them.
- "Cards, algorithm steps, lists, tables, captions and proofs may be terser." Too loose for takeaway bullets: lines 5754 and 5755 use it to chain three or four claims by semicolons in the place a reader goes for a quick check.
- "A chapter opens with statements: the problem it takes up and its main result." Applied strictly, it would remove the cup scenario at 6191, which is the best motivation in the range. Adding the result (Minor 12) is enough.

### Coverage

- Read in full: notes.md 5351-7605; the Preface and Notation (112-247) for conventions.
- Figures viewed in the PDF: E4.1, E4.2, E5.1, E7.1, E8.1. All are readable and agree with their captions; no finding.
- Not checked: claims attributed to cited papers against their sources (for example, line 6764 reports "average gains of 10.0% over GRPO" without naming the metric, and I did not guess it); link targets and most cross-references into Chapters 1-9 and E1-E3; Appendix A row by row against every use; the mathematics beyond what the presentation required.

## How it was applied (2026-12-23)

1. **Edits.** All accepted findings were written into the notes (102 replacements).
2. **Fix check.** Two readers who had not written the edits compared every changed line with the theorem or passage behind it. They reported 21 items, 4 of them Major. Three of those four had been introduced by the edits: the finite-iteration bound of approximate policy iteration was denied (Chapter 2 takeaway), the natural gradient was said to control the step length (Part III opening), and the list of methods without a fixed reference looked complete but was not (E4). The fourth was old: E6 said that a whole action chunk is executed before the next query. All 21 were corrected.
3. **Conflict audit of the whole text.** Four new readers: first half, second half, summary layer, sceptic. After merging duplicates there were 18 items, 3 of them Major:
   - IQL's ceiling holds for the exact expectile only (E2.2 text, method card, Section 9.3 table).
   - Process rewards keep the optimal outputs only if the potential is zero at completed outputs (E5.3).
   - One AWR step averages over the behavior policy's continuations; it does not ignore better ones (Section 8.4).
   The other 15 were missing conditions, a wrong section link, unclear references, and one repeated statement.
4. **Last check.** One more uninvolved reader checked these edits and searched the whole text for the same claims: 13 wording items, no Major. All were applied. These last 13 were checked by the moderator and the scripts only.
5. **Layout.** Figures E3.2 and E4.1 were moved past the algorithm and the equation they illustrate, and a rule before three page breaks, which had produced a blank page, was removed. White space now remains only at the ends of chapters and parts.

**Limits.** All readers are models of one family, so blind spots are shared. Cited papers were not opened in this round. The sceptic read Appendices B and C in full and the rest in excerpts.
