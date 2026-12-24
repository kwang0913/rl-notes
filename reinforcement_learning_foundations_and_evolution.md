<style>
/* Body text: a serif face that matches KaTeX's Computer Modern math. */
/* New Computer Modern (Book weight) is bundled in fonts/ so that every export uses it (see fonts/README.md). */
@font-face { font-family: "New Computer Modern"; src: url("fonts/NewCM10-Book.otf"); font-weight: normal; font-style: normal; }
@font-face { font-family: "New Computer Modern"; src: url("fonts/NewCM10-BookItalic.otf"); font-weight: normal; font-style: italic; }
@font-face { font-family: "New Computer Modern"; src: url("fonts/NewCM10-Bold.otf"); font-weight: bold; font-style: normal; }
@font-face { font-family: "New Computer Modern"; src: url("fonts/NewCM10-BoldItalic.otf"); font-weight: bold; font-style: italic; }
.markdown-preview, .markdown-preview h1, .markdown-preview h2, .markdown-preview h3,
.markdown-preview h4, .markdown-preview h5, .markdown-preview table {
  font-family: "New Computer Modern", "Latin Modern Roman", "LM Roman 10", "STIX Two Text", "Source Serif 4", Georgia, serif;
}
/* Math at the size of the text: the body face is the same Computer Modern design as KaTeX (whose default is 1.21em) */
.markdown-preview .katex { font-size: 1em; }
/* Tables are dense reference material: set them slightly smaller than the text */
.markdown-preview table { font-size: 0.92em; }
@media print {
  .markdown-preview { font-size: 10pt !important; }
}
/* Shaded blocks */
.theory, .algorithm, .guide { padding: 0.4em 1em; margin: 1em 0; border-left: 4px solid; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.theory { border-color: #6a9f6a; background: #f4f9f4; break-inside: auto; }
.theory > p:first-child { break-after: avoid; }
.algorithm { border-color: #4a78b0; background: #f3f6fb; break-inside: auto; }
.guide { border-color: #9a9a9a; background: #f6f6f6; break-inside: auto; }
/* Boxes may continue on the next page, but a box title never ends a page and a single step or question is not split */
.algorithm > p:first-child, .guide > p:first-child { break-after: avoid; page-break-after: avoid; }
.algorithm li:not(:has(ol)), .guide li { break-inside: avoid; page-break-inside: avoid; }
.guide ul { margin-bottom: 0.4em; }
/* Algorithm steps numbered hierarchically (1., 2., 2.1., 2.2.) so that "step 2.3" matches the page */
.algorithm ol, .algorithm ol ol, .algorithm ol ol ol { list-style: none !important; list-style-type: none !important; counter-reset: step; padding-left: 2.4em; }
.algorithm ol > li::marker { content: none; }
.algorithm ol > li { counter-increment: step; position: relative; }
.algorithm ol > li::before { content: counters(step, ".") "."; position: absolute; left: -2.4em; width: 2.1em; text-align: right; white-space: nowrap; }
/* Third-level labels such as "1.2.1." need a wider box */
.algorithm ol ol ol { padding-left: 3.2em; }
.algorithm ol ol ol > li::before { left: -3.2em; width: 2.9em; }
/* Figures: keep diagram and caption together; caption below */
.figure { margin: 1.2em 0; break-inside: avoid; page-break-inside: avoid; }
.figure img { display: block; margin: 0 auto 0.4em auto; max-width: 100%; }
.figure .mermaid, .figure pre.mermaid, .figure div.mermaid { display: flex; justify-content: center; }
/* Compact diagrams (lineage figures): cap the height so two fit on a page */
.figure.compact .mermaid svg { max-height: 4.0in; width: auto !important; }
/* A compact figure that sits alone on its page can be a little taller */
.figure.compact.roomy .mermaid svg { max-height: 4.6in; }
.figure.tall .mermaid svg { max-height: 6.5in; width: auto !important; }
/* Dotted (borrowed-component) edges: mermaid's inline dash pattern makes edges with line hops print solid */
.figure .mermaid path.edge-pattern-dotted { stroke-dasharray: 3 3 !important; }
/* Page breaks */
h1, h2, h3, h4, h5 { break-after: avoid; page-break-after: avoid; }
/* An anchor on its own line renders as an empty paragraph; keep it with what follows, so a heading is not stranded */
.markdown-preview p:has(> a[id]:only-child) { break-after: avoid; page-break-after: avoid; }
tr { break-inside: avoid; page-break-inside: avoid; }
thead { display: table-header-group; }
/* References: hanging indent */
.refs p { padding-left: 2em; text-indent: -2em; }
.refs > p:last-child { margin-bottom: 0; }
</style>

# Reinforcement Learning: Better Sequential Decisions from Rewards

**Contents**

- [Preface: how to read these notes](#introduction)
- [Notation at a glance](#notation-glance)
- [Part I. Foundations](#part-1)
  - [1. Decision process and objective](#sec-1)
  - [2. Values, optimality, and dynamic programming](#sec-2)
    - Algorithms: [Value iteration](#alg-2-2) · [Policy iteration](#alg-2-1)
- [Part II. Value-based learning](#part-2)
  - [3. Learning from sampled experience](#sec-3)
    - Algorithms: [Tabular TD(0) policy evaluation](#alg-3-1) · [Tabular TD(λ) with accumulating traces](#alg-3-1a) · [Tabular SARSA and Q-learning](#alg-3-2)
  - [4. Function approximation and DQN](#sec-4)
    - Algorithms: [DQN with experience replay and a target network](#alg-4-1) · [Double DQN](#alg-4-2)
- [Part III. Policy optimization](#part-3)
  - [5. Policy gradients and advantage estimation](#sec-5)
    - Algorithms: [REINFORCE with a baseline](#alg-5-1) · [One-step actor–critic](#alg-5-2) · [Generalized advantage estimation and critic return targets](#alg-5-3)
  - [6. Controlled policy updates](#sec-6)
    - Algorithms: [Sample-based natural policy gradient](#alg-6-1) · [TRPO](#alg-6-2) · [PPO with clipped surrogate](#alg-6-3)
  - [7. Off-policy actor–critic: DDPG, TD3, SAC](#sec-7)
    - Algorithms: [DDPG](#alg-7-1) · [TD3](#alg-7-2) · [SAC with twin critics](#alg-7-3)
  - [8. Improvement targets and policy fitting](#sec-8)
    - Algorithms: [MPO](#alg-8-1) · [AWR](#alg-8-2)
- [Synthesis](#part-6)
  - [9. Guarantees, lineage, and design space](#sec-10)
- [Optional extensions](#extensions)
  - [Extension E1. Distributional value representations: C51 and QR-DQN](#extension-distributional)
    - Algorithms: [C51 and QR-DQN update loop](#alg-e1-1)
  - [Extension E2. Offline RL and exploration](#ext-offline)
    - Algorithms: [IQL](#alg-9-1)
  - [Extension E3. Model-based RL and world models](#ext-models)
    - Algorithms: [AlphaZero self-play with tree search](#alg-e2-1) · [Dreamer-style world-model learning](#alg-e2-2)
  - [Extension E4. Sequence policies I: RLHF and preference optimization](#ext-sequences)
    - Algorithms: [DPO, offline and iterative](#alg-e3-2)
  - [Extension E5. Sequence policies II: RL with verifiable rewards](#ext-rlvr)
    - Algorithms: [GRPO with clipped tokenwise surrogate and reference penalty](#alg-e3-1)
  - [Extension E6. Action chunks and receding-horizon execution](#extension-robotics)
    - Algorithms: [Action chunking: receding-horizon execution and chunk critic](#alg-e4-1)
  - [Extension E7. Flow and diffusion policies: weighted fitting and RL fine-tuning](#extension-flow)
    - Algorithms: [Weighted conditional flow matching: fit and sample](#alg-e5-1)
  - [Extension E8. GFlowNets: reward-proportional sampling and exponential tilting](#extension-gflownets)
    - Algorithms: [GFlowNet training with trajectory balance](#alg-e6-1)
- [Technical appendices](#technical-appendices)
  - [Appendix A. Overloaded notation](#appendix-a)
  - [Appendix B. Derivations, assumptions, and implementation details](#appendix-b)
  - [Appendix C. Auditing and debugging an update](#appendix-c)
- [References](#bibliography)

---

<a id="introduction"></a>

## Preface: how to read these notes

Reinforcement learning (RL) studies how to learn sequential decisions from scalar reward feedback. A **policy** chooses actions, and because an action changes both the immediate reward and which decisions remain available, evaluating a policy requires estimating long-term consequences.

These notes follow the computational and statistical bottlenecks created by this requirement, rather than historical chronology. Each chapter removes one bottleneck and meets the next:

1. **Known model.** Expected long-term consequences can be computed from the model ([Chapter 2](#sec-2)).
2. **Unknown model.** Consequences must be estimated from sampled experience. Waiting for complete outcomes delays feedback, so current estimates stand in for the unobserved future ([Chapter 3](#sec-3)).
3. **Too many states.** A table with one estimate per state or state–action pair does not scale, so estimates become shared parametric functions. The target then depends on the function being fitted, which brings new stability problems ([Chapter 4](#sec-4)).
4. **Continuous actions.** Choosing the best action from learned action values (acting *greedily*) requires a maximization over actions at every decision, which is expensive when actions are continuous; representing the policy directly, as a parameterized action distribution, avoids it ([Chapter 5](#sec-5)).
5. **Step size and batch reuse.** Policy updates of finite (not infinitesimal) size must be controlled, in their size and in how often one batch is reused ([Chapter 6](#sec-6)).
6. **On-policy data only.** The policy-gradient methods of Chapters 5–6 collect fresh data with the current policy and reuse each batch for at most a few epochs. Off-policy actor–critic methods, which train the policy through a learned action-value function, reuse older data ([Chapter 7](#sec-7)).
7. **Representable improvements.** The chosen policy family must be able to represent the intended improvement ([Chapter 8](#sec-8)).

**Scope.** The main development (Parts I–III) centers on model-free control and policy fitting, starting from exact-model planning. A closing synthesis chapter ([Chapter 9](#sec-10)) draws the results together: guarantees, the lineage of methods, the design space, and a comparison of data regimes ([Section 9.3](#data-regimes)). Eight optional extensions (E1–E8, listed in the contents and placed in the conceptual map) build on the main line. Multi-agent RL, hierarchical RL, and partially observable MDPs (POMDPs) are out of scope.

<a id="common-loop"></a>

**The common loop.** Nearly every method instantiates one loop, and each stage poses a guiding question:

1. **Data-generating distribution:** which policy, dataset, or model generates the observations used by the update?
2. **Evaluation information:** what is estimated about future consequences (returns, TD targets, a critic)?
3. **Improvement rule:** how does that information change behavior (a greedy choice, a gradient, a tilted target)?
4. **Representation and fitting:** what function or distribution family represents the values or policy, and how is it fitted to data or an improvement target?
5. **Stability mechanism:** what limits feedback from sampling, parameter sharing, reusing a current estimate inside a target, or a large policy change (replay, delayed targets, trust regions, clipping)?

One iteration collects data (1), evaluates (2), improves (3), fits (4), and collects again, with stabilizers (5) acting on evaluation and fitting. The examples in parentheses are defined in the chapters that introduce them. On a first reading only the five stage names matter. A stage can be implicit. For example, value-based methods leave the policy inside an action maximization, and policy-gradient methods merge improvement and fitting into one gradient step, which [Section 8.2](#sec-8-1) separates again when the policy family cannot represent the improvement. [Section 9.3](#sec-10-3) tabulates how each method answers the five questions.

**Running examples.** [Example A: sequential credit assignment](#example-a), a two-decision MDP, is reused wherever an update can be checked by hand, from exact values through sampled returns, policy gradients, and GAE. [Example B: multimodal action targets](#example-b), a one-decision task whose reward has two peaks, connects continuous action search, SAC's entropy-regularized target, and actor fitting.

<a id="algorithm-cards"></a>

**Conventions.** Every chapter has the same frame.

- **Numbering and links.** Definitions, propositions, lemmas, corollaries, theory blocks, examples, and remarks share one counter per chapter (Definition 2.1, Proposition 2.7, …); algorithms, equations, and figures count separately, and every reference is a link, as in [Eq. (2.1)](#eq-2-1). The running [Example A](#example-a) and [Example B](#example-b) keep their letters; later uses begin "Example A (continued)".
- **Theory blocks.** A shaded box for a result that explains or limits one technique (a convergence condition, a counterexample, a bias analysis, a bound), with fields *Setting*, *Claim*, *Why it matters*, and *Proof*. A first reading may skim them, except those that a chapter's guide box names.
- **Algorithm cards and boxes.** From Chapter 3 on, a blockquote card opens each algorithm section: the method and its origin, then *Fixes* (the failure of its predecessor), *Idea*, *Data* (where the update's data come from; the regimes are compared in [Section 9.3](#data-regimes)), *Cost*, and *Knobs*. A shaded numbered *Algorithm* box states the complete update loop, unless the loop is a single displayed update or another box already states it (Monte Carlo, PPO-based RLHF), in which case the text says so.
- **Guide boxes and chapter close.** A grey guide box opens each chapter or extension with its questions, prerequisites, and the [common loop](#common-loop) stages it changes; each chapter closes with **Key takeaways** and **Further reading**.

**Conceptual map.** The [map below](#fig-conceptual-map) follows the bottleneck list above. [Section 9.2](#sec-10-2) draws the method-level lineage.

<a id="fig-conceptual-map"></a>

<div class="figure">

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 18, "rankSpacing": 18, "padding": 5, "wrappingWidth": 360}, "themeVariables": {"fontSize": "13px", "fontFamily": "New Computer Modern, serif"}}}%%
flowchart TB
    C1["1 MDP and objective"] --> C2["2 Dynamic programming<br/><i>model known: compute</i>"]
    C2["2 Dynamic programming<br/><i>model known: compute</i>"] --> C3["3 MC, TD, Q-learning<br/><i>no model: sample</i>"]
    C3["3 MC, TD, Q-learning<br/><i>no model: sample</i>"] --> C4["4 Function approx., DQN<br/><i>too many states</i>"]
    C4["4 Function approx., DQN<br/><i>too many states</i>"] --> C5["5 Policy gradients, GAE<br/><i>continuous actions</i>"]
    C5["5 Policy gradients, GAE<br/><i>continuous actions</i>"] --> C6["6 NPG, TRPO, PPO<br/><i>step size, batch reuse</i>"]
    C6["6 NPG, TRPO, PPO<br/><i>step size, batch reuse</i>"] --> C7["7 DDPG, TD3, SAC<br/><i>on-policy data only</i>"]
    C7["7 DDPG, TD3, SAC<br/><i>on-policy data only</i>"] --> C8["8 PMD, MPO, AWR<br/><i>family cannot fit target</i>"]
    C8["8 PMD, MPO, AWR<br/><i>family cannot fit target</i>"] --> C9["9 Synthesis"]
    C2 -.-> E3["E3 Model-based"]
    C3 -.-> E2["E2 Offline RL,<br/>exploration"]
    C4 -.-> E1["E1 Distributional"]
    C6 -.-> E4["E4 RLHF,<br/>preferences"]
    C6 -.-> E5["E5 Verifiable<br/>rewards"]
    E4 -.-> E5
    E2 -.-> E3
    C8 -.-> E6["E6 Action chunks"]
    C8 -.-> E7["E7 Flow policies"]
    C7 -.-> E8["E8 GFlowNets"]
    E4 -.-> E8
    E2 -.-> E8
```

**Conceptual map of the notes.** Solid arrows run along the chapters. The italic line under a chapter names the bottleneck it addresses, that is, the limitation handed forward by the previous chapter (for Chapter 2, the starting regime of a known model). Dotted arrows attach each optional extension to the one main chapter it extends most directly. A dotted arrow between two extensions means that the second builds on the first or uses a section of it named in its guide box: E5 builds on all of Extension E4 and E8 on its RLHF optimum and DPO reparameterization, and E3 (for tree search) and E8 use the exploration of Section E2.3. Other uses of one extension by another, such as those of the offline RL of Section E2.1 by E3, E4, E6 and E7, E7's pointer to Extension E8, and E5's optional use of Section E8.3, are listed only in the guide boxes.

</div>

**Prerequisites and reading route.** The main text assumes probability, linear algebra, multivariable calculus, and gradient-based optimization. Appendix B also uses stochastic approximation ([B.1](#appendix-b-1-projected)), convex duality ([B.7](#appendix-b-7)), and ODE transport ([B.10](#appendix-b-10)). A reader new to RL should read Chapters 1–4 in full, in order, and then follow the last bullet below. A reader who already knows MDPs, dynamic programming, and DQN can read as follows.

- **Skim:** [Chapter 1](#sec-1) and Sections [2.1](#sec-2-1)–[2.3](#sec-2-3) for notation and [Example A](#example-a); [4.2](#sec-4-2)–[4.3](#sec-4-3) for DQN and Double DQN.
- **Read closely:** [2.4](#sec-2-4)–[2.5](#sec-2-5) for contraction, policy improvement, and the approximate-iteration bound; [3.1](#sec-3-1)–[3.3](#sec-3-3) for importance sampling, convergence, and maximization bias, and [3.4](#sec-3-4) for data from another policy; [4.1](#sec-4-1) for the deadly triad; and [4.4](#sec-4-4) for [Example B](#example-b).
- **Then:** read Chapters [5](#sec-5)–[8](#sec-8) in order; [Section 6.1](#sec-6-1) supplies the KL and exponential-tilt tools that later sections reuse, and Chapter 8's generic step, [Eq. (8.1)](#eq-8-9), then reframes Chapters 5–7, with policy mirror descent ([Section 8.1](#sec-8-2)) as its exact case. Finish with [Chapter 9](#sec-10): [9.1](#sec-10-1)–[9.2](#sec-10-2) for guarantees and lineage, and [9.3](#sec-10-3) for the design choices method by method.

Each extension lists its own prerequisites in its opening box. The extensions and the appendices can be deferred. [Appendix A](#appendix-a) lists symbols with several meanings, [Appendix B](#appendix-b) holds the derivations that the chapters cite, and [Appendix C](#appendix-c) turns the chapters' failure modes into an audit and debugging checklist. [Section C.4](#sec-9-5) explains how to measure performance and compare methods fairly.

---

<a id="notation-glance"></a>

## Notation at a glance

This page collects the symbols whose primary meaning is the same throughout the notes. A few, such as \(\alpha\), \(\beta\), \(\epsilon\), and \(\mu\), also have secondary meanings, listed in [Appendix A](#appendix-a). Uppercase letters denote random variables and lowercase letters their realized values. A hat marks an estimate (\(\widehat V\), \(\widehat A\)).

| Symbol | Meaning | First defined |
|---|---|---|
| \(S_t\), \(A_t\), \(R_{t+1}\) | State and action at time \(t\), and the reward received after \(A_t\) | [Definition 1.1](#def-1-1) |
| \(\mathcal S\), \(\mathcal A\) | State and action spaces (finite in Chapters 1–3) | [Definition 1.1](#def-1-1) |
| \(p(s',r\mid s,a)\) | Joint transition–reward kernel of the environment | [Definition 1.1](#def-1-1) |
| \(p_0\) | Initial-state distribution | [Definition 1.1](#def-1-1) |
| \(\gamma\) | Discount factor, \(\gamma\in[0,1)\); \(\gamma=1\) only for episodes of bounded length ([Section 1.3](#sec-1-3)) | [Definition 1.1](#def-1-1) |
| \(\pi(a\mid s)\) | Stationary Markov policy; the target policy when a behavior policy is also present | [Definition 1.2](#def-1-2) |
| \(G_t\) | Discounted return from time \(t\), \(G_t=R_{t+1}+\gamma G_{t+1}\) | [Definition 1.4](#def-1-4) |
| \(J(\pi)\) | Expected-return objective, \(\mathbb E[G_0]\); \(J(\theta):=J(\pi_\theta)\) for a parametric policy | [Definition 1.4](#def-1-4) |
| \(V^\pi\), \(Q^\pi\) | State value and action value of the policy \(\pi\) | [Definition 2.1](#def-2-1) |
| \(A^\pi\) | Advantage, \(Q^\pi-V^\pi\) | [Definition 2.1](#def-2-1) |
| \(V^*\), \(Q^*\) | Optimal state and action values | [Definition 2.3](#def-2-3) |
| \(\pi^*\) | An optimal policy: deterministic, greedy with respect to \(Q^*\) | [Theory 2.9](#theory-2-7) |
| \(\mathcal T^\pi\), \(\mathcal T^*\) | Bellman operators for a policy and for optimality | [Definition 2.5](#def-2-5) |
| \(r_\pi\), \(P_\pi\) | Expected one-step reward vector and state-transition matrix under \(\pi\) | [Section 2.3](#sec-2-3) |
| \(R_{\max}\) | Bound on the reward magnitude, \(\lvert R_{t+1}\rvert\le R_{\max}\) | [Definition 1.1](#def-1-1) |
| \(\pi_k\) | Policy at iteration \(k\); from Chapter 5 on, \(\pi_k:=\pi_{\theta_k}\) for a parametric policy | [Algorithm 2.2](#alg-2-1) |
| \(d_{t+1}\) (also \(d\)) | True-termination flag of a transition: 1 if the transition ends the task, 0 otherwise | [Section 3.2](#sec-3-2) |
| \(\delta_t\) | TD residual; written \(\delta_{t,k}\) with the iteration index in later chapters | [Section 3.2](#sec-3-2) |
| \(\lambda\) | Trace parameter of the \(\lambda\)-return and of GAE | [Section 3.2](#sec-3-2) |
| \(\alpha\) | Step size (learning rate) | [Section 3.1](#sec-3-1) |
| \(\mu\) | Behavior policy, the policy that generated the data | [Definition 3.1](#def-3-1) |
| \(\rho\) | Likelihood ratio of target to behavior policy, \(\pi/\mu\); in policy surrogates, candidate over old | [Section 3.4](#sec-3-4) |
| \(\epsilon\), \(\epsilon_{\mathrm{clip}}\) | \(\epsilon\): exploration probability of \(\epsilon\)-greedy action selection. \(\epsilon_{\mathrm{clip}}\): PPO's clip half-width | [Section 3.3](#sec-3-3), [Section 6.5](#sec-6-5) |
| \(\nu\) | State-weighting distribution under which a value function is fitted, or under which the projection loss \(\ell_{\mathrm{proj}}\) of [Eq. (8.1)](#eq-8-9) is averaged | [Theory 4.2](#theory-4-2) |
| \(\mathcal D\) | Dataset of transitions or a replay buffer | [Section 4.1](#fitted-q-iteration) |
| \(\phi\) | Parameters of a critic (value network) | [Section 4.1](#sec-4-1) |
| \(Q_{\bar\phi}\), \(\bar\phi\) | Target network: a delayed copy of the critic parameters that supplies bootstrap values | [Section 4.2](#sec-4-2) |
| \(\theta\), \(\pi_\theta\) | Parameters of an actor; the parameterized policy | [Section 4.4](#sec-4-4); general actors from [Chapter 5](#sec-5) |
| \(n_\theta\) | Number of policy parameters (never written \(d\)) | [Proposition 6.9](#prop-6-9) |
| \(\omega_\gamma^\pi\) | Normalized discounted state occupancy, \((1-\gamma)\sum_t\gamma^t\Pr_\pi(S_t=s)\); written \(\omega\) because \(d\) is the termination flag | [Definition 5.1](#def-5-1) |
| \(D_{\mathrm{KL}}(P\Vert P')\) | Kullback–Leibler divergence, directional | [Definition 6.1](#def-6-1) |
| \(\mathcal H(P)\) | Entropy of a distribution; differential entropy for densities | [Definition 6.1](#def-6-1) |
| \(q_{\mathrm{ref}}\), \(U\), \(\eta\), \(Z\) | Exponential tilt: reference distribution, utility, temperature, and normalizer, \(q^*\propto q_{\mathrm{ref}}e^{U/\eta}\) | [Proposition 6.2](#prop-6-2) |
| \(\alpha_{\mathrm{ent}}\) | SAC's entropy temperature: the tilt temperature of [Proposition 6.2](#prop-6-2), which in [Eq. (8.1)](#eq-8-9) is the regularizer weight \(\beta\) with a uniform reference | [Definition 7.3](#def-7-3) |
| \(\pi_{\mathrm{ref}}\), \(\beta\) | Fixed reference policy, and the weight of the KL penalty toward it (PPO's adaptive-KL \(\beta\) of [Section 6.5](#sec-6-5) penalizes the divergence from \(\pi_k\) instead) | [Eq. (8.1)](#eq-8-9) |
| \(U_k\), \(\eta_k\), \(\ell_{\mathrm{proj}}\) | Generic improvement step of Chapter 8: the utility that scores actions, the proximal weight anchored at \(\pi_k\) (its inverse is a step size), and the loss that fits the policy family to the target | [Eq. (8.1)](#eq-8-9) (\(\eta_k\) first in [Section 6.3](#pmd-tilt-step)) |
| Example A, Example B | The two running examples: sequential credit assignment and a multimodal action target | [Example A](#example-a), [Example B](#example-b) |

Symbols with no single primary meaning, such as \(\kappa\), \(\tau\), \(h\), \(k\), \(u\), and \(x\), are listed only in [Appendix A](#appendix-a), with their contexts.

<div style="break-before: page"></div>

<a id="part-1"></a>

## Part I. Foundations

Chapters 1–2 set up the problem and solve it exactly with a known model. [Example A](#example-a) makes the computations checkable by hand.

<a id="sec-1"></a>

### 1. Decision process and objective

Chapter 1 fixes the problem that every later method tries to solve: a Markov decision process, a policy that acts in it, and the discounted return whose expectation is the objective. Nothing is learned here. The chapter only sets the notation and the target. The difficulty it hands forward is credit assignment. An action's worth depends on what the agent does afterwards ([Example A](#example-a)), and [Chapter 2](#sec-2) makes that dependence computable.

<div class="guide">

**In this chapter**

- What does a Markov decision process specify, and what is a policy?
- How do episodic and continuing tasks fit into one return?
- What objective does a policy optimize, and what does the discount factor mean?
- Why can a single action not be judged without the policy that follows it?

**Prerequisites:** probability and expectations; the [common loop](#common-loop) and the conventions of the [Preface](#introduction). **Loop stages:** none changed; the chapter fixes the problem that the five stages address.

</div>

<a id="sec-1-1"></a>

#### 1.1 Environment, policy, rewards, and termination

An agent and an environment interact in discrete time steps. At each step the agent observes the current state, chooses an action, and the environment answers with a reward and the next state ([Figure 1.1](#fig-f5)). The agent should choose actions that make the total reward over time large, which is harder than maximizing the next reward, because actions also change which states are reached later. In [Example A](#example-a) below, the agent may stop at once for a sure reward of 1, or go on to a second decision whose reward is either 0 or 4. [Definition 1.1](#def-1-1) makes this picture precise.

<a id="fig-f5"></a>

<div class="figure">

<img src="figures/F5_agent_env_loop.svg" alt="Agent–environment loop and time indexing">

**Figure 1.1 (Agent–environment loop and time indexing).** The agent sends an action \(A_t\); the environment answers with the next state and reward \((S_{t+1},R_{t+1})\), drawn together from \(p(s',r\mid s,a)\) and available one step later. Below, the same loop unrolled in time: the reward that follows action \(A_0\) is \(R_1\), not \(R_0\).

</div>

<a id="def-1-1"></a>

**Definition 1.1 (Finite MDP).** A finite **Markov decision process (MDP)** is a tuple

\[
\mathcal M=(\mathcal S,\mathcal A,\mathcal R,p,p_0,\gamma),
\]

where \(\mathcal S\) and \(\mathcal A\) are finite state and action spaces and, for notational simplicity, the reward alphabet \(\mathcal R\subset[-R_{\max},R_{\max}]\) is also finite. The joint transition–reward mass function \(p(s',r\mid s,a)\) specifies what can happen after an action, \(p_0\) gives the initial-state distribution, and \(\gamma\in[0,1)\) discounts later rewards. Bounded rewards and \(\gamma<1\) make discounted returns finite. [Section 1.3](#sec-1-3) notes when \(\gamma=1\) is also allowed. Chapters [1](#sec-1)–[3](#sec-3) use this finite setting. From [Chapter 4](#sec-4) on, states may be continuous, and from [Section 4.4](#sec-4-4) on actions may be too. Sums over \(s'\) and \(a\) then become integrals against the transition kernel and the policy density. Rewards stay bounded, and each chapter states the further regularity it needs.

The main development assumes that the agent observes the state \(S_t\) in full. At time \(t\), it observes \(S_t=s\), selects \(A_t=a\), and the environment samples \((S_{t+1},R_{t+1})\sim p(\cdot,\cdot\mid s,a)\).

Uppercase symbols denote random variables, and lowercase symbols denote realized observations. The expected one-step reward is

\[
\bar r(s,a)
:=\mathbb E[R_{t+1}\mid S_t=s,A_t=a]
=\sum_{s',r}p(s',r\mid s,a)r.
\]

Given the whole history \((S_0,A_0,R_1,\ldots,S_t,A_t)\), the next pair \((S_{t+1},R_{t+1})\) has law \(p(\cdot,\cdot\mid S_t,A_t)\), so the past matters only through the current state and action. This is the **Markov property**, and such an \(S_t\) is a **Markov state**. If the observed signal lacks this property, the problem is a partially observable MDP (POMDP), which the [Preface](#introduction) sets aside.

<a id="def-1-2"></a>

**Definition 1.2 (Stationary Markov policy).** A **stationary Markov policy** is a time-independent action distribution determined by the current state:

\[
\pi(a\mid s)=\Pr_\pi(A_t=a\mid S_t=s),
\qquad
\sum_{a\in\mathcal A}\pi(a\mid s)=1.
\]

When only a subset \(\mathcal A(s)\subseteq\mathcal A\) is available at \(s\), policies put zero probability outside it and every sum or maximization over actions runs over \(\mathcal A(s)\). These notes use stationary Markov policies throughout. The optimal values of [Definition 2.3](#def-2-3) range over all history-dependent policies, and [Theory 2.9](#theory-2-7) shows that the restriction loses nothing.

<a id="def-1-3"></a>

**Definition 1.3 (Episodic and continuing tasks).** An **episodic task** terminates almost surely at a finite random time \(T\), meaning \(\Pr_\pi(T<\infty)=1\) under the policies considered. It is represented by an absorbing terminal state that is never left and produces no further reward. A single dummy action there keeps its action set nonempty. A **continuing task** has no terminal state, and its return is the full infinite discounted sum.

<a id="sec-1-2"></a>

#### 1.2 Trajectory distribution

The policy \(\pi(a\mid s)\) is the agent's choice, whereas the kernel \(p(s',r\mid s,a)\) is the environment's consequence. A **trajectory** is the time-ordered sequence of states, actions, and rewards. Under a stationary policy, the probability of a finite trajectory prefix is

\[
\Pr_\pi(\tau_{0:n})
:=p_0(s_0)
\prod_{t=0}^{n-1}
\pi(a_t\mid s_t)
p(s_{t+1},r_{t+1}\mid s_t,a_t),
\]

where \(\tau_{0:n}=(s_0,a_0,r_1,\ldots,s_n)\) and \(n\) counts the actions in the prefix. For a complete episode, \(n=T\) is its terminal time.

<a id="sec-1-3"></a>

#### 1.3 Return and objective

<a id="def-1-4"></a>

**Definition 1.4 (Discounted return and objective).** The discounted return from time \(t\) is

<a id="eq-1-1"></a>

\[
G_t:=\sum_{j=0}^{\infty}\gamma^jR_{t+j+1},
\tag{1.1}
\]

and it satisfies the recursion

<a id="eq-new-return-recursion"></a>

\[
G_t=R_{t+1}+\gamma G_{t+1}.
\tag{1.2}
\]

For an episodic task the absorbing terminal state pays zero, so the sum stops at the end of the episode, and one formula covers both kinds of task. If every episode ends within a fixed number of steps, \(\gamma=1\) also gives finite returns. The extensions on games, sequence policies, and GFlowNets ([Extensions E3](#ext-models), [E4](#ext-sequences)–[E5](#ext-rlvr), and [E8](#extension-gflownets)) use this undiscounted case, where backward induction over the bounded horizon replaces the contraction of [Section 2.4](#sec-2-4).

The **risk-neutral**, or expected-return, objective is

\[
J(\pi):=\mathbb E_{S_0\sim p_0,\pi}[G_0].
\]

<a id="discounting"></a>

<a id="rem-1-5"></a>

**Remark 1.5 (Why discount).** Discounting is a modeling choice with three readings. A reward \(j\) steps away counts \(\gamma^j\) as much as an immediate one. In expectation, the objective equals that of an undiscounted task that ends with probability \(1-\gamma\) after every step, so the objective looks roughly \(1/(1-\gamma)\) steps ahead, for example ten steps at \(\gamma=0.9\). Mathematically, \(\gamma<1\) keeps returns finite and makes the Bellman updates of [Section 2.4](#sec-2-4) contractions. A larger \(\gamma\) weights long-term consequences more heavily. The effective horizon \(1/(1-\gamma)\) sets how far value errors propagate under these updates and how long sampled returns are ([Section 3.1](#sec-3-1)).

<a id="fig-f4"></a>

<div class="figure">

<img src="figures/F4_example_a_tree.svg" alt="Example A as a decision tree">

**Figure 1.2 (Example A as a decision tree).** Circles are decision states, the diamond is the reward draw after "try", squares are terminal. Orange: state values under the uniform policy \(\pi\) and under the optimal policy, \(V^\pi(s_0)=0.95\), \(V^*(s_0)=1.8\), \(V^\pi(s_1)=1\), \(V^*(s_1)=2\) (\(\gamma=0.9\)). Blue: action values \(Q^\pi\) and \(Q^*\) on each edge. Under the uniform policy, going is worth \(0.9<1\); under the optimal one, it is worth \(1.8>1\).

</div>

<a id="example-a"></a>

**Example A: sequential credit assignment.** Start in state \(s_0\) (so \(p_0(s_0)=1\)), with discount \(\gamma=0.9\), and choose between stopping for a certain reward and proceeding to a second decision at \(s_1\). The transitions are

| State | Action | Reward | Next state |
|---|---|---|---|
| \(s_0\) | stop | \(1\) | terminal |
| \(s_0\) | go | \(0\) | \(s_1\) |
| \(s_1\) | pass | \(0\) | terminal |
| \(s_1\) | try | \(0\) or \(4\), each with probability \(1/2\) | terminal |

[Figure 1.2](#fig-f4), above, draws these transitions as a decision tree and annotates it with the values computed in [Chapter 2](#sec-2). A uniform policy selects each available action with equal probability. The value of going depends on the later choice. Going and then trying earns \(0.9\times2=1.8\) in expectation, more than the \(1\) for stopping, while going and then passing earns \(0\). Later sections reuse the same problem to compare sampled updates.

**Key takeaways**

- A finite MDP is fixed by the kernel \(p(s',r\mid s,a)\), the initial distribution \(p_0\), and \(\gamma\); the agent controls only the policy factors of the trajectory probability.
- An absorbing, reward-free terminal state lets one discounted sum define the return of episodic and continuing tasks; the return satisfies \(G_t=R_{t+1}+\gamma G_{t+1}\), the recursion behind every Bellman equation in these notes.
- In expectation, the discounted objective equals that of an undiscounted task that is stopped with probability \(1-\gamma\) after every step, so the stopping time is geometric with mean \(1/(1-\gamma)\).
- In Example A, whether "go" pays off depends on how the policy behaves at \(s_1\): credit for an early action is defined only relative to its continuation.

**Further reading**

- [Sutton and Barto, 2018](#ref-sutton-barto-2018): chapters 1 and 3 introduce the MDP, returns, and discounting at textbook pace.
- [Bertsekas and Tsitsiklis, 1996](#ref-bertsekas-1996): rigorous treatment of discounted MDPs and their dynamic-programming theory.

---

<a id="sec-2"></a>

### 2. Values, optimality, and dynamic programming

Chapter 2 computes everything exactly. With a known model, values are the fixed points of Bellman operators ([Bellman, 1957](#ref-bellman-1957)), and acting greedily on them improves the policy. These exact evaluate-and-improve computations are the reference that every sampled or fitted method in the rest of these notes approximates. They address the two problems that recur throughout: **policy evaluation** estimates the expected long-term reward of a fixed policy, and **control** searches for a better policy. Here both are solved by **planning**: computing consequences with a **model** of the environment, a representation of its transition-and-reward law that may be known, as in this chapter, or learned. The bottleneck the chapter hands forward is the cost of exactness. Every update needs the model \(p\) and a sweep over a table with one entry per state.

<div class="guide">

**In this chapter**

- How is the value of a policy defined, and what equation does it satisfy?
- What are the optimal values, and why can the search be restricted to deterministic stationary policies ([Theory 2.9](#theory-2-7))?
- Why do exact Bellman updates converge, and how fast?
- Which reward bonuses leave the optimal policy unchanged ([Remark 2.10](#rem-2-7a))?
- When does acting greedily on values improve a policy ([Proposition 2.12](#prop-2-9)), why does policy iteration then stop at an optimal policy ([Proposition 2.13](#prop-2-10)), and how much does an evaluation error cost ([Theory 2.14](#theory-2-11))?

**Prerequisites:** [Chapter 1](#sec-1) (MDP, policy, discounted return, [Example A](#example-a)); the [common loop](#common-loop). **Loop stages:** evaluation information (exact values) and improvement rule (the greedy step); the other stages stay at their simplest form.

</div>

<a id="sec-2-1"></a>

#### 2.1 Policy evaluation: values and advantages

<a id="def-2-1"></a>

**Definition 2.1 (Value and advantage functions).** For a fixed policy \(\pi\), define values from a fresh initial condition:

\[
\begin{aligned}
V^\pi(s)&:=\mathbb E_\pi[G_0\mid S_0=s],\\
Q^\pi(s,a)&:=\mathbb E_\pi[G_0\mid S_0=s,A_0=a].
\end{aligned}
\]

In \(Q^\pi\), the first action is imposed as \(A_0=a\) and \(\pi\) acts from time 1 on.

\(V^\pi\) is the **state-value function** and \(Q^\pi\) the **action-value function**. They are defined for every state and state–action pair, including ones assigned zero probability by \(p_0\) or \(\pi\). Stationarity permits the equivalent time-\(t\) interpretation whenever the corresponding conditioning event has positive probability.

By the law of total expectation, the state value is the policy-weighted average of the action values. The **advantage function** compares the value of taking action \(a\) in state \(s\) with the value obtained on average under policy \(\pi\):

\[
\begin{aligned}
V^\pi(s)&=\sum_a\pi(a\mid s)Q^\pi(s,a),\\
A^\pi(s,a)&:=Q^\pi(s,a)-V^\pi(s).
\end{aligned}
\]

The identity \(V^\pi(s)=\sum_a\pi(a\mid s)Q^\pi(s,a)\) implies that the advantage averages to zero under the policy itself, \(\sum_a\pi(a\mid s)A^\pi(s,a)=0\). An action is better or worse than average only relative to the other actions that \(\pi\) takes. The optimal advantage \(A^*:=Q^*-V^*\) of [Section 2.2](#sec-2-2) satisfies \(A^*\le0\), with equality exactly at the actions that maximize \(Q^*(s,\cdot)\), because \(V^*(s)=\max_aQ^*(s,a)\) ([Eq. (2.2)](#eq-2-2) and [Theory 2.9](#theory-2-7)). Finally, the objective of [Definition 1.4](#def-1-4) is the initial-state average of the values:

\[
J(\pi)=\sum_sp_0(s)V^\pi(s).
\]

<a id="prop-2-2"></a>

**Proposition 2.2 (Bellman equations for a policy).** For every stationary Markov policy \(\pi\), the values satisfy

<a id="eq-2-1"></a>

\[
\begin{aligned}
V^\pi(s)&=\sum_a\pi(a\mid s)\sum_{s',r}p(s',r\mid s,a)\left[r+\gamma V^\pi(s')\right],\\
Q^\pi(s,a)&=\sum_{s',r}p(s',r\mid s,a)\left[r+\gamma\sum_{a'}\pi(a'\mid s')Q^\pi(s',a')\right].
\end{aligned}
\tag{2.1}
\]

*Proof.* Write \(G_0=R_1+\gamma G_1\) ([Eq. (1.2)](#eq-new-return-recursion)) and condition on \((S_0,A_0,S_1,R_1)=(s,a,s',r)\). By the Markov property and stationarity, \(\mathbb E[G_1\mid S_0=s,A_0=a,S_1=s',R_1=r]=V^\pi(s')\). Averaging over \((s',r)\sim p(\cdot,\cdot\mid s,a)\) gives

\[
Q^\pi(s,a)=\sum_{s',r}p(s',r\mid s,a)\bigl[r+\gamma V^\pi(s')\bigr],
\]

and averaging that over \(a\sim\pi(\cdot\mid s)\) gives the first line; substituting \(V^\pi(s')=\sum_{a'}\pi(a'\mid s')Q^\pi(s',a')\) gives the second. \(\square\)

**Example A (continued).** For the uniform policy,

\[
Q^\pi(s_1,\mathrm{pass})=0,\qquad
Q^\pi(s_1,\mathrm{try})=2,\qquad
V^\pi(s_1)=1.
\]

Consequently, \(Q^\pi(s_0,\mathrm{go})=0.9\), \(Q^\pi(s_0,\mathrm{stop})=1\), and \(J(\pi)=V^\pi(s_0)=0.95\) because \(p_0(s_0)=1\). Going currently has negative advantage at \(s_0\), namely \(A^\pi(s_0,\mathrm{go})=0.9-0.95=-0.05\), even though always going and then trying would earn expected return \(1.8\).

<a id="sec-2-2"></a>

#### 2.2 Optimal control: Bellman optimality equations

<a id="def-2-3"></a>

**Definition 2.3 (Optimal value functions).** Let \(\Pi\) denote the class of all admissible policies, including history-dependent policies. A history-dependent policy draws \(a_t\) from a distribution that may depend on the whole history \((s_0,a_0,r_1,\ldots,s_t)\). Its trajectory law is that of [Section 1.2](#sec-1-2) with this conditional in place of \(\pi(a_t\mid s_t)\). Define values from a fresh initial condition by

\[
\begin{aligned}
V^*(s)&:=\sup_{\pi\in\Pi}\mathbb E_\pi[G_0\mid S_0=s],\\
Q^*(s,a)&:=\sup_{\pi\in\Pi}\mathbb E_\pi[G_0\mid S_0=s,A_0=a].
\end{aligned}
\]

In \(Q^*\), the first action is imposed as \(A_0=a\) and the supremum ranges over the continuation policy.

<a id="prop-2-4"></a>

**Proposition 2.4 (Bellman optimality equations).** For a finite discounted MDP, the optimal values satisfy

<a id="eq-2-2"></a>

\[
\begin{aligned}
V^*(s)&=\max_a\sum_{s',r}p(s',r\mid s,a)\left[r+\gamma V^*(s')\right],\\
Q^*(s,a)&=\sum_{s',r}p(s',r\mid s,a)\left[r+\gamma\max_{a'}Q^*(s',a')\right].
\end{aligned}
\tag{2.2}
\]

*Idea.* This is the **principle of optimality**. After the first transition the remaining problem is the same problem started from \(s'\), so optimizing the first action separately loses nothing. A complete proof needs the Bellman operators of [Section 2.3](#sec-2-3) and their contraction ([Proposition 2.7](#prop-2-6)), and such a proof is given inside [Theory 2.9](#theory-2-7) of [Section 2.4](#sec-2-4), which does not use this proposition.

In the equation for \(V^*\), the maximization selects the current action at state \(s\), whereas in the equation for \(Q^*\), it selects the continuation action at the next state \(s'\).

<a id="sec-2-3"></a>

#### 2.3 Dynamic programming with a known model

<a id="def-2-5"></a>

**Definition 2.5 (Bellman operators).** When \(p(s',r\mid s,a)\) is known, the Bellman equations specify computations that can be repeated from an initial value table. Computing values recursively from a known model is called **dynamic programming**. The two Bellman updates are the operators

<a id="eq-2-3"></a>

\[
\begin{aligned}
(\mathcal T^\pi V)(s)&:=\sum_a\pi(a\mid s)\sum_{s',r}p(s',r\mid s,a)\bigl[r+\gamma V(s')\bigr],\\
(\mathcal T^*V)(s)&:=\max_a\sum_{s',r}p(s',r\mid s,a)\bigl[r+\gamma V(s')\bigr].
\end{aligned}
\tag{2.3}
\]

In vector form, \(\mathcal T^\pi V=r_\pi+\gamma P_\pi V\), with

\[
r_\pi(s):=\sum_a\pi(a\mid s)\bar r(s,a),
\qquad
P_\pi(s,s'):=\sum_a\pi(a\mid s)\sum_rp(s',r\mid s,a).
\]

The action-value versions of the two operators are

<a id="eq-new-q-operators"></a>

\[
\begin{aligned}
(\mathcal T^\pi Q)(s,a)&:=\sum_{s',r}p(s',r\mid s,a)\Bigl[r+\gamma\sum_{a'}\pi(a'\mid s')Q(s',a')\Bigr],\\
(\mathcal T^*Q)(s,a)&:=\sum_{s',r}p(s',r\mid s,a)\Bigl[r+\gamma\max_{a'}Q(s',a')\Bigr],
\end{aligned}
\tag{2.4}
\]

whose fixed points are \(Q^\pi\) ([Eq. (2.1)](#eq-2-1)) and \(Q^*\) ([Eq. (2.2)](#eq-2-2)).

<a id="lem-2-5a"></a>

**Lemma 2.6 (Properties of the Bellman operators).** Let \(\mathcal T\) be either \(\mathcal T^\pi\) or \(\mathcal T^*\), acting on value tables \(V\) or on action-value tables \(Q\), and let \(\mathbf 1\) be the all-ones table. Then:

(a) *Monotonicity.* \(V\le V'\) entrywise implies \(\mathcal TV\le\mathcal TV'\); likewise for \(Q\).

(b) *Constant shift.* For every \(c\in\mathbb R\),

\[
\mathcal T(V+c\mathbf 1)=\mathcal TV+\gamma c\,\mathbf 1.
\]

(c) *Closed form.* For every policy \(\pi\), the matrix \(I-\gamma P_\pi\) is invertible and

\[
V^\pi=(I-\gamma P_\pi)^{-1}r_\pi,
\qquad
(I-\gamma P_\pi)^{-1}=\sum_{t=0}^{\infty}\gamma^tP_\pi^t.
\]

*Proof.* Monotonicity holds because \(\gamma\ge0\) and averages and maxima preserve order. For the shift, the added constant passes through the probability-weighted sum, which has total weight one, and through the maximum, and it enters multiplied by \(\gamma\). For the closed form, [Eq. (2.1)](#eq-2-1) reads \(V^\pi=r_\pi+\gamma P_\pi V^\pi\), that is, \((I-\gamma P_\pi)V^\pi=r_\pi\). The matrix \(P_\pi\) is row-stochastic, so \(\|P_\pi\|_\infty=1\) and the series \(\sum_t\gamma^tP_\pi^t\) converges absolutely, because \(\gamma<1\). Its partial sums satisfy \((I-\gamma P_\pi)\sum_{t<N}\gamma^tP_\pi^t=I-\gamma^NP_\pi^N\to I\), so the series is the inverse. \(\square\)

Parts (a) and (b) are the tools of the error bound in [Theory 2.14](#theory-2-11). Part (c) turns exact evaluation into one linear solve, at a cost of \(O(|\mathcal S|^3)\) operations. The entry \((P_\pi^t)(s,s')\) is the probability of being in \(s'\) after \(t\) steps from \(s\), so the inverse counts discounted expected visits, which reappears as the occupancy measure of [Definition 5.1](#def-5-1).

Let \(k\) count sweeps of the table. Each update averages the immediate reward and the current estimate of what follows. The one-step expectation is exact, although the continuation \(V_k\) remains provisional. Using a current estimate of a continuation value to update another estimate is called **bootstrapping** (unrelated to the statistical bootstrap). Three computations use this structure:

- **Policy evaluation** keeps \(\pi\) fixed and iterates \(V_{k+1}=\mathcal T^\pi V_k\).
- **Policy iteration** ([Algorithm 2.2](#alg-2-1)) alternates evaluation of the current policy with a change to a **greedy** policy, one that puts all its probability on value-maximizing actions at every state.
- **Value iteration** ([Algorithm 2.1](#alg-2-2)) iterates \(V_{k+1}=\mathcal T^*V_k\), in which a maximum replaces the policy-weighted action average, and then extracts a greedy policy from the resulting values.

A **backup** is one application of such an update. It carries value information from successor states back to the state being updated.

**Example A (continued).** Initialize all value estimates to zero, keep the terminal value at zero, and update both decision states using the previous table. Under the uniform policy, the first update learns the immediate consequences at each state, and the second brings the value of the later decision back to the earlier one:

| Exact computation | Initial values \((V_0(s_0),V_0(s_1))\) | After one update | After two updates |
|---|---|---|---|
| Evaluate the uniform policy | \((0,0)\) | \((0.5,1)\) | \((0.95,1)\) |
| Value iteration: maximize over actions | \((0,0)\) | \((1,2)\) | \((1.8,2)\) |

For evaluation, the second update at \(s_0\) is \(0.5\times1+0.5\times0.9\times1=0.95\). Value iteration instead compares stopping for one with going for \(0.9\times2=1.8\). Both computations have now settled because this task contains only two decisions. Longer tasks may require many more updates for later consequences to affect earlier states.

<a id="sec-2-4"></a>

#### 2.4 Bellman fixed points and convergence

With the exact expectations of [Eq. (2.3)](#eq-2-3), repeated sweeps of \(\mathcal T^\pi\) and \(\mathcal T^*\) converge on tasks of any length.

<a id="prop-2-6"></a>

**Proposition 2.7 (Bellman contraction).** Both operators act on bounded value tables, measured in the sup-norm

\[
\|V\|_\infty:=\max_s|V(s)|.
\]

For any tables \(V,V'\),

<a id="eq-2-4"></a>

\[
\|\mathcal T^\pi V-\mathcal T^\pi V'\|_\infty\le\gamma\|V-V'\|_\infty,
\qquad
\|\mathcal T^*V-\mathcal T^*V'\|_\infty\le\gamma\|V-V'\|_\infty.
\tag{2.5}
\]

Consequently each operator has a unique fixed point, \(V^\pi\) for \(\mathcal T^\pi\) by [Eq. (2.1)](#eq-2-1) and \(V^*\) for \(\mathcal T^*\) by [Theory 2.9](#theory-2-7) below, and iteration from any initial table converges to it geometrically:

\[
\|V_k-V^\pi\|_\infty\le\gamma^k\|V_0-V^\pi\|_\infty,
\]

with the same bound for value iteration and \(V^*\). Each factor-\(e\) reduction of the error takes at most about \(1/(1-\gamma)\) updates of the whole table, so a discount near one makes exact iteration slow. The action-value operators of [Eq. (2.4)](#eq-new-q-operators) contract in the same way, toward \(Q^\pi\) under averaging and \(Q^*\) under maximization. The proof is identical.

*Proof.* For \(\mathcal T^\pi\), the two updates differ at \(s\) by

\[
(\mathcal T^\pi V-\mathcal T^\pi V')(s)=\gamma\,\mathbb E_\pi\bigl[V(S')-V'(S')\bigm|S=s\bigr],
\]

an average of differences each bounded by \(\|V-V'\|_\infty\). For \(\mathcal T^*\), the same bound follows from

\[
\Bigl|\max_af(a)-\max_ag(a)\Bigr|\le\max_a|f(a)-g(a)|,
\]

applied to the one-step action values built from \(V\) and \(V'\). The Banach fixed-point theorem then gives the unique fixed point and the geometric rate: a contraction on a complete metric space, here bounded tables under the sup-norm, has exactly one fixed point, and iterating it from any starting point converges to that point geometrically. \(\square\)

<a id="stopping-rule-value-iteration"></a>

<a id="cor-2-6a"></a>

**Corollary 2.8 (Stopping rule and greedy loss).** Let \(V_K=\mathcal T^*V_{K-1}\) be an iterate of value iteration.

(a) *Stopping rule.* The error is bounded by the last change, which is computable:

\[
\|V_K-V^*\|_\infty\le\frac{\gamma}{1-\gamma}\,\|V_K-V_{K-1}\|_\infty.
\]

(b) *Greedy loss.* If \(\|V-V^*\|_\infty\le\varepsilon\) and \(\pi\) is greedy for \(V\), so that \(\mathcal T^\pi V=\mathcal T^*V\), then

\[
\|V^\pi-V^*\|_\infty\le\frac{2\gamma\varepsilon}{1-\gamma}.
\]

*Proof.* (a) Both \(V_K\) and \(V^*\) are images under \(\mathcal T^*\), so the contraction and the triangle inequality give

\[
\begin{aligned}
\|V_K-V^*\|_\infty&\le\gamma\|V_{K-1}-V^*\|_\infty\\
&\le\gamma\bigl(\|V_{K-1}-V_K\|_\infty+\|V_K-V^*\|_\infty\bigr),
\end{aligned}
\]

and moving the last term to the left gives the claim. (b) Since \(\mathcal T^\pi V=\mathcal T^*V\),

\[
V^\pi-V^*=\bigl(\mathcal T^\pi V^\pi-\mathcal T^\pi V\bigr)+\bigl(\mathcal T^*V-\mathcal T^*V^*\bigr).
\]

The contraction bounds each term, and \(\|V^\pi-V\|_\infty\le\|V^\pi-V^*\|_\infty+\varepsilon\), so

\[
\begin{aligned}
\|V^\pi-V^*\|_\infty&\le\gamma\|V^\pi-V\|_\infty+\gamma\|V-V^*\|_\infty\\
&\le\gamma\|V^\pi-V^*\|_\infty+2\gamma\varepsilon,
\end{aligned}
\]

which gives the claim. \(\square\)

One greedy step thus loses a factor \(1/(1-\gamma)\) on the table error. [Theory 2.14](#theory-2-11) has \((1-\gamma)^{-2}\) because in approximate policy iteration this loss also compounds across iterations.

[Algorithm 2.1](#alg-2-2) turns the stopping rule of [Corollary 2.8](#cor-2-6a) into value iteration with a guaranteed accuracy.

<a id="alg-2-2"></a>

<div class="algorithm">

**Algorithm 2.1 (Value iteration)**

**Input:** known kernel \(p(s',r\mid s,a)\), discount \(\gamma\in(0,1)\) (for \(\gamma=0\) one sweep is exact), initial table \(V_0\) with terminal value \(0\), accuracy \(\epsilon_{\mathrm{tol}}>0\).

**Output:** a table \(V_K\) and a deterministic policy greedy for it; the guarantees follow below.

1. For \(k=0,1,2,\ldots\):
   1. **Sweep.** For every state \(s\), set \(V_{k+1}(s)\leftarrow\max_a\sum_{s',r}p(s',r\mid s,a)\bigl[r+\gamma V_k(s')\bigr]\), reading only \(V_k\) on the right-hand side.
   2. **Stop test.** If \(\|V_{k+1}-V_k\|_\infty\le\epsilon_{\mathrm{tol}}(1-\gamma)/\gamma\), set \(K=k+1\) and stop.
2. Return \(V_K\) and, for every \(s\), an action in \(\arg\max_a\sum_{s',r}p(s',r\mid s,a)\bigl[r+\gamma V_K(s')\bigr]\).

</div>

By [Corollary 2.8](#cor-2-6a)(a), the stop test guarantees \(\|V_K-V^*\|_\infty\le\epsilon_{\mathrm{tol}}\). A policy \(\pi\) greedy for \(V_K\) is also within \(2\epsilon_{\mathrm{tol}}\) of optimal. Since \(\mathcal T^\pi V_K=\mathcal T^*V_K\) and \(V_K=\mathcal T^*V_{K-1}\), the contraction gives \(\|V^\pi-V_K\|_\infty\le\gamma\|V^\pi-V_K\|_\infty+\gamma\|V_K-V_{K-1}\|_\infty\), so \(\|V^\pi-V_K\|_\infty\le\epsilon_{\mathrm{tol}}\), and the triangle inequality gives

\[
\|V^\pi-V^*\|_\infty\le2\epsilon_{\mathrm{tol}}.
\]

[Corollary 2.8](#cor-2-6a)(b) alone, which uses only the table error, would give \(2\gamma\epsilon_{\mathrm{tol}}/(1-\gamma)\), a weaker bound whenever \(\gamma>1/2\).

<a id="theory-2-7"></a>

<div class="theory">

**Theory 2.9 (A deterministic stationary policy attains the optimum).**

*Setting.* A finite MDP with bounded rewards and \(\gamma<1\); \(V^*\) and \(Q^*\) are the suprema over all history-dependent policies of [Definition 2.3](#def-2-3). \(\mathcal T^\pi\) and \(\mathcal T^*\) are the operators of [Definition 2.5](#def-2-5); by [Proposition 2.7](#prop-2-6), each has a unique fixed point, and iteration from any table converges to it.

*Claim.* The suprema are attained simultaneously at every state by a deterministic stationary policy. Precisely, \(V^*\) is the unique fixed point of \(\mathcal T^*\), \(Q^*\) is the one-step lookahead of \(V^*\), and any deterministic selector \(m^*\) that maximizes \(Q^*\) induces an optimal policy:

\[
\begin{gathered}
Q^*(s,a)=\sum_{s',r}p(s',r\mid s,a)\bigl[r+\gamma V^*(s')\bigr],\\
\pi^*(a\mid s)=\mathbf 1\{a=m^*(s)\},\qquad m^*(s)\in\arg\max_aQ^*(s,a),
\end{gathered}
\]

and then \(V^{\pi^*}=V^*\). In particular [Eq. (2.2)](#eq-2-2) holds.

*Why it matters.* Restricting attention to stationary Markov policies loses nothing, and every method that acts greedily on learned action values (Q-learning, DQN) is aiming at an optimal policy.

*Proof.* Let \(W\) be the unique fixed point of \(\mathcal T^*\). For a policy \(\pi\) (history-dependent allowed) let

\[
V^\pi_n(s):=\mathbb E_\pi\Bigl[\sum_{j=0}^{n-1}\gamma^jR_{j+1}\Bigm|S_0=s\Bigr].
\]

First, \(V^\pi_n\le(\mathcal T^*)^n\mathbf 0\) for every \(n\) and every \(\pi\), by induction on \(n\). Split \(V^\pi_{n+1}(s)\) at the first transition. Given \((A_0,S_1,R_1)=(a,s',r)\), the rest of the history is an \(n\)-step problem from \(s'\) run by some continuation policy, so the induction hypothesis bounds it by \(((\mathcal T^*)^n\mathbf 0)(s')\). Bounding the average over \(a\) by the maximum, and using that \(\mathcal T^*\) is monotone, gives \(V^\pi_{n+1}\le\mathcal T^*(\mathcal T^*)^n\mathbf 0\). Bounded rewards give \(V^\pi=\lim_nV^\pi_n\le\lim_n(\mathcal T^*)^n\mathbf 0=W\), so \(V^*\le W\).

Second, let \(\pi^*\) be greedy for \(W\), meaning \(m^*\) selects

\[
m^*(s)\in\arg\max_a\sum_{s',r}p(s',r\mid s,a)\bigl[r+\gamma W(s')\bigr].
\]

Then \(\mathcal T^{\pi^*}W=\mathcal T^*W=W\), so \(V^{\pi^*}=W\) by uniqueness of the fixed point of \(\mathcal T^{\pi^*}\). Hence \(W=V^{\pi^*}\le V^*\le W\). For \(Q^*\), the same argument with the first action fixed gives the lookahead identity of the Claim, attained by following \(\pi^*\) from time 1; therefore \(V^*(s)=\max_aQ^*(s,a)\) at every \(s\), which is [Eq. (2.2)](#eq-2-2), and \(m^*\) maximizes \(Q^*\). \(\square\)

</div>

<a id="rem-2-7a"></a>

**Remark 2.10 (Potential-based reward shaping).** A sparse reward, such as the single payoff at the end of [Example A](#example-a), gives little feedback early in learning, so task designers often add intermediate rewards. An arbitrary bonus can change which policy is optimal, for instance by paying an agent to circle instead of finishing. A bonus of the following form cannot. Let \(\Phi:\mathcal S\to\mathbb R\) be a bounded function with \(\Phi=0\) at the terminal state, and give each transition the shaped reward

\[
r'=r+\gamma\Phi(s')-\Phi(s).
\]

Then the shaped task has optimal action values \(Q'^*(s,a)=Q^*(s,a)-\Phi(s)\). The shift does not depend on \(a\), so the greedy actions, and hence the optimal policies, are the same as in the original task ([Ng et al., 1999](#ref-ng-1999)). To see this, substitute \(Q^*(s,a)-\Phi(s)\) for the action values in the shaped version of [Eq. (2.2)](#eq-2-2). The terms \(\gamma\Phi(s')\) cancel, and \(\Phi(s)\) leaves the sum over \((s',r)\) because the probabilities add to one:

\[
\sum_{s',r}p(s',r\mid s,a)\Bigl[r+\gamma\Phi(s')-\Phi(s)+\gamma\max_{a'}\bigl(Q^*(s',a')-\Phi(s')\bigr)\Bigr]
=Q^*(s,a)-\Phi(s).
\]

So \(Q^*-\Phi\) is a fixed point of the shaped optimality operator, and it is the only one by [Proposition 2.7](#prop-2-6). The condition \(\Phi=0\) at the terminal state keeps that state reward-free. Along any trajectory the shaping terms telescope to \(-\Phi(S_0)\), which no later action affects. Shaping therefore changes the learning signal but not which policy is best.

The same substitution in [Eq. (2.1)](#eq-2-1) gives \(Q'^\pi=Q^\pi-\Phi\) and \(V'^\pi=V^\pi-\Phi\) for every policy \(\pi\), so every advantage \(A^\pi\) is unchanged. The principle is general. Subtracting a function of the state alone leaves every comparison between actions at that state intact. The advantage of [Definition 2.1](#def-2-1) subtracts \(V^\pi(s)\) without changing which action is better, and for the same reason a baseline that depends only on the state can be subtracted from the return in [Section 5.2](#sec-5-2) without changing the expected policy gradient.

<a id="rem-2-8"></a>

**Remark 2.11 (What the contraction needs).** Exact expectations, bounded rewards, and \(\gamma<1\) are enough. Sampled updates add noise and depend on visitation and step sizes ([Section 3.2](#sec-3-2)), and fitted functions follow each backup with a projection that need not be a sup-norm non-expansion, so the composition need not contract ([Section 4.1](#sec-4-1-3)). The contraction argument covers neither.

<a id="sec-2-5"></a>

#### 2.5 Policy improvement

The action values \(Q^\pi\) of [Section 2.1](#sec-2-1) give a test for policies that are no worse than \(\pi\): a candidate whose expected \(Q^\pi\) is at least \(V^\pi\) at every state is at least as good as \(\pi\) at every state.

<a id="exact-improvement-condition"></a>

<a id="prop-2-9"></a>

**Proposition 2.12 (Policy improvement).** Let \(\pi\) be the current policy and \(\pi'\) a candidate. If, for every state \(s\),

\[
\sum_a\pi'(a\mid s)Q^\pi(s,a)\ge V^\pi(s),
\]

then \(V^{\pi'}(s)\ge V^\pi(s)\) for every \(s\). In particular, a deterministic greedy policy, one that puts all its probability on an action maximizing \(Q^\pi(s,\cdot)\), satisfies the premise, so the greedy policy is no worse than \(\pi\).

The premise compares candidate actions while still evaluating their continuation under the old policy. If that comparison is favorable at every state, adopting the candidate throughout the task cannot reduce value.

*Proof.* The premise bounds \(V^\pi(s)\) by the one-step lookahead under \(\pi'\) that continues with \(V^\pi\). Applying the same inequality to \(V^\pi(S_1)\) inside that expectation, and repeating, gives

<a id="eq-2-5"></a>

\[
\begin{aligned}
V^\pi(s)&\le\sum_a\pi'(a\mid s)Q^\pi(s,a)=\mathbb E_{\pi'}\bigl[R_1+\gamma V^\pi(S_1)\bigm|S_0=s\bigr]\\
&\le\mathbb E_{\pi'}\Bigl[\sum_{j=0}^{n-1}\gamma^jR_{j+1}+\gamma^nV^\pi(S_n)\Bigm|S_0=s\Bigr].
\end{aligned}
\tag{2.6}
\]

The second inequality holds for every \(n\ge1\). As \(n\to\infty\), the reward sum on the right tends to \(V^{\pi'}(s)\) and, because values are bounded, the term \(\gamma^nV^\pi(S_n)\) vanishes, leaving \(V^\pi(s)\le V^{\pi'}(s)\). [Section 6.2](#sec-6-2-1) sharpens this argument into an exact identity. \(\square\)

[Algorithm 2.2](#alg-2-1) applies this improvement after each evaluation. It chooses \(\pi_{k+1}\) greedily with respect to \(Q^{\pi_k}\).

**Example A (continued).** Starting from the uniform policy, the first improvement chooses stop at \(s_0\) and try at \(s_1\), the maximizers of \(Q^\pi\) in [Section 2.1](#sec-2-1). Evaluating this policy raises the value of going to \(0.9\times2=1.8>1\), so the next improvement chooses go. Improving the later decision has changed which earlier action is preferable.

<a id="prop-2-10"></a>

**Proposition 2.13 (Finite termination and optimality of policy iteration).** In a finite discounted MDP, policy iteration with exact evaluation ([Algorithm 2.2](#alg-2-1)) stops after finitely many improvements, at a policy that is greedy with respect to its own action values, and that policy is optimal.

*Proof.* Let \(\pi_{k+1}\) be the greedy policy chosen from \(Q^{\pi_k}\). It satisfies the premise of [Proposition 2.12](#prop-2-9), so \(V^{\pi_{k+1}}\ge V^{\pi_k}\). If \(\pi_k\) is not greedy for \(Q^{\pi_k}\), then at some state \(\max_aQ^{\pi_k}(s,a)>V^{\pi_k}(s)\), so the first inequality of [Eq. (2.6)](#eq-2-5) is strict there and the value vector increases strictly at that state. Hence no deterministic policy is visited twice before a policy that is greedy for its own action values is reached, and there are finitely many deterministic policies. Policy iteration therefore ends at a policy \(\pi_k\) that is greedy for \(Q^{\pi_k}\); then \(V^{\pi_k}(s)=\max_aQ^{\pi_k}(s,a)\) at every \(s\), that is, \(\mathcal T^*V^{\pi_k}=V^{\pi_k}\), so \(V^{\pi_k}=V^*\) by uniqueness of the fixed point ([Proposition 2.7](#prop-2-6)) and \(\pi_k\) is optimal. \(\square\)

With approximate evaluation the stop test of [Algorithm 2.2](#alg-2-1) may never pass, so the loop is capped at \(K_{\max}\) iterations. [Theory 2.14](#theory-2-11) below bounds what the evaluation error can cost.

<a id="alg-2-1"></a>

<div class="algorithm">

**Algorithm 2.2 (Policy iteration)**

**Input:** known kernel \(p(s',r\mid s,a)\), discount \(\gamma\), initial policy \(\pi_0\), maximum number of iterations \(K_{\max}\) (needed when evaluation is approximate).

**Output:** a policy and its value; see [Proposition 2.13](#prop-2-10).

1. For \(k=0,1,\ldots,K_{\max}-1\):
   1. **Evaluate.** Compute \(V^{\pi_k}\), exactly by solving the linear system \(V=r_{\pi_k}+\gamma P_{\pi_k}V\) ([Lemma 2.6](#lem-2-5a)), or approximately by iterating \(V\leftarrow\mathcal T^{\pi_k}V\) ([Eq. (2.3)](#eq-2-3)) until successive iterates differ by at most a chosen tolerance.
   2. **Look ahead.** For every \(s,a\): \(Q^{\pi_k}(s,a)\leftarrow\sum_{s',r}p(s',r\mid s,a)\bigl[r+\gamma V^{\pi_k}(s')\bigr]\).
   3. **Stop test.** If \(\pi_k\) is greedy for \(Q^{\pi_k}\) (every action with positive probability maximizes \(Q^{\pi_k}(s,\cdot)\) at every \(s\)), return \(\pi_k\) and \(V^{\pi_k}\).
   4. **Improve.** Let \(\pi_{k+1}\) be a deterministic greedy policy for \(Q^{\pi_k}\) ([Proposition 2.12](#prop-2-9)).
2. If the loop ends without the stop test passing, return \(\pi_{K_{\max}-1}\) and its estimated value; for large \(K_{\max}\), [Theory 2.14](#theory-2-11) bounds its loss.

</div>

<a id="theory-2-11"></a>

<div class="theory">

**Theory 2.14 (Approximate policy iteration error bound).**

*Setting.* Approximate policy iteration, the simplest instance of the [common loop](#common-loop) of the [Preface](#introduction), evaluates each policy to a bounded error and then improves greedily. At each iteration \(k\), the evaluation \(\widehat V_k\) of \(\pi_k\) satisfies \(\|\widehat V_k-V^{\pi_k}\|_\infty\le\varepsilon\), and \(\pi_{k+1}\) is greedy with respect to \(\widehat V_k\).

*Claim.* The values of the policies produced eventually stay within a bounded distance of the optimum:

\[
\limsup_{k\to\infty}\|V^{\pi_k}-V^*\|_\infty\le\frac{2\gamma\varepsilon}{(1-\gamma)^2}.
\]

*Why it matters.* The guarantee amplifies evaluation error by the factor \(2\gamma/(1-\gamma)^2\), about \(2\times10^4\) at \(\gamma=0.99\). The bound assumes a sup-norm error \(\varepsilon\). The tabular methods of [Chapter 3](#sec-3) reach exact values only in the limit, and the fitted methods of [Chapter 4](#sec-4) control only an average error weighted by a state distribution \(\nu\) ([Theory 4.2](#theory-4-2)), so the bound does not apply to them directly.

*Proof.* This is the standard argument of [Bertsekas and Tsitsiklis, 1996](#ref-bertsekas-1996), with exact greedy improvement. Besides the monotonicity and constant shift of [Lemma 2.6](#lem-2-5a), it uses only the fixed points of [Proposition 2.7](#prop-2-6) and the convergence of iteration to them, and an optimal policy from [Theory 2.9](#theory-2-7). Let \(c:=2\gamma\varepsilon\), let \(\pi^*\) be an optimal deterministic stationary policy ([Theory 2.9](#theory-2-7)), and let \(\Delta_k:=V^*-V^{\pi_k}\ge0\). Monotonicity and constant shift, applied with \(\widehat V_k\) within \(\varepsilon\) of \(V^{\pi_k}\) on both sides and with \(\mathcal T^{\pi_{k+1}}\widehat V_k=\mathcal T^*\widehat V_k\ge\mathcal T^{\pi'}\widehat V_k\), give for every policy \(\pi'\)

\[
\mathcal T^{\pi_{k+1}}V^{\pi_k}\ge\mathcal T^{\pi_{k+1}}\widehat V_k-\gamma\varepsilon\mathbf 1\ge\mathcal T^{\pi'}\widehat V_k-\gamma\varepsilon\mathbf 1\ge\mathcal T^{\pi'}V^{\pi_k}-c\,\mathbf 1.
\]

With \(\pi'=\pi_k\), the chain says \(\mathcal T^{\pi_{k+1}}V^{\pi_k}\ge V^{\pi_k}-c\mathbf 1\). Applying \(\mathcal T^{\pi_{k+1}}\) repeatedly, each application adds at most \(\gamma\) times the previous loss, so \(V^{\pi_{k+1}}\ge V^{\pi_k}-\tfrac{c}{1-\gamma}\mathbf 1\) in the limit. Using this once more, and then the chain with \(\pi'=\pi^*\),

\[
\begin{aligned}
V^{\pi_{k+1}}&=\mathcal T^{\pi_{k+1}}V^{\pi_{k+1}}\ge\mathcal T^{\pi_{k+1}}V^{\pi_k}-\tfrac{\gamma c}{1-\gamma}\mathbf 1\\
&\ge\mathcal T^{\pi^*}V^{\pi_k}-\tfrac{c}{1-\gamma}\mathbf 1.
\end{aligned}
\]

Subtracting this from \(V^*=\mathcal T^{\pi^*}V^*\) gives \(\Delta_{k+1}\le\gamma P_{\pi^*}\Delta_k+\tfrac{c}{1-\gamma}\mathbf 1\), hence

\[
\|\Delta_{k+1}\|_\infty\le\gamma\|\Delta_k\|_\infty+\frac{2\gamma\varepsilon}{1-\gamma}.
\]

Iterating, \(\|\Delta_k\|_\infty\le\gamma^k\|\Delta_0\|_\infty+2\gamma\varepsilon/(1-\gamma)^2\), and \(\gamma^k\to0\). \(\square\)

</div>

**Limits.** Each sweep of value iteration costs \(O(|\mathcal S|^2|\mathcal A|)\) operations (with \(\bar r\) and the marginal \(p(s'\mid s,a)\) precomputed), and exact evaluation costs \(O(|\mathcal S|^3)\). Both need the model \(p\) and a table with one entry per state. Policy improvement is extended in two later steps: a softened, KL-regularized greedy step that reweights the old policy by exponentiated action values ([Section 6.3](#pmd-tilt-step)), and the fitting of an improved policy within a chosen family ([Chapter 8](#sec-8)).

**Key takeaways**

- For a fixed policy, \(V^\pi\) and \(Q^\pi\) satisfy linear Bellman equations with known coefficients, so evaluation with a model is a linear solve or an iteration, not an estimation problem.
- The optimal values satisfy the Bellman optimality equations, and a deterministic stationary policy that is greedy for \(Q^*\) attains them; the search over history-dependent policies can be dropped.
- \(\mathcal T^\pi\) and \(\mathcal T^*\) are \(\gamma\)-contractions in the sup-norm, so iteration from any table converges geometrically, with about \(1/(1-\gamma)\) sweeps per factor-\(e\) error reduction.
- Acting greedily on the exact \(Q^\pi\) never lowers the value at any state, and raises it somewhere unless the policy is already optimal. A finite MDP has finitely many deterministic policies, so policy iteration with exact evaluation stops after finitely many improvements at an optimal policy. In Example A, improving the later decision changes which earlier action is better.
- The contraction argument covers exact expectations over a table; sampled updates add noise, and fitted functions follow each backup with a projection that need not contract, which is where Part II starts.
- For a bounded potential \(\Phi\) that is zero at the terminal state, adding \(\gamma\Phi(s')-\Phi(s)\) to the reward shifts every action value by \(-\Phi(s)\) and leaves advantages and optimal policies unchanged, so shaping can densify a sparse reward.
- Approximate policy iteration with evaluation error at most \(\varepsilon\) in sup-norm and exact greedy improvement need not converge. The limit superior of its loss is at most \(2\gamma\varepsilon/(1-\gamma)^2\), about \(2\times10^4\varepsilon\) at \(\gamma=0.99\).

**Further reading**

- [Bellman, 1957](#ref-bellman-1957): origin of dynamic programming and the principle of optimality behind [Eq. (2.2)](#eq-2-2).
- [Bertsekas and Tsitsiklis, 1996](#ref-bertsekas-1996): contraction arguments, policy iteration, and the approximate-iteration bound of [Theory 2.14](#theory-2-11).
- [Sutton and Barto, 2018](#ref-sutton-barto-2018): chapter 4 develops dynamic programming and generalized policy iteration at textbook pace.
- [Ng et al., 1999](#ref-ng-1999): potential-based reward shaping and its policy invariance ([Remark 2.10](#rem-2-7a)).

<div style="break-before: page"></div>

<a id="part-2"></a>

## Part II. Value-based learning

Without a model, the quantities of [Part I](#part-1) must be estimated from sampled experience ([Chapter 3](#sec-3)). The estimates then need shared function approximators ([Chapter 4](#sec-4)), and greedy control over continuous actions becomes an expensive maximization, which motivates the explicit policies of [Part III](#part-3).

<a id="sec-3"></a>

### 3. Learning from sampled experience

[Chapter 2](#sec-2) computed values and improved policies exactly, using the model \(p\). This chapter removes that requirement. Its methods are **model-free**. They learn values from experience gathered by interacting with the environment and never plan with a model. Interacting with a simulator does not by itself make a method model-based. Each Bellman expectation is replaced by a sample: either a complete return (Monte Carlo) or a one-step target that bootstraps from the current estimate (temporal-difference learning). The same two ideas turn evaluation into control with action values (SARSA, Q-learning). [Section 3.4](#sec-3-4) then asks when data generated by another policy can be reused, which depends on whether those data cover the actions the update needs. The representation is still a table, with one estimate per state or state–action pair updated only where data arrive, until [Chapter 4](#sec-4) replaces it.

<div class="guide">

**In this chapter**

- How is a Bellman backup estimated from samples, and why does bootstrapping from a wrong estimate still converge ([Theory 3.3](#theory-3-3))?
- What does a complete return, a one-step target, or a \(\lambda\)-mixture gain or lose?
- How do SARSA and Q-learning differ, and why does the greedy maximum bias values upward ([Theory 3.6](#maximization-bias))?
- When can data gathered by another policy be reused?

**Prerequisites:** [Sections 2.1](#sec-2-1)–[2.5](#sec-2-5) (2.1–2.2 give the Bellman equations that the targets sample), [Example A](#example-a). **Loop stages:** evaluation information (sampled targets) and data-generating distribution (behavior may differ from target).

</div>

<a id="def-3-1"></a>

**Definition 3.1 (Target and behavior policy; on-/off-policy).** The **target policy** \(\pi\) is the policy being evaluated or improved, and the **behavior policy** \(\mu\) is the one that generates the observations. Learning is **on-policy** when \(\mu=\pi\) and **off-policy** when they differ. Either way, the policy that acts decides which states and actions appear in the data at all, so changing the policy changes the data distribution. The synthesis chapter tabulates the data regimes used in these notes ([Section 9.3](#data-regimes)).

<a id="sec-3-1"></a>

#### 3.1 Monte Carlo learning: complete sampled returns

> **Monte Carlo evaluation and control** ([Sutton and Barto, 2018, Chapter 5](#ref-sutton-barto-2018))
>
> - **Fixes:** dynamic programming's need for the model \(p\).
> - **Idea:** average complete sampled returns; alternate with \(\epsilon\)-greedy improvement for control.
> - **Data:** on-policy complete episodes (off-policy with importance ratios)
> - **Cost:** feedback only at episode end; high variance; episodic tasks only.
> - **Knobs:** step size \(\alpha\), first- or every-visit, \(\epsilon\).

**Data, targets, and updates.** For an episodic task that terminates almost surely, **Monte Carlo evaluation** can replace a model expectation by an observed complete return. Let a trajectory generated by \(\pi\) contain state \(s_t\), let \(g_t\) be the realized return through termination, and let \(\alpha>0\) be the step size of this visit to \(s_t\) (write \(\alpha_u(s)\) for the step size of the \(u\)-th update of state \(s\); [Theory 3.3](#theory-3-3) states the conditions on this sequence). A hat denotes an estimate, and \(\leftarrow\) overwrites the table entry:

\[
\widehat V(s_t)
\leftarrow\widehat V(s_t)+\alpha\,[g_t-\widehat V(s_t)].
\]

Conditional on \(S_t=s_t\), a complete continuation generated by \(\pi\) makes \(G_t\) an unbiased sample of \(V^\pi(s_t)\). The update therefore performs policy evaluation without bootstrapping. Its price is delayed, often high-variance feedback. Nothing can be updated before the episode ends. Generating an episode with \(\pi\) and applying this update at its visited states is the complete evaluation loop. Monte Carlo control below only alternates the same loop, run on action values, with \(\epsilon\)-greedy improvement, so the card has no separate algorithm box.

If a state repeats within an episode, **first-visit** Monte Carlo uses only the return that follows its first occurrence, which yields independent unbiased samples across episodes. **Every-visit** Monte Carlo uses the return after every occurrence. Each such return is unbiased, but the number of visits per episode is random and correlated with the returns. The pooled average, a ratio of sums, is therefore biased for finitely many episodes but still consistent. **Monte Carlo control** estimates action values instead and alternates those estimates with policy improvement, for example making the policy \(\epsilon\)-greedy ([Section 3.3](#sec-3-3)) with respect to the current table so that every action keeps being tried.

In a continuing task, an infinite discounted return is finite but cannot be observed completely in finite time. A finite **rollout**, a sampled trajectory segment, must therefore retain a bootstrap value or accept truncation bias, unless another estimator is justified.

**Example A (continued): on-policy Monte Carlo estimate.** At \(s_1\) in Example A, the uniform policy produces a complete return of \(4\) with probability \(1/4\) and \(0\) otherwise. Its expected return is \(1\), so averaging these samples estimates \(V^\pi(s_1)=1\) without a continuation estimate.

**Off-policy correction by importance sampling.** A complete return generated by the behavior policy describes that policy's continuation. Using it to evaluate a different target policy requires a correction, and **importance sampling** supplies one by reweighting the observed samples.

<a id="prop-3-2"></a>

<a id="importance-sampling-identity"></a>

**Proposition 3.2 (Importance-sampling identity).** At a fixed state \(s\), let \(f(s,a)\) be integrable under a target policy \(\pi(\cdot\mid s)\), and let the behavior policy satisfy \(\mu(a\mid s)>0\) whenever \(\pi(a\mid s)>0\). Then

<a id="eq-3-1"></a>

\[
\mathbb E_{A\sim\pi(\cdot\mid s)}[f(s,A)]
=\mathbb E_{A\sim\mu(\cdot\mid s)}
\left[
\frac{\pi(A\mid s)}{\mu(A\mid s)}f(s,A)
\right].
\tag{3.1}
\]

*Proof.* For finite actions,

\[
\sum_{a:\,\mu(a\mid s)>0}\mu(a\mid s)\frac{\pi(a\mid s)}{\mu(a\mid s)}f(s,a)=\sum_{a:\,\pi(a\mid s)>0}\pi(a\mid s)f(s,a),
\]

because every action with \(\pi>0\) has \(\mu>0\) and the remaining terms vanish. For continuous actions the same computation uses densities with respect to a common base measure. \(\square\)

Reweighting leaves the samples as they are and changes the action distribution that the expectation represents. At \(s_1\) of Example A, for instance, a uniform behavior policy and a target \(\pi_{\mathrm{try}}\) that always tries give ratios \(0\) for pass and \(2\) for try, so the reweighted mean return is \(2=V^{\pi_{\mathrm{try}}}(s_1)\), while the unweighted mean is \(1\).

The proviso in [Eq. (3.1)](#eq-3-1) is a requirement on the data, since reweighting cannot recover actions that the behavior policy never takes. Correcting a complete return also multiplies one ratio per later decision, and the variance of the product can grow exponentially with the horizon. [Section 3.4](#sec-3-4) develops both, with coverage in [Definition 3.7](#def-9-1) and the product forms after it.

<a id="sec-3-2"></a>

#### 3.2 Temporal-difference learning and multistep returns

> **TD learning** ([Sutton, 1988](#ref-sutton-1988))
>
> - **Fixes:** dynamic programming's model requirement and Monte Carlo's delayed, high-variance feedback.
> - **Idea:** bootstrap from one observed reward plus the current estimate at the next state; \(\lambda\) interpolates back to Monte Carlo.
> - **Data:** on-policy stream
> - **Cost:** bootstrap bias; off-policy use needs corrections and coverage (data that contain the actions the update needs; [Section 3.4](#sec-3-4)).
> - **Knobs:** step size \(\alpha\), \(\lambda\).

Monte Carlo must wait for termination. **Temporal-difference (TD) learning** instead replaces the unobserved tail of a return by a current value estimate.

**Data, targets, and updates.** Let \(d_{t+1}=1\) for a transition that truly terminates the task and zero otherwise. From an observed transition \((s_t,r_{t+1},s_{t+1},d_{t+1})\) and the current table, form the one-step target and residual

<a id="eq-3-2"></a>

\[
\begin{aligned}
y_t^{\mathrm{TD}}
&:=r_{t+1}
+\gamma(1-d_{t+1})\widehat V(s_{t+1}),\\
\delta_t
&:=y_t^{\mathrm{TD}}-\widehat V(s_t),
\end{aligned}
\tag{3.2}
\]

and update the visited table entry, with \(\alpha\) the step size of this visit, by

\[
\widehat V(s_t)
\leftarrow\widehat V(s_t)+\alpha\,\delta_t.
\]

The observed reward and next state are data, whereas \(\widehat V(s_{t+1})\) is the current estimate. Substituting that estimate for future rewards is bootstrapping, as defined in [Section 2.3](#sec-2-3). It gives earlier and often lower-variance feedback than Monte Carlo, but an inaccurate continuation biases the target, and later backups propagate that bias.

*Notation.* With a single table there is only one estimate, so this chapter carries no iteration subscript on \(y_t\), \(\delta_t\), or the multistep targets \(g_t^{(n)}\), \(g_t^{\lambda}\) defined below. Later chapters evaluate the same targets with the estimate of iteration \(k\) and write \(y_{t,k}\), \(\delta_{t,k}\), \(g_{t,k}^{(n)}\), \(g_{t,k}^{\lambda}\).

**Design choice: sample the Bellman backup.** Given \(S_t=s_t\) and an action drawn from \(\pi\), the target \(y_t^{\mathrm{TD}}\) has expectation \((\mathcal T^\pi\widehat V)(s_t)\), the exact backup of [Section 2.3](#sec-2-3). TD replaces the model expectation by one sampled transition and lets the step sizes average out the sampling noise. [Theory 3.3](#theory-3-3) states when this converges even though the bootstrapped estimate is wrong.

**Example A (continued): complete return versus one-step bootstrap.** Take a trajectory that chooses go and then follows the uniform policy at \(s_1\). Its complete return from \(s_0\) is \(3.6\) with probability \(1/4\) and zero otherwise. Its mean is \(0.9\), the action value of going. With the exact continuation estimate \(V^\pi(s_1)=1\), the one-step target for this same transition is always \(0.9\), because the estimate replaces the randomness of the later action and reward by its mean. If that continuation estimate were zero, however, the target would also be zero until learning at \(s_1\) supplied the missing value.

<a id="alg-3-1"></a>

<div class="algorithm">

**Algorithm 3.1 (Tabular TD(0) policy evaluation)**

**Input:** policy \(\pi\); discount \(\gamma\); step size \(\alpha_u(s)\) for the \(u\)-th update of state \(s\) (for example \(1/u\)), satisfying the Robbins–Monro conditions of [Theory 3.3](#theory-3-3) for every state; initial table \(\widehat V\) (value zero at termination).

**Output:** \(\widehat V\approx V^\pi\).

1. For each episode, observe the initial state \(s_0\). For \(t=0,1,\ldots\) until termination:
   1. Sample \(a_t\sim\pi(\cdot\mid s_t)\), execute it, and observe \(r_{t+1}\), \(s_{t+1}\), \(d_{t+1}\).
   2. Form the target \(y_t^{\mathrm{TD}}\) and residual \(\delta_t\) of [Eq. (3.2)](#eq-3-2).
   3. Update only the visited entry: \(\widehat V(s_t)\leftarrow\widehat V(s_t)+\alpha_u(s_t)\delta_t\), where \(u\) counts the updates of \(s_t\) so far, this one included.

</div>

<a id="time-limit-convention"></a>

**Termination versus truncation.** The factor \(1-d_{t+1}\) removes the continuation only at true termination. A time limit that is part of the task is termination, \(d_{t+1}=1\), so the state must carry the remaining time (or values and policies must be indexed by time), because the same situation has different continuation values near and far from the deadline. A cutoff imposed only on data collection leaves the task running, so \(d_{t+1}=0\) and the bootstrap value is retained. An **external timeout**, a time limit imposed by the environment interface rather than by the task, is such a cutoff even though a reset follows, and it also sets \(d_{t+1}=0\) ([Appendix B.3](#appendix-b-3) tabulates these cases).

<a id="theory-3-3"></a>

<div class="theory">

**Theory 3.3 (Tabular TD(0) converges under Robbins–Monro step sizes).**

*Setting.* A finite MDP with bounded rewards and \(\gamma<1\); a fixed policy \(\pi\) that selects the actions, with transitions drawn from the MDP kernel. Every state is updated infinitely often, and the step sizes \(\alpha_u(s)\) used on the \(u\)-th update of state \(s\) satisfy the **Robbins–Monro conditions** of stochastic approximation,

\[
\sum_{u=1}^{\infty}\alpha_u(s)=\infty,
\qquad
\sum_{u=1}^{\infty}\alpha_u(s)^2<\infty.
\]

*Claim.* Let \(\widehat V_k\) be the table after \(k\) updates. The updates \(\widehat V_{k+1}(s_t)=\widehat V_k(s_t)+\alpha_u(s_t)\delta_t\), with the residual \(\delta_t\) of [Eq. (3.2)](#eq-3-2) computed from \(\widehat V_k\), converge almost surely: \(\widehat V_k\to V^\pi\).

*Why it matters.* The first condition lets the steps travel any distance, so a poor initial table is forgotten. The second makes the steps shrink fast enough that sampling noise averages out. In a table, bootstrapping from a wrong estimate does not prevent convergence. With shared parameters, [Section 4.1](#sec-4-1-3) shows that on-policy linear TD still converges, but to the projected fixed point of [Theory 4.2](#theory-4-2) rather than to \(V^\pi\). Off-policy, linear TD can fail (the deadly triad, [Theory 4.3](#theory-4-3)).

*Proof.* Not reproduced. The update is an asynchronous stochastic-approximation iteration for the fixed point of the \(\gamma\)-contraction \(\mathcal T^\pi\) with bounded sampling noise and per-state step sizes. For lookup tables, it is covered by [Bertsekas and Tsitsiklis, 1996](#ref-bertsekas-1996), Chapters 4–5, and [Sutton and Barto, 2018, Section 6.2](#ref-sutton-barto-2018) states the result.

</div>

**Batch TD and Monte Carlo.** On a fixed batch replayed to convergence, TD(0) reaches the values of the maximum-likelihood model fitted to the observed transitions, so it pools evidence through shared successor states. Monte Carlo instead reaches the per-state average of observed returns ([Sutton and Barto, 2018, Section 6.3](#ref-sutton-barto-2018)). Because the TD(0) values are those of a fitted model, the simulation lemma of the optional [Theory E3.1](#theory-e2-1) bounds the part of this estimate's error that comes from the estimated transitions. An error of at most \(\varepsilon_r\) in the estimated expected reward adds at most \(\varepsilon_r/(1-\gamma)\).

**Multistep returns.** Between the one-step bootstrap and a complete return, a multistep target uses several observed rewards before estimating the remaining continuation. For an observed segment whose first \(n-1\) transitions are nonterminal, the \(n\)-step target is

\[
g_t^{(n)}
:=\sum_{j=0}^{n-1}\gamma^j r_{t+j+1}
+\gamma^n(1-d_{t+n})\widehat V(s_{t+n}).
\]

If the task terminates earlier, the sum stops there and the continuation is zero. With the convention \(g_t^{(0)}:=\widehat V(s_t)\), the case \(n=1\) recovers \(y_t^{\mathrm{TD}}\), and the targets satisfy the recursion

<a id="eq-new-nstep-recursion"></a>

\[
g_t^{(n)}=r_{t+1}+\gamma(1-d_{t+1})\,g_{t+1}^{(n-1)},\qquad n\ge1.
\tag{3.3}
\]

For \(0\le\lambda<1\), the **\(\lambda\)-return** ([Watkins, 1989](#ref-watkins-1989)), a geometric mixture of all \(n\)-step targets, is

\[
g_t^{\lambda}
:=(1-\lambda)\sum_{n=1}^{\infty}
\lambda^{n-1}g_t^{(n)}.
\]

When a complete terminating return is available, define the endpoint separately by \(g_t^{\lambda=1}:=g_t\). Increasing \(\lambda\) uses longer observed reward sequences, reducing reliance on the bootstrap while usually increasing sampling variance. [Figure 3.1](#fig-f17) shows which rewards each target uses and how the weights \((1-\lambda)\lambda^{n-1}\) spread over \(n\). These weights are the law of a geometric stopping time, like discounting in [Remark 1.5](#rem-1-5). [Section 5.4](#sec-5-4) uses this reading to explain the factor \((\gamma\lambda)^j\).

<a id="fig-f17"></a>

<div class="figure">

<img src="figures/F17_backup_diagrams.svg" alt="Backup diagrams">

**Figure 3.1 (Backup diagrams).** Open circles are states, filled dots are actions, the square is the terminal state, and a blue ring marks a state whose estimate \(\widehat V\) is used (a bootstrap point; in TD(\(\lambda\)) every state on the path is one, weighted as shown). Monte Carlo uses the complete return \(g_t\); TD(0) uses one reward and \(\widehat V(S_{t+1})\); \(n\)-step TD (here \(n=3\)) uses \(n\) rewards and \(\widehat V(S_{t+n})\); and TD(\(\lambda\)) averages all \(n\)-step targets with weights \((1-\lambda)\lambda^{n-1}\) (shown for \(\lambda=0.8\), with the remaining weight \(\lambda^{3}\) on the complete return of this four-step episode).

</div>

The \(\lambda\)-return mixes infinitely many \(n\)-step targets, yet [Proposition 3.4](#prop-3-4) shows that its error is a sum of one-step TD residuals. That form lets the error be computed one step at a time, which is what makes eligibility traces (below) and the advantage estimates of [Section 5.4](#sec-5-4) possible.

<a id="prop-3-4"></a>

**Proposition 3.4 (Residual form of the \(\lambda\)-return).** For \(0\le\lambda\le1\), if the estimate \(\widehat V\) is held fixed over the segment, the \(\lambda\)-return error is a discounted sum of TD residuals, stopping at termination:

<a id="eq-3-3"></a>

\[
g_t^{\lambda}-\widehat V(s_t)=\sum_{j\ge0}(\gamma\lambda)^j\,\delta_{t+j}.
\tag{3.4}
\]

*Proof.* Insert the recursion [Eq. (3.3)](#eq-new-nstep-recursion) for \(g_t^{(n)}\) into the mixture. The reward weights \((1-\lambda)\sum_{n\ge1}\lambda^{n-1}\) sum to one, the \(n=1\) term contributes \((1-\lambda)g_{t+1}^{(0)}=(1-\lambda)\widehat V(s_{t+1})\), and the terms \(n\ge2\) regroup into \(\lambda g_{t+1}^{\lambda}\). Subtracting \(\widehat V(s_t)\) from both sides and using [Eq. (3.2)](#eq-3-2) gives the second line below:

\[
\begin{aligned}
g_t^{\lambda}&=(1-\lambda)\sum_{n=1}^{\infty}\lambda^{n-1}\bigl[r_{t+1}+\gamma(1-d_{t+1})g_{t+1}^{(n-1)}\bigr]\\
&=r_{t+1}+\gamma(1-d_{t+1})\bigl[(1-\lambda)\widehat V(s_{t+1})+\lambda g_{t+1}^{\lambda}\bigr],\\
g_t^{\lambda}-\widehat V(s_t)&=\delta_t+\gamma\lambda(1-d_{t+1})\bigl[g_{t+1}^{\lambda}-\widehat V(s_{t+1})\bigr].
\end{aligned}
\]

For \(\lambda=1\), with \(g_t^{\lambda=1}:=g_t\) on a terminating episode, the last line holds directly because \(g_t=r_{t+1}+\gamma(1-d_{t+1})g_{t+1}\). Unrolling the last line until termination yields the sum. \(\square\)

**Eligibility traces.** [Eq. (3.4)](#eq-3-3) credits the residual at time \(t+j\) to the state visited at time \(t\), so the forward view needs residuals that have not happened yet. The **backward view** reverses the bookkeeping. When residual \(\delta_t\) arrives, every earlier state receives a share proportional to how recently and how often it was visited. **TD(\(\lambda\))** ([Sutton, 1988](#ref-sutton-1988)) stores that share in a trace \(e_t(s)\), zero at the start of each episode. In the tabular case with accumulating traces, each transition updates the trace and then every state ([Algorithm 3.2](#alg-3-1a)):

\[
\begin{aligned}
e_t(s)&=\gamma\lambda\,e_{t-1}(s)+\mathbf 1\{s=s_t\},\\
\widehat V(s)&\leftarrow\widehat V(s)+\alpha\,\delta_t\,e_t(s)\quad\text{for every }s.
\end{aligned}
\]

For \(\lambda=0\) the trace is the indicator of the current state, which is TD(0). For general \(\lambda\), the backward view is exactly equivalent to the forward \(\lambda\)-return when the table is held fixed over an episode and the updates are summed ([Sutton and Barto, 2018, Chapter 12](#ref-sutton-barto-2018)). To see it, unroll the trace as \(e_t(s)=\sum_{i\le t}(\gamma\lambda)^{t-i}\mathbf 1\{s_i=s\}\), swap the sums over \(t\) and \(i\), and apply [Eq. (3.4)](#eq-3-3):

\[
\sum_t\delta_t\,e_t(s)
=\sum_i\mathbf 1\{s_i=s\}\sum_{t\ge i}(\gamma\lambda)^{t-i}\delta_t
=\sum_i\mathbf 1\{s_i=s\}\bigl[g_i^{\lambda}-\widehat V(s_i)\bigr].
\]

At \(\lambda=1\) the right side is the every-visit Monte Carlo error. When \(\widehat V\) changes during the episode the two views differ slightly.

<a id="alg-3-1a"></a>

<div class="algorithm">

**Algorithm 3.2 (Tabular TD(λ) with accumulating traces)**

**Input:** policy \(\pi\); discount \(\gamma\); trace decay \(\lambda\in[0,1]\); step size \(\alpha>0\); initial table \(\widehat V\) (value zero at termination).

**Output:** \(\widehat V\approx V^\pi\).

1. For each episode, set \(e(s)\leftarrow0\) for every state and observe \(s_0\). For \(t=0,1,\ldots\) until termination:
   1. Sample \(a_t\sim\pi(\cdot\mid s_t)\), execute it, and observe \(r_{t+1}\), \(s_{t+1}\), \(d_{t+1}\).
   2. Form the residual \(\delta_t\) of [Eq. (3.2)](#eq-3-2).
   3. Decay and mark the traces: \(e(s)\leftarrow\gamma\lambda\,e(s)\) for every state, then \(e(s_t)\leftarrow e(s_t)+1\).
   4. Update every state: \(\widehat V(s)\leftarrow\widehat V(s)+\alpha\,\delta_t\,e(s)\).

</div>

**Limits.** For state-value evaluation, the actions taken at the updated states must be distributed as the evaluated policy chooses them. Keeping only the go transitions of the earlier Example A comparison (complete return versus one-step bootstrap) would estimate \(Q^\pi(s_0,\mathrm{go})=0.9\) instead of \(V^\pi(s_0)=\tfrac12(1)+\tfrac12(0.9)=0.95\), which averages the two choices. Off-policy evaluation with TD needs corrected targets, which [Section 3.4](#sec-3-4) develops together with the coverage condition. TD targets and \(\lambda\)-returns reappear in DQN ([Chapter 4](#sec-4)) and in GAE ([Section 5.4](#sec-5-4)).

<a id="sec-3-3"></a>

#### 3.3 SARSA and Q-learning: sampled and greedy next actions

> **SARSA** ([Rummery and Niranjan, 1994](#ref-rummery-1994)) **and Q-learning** ([Watkins, 1989](#ref-watkins-1989); [Watkins and Dayan, 1992](#ref-watkins-1992))
>
> - **Fixes:** TD evaluation of a fixed policy cannot improve behavior without a model.
> - **Idea:** TD on action values; SARSA bootstraps from the next action taken, Q-learning from the greedy action, so behavior can explore while the target is greedy.
> - **Data:** on-policy stream (SARSA); off-policy stream (Q-learning)
> - **Cost:** SARSA learns the value of the exploring policy; Q-learning has maximization bias and, because its greedy target is off-policy, can diverge once values share parameters ([Section 4.1](#sec-4-1-3)).
> - **Knobs:** \(\epsilon\) schedule, step size \(\alpha\).

**Why action values.** TD becomes model-free control when it updates action values and acts greedily on them. Greedy improvement from state values needs the model, because finding the maximizing action in \((\mathcal T^*V)(s)\) of [Eq. (2.3)](#eq-2-3) requires \(p\) for a one-step lookahead. An action-value table stores that lookahead directly, so \(\arg\max_aQ(s,a)\) improves the policy without a model. The price is one estimate per state–action pair instead of one per state, and every model-free value-based control method in Part II, DQN included, pays it.

**Data, targets, and updates.** SARSA and Q-learning sample the action-value Bellman equations (the second lines of [Eq. (2.1)](#eq-2-1) and [Eq. (2.2)](#eq-2-2)), one transition per update, as TD(0) samples \(\mathcal T^\pi\) for state values. Given \((s_t,a_t)\), the Q-learning target below has mean \((\mathcal T^*\widehat Q)(s_t,a_t)\), and the SARSA target (with \(a_{t+1}\sim\pi\)) and the Expected-SARSA target have mean \((\mathcal T^\pi\widehat Q)(s_t,a_t)\), the action-value operators of [Eq. (2.4)](#eq-new-q-operators). For a transition \((s_t,a_t,r_{t+1},s_{t+1},d_{t+1})\), the three targets below (SARSA, Q-learning, Expected SARSA) have the form \(r_{t+1}+\gamma(1-d_{t+1})\times(\text{continuation})\). They differ only in how the continuation action is chosen.

- **SARSA** (state–action–reward–state–action, named for the five variables in its update) uses the *sampled* next action \(a_{t+1}\) of the behavior policy ([Rummery and Niranjan, 1994](#ref-rummery-1994)), so it evaluates the policy that is actually executed.
- **Q-learning** uses the *greedy* continuation, which evaluates the greedy policy while behavior may explore.
- **Expected SARSA** uses the *expected* continuation under a specified policy \(\pi\), which removes the variance due solely to sampling \(a_{t+1}\).

<a id="eq-3-4"></a>

\[
\begin{aligned}
y_t^{\mathrm{SARSA}}&:=r_{t+1}+\gamma(1-d_{t+1})\,\widehat Q(s_{t+1},a_{t+1}),\\
y_t^{Q}&:=r_{t+1}+\gamma(1-d_{t+1})\max_{a'}\widehat Q(s_{t+1},a'),\\
y_t^{\mathrm{ExpSARSA}}&:=r_{t+1}+\gamma(1-d_{t+1})\sum_{a'}\pi(a'\mid s_{t+1})\widehat Q(s_{t+1},a').
\end{aligned}
\tag{3.5}
\]

Each target enters the same update, in which \(y_t\) stands for whichever target is chosen and \(\alpha\) is the step size of this visit to the pair:

\[
\widehat Q(s_t,a_t)\leftarrow\widehat Q(s_t,a_t)+\alpha\bigl[y_t-\widehat Q(s_t,a_t)\bigr].
\]

The Expected SARSA expectation requires summing over all next actions. Choosing a greedy \(\pi\) recovers the Q-learning target; choosing the behavior policy gives an on-policy expectation.

**Exploration** means selecting varied, possibly nongreedy actions so that their consequences can be observed. Because the continuation action comes from the policy that generates experience, the SARSA backup evaluates the exploratory behavior policy. SARSA control also updates that policy, commonly by making it \(\epsilon\)-greedy with respect to the changing action-value estimate. With probability \(1-\epsilon\) such a policy selects a greedy action, breaking ties at random. Otherwise it draws an action uniformly at random.

**Off-policy without importance ratios.** In the vocabulary of [Definition 3.1](#def-3-1), SARSA is on-policy, since its target policy is the \(\epsilon\)-greedy behavior policy. Q-learning is off-policy, since its target policy is greedy while behavior explores, yet its one-step update needs no action importance ratio. The reason is route (b) of [Proposition 3.8](#prop-9-2). The environment draws \((r,s')\) from \(p(\cdot\mid s_t,a_t)\) however \(a_t\) was chosen. The same holds for Expected SARSA.

<a id="alg-3-2"></a>

<div class="algorithm">

**Algorithm 3.3 (Tabular SARSA and Q-learning)**

**Input:** discount \(\gamma\); step size \(\alpha_u(s,a)\) for the \(u\)-th update of pair \((s,a)\), satisfying the Robbins–Monro conditions of [Theory 3.3](#theory-3-3) for every pair; exploration rate \(\epsilon\) (possibly decaying over episodes); target variant (SARSA, Q-learning, or Expected SARSA with continuation policy \(\pi\)); initial table \(\widehat Q\) (value zero at termination).

**Output:** Q-learning: \(\widehat Q\to Q^*\) if every pair is updated infinitely often ([Theory 3.5](#theory-3-5)). SARSA: \(Q^*\) under a schedule that is greedy in the limit with infinite exploration ([Theory 3.5](#theory-3-5)), otherwise approximately the action values of the current \(\epsilon\)-greedy policy. Expected SARSA: approximately \(Q^\pi\) of its continuation policy \(\pi\).

1. For each episode, observe \(s_0\) and choose \(a_0\) \(\epsilon\)-greedily with respect to \(\widehat Q(s_0,\cdot)\). For \(t=0,1,\ldots\) until termination:
   1. Execute \(a_t\); observe \(r_{t+1}\), \(s_{t+1}\), \(d_{t+1}\).
   2. Choose \(a_{t+1}\) \(\epsilon\)-greedily with respect to \(\widehat Q(s_{t+1},\cdot)\).
   3. Form \(y_t\) from [Eq. (3.5)](#eq-3-4): \(y_t^{\mathrm{SARSA}}\) uses the chosen \(a_{t+1}\), \(y_t^{Q}\) the maximum over next actions, and \(y_t^{\mathrm{ExpSARSA}}\) the average under \(\pi\).
   4. Update only the visited pair: \(\widehat Q(s_t,a_t)\leftarrow\widehat Q(s_t,a_t)+\alpha_u(s_t,a_t)[y_t-\widehat Q(s_t,a_t)]\), where \(u\) counts the updates of \((s_t,a_t)\) so far, this one included.

</div>

**Example A (continued): comparing continuation targets.** With accurate action values at \(s_1\), Example A's go transition gives a SARSA target of zero or \(1.8\), according to whether the sampled continuation is pass or try. Under the uniform behavior policy its mean is \(0.9\). Q-learning instead uses \(1.8\) on every such transition because it selects try in the continuation maximization, and Expected SARSA under the uniform continuation policy uses \(0.9\).

<a id="theory-3-5"></a>

<div class="theory">

**Theory 3.5 (Tabular Q-learning and SARSA converge).**

*Setting.* A finite MDP with bounded rewards and \(\gamma<1\), tabular estimates \(\widehat Q_k\) after \(k\) updates, samples that follow the MDP kernel, and every pair \((s,a)\) updated infinitely often with step sizes \(\alpha_u(s,a)\) satisfying the Robbins–Monro conditions of [Theory 3.3](#theory-3-3) for every pair.

*Claim.* Q-learning converges almost surely: \(\widehat Q_k\to Q^*\). SARSA converges to \(Q^*\) as well when exploration is infinite in the limit and the behavior policy becomes greedy in the limit (GLIE), for example \(\epsilon\)-greedy with \(\epsilon=c/n_t(s)\) for a constant \(0<c<1\), where \(n_t(s)\) counts the visits to \(s\).

*Why it matters.* Q-learning reaches \(Q^*\) while an exploratory policy generates the data, provided every pair keeps being updated. SARSA reaches it only if its own exploration fades. Both results are tabular. They do not cover DQN and its successors, which apply the Q-learning target with parameters shared across inputs ([Chapter 4](#sec-4)).

*Proof.* As in [Theory 3.3](#theory-3-3), Q-learning is an asynchronous stochastic-approximation iteration for the fixed point of the \(\gamma\)-contraction \(\mathcal T^*\) of [Eq. (2.4)](#eq-new-q-operators). The details are not reproduced. See [Watkins and Dayan, 1992](#ref-watkins-1992) for Q-learning and [Singh et al., 2000](#ref-singh-2000) for SARSA with decaying exploration.

</div>

**Maximization bias.** Before convergence, Q-learning's target takes a maximum over noisy estimates. Even when every action at a state is equally good, the largest of several noisy estimates exceeds the common true value on average, and with independent errors the more actions there are, the larger the effect.

<a id="theory-3-6"></a>

<a id="maximization-bias"></a>

<div class="theory">

**Theory 3.6 (Maximization bias of the greedy target).**

*Setting.* Write \(\widehat Q(s,a)=Q_{\mathrm{true}}(s,a)+e_a\), where \(Q_{\mathrm{true}}\) is the underlying error-free action value and the errors \(e_a\) have exactly zero mean.

*Claim.* (i) The maximum over actions overestimates on average:

\[
\mathbb E\Bigl[\max_a\widehat Q(s,a)\Bigr]\ge\max_a\mathbb E\bigl[\widehat Q(s,a)\bigr]=\max_aQ_{\mathrm{true}}(s,a).
\]

(ii) For two actions with equal true values and independent \(\mathcal N(0,\sigma_e^2)\) errors, the overestimate is \(\sigma_e/\sqrt\pi\):

\[
\max(e_1,e_2)=\tfrac12(e_1+e_2)+\tfrac12|e_1-e_2|
\quad\Longrightarrow\quad
\mathbb E\max(e_1,e_2)=\tfrac12\mathbb E|e_1-e_2|=\frac{\sigma_e}{\sqrt\pi}.
\]

*Why it matters.* This upward error, **maximization bias**, makes bootstrap targets too large on average even when every individual estimate is unbiased, and later backups propagate it to earlier states. ([Theory 7.2](#theory-7-2) in [Section 7.2](#sec-7-2) gets the same constant, with the opposite sign, for the minimum of two critics.)

*Proof.* (i) The maximum preferentially selects actions whose errors happen to be positive. Formally, for every fixed action \(a'\), \(\max_a\widehat Q(s,a)\ge\widehat Q(s,a')\); take expectations, then maximize the right side over \(a'\). (ii) The difference \(e_1-e_2\sim\mathcal N(0,2\sigma_e^2)\) has mean absolute value \(2\sigma_e/\sqrt\pi\), which gives the stated constant. \(\square\)

</div>

**Soft maxima.** Part (i) is also Jensen's inequality for the convex function \(\max_a\), so it extends to every convex smooth maximum. An example is the soft value \(\eta\log\sum_a e^{\widehat Q(s,a)/\eta}\) used in later chapters, with temperature \(\eta>0\) (the penalty coefficient of [Proposition 6.2](#prop-6-2); SAC writes it \(\alpha_{\mathrm{ent}}\), [Section 7.3](#sec-7-3)). Hence

\[
\mathbb E\left[\eta\log\sum_ae^{\widehat Q(s,a)/\eta}\right]\ge\eta\log\sum_ae^{Q_{\mathrm{true}}(s,a)/\eta},
\]

so on average the soft value of noisy estimates is at least the soft value of the error-free action values. Exponentiated advantage weights show the same effect ([Section 8.4](#sec-8-4), [Example B.8.6](#ex-b-8-6)).

**Limits.** Tabular convergence is asymptotic and needs every pair updated infinitely often, which is a requirement on the data. The optional extension on exploration ([Section E2.3](#sec-9-4)) takes up which transitions arrive at all. Reuse of behavior data also needs coverage of the relevant state–action pairs, the subject of [Section 3.4](#sec-3-4).

<a id="sec-3-4"></a>
<a id="sec-9-1"></a>

#### 3.4 Reusing data from another policy

Q-learning learns the values of the greedy policy from data that an exploring policy generates, so some reuse of another policy's data is evidently valid. Whether an update stays valid on data the current policy did not generate depends on what the update does with them, and the central difficulty is that observed data constrain values only at the observed actions ([Example 3.9](#coverage-counterexample) below). This section defines the coverage condition ([Definition 3.7](#def-9-1)), states the three routes by which an update can use such data ([Proposition 3.8](#prop-9-2)), two of which depend on coverage, and works the importance-ratio and off-policy TD cases.

Two further terms complete the vocabulary of [Definition 3.1](#def-3-1). Learning is **online** when new interaction is collected during training and **offline** when the dataset is fixed. The two axes are independent. For example, storing and reusing experience in a replay buffer does not make learning offline.

<a id="coverage-condition"></a>
<a id="def-9-1"></a>

**Definition 3.7 (Coverage condition).** A behavior policy \(\mu\) *covers* a target policy \(\pi\) at a state \(s\) if \(\mu(a\mid s)>0\) whenever \(\pi(a\mid s)>0\). The proviso in the importance-sampling identity ([Eq. (3.1)](#eq-3-1)) is exactly this requirement. Reweighting observations cannot recover consequences outside the support of what was observed.

<a id="prop-9-2"></a>

**Proposition 3.8 (Three routes by which an update uses non-current data).** Let transitions \((s,a,r,s',d)\) be generated by a behavior policy \(\mu\), and let \(\pi\) be the policy that the update evaluates or improves. An update can use such data by three routes.

- **(a) Action-level importance ratio.** If \(\mu\) covers \(\pi\) at \(s\) ([Definition 3.7](#def-9-1)), then [Eq. (3.1)](#eq-3-1) gives \(\mathbb E_\pi[f]=\mathbb E_\mu[\rho f]\) with \(\rho=\pi/\mu\), so an update that weights each stored action by \(\rho\) evaluates \(\pi\). The cost is the variance of the ratio (see the ratio products below).
- **(b) Target conditioned on the stored action.** For every stored pair, the conditional law of \((r,s',d)\) given \((s,a)\) is the environment kernel and does not depend on \(\mu\). A regression target of the form \(r+\gamma(1-d)h(s')\), where \(h\) is a maximum or a \(\pi\)-average of the current action-value estimate \(\widehat Q(s',\cdot)\), is therefore an unbiased sample of the Bellman backup at \((s,a)\) with no importance ratio. Such an update says nothing about pairs that were never stored.
- **(c) Queried action.** An update that evaluates a learned function at an action not stored with that state (the maximizing action in a Q-learning target, or an action proposed by a learned actor) is determined by the data only through the function's generalization. Values at such extrapolated actions are unconstrained by the batch.

*Proof.* (a) is [Eq. (3.1)](#eq-3-1). (b) is the Markov property: given \((s,a)\) the next reward and state are drawn from \(p\) regardless of how \(a\) was chosen. (c) [Example 3.9](#coverage-counterexample) below gives two functions that fit the same batch exactly and differ at every other action. \(\square\)

One-step Q-learning and Expected SARSA use route (b) for their targets, and both also query next actions by route (c): Q-learning at the maximizing action, Expected SARSA at every action that \(\pi\) takes at \(s'\) (the data can contain these actions only where \(\mu\) covers \(\pi\) at \(s'\), [Definition 3.7](#def-9-1)). This is why replay still needs coverage ([Section 4.2](#sec-4-2)). The value targets of the later actor–critic methods ([Chapter 7](#sec-7)) follow the same pattern. Route (b) also covers losses that weight stored actions by a function of the stored transition, as AWR does ([Section 8.4](#sec-8-4)). Such a loss needs no ratio, but it improves on \(\mu\) rather than on \(\pi\). The policy-gradient updates of [Chapter 5](#sec-5) have no route-(b) form and must use route (a) or fresh data. With function approximation, the weighting of states in the fit also depends on the batch distribution ([Section 4.1](#sec-4-1-3)). The proposition concerns only the targets, not that weighting.

<a id="coverage-counterexample"></a>
<a id="ex-9-3"></a>

**Example 3.9 (Coverage counterexample).** Accurate fitting on observed data does not determine action values outside those data. Consider a one-decision task with \(a\in[-1,1]\) and true reward \(r(a)=-a^2\). Suppose the fixed dataset contains only \(a=0\), with reward zero. Both the correct action-value function \(-a^2\) and the incorrect fitted function \(+a^2\) match every observation exactly. Maximizing the latter can select \(a=\pm1\), earning \(-1\) instead of the observed action's zero. This example has no bootstrap. In a multistep problem, unsupported predictions can also enter continuation targets and propagate backward.

**Example A (continued): route (a) needs coverage.** The reweighted mean return computed after [Proposition 3.2](#prop-3-2) equals \(V^{\pi_{\mathrm{try}}}(s_1)=2\) only because the uniform \(\mu\) sometimes tries. A single sampled update uses the observed return, zero or four, in place of \(\mathbb E[G\mid\mathrm{try}]=2\). Had \(\mu\) never chosen try, no reweighting of its returns could reveal \(\mathbb E[G\mid\mathrm{try}]\).

In a multistep task, complete-return correction also reweights the later action choices. With \(\rho_j:=\pi(A_j\mid S_j)/\mu(A_j\mid S_j)\), trajectory-wise correction multiplies the return from \(t\) by a product of ratios, while per-decision correction attaches to each reward only the ratios up to its own time:

\[
\begin{aligned}
&\Bigl(\prod_{\ell=t}^{T-1}\rho_\ell\Bigr)G_t &&\text{(trajectory-wise)},\\
&\sum_{j=0}^{T-t-1}\gamma^j\Bigl(\prod_{\ell=t}^{t+j}\rho_\ell\Bigr)R_{t+j+1} &&\text{(per-decision)}.
\end{aligned}
\]

For an action value the current action is given, so correction starts at \(t+1\). The variance of such products can grow exponentially with the horizon, which is why later methods, including Retrace and V-trace below, avoid full-trajectory correction.

**Off-policy temporal-difference learning (optional on a first reading).** TD evaluation of a state value from behavior data needs the coverage condition and ratio corrections on the bootstrapped target. For \(V^\pi\), TD(0) multiplies its TD error by \(\rho_t\), and an \(n\)-step target by the product of its ratios. Retrace ([Munos et al., 2016](#ref-munos-2016)) replaces each ratio \(\rho_\ell\) in the product that weights later TD errors (its trace) by \(\min(1,\rho_\ell)\) and keeps \(Q^\pi\) as the fixed point. V-trace ([Espeholt et al., 2018](#ref-espeholt-2018)) truncates the ratio in the target itself and so evaluates a policy between \(\mu\) and \(\pi\). Both truncations limit the variance of these products.

For action values, Retrace uses the expected TD error

\[
\delta^Q_j:=r_{j+1}+\gamma(1-d_{j+1})\,\mathbb E_{a'\sim\pi(\cdot\mid s_{j+1})}\widehat Q(s_{j+1},a')-\widehat Q(s_j,a_j),
\]

with \(\rho_\ell\) the ratio above at the stored pair \((s_\ell,a_\ell)\). With trace decay \(\lambda\in[0,1]\), it moves \(\widehat Q(s_t,a_t)\) toward

\[
\widehat Q(s_t,a_t)+\sum_{j\ge t}\gamma^{j-t}\Bigl(\prod_{\ell=t+1}^{j}\lambda\min(1,\rho_\ell)\Bigr)\delta^Q_j,
\]

where an empty product is one and the sum stops at termination. Keeping only the \(j=t\) term gives the one-step Expected-SARSA target. V-trace, with constants \(\bar\rho\ge\bar c\) and the state-value residual \(\delta^V_j\) (the residual \(\delta_t\) of [Eq. (3.2)](#eq-3-2) at time \(j\)), forms

\[
\begin{aligned}
\delta^V_j&:=r_{j+1}+\gamma(1-d_{j+1})\widehat V(s_{j+1})-\widehat V(s_j),\\
v_t&:=\widehat V(s_t)+\sum_{j=t}^{t+n-1}\gamma^{j-t}\Bigl(\prod_{\ell=t}^{j-1}\min(\bar c,\rho_\ell)\Bigr)\min(\bar\rho,\rho_j)\,\delta^V_j.
\end{aligned}
\]

Truncating at \(\bar\rho\) moves the fixed point to the value of the policy proportional to \(\min(\bar\rho\mu,\pi)\), the policy between \(\mu\) and \(\pi\) above. The constant \(\bar c\) affects only the speed of convergence. The actor that [Espeholt et al., 2018](#ref-espeholt-2018) pair with these targets needs the policy-gradient machinery of [Section 5.1](#sec-5-1).

The optional extension on offline RL and exploration ([Section E2.1](#sec-9-2) and [Section E2.3](#sec-9-4)) develops the consequences for offline policy improvement and for collecting the missing evidence. So far the value of every state or pair was a separate table entry, changed only by updates that visit it. Generalizing across inputs requires a shared representation, the subject of [Chapter 4](#sec-4).

**Key takeaways**

- A Monte Carlo return is an unbiased sample of \(V^\pi(s_t)\), but its feedback is delayed and has high variance; TD trades some bias for earlier, often lower-variance feedback by bootstrapping from the current estimate.
- Tabular TD(0), with every state updated infinitely often, converges even though its target uses an inaccurate estimate: the sampled target has mean \(\mathcal T^\pi\widehat V\), the backup of a \(\gamma\)-contraction whose fixed point is \(V^\pi\), and Robbins–Monro steps average out the noise.
- The \(\lambda\)-return interpolates between the one-step TD target and the complete return; its error is a \((\gamma\lambda)\)-discounted sum of TD residuals ([Eq. (3.4)](#eq-3-3)), which gives eligibility traces and advantage estimation.
- SARSA evaluates the exploring policy and Q-learning the greedy one; Q-learning converges to \(Q^*\) when every pair is updated infinitely often with Robbins–Monro step sizes, yet its greedy maximum over noisy estimates biases targets upward.
- An update can use another policy's data in three ways. An action ratio needs coverage. A target conditioned on the stored action, such as the one-step Q-learning or Expected-SARSA target at the stored pair, needs no ratio. The third way queries the learned function at an action not stored with that state, as the next actions inside those targets do, maximized or averaged under \(\pi\). The data constrain such values only where they cover those actions, and elsewhere only generalization does.
- Products of action ratios have variance that can grow exponentially with the horizon, which Retrace and V-trace limit by truncating the ratios.

**Further reading**

- [Sutton, 1988](#ref-sutton-1988): introduces TD methods and TD(\(\lambda\)) with eligibility traces (see also [Sutton and Barto, 2018, Chapter 12](#ref-sutton-barto-2018) and [van Seijen et al., 2016](#ref-van-seijen-2016) for true online TD(\(\lambda\))); the \(\lambda\)-return view is due to [Watkins, 1989](#ref-watkins-1989).
- [Watkins and Dayan, 1992](#ref-watkins-1992): Q-learning and its tabular almost-sure convergence proof under infinite visitation and Robbins–Monro steps.
- [Tsitsiklis and Van Roy, 1997](#ref-tsitsiklis-1997): convergence and error bound for TD with linear features, of which tabular TD(0) on a continuing ergodic chain is the identity-feature case; the projected fixed point and error bound appear as [Theory 4.2](#theory-4-2).

---

<a id="sec-4"></a>

### 4. Function approximation and DQN

[Chapter 3](#sec-3) gave one estimate per state–action pair, which neither scales nor generalizes. This chapter replaces the table by a parameterized function, so that one observation informs related inputs. The bootstrap target then sits inside the model being fitted. DQN stabilizes the resulting feedback with replay and a delayed target network, and Double DQN reduces the target's maximization bias. For continuous actions the maximization itself becomes the bottleneck, which [Part III](#part-3) addresses with explicit policies.

<div class="guide">

**In this chapter**

- What does a gradient update mean when the regression target depends on the parameters being fitted?
- What does on-policy linear TD converge to ([Theory 4.2](#theory-4-2)), and why can function approximation, bootstrapping, and off-policy data together diverge, even in a linear model ([Theory 4.3](#theory-4-3))?
- What do replay and a target network fix in DQN, and what do they leave unfixed?
- How does Double DQN reduce overestimation, and why does continuous control still defeat greedy action selection?

**Prerequisites:** [Section 2.3](#sec-2-3), [Section 2.4](#sec-2-4), [Theory 2.14](#theory-2-11) (approximate policy iteration), [Section 3.2](#sec-3-2), [Section 3.3](#sec-3-3), [Section 3.4](#sec-3-4) (coverage and off-policy targets), [Theory 3.6](#maximization-bias). **Loop stages:** representation and fitting (table to fitted network) and stability mechanism (replay and a target network); replay also changes the data-generating distribution by reusing data from older policies.

</div>

<a id="sec-4-1"></a>

#### 4.1 From tables to function approximation

Once values share parameters, the update target depends on the parameters being fitted, and bootstrapped errors can feed back through later updates.

<a id="sec-4-1-1"></a>

Function approximation replaces the table entry \(\widehat Q(s,a)\) of [Section 3.3](#sec-3-3) by a member \(Q_{\phi_k}(s,a)\) of a parameterized family, typically a neural network, aiming at \(Q_{\phi}\approx Q^*\). The parameter subscript replaces the hat because \(Q_\phi\) is an estimate by construction. Sharing parameters lets one observation inform predictions at related inputs, which makes large or continuous state spaces tractable. The same coupling lets an update disturb predictions at inputs absent from the sample. For a stored transition \((s,a,r,s',d)\) at update \(k\), construct

\[
y_k^Q:=r+\gamma(1-d)\max_{a'}Q_{\phi_k}(s',a'),
\]

and minimize

\[
L_k(\phi):=\frac12[y_k^Q-Q_\phi(s,a)]^2.
\]

<a id="frozen-target-convention"></a>

**Frozen-target convention.** Here \(\phi_k\) identifies the parameter version used to construct the target, while \(\phi\) is the variable being fitted. The target is held constant while \(\phi\) is fitted to it (for one gradient step in [Eq. (4.1)](#eq-4-1), for one full regression in fitted Q-iteration below, and for one refresh period of the target network in DQN, [Section 4.2](#sec-4-2)). It is a pseudo-label that is not differentiated. Differentiating only the prediction gives the gradient and the gradient-descent update

<a id="eq-4-1"></a>

\[
\begin{aligned}
\nabla_\phi L_k(\phi)&=-\bigl[y_k^Q-Q_\phi(s,a)\bigr]\nabla_\phi Q_\phi(s,a),\\
\phi_{k+1}&:=\phi_k-\alpha_k\nabla_\phi L_k(\phi)\big|_{\phi=\phi_k}\\
&=\phi_k+\alpha_k\bigl[y_k^Q-Q_{\phi_k}(s,a)\bigr]\nabla_\phi Q_\phi(s,a)\big|_{\phi=\phi_k}.
\end{aligned}
\tag{4.1}
\]

<a id="def-4-1"></a>

**Definition 4.1 (Semi-gradient update).** The update [Eq. (4.1)](#eq-4-1) is called a **semi-gradient** because it ignores the target's own dependence on the parameters. The gradient is taken through the prediction \(Q_\phi(s,a)\) only. In a table, the gradient selects one entry and recovers the Q-learning update of [Section 3.3](#sec-3-3), with \(\alpha_k\) in the role of the per-pair step \(\alpha_u(s,a)\). The selected prediction moves toward its sampled Bellman backup.

Differentiating through the target as well gives the residual-gradient method ([Baird, 1995](#ref-baird-1995)). With stochastic transitions, its one-sample gradient is an unbiased gradient of the expected squared residual, which equals the mean squared Bellman error plus a conditional variance ([Proposition B.1.1](#prop-b-1-1)). An unbiased gradient of the Bellman error alone needs two independent transitions from the same state–action pair ([Remark B.1.2](#rem-b-1-2)).

<a id="fitted-q-iteration"></a>

**From one-sample updates to fitted Q-iteration.** The same frozen-target idea can organize a batch method. For a fixed dataset \(\mathcal D=\{(s_i,a_i,r_i,s_i',d_i)\}_{i=1}^N\), **fitted Q-iteration (FQI)** alternates target construction and regression, as introduced for tree-based batch learning by [Ernst et al., 2005](#ref-ernst-2005) and for neural approximators by [Riedmiller, 2005](#ref-riedmiller-2005):

\[
\begin{aligned}
y_{i,k}&:=r_i+\gamma(1-d_i)\max_{a'}Q_{\phi_k}(s_i',a'),\\
\phi_{k+1}&\in\arg\min_\phi\frac1{2N}\sum_{i=1}^N
\left[Q_\phi(s_i,a_i)-y_{i,k}\right]^2.
\end{aligned}
\]

In practice, optimization may only approximate the displayed minimizer. Each iteration regenerates the targets from the newly fitted estimator, so a regression error enters the next iteration's targets and compounds. FQI is value iteration ([Algorithm 2.1](#alg-2-2)) with each sweep replaced by a sampled regression. [Corollary 2.8](#cor-2-6a) bounds what one greedy step loses to such an error, and [Theory 2.14](#theory-2-11) shows, for approximate policy iteration, how the loss compounds across iterations. Both bounds use the sup-norm, whereas regression controls only an error weighted by the data distribution \(\nu\) ([Theory 4.2](#theory-4-2)). The targets are sampled Bellman backups built from the current estimate, not independently known true values, so accurate regression alone does not establish accurate control.

FQI as defined here reuses one fixed batch across these iterations. [Section 4.2](#sec-4-2) shows that DQN runs the same template incrementally on a replay buffer. Because its batch is fixed, FQI is also the basic offline value method. Its maximization queries actions the batch may not contain (route (c) of [Proposition 3.8](#prop-9-2)), the failure that the optional [Section E2.1](#sec-9-2) takes up.

<a id="sec-4-1-3"></a>

**Bootstrapping feedback and the deadly triad.** Freezing targets does not remove the feedback that develops across updates through shared parameters. Three ingredients can interact destructively: function approximation, bootstrapping, and off-policy learning. Together they are the **deadly triad** ([Sutton and Barto, 2018, Chapter 11](#ref-sutton-barto-2018)). In a linear model, on-policy stationary sampling keeps TD convergent and within a constant factor of the best fit ([Theory 4.2](#theory-4-2)), whereas off-policy sampling can make the same update diverge ([Theory 4.3](#theory-4-3)).

<a id="theory-4-2"></a>

<div class="theory">

**Theory 4.2 (Linear TD: projected fixed point and error bound).**

*Setting.* Unlike the Q-learning control of this chapter, the result concerns evaluating a fixed policy \(\pi\) in a continuing task with a finite state space; \(\mathcal T^\pi\) and \(P_\pi\) are the Bellman operator and transition matrix of [Section 2.3](#sec-2-3). The features are the rows \(x(s)^\top\) of a matrix \(\Phi\in\mathbb R^{|\mathcal S|\times d_w}\) (\(d_w\) features) with linearly independent columns, and the values are \(V_w=\Phi w\). States are sampled from a distribution \(\nu\) with \(\nu(s)>0\) for every state; write \(D_\nu:=\operatorname{diag}(\nu)\) and \(\|V\|_\nu:=(V^\top D_\nu V)^{1/2}\).

With the target \(r+\gamma V_w(s')\), the semi-gradient update of [Eq. (4.1)](#eq-4-1) is the linear TD(0) update with step size \(\alpha_k\),

\[
w\leftarrow w+\alpha_k\,\delta\,x(s),\qquad
\delta:=r+\gamma x(s')^\top w-x(s)^\top w.
\]

Averaged over \(S\sim\nu\) and \(S'\sim P_\pi(\cdot\mid S)\), this update moves \(w\) along the mean update \(\bar g(w):=\Phi^\top D_\nu(\mathcal T^\pi\Phi w-\Phi w)\).

*Claim.* The zeros of \(\bar g\) solve the **projected Bellman equation**

<a id="eq-4-2"></a>

\[
\bar g(w)=0\quad\Longleftrightarrow\quad\Phi w=\Pi_\nu\mathcal T^\pi\Phi w,
\tag{4.2}
\]

where \(\Pi_\nu\), the \(\nu\)-weighted least-squares projection onto the span of the features, is

\[
\Pi_\nu:=\Phi(\Phi^\top D_\nu\Phi)^{-1}\Phi^\top D_\nu.
\]

Suppose \(\nu\) is the stationary state distribution of \(\pi\) in an ergodic continuing task: \(\nu^\top P_\pi=\nu^\top\), and the chain is irreducible and aperiodic (every state can be reached from every other, with no fixed cycle length), so \(\nu\) is unique and positive. Then \(\mathcal T^\pi\) is a \(\gamma\)-contraction in \(\|\cdot\|_\nu\), and so is \(\Pi_\nu\mathcal T^\pi\). TD converges almost surely when the step sizes are positive, nonincreasing, fixed in advance, and satisfy the Robbins–Monro conditions ([Tsitsiklis and Van Roy, 1997](#ref-tsitsiklis-1997)), and its limit \(w^\star\) satisfies

<a id="eq-4-3"></a>

\[
\|\Phi w^\star-V^\pi\|_\nu\le\frac{1}{\sqrt{1-\gamma^2}}\,\|\Pi_\nu V^\pi-V^\pi\|_\nu.
\tag{4.3}
\]

*Why it matters.* By [Eq. (4.3)](#eq-4-3), TD's error is at most a constant factor above the best error the features allow. Each ingredient of the deadly triad supplies one piece of [Eq. (4.2)](#eq-4-2):

- Function approximation supplies \(\Pi_\nu\), a non-expansion in \(\|\cdot\|_\nu\).
- Bootstrapping supplies \(\mathcal T^\pi\); a Monte Carlo target would replace \(\mathcal T^\pi\Phi w\) by the fixed vector \(V^\pi\), leaving an ordinary regression with no feedback.
- Off-policy learning enters through \(\nu\), which sets the norm in which the projection is measured.

*Proof.* See [Appendix B.1](#appendix-b-1-projected).

</div>

<a id="theory-4-3"></a>

<div class="theory">

**Theory 4.3 (Deadly triad: off-policy linear TD can diverge).**

*Setting.* The two-state example of [Sutton and Barto, 2018, Section 11.2](#ref-sutton-barto-2018). Two states with scalar features \(1\) and \(2\) (so \(V_w=(w,2w)\)), every reward zero, and a single recorded transition from the first state to the second, repeated. The second state is never updated, so its outgoing transitions play no role. The sampling distribution \(\nu\) is concentrated on the first state, so it lies outside the assumption \(\nu(s)>0\) and the on-policy stationarity of [Theory 4.2](#theory-4-2). The step size is \(\alpha>0\), and \(w=0\) represents the true values exactly.

*Claim.* Each update gives

\[
w_{k+1}=w_k+\alpha(2\gamma-1)w_k=\bigl(1+\alpha(2\gamma-1)\bigr)w_k,
\]

and for \(\gamma>1/2\) every nonzero \(w\) grows geometrically.

*Why it matters.* The data never sample the second state, so its estimate \(2w\) is never corrected by a transition of its own. On-policy sampling would include such transitions in proportion to that state's stationary weight. Baird's counterexample shows divergence even with exact expected updates ([Baird, 1995](#ref-baird-1995)). Gradient-TD ([Sutton et al., 2009](#ref-sutton-2009)) and emphatic-TD ([Sutton et al., 2016](#ref-sutton-2016)) methods restore stability.

*Proof.* With \(x(s)=1\) at the first state, the sample update of [Theory 4.2](#theory-4-2) is \(w_{k+1}=w_k+\alpha\delta_k\), where the TD residual is \(\delta_k=\gamma\cdot2w_k-w_k\) because every reward is zero and the second state has feature \(2\). For the general mechanism (the mean-update matrix can acquire an eigenvalue with positive real part) see [Appendix B.1](#appendix-b-1-projected), step 5. \(\square\)

</div>

**What changes off-policy.** With behavior data, multiplying each residual by the action ratio \(\pi(a_t\mid s_t)/\mu(a_t\mid s_t)\) ([Section 3.4](#sec-3-4)) gives the mean update of \(\mathcal T^\pi\), but with \(\nu\) equal to the behavior policy's state distribution. \(\mathcal T^\pi\) contracts in \(\|\cdot\|_\nu\) when \(\nu\) is stationary for \(\pi\), as [Theory 4.2](#theory-4-2) assumes. Under a behavior policy's \(\nu\) the contraction can fail, and TD can then diverge, as [Theory 4.3](#theory-4-3) shows ([Appendix B.1](#appendix-b-1-projected), steps 2 and 5).

<a id="sec-4-1-2"></a>

Nonlinear networks and a greedy target add feedback that this linear analysis does not capture. An error can enter a bootstrap target, spread through shared parameters, and reappear in later targets, and no sample contradicts an inflated estimate at a state–action pair the data never visit. Consecutive environment samples also make successive updates correlated. These effects motivate mechanisms that change the data stream and the speed at which targets move.

<a id="sec-4-2"></a>

#### 4.2 DQN: two stability mechanisms for shared Q-functions

> **DQN** ([Mnih et al., 2013](#ref-mnih-2013), [2015](#ref-mnih-2015))
>
> - **Fixes:** online Q-learning with nonlinear networks was unstable; neural FQI refit the network on the whole stored batch at every iteration, a cost that grows with the dataset.
> - **Idea:** experience replay ([Lin, 1992](#ref-lin-1992)) and a delayed target network make bootstrapped regression stable enough to learn from pixels.
> - **Data:** off-policy replay
> - **Cost:** discrete actions only; overestimation; 50 million frames per Atari game in the 2015 paper.
> - **Knobs:** target-refresh period \(C\) (in gradient updates), replay size, \(\epsilon\) schedule, learning rate.

**Design choice.** A **deep Q-network (DQN)** retains the greedy Q-learning target but adds two mechanisms against the correlated samples and moving targets described at the end of [Section 4.1](#sec-4-1-2).

1. **Experience replay** stores transitions in \(\mathcal D\) and samples randomized minibatches. It reuses past experience and reduces short-range sample correlation, but the buffer may cover the states and actions relevant to the current policy poorly. Replay is admissible for Q-learning because the one-step target needs no action importance ratio, so a transition gathered under an older \(\epsilon\)-greedy policy is still a valid environment sample ([Section 3.4](#sec-3-4)).
2. A **target network** \(Q_{\bar\phi_k}\) supplies bootstrap targets from delayed parameters. Within a refresh period the regression is toward a fixed target; without the delay, each gradient step would move its own target. The lag slows target motion, but it can also slow adaptation.

**Data, targets, and updates.** At step \(k\) (after warm-up), for minibatch size \(B\), sample a minibatch \(\mathcal B_k\) of \(B\) transitions uniformly from \(\mathcal D\):

\[
\mathcal B_k=\{(s_i,a_i,r_i,s_i',d_i)\}_{i=1}^{B}.
\]

The online network \(Q_{\phi_k}\) acts \(\epsilon\)-greedily and makes the current-state predictions, whereas the target network supplies the bootstrap. For every replay item, form the fixed target

<a id="eq-4-4"></a>

\[
y_{i,k}^{\mathrm{DQN}}
:=r_i+\gamma(1-d_i)
\max_{a'}Q_{\bar\phi_k}(s_i',a'),
\tag{4.4}
\]

and minimize

\[
\begin{aligned}
L_k(\phi)&:=\frac{1}{2B}\sum_{i=1}^{B}[y_{i,k}^{\mathrm{DQN}}-Q_\phi(s_i,a_i)]^2,\\
\phi_{k+1}&:=\phi_k-\alpha_k\nabla_\phi L_k(\phi)\big|_{\phi=\phi_k}.
\end{aligned}
\]

The squared loss is the conceptual form. The 2015 agent clipped the error term \(y-Q\) *in the gradient* to \([-1,1]\), which is the gradient of the Huber loss (quadratic for \(|y-Q|\le1\), linear beyond). Clipping the error inside the squared loss would instead zero the gradient of large errors.

The target parameters receive no gradient. They are refreshed either by a hard copy \(\bar\phi\leftarrow\phi\) every \(C\) gradient updates or by Polyak averaging after each update,

\[
\bar\phi\leftarrow(1-\tau_{\mathrm{target}})\bar\phi+\tau_{\mathrm{target}}\phi.
\]

Polyak averaging is the soft update introduced with DDPG ([Lillicrap et al., 2016](#ref-lillicrap-2016)).

With hard refreshes, DQN is an incremental form of [fitted Q-iteration](#fitted-q-iteration). Each refresh period is one inexact regression phase toward frozen targets, run by stochastic semi-gradient steps on a replay buffer that keeps receiving new transitions.

[Figure 4.1](#fig-f19) shows the data flow of [Algorithm 4.1](#alg-4-1).

<a id="fig-4-1"></a>

<a id="fig-f19"></a>

<div class="figure">

<img src="figures/F19_dqn_flow.svg" alt="DQN data flow">

**Figure 4.1 (DQN data flow).** The online network \(Q_\phi\) acts \(\epsilon\)-greedily in the environment, and each transition \((s,a,r,s',d)\) is stored in the replay buffer \(\mathcal D\). The replay buffer passes the next states \(s'\) to the delayed target network \(Q_{\bar\phi}\) (black dashed arrow), which returns \(\max_{a'}Q_{\bar\phi}(s',a')\); with the stored \(r\) and \(d\), this forms the target \(y\) of [Eq. (4.4)](#eq-4-4). The orange dotted arrow is the target network's periodic copy or Polyak update from the online network. The semi-gradient step of the squared TD error updates only the online network.

</div>

<a id="alg-4-1"></a>

<div class="algorithm">

**Algorithm 4.1 (DQN with experience replay and a target network)**

**Input:** discount \(\gamma\); minibatch size \(B\); replay capacity; exploration schedule \(\epsilon_k\); learning rates \(\alpha_k\); target-refresh rule (hard copy every \(C\) gradient updates, or Polyak rate \(\tau_{\mathrm{target}}\)); warm-up size \(N_{\mathrm{warm}}\ge B\); initial parameters \(\phi_0\).

**Output:** \(Q_\phi\approx Q^*\) and its greedy policy.

1. Initialize \(\bar\phi_0\leftarrow\phi_0\), an empty replay buffer \(\mathcal D\), and the initial state \(s\).
2. For \(k=0,1,2,\ldots\) (one environment step each):
   1. Act: choose \(a\) \(\epsilon_k\)-greedily with respect to \(Q_{\phi_k}(s,\cdot)\); execute it; observe \(r\), \(s'\), \(d\). Store \((s,a,r,s',d)\) in \(\mathcal D\) (overwriting the oldest item when full), with \(d=1\) only at true termination ([Section 3.2](#time-limit-convention)). Set \(s\leftarrow s'\), or reset to an initial state if the episode ended (termination or external timeout).
   2. Sample: if \(\mathcal D\) holds fewer than \(N_{\mathrm{warm}}\) transitions, set \(\phi_{k+1}\leftarrow\phi_k\) and skip steps 2.3–2.5; otherwise draw a minibatch \(\mathcal B_k\) of \(B\) transitions uniformly from \(\mathcal D\).
   3. Target: for every item form \(y_{i,k}^{\mathrm{DQN}}\) of [Eq. (4.4)](#eq-4-4) from the target network \(Q_{\bar\phi_k}\); no gradient flows through it.
   4. Update: take the semi-gradient step of [Eq. (4.1)](#eq-4-1), averaged over the minibatch, with step size \(\alpha_k\); this is the semi-gradient of the minibatch loss \(L_k(\phi)\) displayed above.
   5. Refresh: update the target parameters by the hard copy or the Polyak rule displayed above; skipped steps do not count toward the \(C\) gradient updates.

</div>

**Limits.** Replay and delayed targets address correlation and target motion, but they do not restore the tabular convergence guarantee of [Section 3.3](#sec-3-3). The two mechanisms also leave the target's construction unchanged. One network still selects and evaluates the maximizing next action, the source of maximization bias. [Section 4.3](#sec-4-3) changes how the two networks cooperate to construct each target. When actions are continuous, the maximization cannot be enumerated at all ([Section 4.4](#sec-4-4)).

<a id="sec-4-3"></a>

#### 4.3 Double DQN: separating action selection from evaluation

> **Double DQN** ([van Hasselt et al., 2016](#ref-van-hasselt-2016))
>
> - **Fixes:** DQN's overestimation of action values; Double Q-learning handled only tables.
> - **Idea:** let the online network select and the existing target network evaluate, with no new parameters.
> - **Data:** off-policy replay
> - **Cost:** the two networks stay correlated, so some bias remains; underestimation is possible.
> - **Knobs:** as DQN.

**Design choice.** The upward bias of [Theory 3.6](#maximization-bias) arises because one estimate both chooses and scores the maximizing action. Double Q-learning ([van Hasselt, 2010](#ref-van-hasselt-2010)) separates the roles with two independently updated estimates, one choosing the maximizing action and the other scoring it ([Theory 4.4](#theory-4-4)). Double DQN ([van Hasselt et al., 2016](#ref-van-hasselt-2016)) approximates this with the two networks DQN already has. It keeps DQN's representation, replay buffer, loss, and target-refresh procedure, changes only which network performs each part of the next-state maximization, and adds no parameters and almost no computation.

<a id="theory-4-4"></a>

<div class="theory">

**Theory 4.4 (A double estimator removes the selection bias).**

*Setting.* Two estimates \(\widehat Q^A(s,\cdot)\) and \(\widehat Q^B(s,\cdot)\) of the same \(Q_{\mathrm{true}}(s,\cdot)\), independent of each other, each with zero-mean errors. Let \(a^\star\in\arg\max_a\widehat Q^A(s,a)\).

*Claim.* The evaluation \(\widehat Q^B(s,a^\star)\) is unbiased for the selected action's true value, which can fall below the true maximum:

\[
\mathbb E[\widehat Q^B(s,a^\star)]=\mathbb E[Q_{\mathrm{true}}(s,a^\star)]\le\max_aQ_{\mathrm{true}}(s,a).
\]

*Why it matters.* Removing the upward selection bias of [Theory 3.6](#maximization-bias) has a price. When \(\widehat Q^A\) selects a suboptimal action, the expected evaluation is that action's true value, below \(\max_aQ_{\mathrm{true}}(s,a)\). This is the underestimation that Double DQN can exhibit. Double DQN only approximates the independence assumed here (see Limits below).

*Proof.* Conditional on \(\widehat Q^A\), the action \(a^\star\) is fixed and \(\widehat Q^B\) is independent of it, so

\[
\mathbb E[\widehat Q^B(s,a^\star)\mid\widehat Q^A]=Q_{\mathrm{true}}(s,a^\star)\le\max_aQ_{\mathrm{true}}(s,a),
\]

and taking expectations gives the claim. \(\square\)

</div>

**Data, targets, and updates.** For replay item \(i\), the online network selects

\[
a_{i,k}^{\mathrm{sel}}
\in\arg\max_{a'}Q_{\phi_k}(s_i',a'),
\]

and the target network evaluates that fixed action:

\[
y_{i,k}^{\mathrm{DoubleDQN}}
:=r_i+\gamma(1-d_i)
Q_{\bar\phi_k}(s_i',a_{i,k}^{\mathrm{sel}}).
\]

The loss is DQN's \(L_k(\phi)\) with \(y_{i,k}^{\mathrm{DoubleDQN}}\) in place of \(y_{i,k}^{\mathrm{DQN}}\). Only the online parameters \(\phi\) receive gradients, and \(\bar\phi\) changes only through the delayed refresh.

<a id="alg-4-2"></a>

<div class="algorithm">

**Algorithm 4.2 (Double DQN)**

**Input** and **Output:** as [Algorithm 4.1](#alg-4-1).

1. Run [Algorithm 4.1](#alg-4-1) with step 2.3 replaced by:
   1. Select: for every minibatch item, the online network \(Q_{\phi_k}\) chooses the greedy next action \(a_{i,k}^{\mathrm{sel}}\) displayed above.
   2. Evaluate: form \(y_{i,k}^{\mathrm{DoubleDQN}}\) by scoring that action with the target network \(Q_{\bar\phi_k}\); no gradient flows through the target or the selected action.

</div>

**Limits.** The target network is a delayed copy of the online network, so the selecting and scoring estimates stay correlated and some bias remains. Immediately after a hard refresh the two networks coincide, so the Double DQN target equals the DQN target. In continuous control the correlation is stronger still, which is why TD3 replaces decoupling by a minimum over two critics ([Section 7.2](#sec-7-2)). In the original Double DQN paper, the change lowered DQN's value estimates toward the true returns and raised its Atari scores ([van Hasselt et al., 2016](#ref-van-hasselt-2016)). Rainbow ([Hessel et al., 2018](#ref-hessel-2018)) later combined Double Q-learning with several other DQN extensions, including \(n\)-step and distributional targets ([Extension E1](#extension-distributional)). In its ablation, removing Double Q-learning changed the median score little.

<a id="sec-4-4"></a>

#### 4.4 Continuous actions expose a new bottleneck

Even with accurate action values, control still requires selecting an action. For a finite action set, a DQN outputs one value per action, and \(\arg\max_aQ_\phi(s,a)\) supplies both the greedy behavior action and the maximizing action in the target. If \(\mathcal A\subseteq\mathbb R^{d_a}\) is continuous, the network cannot output one value per action. A continuous-action **critic** \(Q_\phi(s,a)\) instead takes the action as input and returns a scalar, so \(\arg\max_{a\in\mathcal A}Q_\phi(s,a)\) becomes a separate, generally nonconvex optimization problem at every decision and every bootstrap target. Four responses are common:

1. **Numerical action optimization:** optimize \(Q_\phi(s,a)\) over \(a\) at each use, for example with the cross-entropy method in QT-Opt ([Kalashnikov et al., 2018](#ref-kalashnikov-2018)). This may be expensive and nonconvex.
2. **Action discretization:** replace the continuous space by a finite grid. A grid with \(K\) points per dimension has \(K^{d_a}\) points, and good actions may still lie between them.
3. **A critic with an analytic maximizer:** restrict \(Q_\phi\) so that the maximization has a closed form, as in normalized advantage functions (NAF), whose critic is quadratic in \(a\) ([Gu et al., 2016](#ref-gu-2016)). Such a critic has one peak per state, so it cannot represent the two optima of [Example B](#example-b) below.
4. **An explicit actor:** learn an **actor** \(m_\theta(s)\in\mathcal A\) with parameters \(\theta\), a function that directly proposes an action, so that
   \[
   m_\theta(s)\approx\arg\max_{a\in\mathcal A}Q_\phi(s,a).
   \]
   This moves repeated action optimization into one evaluation of the learned actor network, a strategy called **amortizing** the optimization. Training is generally local and does not guarantee the global maximizer. Deterministic actor methods use this approach and can learn from replay ([Section 7.1](#sec-7-1)). Stochastic policy methods instead learn an action distribution \(\pi_\theta(\cdot\mid s)\). The policy gradient of [Chapter 5](#sec-5) improves such a policy with no maximization over actions and, in its basic form, no critic; [Part III](#part-3) takes this route first.

<a id="example-b"></a>

**Example B: multimodal action targets.** Take a one-decision task on \(\mathcal A=[-2,2]\) with reward \(r(a)=-(a^2-1)^2\) and an episode that ends after one action, so the exact critic is \(Q(s,a)=r(a)\). Actions \(a=-1\) and \(a=1\) both earn the maximum reward zero, whereas their average \(a=0\) earns \(-1\). Even this exact critic has no unique maximizer. Numerical optimization from a starting action climbs to the maximizer on its side. A grid finds the best actions only if it places points near \(\pm1\), and any rule that averages the two good actions selects the poor one between them. Later chapters return to this task: a deterministic actor ([Section 7.1](#sec-7-1)), an entropy-regularized target ([Section 7.3](#sec-7-3)), and a fitted actor that can retain both peaks ([Chapter 8](#sec-8)).

**Key takeaways**

- Parameter sharing generalizes across inputs but lets an update disturb unsampled ones; a semi-gradient update fits a frozen pseudo-label and reduces to Q-learning in a table.
- For a fixed policy in an ergodic continuing task, with on-policy stationary sampling and suitable diminishing step sizes, linear TD converges to the projected Bellman fixed point, within a factor \(1/\sqrt{1-\gamma^2}\) of the best error the features allow.
- Off-policy sampling changes the norm of the projection, the contraction can fail, and linear TD can diverge (the deadly triad: function approximation, bootstrapping, off-policy data).
- Replay and a delayed target network address sample correlation and target motion, but they restore no tabular guarantee, and replay still needs a buffer that covers the actions the policy would select.
- Double DQN reduces upward selection bias by letting one network select and another score the next action; with a delayed copy the two stay correlated, so some bias remains.
- With continuous actions \(\arg\max_aQ_\phi(s,a)\) is a nonconvex optimization at every use, and even an exact critic can have several maximizers ([Example B](#example-b)), which motivates explicit actors.

**Further reading**

- [Ernst et al., 2005](#ref-ernst-2005): tree-based fitted Q-iteration, the batch template of alternating target construction and regression that DQN runs incrementally.
- [Riedmiller, 2005](#ref-riedmiller-2005): neural fitted Q iteration, batch regression with a neural network and a direct precursor of DQN.
- [Mnih et al., 2015](#ref-mnih-2015): DQN with replay and a target network, and the Atari evaluation.
- [van Hasselt et al., 2016](#ref-van-hasselt-2016): Double DQN, which reuses DQN's two networks to decouple selection from evaluation.

<div style="break-before: page"></div>

<a id="part-3"></a>

## Part III. Policy optimization

An explicit policy needs a rule for updating its parameters. Chapters 5–8 develop three kinds of update, distinguished by how action-quality information reaches those parameters. A **score-function update** holds a sampled action fixed and changes its log probability according to a return or advantage weight. Policy gradients supply the signal ([Chapter 5](#sec-5)). The natural gradient then reshapes the step, TRPO bounds how far it moves the policy, and PPO removes the incentive to move far ([Chapter 6](#sec-6)). A **pathwise update** differentiates the critic through an action generated by the actor, so that the critic's gradient tells the actor how to change that action: DDPG, TD3, and SAC ([Chapter 7](#sec-7)). [Section 7.4](#sec-7-4) compares these two kinds of update. A **target-fitting update** first constructs an improved action distribution, an exponential tilt of a reference policy (the old actor in MPO, the behavior policy in AWR; [Section 6.1](#exponential-tilt-identity)), and then fits the actor to it by weighted maximum likelihood: MPO and AWR ([Chapter 8](#sec-8)). Chapter 8 opens with the generic, KL-regularized form of this update, [Eq. (8.1)](#eq-8-9). Policy mirror descent is its exact case, and the natural gradient, TRPO and PPO, SAC's soft target, MPO and AWR instantiate or approximate it.

Read in order, the chapters follow the Preface's chain of bottlenecks. Chapter 5 obtains a gradient without action maximization. Chapter 6 controls the step so that a batch can be reused. Chapter 7 removes the on-policy restriction by training against a Q-critic on replayed data. Chapter 8 handles a policy family that cannot represent the improvement it is given.

<a id="sec-5"></a>

### 5. Policy gradients and advantage estimation

[Chapter 4](#sec-4) ended with a critic that can score continuous actions but cannot cheaply choose among them. This chapter takes the route that [Section 4.4](#sec-4-4) lists last, an explicit actor: parameterize the policy and ascend expected return directly, from sampled returns or a learned evaluator, with no environment derivatives and no action maximization. REINFORCE is unbiased but noisy. A learned critic and then generalized advantage estimation (GAE) trade variance for bias. All of it is on-policy. The data come from the policy being improved, and how far one step may go is the subject of [Chapter 6](#sec-6).

<div class="guide">

**In this chapter**

- How is the gradient of expected return estimated when the dynamics are unknown and not differentiable?
- Why does a baseline reduce variance without changing the expected gradient, and when does that fail ([Theory 5.4](#theory-5-5))?
- How does a learned critic trade variance for bias, and how does GAE interpolate between TD and Monte Carlo ([Theory 5.6](#theory-5-7))?
- Which state weighting do the exact identities use, and how do practical losses differ?

**Prerequisites:** [Section 2.1](#sec-2-1) (values, advantages, Example A), [Section 2.4](#sec-2-4) (existence of a deterministic optimum, for "Why stochastic policies"), [Section 3.2](#sec-3-2) (TD residuals, \(n\)-step returns), [Section 4.1](#sec-4-1) (semi-gradient updates), [Section 4.4](#sec-4-4) (why an explicit actor), [Remark 1.5](#rem-1-5) (stopping reading of discounting) and [Remark 2.10](#rem-2-7a) (potential-based shaping, for baselines and GAE as shaping). **Loop stages:** improvement rule, merged with representation and fitting (one gradient step on an explicit policy, weighted by a return or advantage), and data-generating distribution (fresh on-policy batches instead of replay).

</div>

From here on, *actor* means any parameterized policy and *critic* any learned value or advantage estimator used to train it, with parameters \(\theta\) and \(\phi\). [Chapter 7](#sec-7) returns to the deterministic actor \(m_\theta\) of [Section 4.4](#sec-4-4).

<a id="why-stochastic-policies"></a>

**Why stochastic policies.** [Section 2.4](#sec-2-4) showed that an optimal policy can be deterministic, yet this chapter trains stochastic ones. With discrete actions, a deterministic policy changes only in jumps, so return is piecewise constant in its parameters and has no useful gradient. Action probabilities make return a smooth function of \(\theta\), as [Section 5.1](#sec-5-1-1) shows for Example A. Sampling from the policy also provides on-policy exploration, and training can still concentrate the probabilities until the policy is nearly deterministic. For continuous actions, [Section 7.1](#sec-7-1) develops the alternative: a deterministic actor differentiated through a critic.

<a id="sec-5-1"></a>

#### 5.1 Gradient of expected return for a stochastic policy

<a id="sec-5-1-1"></a>

**Example A (continued).** Return depends both on the action chosen now and on the policy followed afterward. In Example A, write \(p_{\mathrm{go}}:=\pi(\mathrm{go}\mid s_0)\) and \(p_{\mathrm{try}}:=\pi(\mathrm{try}\mid s_1)\). Stopping contributes \(1-p_{\mathrm{go}}\) to expected return, while going and then trying contributes \(0.9\times2p_{\mathrm{go}}p_{\mathrm{try}}\) (trying pays \(2\) on average, [Section 1.3](#sec-1-3)). Hence

\[
\begin{aligned}
J(p_{\mathrm{go}},p_{\mathrm{try}})
&=1-p_{\mathrm{go}}+1.8p_{\mathrm{go}}p_{\mathrm{try}},\\
\frac{\partial J}{\partial p_{\mathrm{go}}}
&=-1+1.8p_{\mathrm{try}},
\qquad
\frac{\partial J}{\partial p_{\mathrm{try}}}
=1.8p_{\mathrm{go}}.
\end{aligned}
\]

At the uniform policy these derivatives are \(-0.1\) and \(0.9\). Increasing the probability of trying helps, but increasing the probability of going is initially unfavorable because the continuation policy still passes half the time. Once \(p_{\mathrm{try}}>1/1.8\), going becomes the better choice. A parameterized actor obtains its parameter gradient by applying the chain rule to these probabilities. Here the known model makes \(J\) directly differentiable. When no such expression is available, the policy-gradient estimator below obtains the same direction from sampled experience.

<a id="sec-5-1-2"></a>

The derivative for trying also contains \(p_{\mathrm{go}}\), the probability of reaching the later decision. Estimating such contributions from experience requires accounting for state visitation as well as action quality. In a general MDP, the normalized discounted state-occupancy distribution records this weighting.

<a id="def-5-1"></a>

**Definition 5.1 (Discounted state occupancy).** For a policy \(\pi\), the **discounted state-occupancy distribution** is

\[
\omega_\gamma^\pi(s)
:=(1-\gamma)\sum_{t=0}^{\infty}\gamma^t
\Pr_\pi(S_t=s\mid S_0\sim p_0).
\]

In Example A,

\[
\omega_\gamma^\pi(s_0)=0.1,\qquad
\omega_\gamma^\pi(s_1)=0.09\,\pi(\mathrm{go}\mid s_0).
\]

Changing the probability of going from \(1/2\) to \(1\) doubles the weight of the later decision from \(0.045\) to \(0.09\). The remaining occupancy belongs to the absorbing terminal state and contributes no policy gradient because its continuation value is zero.

**Stopping reading.** Equivalently, \(\omega_\gamma^\pi\) is the law of \(S_{T_\gamma}\), where the random time \(T_\gamma\) is independent of the trajectory and \(\Pr(T_\gamma=t)=(1-\gamma)\gamma^t\). This is the stopping reading of discounting in [Remark 1.5](#rem-1-5). Ending a rollout with probability \(1-\gamma\) at each visited state and keeping the state at which it ends therefore gives one sample from \(\omega_\gamma^\pi\) ([Algorithm 6.1](#alg-6-1)), and the factor \(1/(1-\gamma)=\mathbb E[T_\gamma+1]\) in [Eq. (5.2)](#eq-5-2) is the expected number of states visited up to and including the stopping time.

<a id="sec-5-1-3"></a>

**Assumptions of the policy-gradient theorem.** Let \(\pi_\theta\) be a stochastic policy, with a probability mass on finite action spaces and a density on continuous ones, and write \(J(\theta):=J(\pi_\theta)\). Assume \(\pi_\theta\) is differentiable in \(\theta\) with parameter-independent **support**, the set of actions with positive mass or density ([Appendix B.2](#appendix-b-2)). For example, a Gaussian policy \(\mathcal N(\mu_\theta(s),\sigma^2)\) with fixed \(\sigma\) has score \(\nabla_\theta\log\pi_\theta(a\mid s)=\sigma^{-2}(a-\mu_\theta(s))\nabla_\theta\mu_\theta(s)\). [Section 7.3.3](#sec-7-3-3) adds the squashing used for bounded actions.

<a id="pg-log-derivative"></a>

**The score-function estimator.** The central step is the score-function (likelihood-ratio, or log-derivative) estimator. For episodes that terminate by a bounded time \(T\) (any deadline being part of the state, [Section 3.2](#time-limit-convention)), write \(P_\theta(\tau):=\Pr_{\pi_\theta}(\tau_{0:T})\) for the trajectory probability of [Section 1.2](#sec-1-2). The identity \(\nabla_\theta P_\theta=P_\theta\nabla_\theta\log P_\theta\) gives the first equation below. The log of the trajectory product splits into initial-state, policy, and environment terms, and only the policy terms depend on \(\theta\), which gives the second:

\[
\nabla_\theta J(\theta)=\mathbb E_{\tau\sim P_\theta}\bigl[G_0\,\nabla_\theta\log P_\theta(\tau)\bigr],
\qquad
\nabla_\theta\log P_\theta(\tau)=\sum_{t=0}^{T-1}\nabla_\theta\log\pi_\theta(a_t\mid s_t).
\]

The gradient therefore needs only the agent's own log probabilities, and the unknown dynamics enter through sampled returns, never through derivatives. The vector \(\nabla_\theta\log\pi_\theta(a\mid s)\) is the policy's **score**. Its expected outer product is the Fisher information matrix used in [Section 6.3](#sec-6-3).

Causality removes further terms. Write \(\psi_t:=\nabla_\theta\log\pi_\theta(A_t\mid S_t)\) for the score at time \(t\), and \(G_t:=\sum_{j\ge0}\gamma^jR_{t+j+1}\) for the discounted return that follows the decision at time \(t\) ([Eq. (1.1)](#eq-1-1); rewards after termination are zero). Two facts justify removing these terms.

First, the score has zero mean given the history up to \(S_t\):

\[
\mathbb E[\psi_t\mid\text{history up to }S_t]
=\sum_a\pi_\theta(a\mid S_t)\nabla_\theta\log\pi_\theta(a\mid S_t)
=\sum_a\nabla_\theta\pi_\theta(a\mid S_t)=\nabla_\theta 1=0
\]

(the identity behind [Proposition 5.3](#prop-5-4)), so its product with any earlier reward \(R_{j+1}\), \(j<t\), has zero expectation. Second, replacing a sampled return by its conditional expectation given \((S_t,A_t)\) does not change the expected product (the tower property). Applying them in turn to the score-function form of \(\nabla_\theta J\) gives

<a id="eq-5-1"></a>

\[
\begin{aligned}
\nabla_\theta J(\theta)
&=\mathbb E_{\pi_\theta}\Bigl[\sum_{t=0}^{T-1}\psi_t\sum_{j=0}^{T-1}\gamma^jR_{j+1}\Bigr]
&&\text{expand }G_0\\
&=\mathbb E_{\pi_\theta}\Bigl[\sum_{t=0}^{T-1}\psi_t\sum_{j=t}^{T-1}\gamma^jR_{j+1}\Bigr]
&&\text{drop rewards before }t\text{ (zero-mean score)}\\
&=\mathbb E_{\pi_\theta}\Bigl[\sum_{t=0}^{T-1}\gamma^t G_t\,\psi_t\Bigr]
&&\text{regroup: }\textstyle\sum_{j\ge t}\gamma^jR_{j+1}=\gamma^tG_t\\
&=\mathbb E_{\pi_\theta}\Bigl[\sum_{t=0}^{T-1}\gamma^t Q^{\pi_\theta}(S_t,A_t)\,\psi_t\Bigr]
&&\text{tower property.}
\end{aligned}
\tag{5.1}
\]

The last line uses the stationary \(Q^{\pi_\theta}\) of [Chapter 2](#sec-2), because \(T\) is a termination time and not a horizon cutoff of a continuing task.

<a id="prop-5-2"></a>

**Proposition 5.2 (Policy-gradient theorem; [Sutton et al., 2000](#ref-sutton-2000)).** Under the regularity conditions of [Appendix B.2](#appendix-b-2), the gradient of the start-state objective is [Eq. (5.1)](#eq-5-1) for episodes that terminate by a bounded time. For \(\gamma<1\), its occupancy form, which also covers the infinite-horizon limit, is

<a id="eq-5-2"></a>

\[
\nabla_\theta J(\theta)
=\frac{1}{1-\gamma}
\mathbb E_{\substack{S\sim \omega_\gamma^{\pi_\theta}\\
A\sim\pi_\theta(\cdot\mid S)}}
\left[
Q^{\pi_\theta}(S,A)
\nabla_\theta\log\pi_\theta(A\mid S)
\right],
\tag{5.2}
\]

where \(1/(1-\gamma)\) compensates for the normalization of \(\omega_\gamma^{\pi_\theta}\).

*Proof.* [Eq. (5.1)](#eq-5-1) is the derivation above (score-function identity, causality, tower property). Grouping the terms of its last line by state uses

\[
\sum_t\gamma^t\Pr_{\pi_\theta}(S_t=s\mid S_0\sim p_0)=\frac{\omega_\gamma^{\pi_\theta}(s)}{1-\gamma},
\]

and the infinite-horizon limit is justified by the conditions of [Appendix B.2](#appendix-b-2). \(\square\)

In [Proposition 5.2](#prop-5-2), multiplying a sampled action's score by a positive value or advantage moves the parameters locally toward greater probability for that action. The action's effects on later rewards enter through \(Q^{\pi_\theta}\), and occupancy determines how often each decision contributes.

**Example A (continued).** Take the two probabilities as the parameters. The action expectation can be written as a sum over actions of \(Q^\pi\) times the derivative of the probability,

\[
\mathbb E_{A\sim\pi(\cdot\mid s)}\bigl[Q^\pi(s,A)\nabla\log\pi(A\mid s)\bigr]
=\sum_aQ^\pi(s,a)\nabla\pi(a\mid s).
\]

Raising \(p_{\mathrm{try}}\) moves probability from pass to try at \(s_1\), and raising \(p_{\mathrm{go}}\) moves it from stop to go at \(s_0\), so the theorem gives

\[
\begin{aligned}
\frac{\partial J}{\partial p_{\mathrm{try}}}&=\frac{\omega_\gamma^\pi(s_1)}{1-\gamma}\bigl[Q^\pi(s_1,\mathrm{try})-Q^\pi(s_1,\mathrm{pass})\bigr]=\frac{0.09\,p_{\mathrm{go}}}{0.1}\,(2-0)=1.8\,p_{\mathrm{go}},\\
\frac{\partial J}{\partial p_{\mathrm{go}}}&=\frac{\omega_\gamma^\pi(s_0)}{1-\gamma}\bigl[Q^\pi(s_0,\mathrm{go})-Q^\pi(s_0,\mathrm{stop})\bigr]=\frac{0.1}{0.1}\,(0.9\times2p_{\mathrm{try}}-1)=1.8\,p_{\mathrm{try}}-1.
\end{aligned}
\]

Here \(Q^\pi(s_0,\mathrm{go})=0.9\,V^\pi(s_1)=0.9\times2p_{\mathrm{try}}\). Both match the derivatives of \(J(p_{\mathrm{go}},p_{\mathrm{try}})\) computed above.

Practical implementations drop the factor \(\gamma^t\) of [Eq. (5.1)](#eq-5-1) and average stored steps equally. [Remark 5.7](#rem-5-3), at the end of [Section 5.4](#sec-5-4), says what this costs once the advantage estimators are in place.

<a id="sec-5-2"></a>

#### 5.2 REINFORCE: Monte Carlo policy gradients

> **REINFORCE** ([Williams, 1992](#ref-williams-1992))
>
> - **Fixes:** value-based control's action maximization and implicit policy.
> - **Idea:** score-function gradient of expected return; needs no critic and no environment derivatives.
> - **Data:** on-policy, single use
> - **Cost:** high variance.
> - **Knobs:** learning rate, baseline, batch size.

**Design choice.** The policy-gradient theorem weights each score by the unknown action value \(Q^{\pi_\theta}\), and no evaluator has been learned yet. REINFORCE assumes nothing beyond the policy's own probabilities and replaces \(Q^{\pi_\theta}\) by the observed complete return, which is unbiased but noisy. No critic or model is needed, and any reward signal works, including non-differentiable or black-box ones. The cost is variance, which a baseline and later a learned critic reduce.

**Data, targets, and updates.** Consider a terminating trajectory of length \(T\) generated by the **frozen** policy \(\pi_k:=\pi_{\theta_k}\), meaning its parameters are held fixed while the trajectory and update batch are formed. For each \(t<T\), let

\[
g_t:=\sum_{j=0}^{T-t-1}\gamma^j r_{t+j+1}
\]

be the realized return from the sampled state–action pair \((s_t,a_t)\). Let \(b_k(s_t)\) be a state-dependent reference value, called a **baseline**. **REINFORCE** uses these complete returns to form the Monte Carlo policy-gradient estimate ([Williams, 1992](#ref-williams-1992))

\[
\widehat{\nabla J}_k
:=\sum_{t=0}^{T-1}\gamma^t
\bigl[g_t-b_k(s_t)\bigr]
\nabla_\theta\log\pi_\theta(a_t\mid s_t)
\big|_{\theta=\theta_k},
\]

and applies the ascent step

\[
\theta_{k+1}
:=\theta_k+\alpha_k\widehat{\nabla J}_k.
\]

The outer factor \(\gamma^t\) weights the decision time from the start of the episode, whereas \(g_t\) discounts the rewards that follow that decision.

<a id="prop-5-4"></a>

**Proposition 5.3 (Baseline invariance).** Let \(b(s)\) be independent of the sampled action given \(s\). Then

\[
\mathbb E_{A\sim\pi_\theta(\cdot\mid s)}\bigl[b(s)\nabla_\theta\log\pi_\theta(A\mid s)\bigr]=0
\]

at every state, so replacing \(G_t\) by \(G_t-b(S_t)\) in [Eq. (5.1)](#eq-5-1) leaves the expected gradient unchanged.

*Proof.*

\[
\begin{aligned}
\mathbb E_{A\sim\pi_\theta(\cdot\mid s)}
\left[
b(s)\nabla_\theta\log\pi_\theta(A\mid s)
\right]
&=b(s)\sum_a\nabla_\theta\pi_\theta(a\mid s)\\
&=b(s)\nabla_\theta 1=0.
\end{aligned}
\]

For continuous actions, the sum is replaced by an integral. \(\square\)

Thus an action-independent baseline is a **control variate**: a zero-mean term whose subtraction can reduce variance without changing the expected gradient. It is the policy-gradient case of the principle in [Remark 2.10](#rem-2-7a) that a function of the state alone does not change comparisons between actions. A natural choice is \(b(s)=V^{\pi_k}(s)\), which converts \(Q^{\pi_k}\) into the advantage \(A^{\pi_k}\). Because the mean is unchanged, a baseline lowers the variance exactly when it lowers the second moment \(\mathbb E[(G_t-b(S_t))^2\|\psi_t\|^2]\).

Writing \(\psi_\theta(s,a):=\nabla_\theta\log\pi_\theta(a\mid s)\), for a single decision this second moment is minimized by \(b^\star(s)=\mathbb E_{A\sim\pi_k}[\|\psi_\theta(s,A)\|^2Q^{\pi_k}(s,A)]/\mathbb E_{A\sim\pi_k}[\|\psi_\theta(s,A)\|^2]\), a score-weighted average of action values. The state value \(V^{\pi_k}(s)\) is the unweighted average, so it is the minimizer when the score has the same magnitude for every action (more generally, when \(\|\psi_\theta\|^2\) and \(Q^{\pi_k}\) are uncorrelated under \(\pi_k\)), but not in general. A learned baseline can serve as \(b\) when it is frozen before collecting the current batch. The actor gradient treats its value as a constant.

**Example A (continued).** Consider the single decision at \(s_1\), an episode that starts there. The objective is then the value \(V^\pi(s_1)\), not the full objective \(J\) of [Section 5.1](#sec-5-1-1), which starts at \(s_0\). Let \(\pi(\mathrm{try}\mid s_1)=1/(1+e^{-z})\) at \(z=0\), so \(p_{\mathrm{try}}=\tfrac12\) and the score of the logit is \(+\tfrac12\) for try and \(-\tfrac12\) for pass. The one-sample estimate of \(\partial V^\pi(s_1)/\partial z\) is the return times the score, or the return minus the baseline times the score. The table lists its three outcomes, with \(b=V^\pi(s_1)=1\):

| outcome | probability | estimate without baseline | estimate with \(b=1\) |
|---|---|---|---|
| try, reward \(4\) | \(1/4\) | \(4\times\tfrac12=2\) | \(3\times\tfrac12=1.5\) |
| try, reward \(0\) | \(1/4\) | \(0\) | \(-1\times\tfrac12=-0.5\) |
| pass | \(1/2\) | \(0\) | \((-1)\times(-\tfrac12)=0.5\) |

Both columns have mean \(0.5\), which equals \(\partial V^\pi(s_1)/\partial z=2\,p_{\mathrm{try}}(1-p_{\mathrm{try}})\). The second moments are \(1\) and \(0.75\), so the variance falls from \(0.75\) without a baseline to \(0.5\) with one. Here \(|\psi|=\tfrac12\) for both actions, so the second moment is \((3+(1-b)^2)/4\) and \(b=1=V^\pi(s_1)\) is the best constant. The full objective reaches \(s_1\) only after going, so \(\partial J/\partial z=\gamma\,p_{\mathrm{go}}\,\partial V^\pi(s_1)/\partial z=0.9\times\tfrac12\times0.5=0.225\), the value used in [Section 6.3](#sec-6-3).

<a id="theory-5-5"></a>

<div class="theory">

**Theory 5.4 (A baseline fitted on the batch it serves can bias the gradient).**

*Setting.* The baseline has a state-only input but is obtained by fitting to the same sampled actions and returns that form the current update, instead of being frozen before collection.

*Claim.* The fitted value \(b(S_t)\) can depend on the sampled action \(A_t\) through the sampled return, so the zero-mean argument of [Proposition 5.3](#prop-5-4) no longer applies to it. In the extreme case of an unrestricted baseline fitted to a single sample, the advantage is identically zero.

*Why it matters.* This is why the methods below use a baseline or critic frozen before the batch is collected, although a baseline fitted on the current batch is not necessarily badly biased. In language-model fine-tuning, the group mean of GRPO ([Extension E5](#ext-rlvr)) is such a baseline. [Proposition E5.2](#prop-e3-7) shows that its only cost is a factor \((M-1)/M\) on the step, for groups of \(M\) outputs.

*Proof.* See [Appendix B.2](#appendix-b-2).

</div>

<a id="alg-5-1"></a>

<div class="algorithm">

**Algorithm 5.1 (REINFORCE with a baseline)**

**Input:** differentiable stochastic policy \(\pi_\theta\), initial parameters \(\theta_0\), discount \(\gamma\), step sizes \(\alpha_k\), batch size \(N\) episodes, a state-dependent baseline \(b_k\) that is fixed before the batch is collected (for example the value estimate fitted on the previous batch).

**Output:** parameters \(\theta_K\).

1. For \(k=0,1,\ldots,K-1\):
   1. Freeze \(\pi_k\) and collect \(N\) complete episodes, storing \((s_t,a_t,r_{t+1})\) for every step.
   2. For every stored step compute the realized return \(g_t\) and the baseline value \(b_k(s_t)\) defined above.
   3. Form the estimate \(\widehat{\nabla J}_k\) displayed above, averaged over the \(N\) episodes.
   4. Take the ascent step displayed above with step size \(\alpha_k\) to obtain \(\theta_{k+1}\).
   5. Fit the baseline to the returns \(g_t\) for use with the next batch, and discard this batch.

</div>

**Limits.** With complete episodes the estimator is unbiased, and an action-independent baseline keeps it so. Each return, however, carries all downstream reward noise, and because the estimator, which has no importance ratios, is valid only at the policy that collected the batch, REINFORCE uses each batch for one gradient step ([Chapter 6](#sec-6) relaxes this). A bootstrapped evaluator gives earlier, lower-variance feedback. REINFORCE with group or leave-one-out baselines reappears in language-model fine-tuning ([Extension E5](#ext-rlvr); [Ahmadian et al., 2024](#ref-ahmadian-2024)).

<a id="sec-5-3"></a>

#### 5.3 Actor–critic: learning an evaluator

> **Actor–critic** ([Barto et al., 1983](#ref-barto-1983); convergence analysis: [Konda and Tsitsiklis, 2000](#ref-konda-2000))
>
> - **Fixes:** noisy, slow learning from raw delayed rewards.
> - **Idea:** a learned critic supplies lower-variance, bootstrapped advantage estimates.
> - **Data:** on-policy stream
> - **Cost:** critic bias enters the actor gradient; two coupled learners must be tuned together.
> - **Knobs:** actor-to-critic step-size ratio, bootstrap length.

**Design choice.** REINFORCE weights each action by a complete return, which carries the noise of every later reward and action and arrives only at episode end. A baseline removes some of that variance but cannot shorten the delay. Actor–critic methods trade the unbiased but noisy return for a learned evaluator. The critic serves twice: as a learned, state-dependent baseline (control variate) and as a bootstrapped continuation estimate. Feedback then arrives after one transition rather than at episode end, at the cost of bias wherever the critic is wrong.

**Data, targets, and updates.** An **actor–critic** method keeps the actor as the object being improved and adds the critic as its evaluator ([Barto et al., 1983](#ref-barto-1983)). Suppose update \(k\) processes a realized transition \((s_t,a_t,r_{t+1},s_{t+1},d_{t+1})\) at time \(t\) of an episode started from \(p_0\), with \(a_t\) drawn from the current actor \(\pi_k\). A state-value critic supplies an advantage estimate through the one-step TD residual,

\[
\delta_{t,k}
:=r_{t+1}
+\gamma(1-d_{t+1})V_{\phi_k}(s_{t+1})
-V_{\phi_k}(s_t).
\]

The reward, next state, and termination flag are observed quantities, whereas both value terms use the critic version available before the update.

<a id="prop-5-6"></a>

**Proposition 5.5 (TD residual as an advantage estimate).** If \(V_{\phi_k}=V^{\pi_k}\), then \(\mathbb E[\delta_{t,k}\mid S_t=s,A_t=a]=A^{\pi_k}(s,a)\).

*Proof.* By [Eq. (2.1)](#eq-2-1),

\[
\mathbb E\bigl[R_{t+1}+\gamma(1-d_{t+1})V^{\pi_k}(S_{t+1})\bigm|S_t=s,A_t=a\bigr]=Q^{\pi_k}(s,a),
\]

because \(V^{\pi_k}\) vanishes at a terminal state. Subtracting \(V^{\pi_k}(s)\) gives the advantage. \(\square\)

A basic one-step actor–critic uses the same residual to fit the value estimate and improve the policy. The actor contribution includes \(\gamma^t\) to retain the start-state objective from [Section 5.1](#sec-5-1):

\[
\begin{aligned}
\phi_{k+1}&:=\phi_k+\alpha_{\phi,k}\delta_{t,k}
\nabla_\phi V_\phi(s_t)\big|_{\phi=\phi_k},\\
\theta_{k+1}&:=\theta_k+\alpha_{\theta,k}\gamma^t\delta_{t,k}
\nabla_\theta\log\pi_\theta(a_t\mid s_t)\big|_{\theta=\theta_k}.
\end{aligned}
\]

The critic takes the semi-gradient step defined in [Section 4.1](#sec-4-1). The actor uses the residual as a numerical advantage estimate. If the critic is exact and both parameter vectors stay fixed for a whole episode, the actor contributions summed over that episode estimate the start-state gradient without bias ([Proposition 5.5](#prop-5-6)). The critic must also track the current actor, which the convergence analysis of [Konda and Tsitsiklis, 2000](#ref-konda-2000) expresses as \(\alpha_{\theta,k}/\alpha_{\phi,k}\to0\).

<a id="alg-5-2"></a>

<div class="algorithm">

**Algorithm 5.2 (One-step actor–critic)**

**Input:** actor \(\pi_\theta\), state-value critic \(V_\phi\), discount \(\gamma\), step sizes \(\alpha_{\theta,k}\) and \(\alpha_{\phi,k}\) with \(\alpha_{\theta,k}/\alpha_{\phi,k}\to0\).

**Output:** actor and critic parameters.

1. Initialize \(\theta_0\), \(\phi_0\), and \(k\leftarrow0\). For each episode, with \(s_0\sim p_0\), for \(t=0,1,\ldots\) until termination:
   1. Sample \(a_t\sim\pi_k(\cdot\mid s_t)\) and observe \(r_{t+1}\), \(s_{t+1}\), and the termination flag \(d_{t+1}\).
   2. Compute the TD residual \(\delta_{t,k}\) defined above with the parameters before either update.
   3. Critic step: update \(\phi\) by the semi-gradient step displayed above with step size \(\alpha_{\phi,k}\).
   4. Actor step: update \(\theta\) by the \(\gamma^t\)-weighted residual step displayed above with step size \(\alpha_{\theta,k}\).
   5. Increment \(k\) and continue with \(s_{t+1}\).

</div>

**A3C and A2C.** [Algorithm 5.2](#alg-5-2) learns from one stream of transitions. The asynchronous advantage actor–critic (A3C; [Mnih et al., 2016](#ref-mnih-2016)) runs many actor-learners in parallel on separate copies of the environment. Each applies \(n\)-step advantage updates (the form displayed in [Section 5.4](#sec-5-4)) to shared parameters, and the parallel streams decorrelate the data without a replay buffer. The synchronous variant, A2C, steps a batch of environments together and applies one averaged update per rollout, which removes the parameter staleness of A3C.

<a id="compatible-fa"></a>

**Compatible function approximation.** An approximate critic can leave the actor gradient exact. Write \(\psi_\theta(s,a):=\nabla_\theta\log\pi_\theta(a\mid s)\) and let \(f_w(s,a)\) approximate \(Q^{\pi_\theta}\). [Sutton et al. (2000, Theorem 2)](#ref-sutton-2000) show that \(f_w\) can replace \(Q^{\pi_\theta}\) in [Eq. (5.2)](#eq-5-2) under two conditions, compatibility with the policy parameterization and stationarity of the critic's squared error (a minimizer, for a critic linear in \(w\)):

\[
\nabla_wf_w(s,a)=\psi_\theta(s,a),
\qquad
\mathbb E_{\substack{S\sim\omega_\gamma^{\pi_\theta}\\
A\sim\pi_\theta(\cdot\mid S)}}\Bigl[\bigl(Q^{\pi_\theta}(S,A)-f_w(S,A)\bigr)\nabla_wf_w(S,A)\Bigr]=0,
\]

and the conclusion is

\[
\nabla_\theta J(\theta)=\frac{1}{1-\gamma}\,
\mathbb E_{\substack{S\sim\omega_\gamma^{\pi_\theta}\\
A\sim\pi_\theta(\cdot\mid S)}}\bigl[f_w(S,A)\,\psi_\theta(S,A)\bigr].
\]

Together the conditions say that the critic's error is orthogonal to the score, so the error term that [Eq. (5.2)](#eq-5-2) would add contributes zero. Because the score has zero mean at every state, a critic \(w^\top\psi_\theta\) averages to zero over actions, so it can fit at most the advantage part of \(Q^{\pi_\theta}\), never the state-value part. [Proposition 6.11](#prop-6-11) shows that its least-squares weights equal the natural gradient up to the factor \(1-\gamma\).

**Limits.** The one-step residual removes most return noise but leans entirely on the critic, so critic error biases the actor gradient. [Section 5.4](#sec-5-4) interpolates between this estimate and REINFORCE's complete return.

<a id="sec-5-4"></a>

#### 5.4 GAE and critic return targets

> **GAE** ([Schulman et al., 2016](#ref-schulman-2016))
>
> - **Fixes:** TD advantages' critic bias and Monte Carlo advantages' noise.
> - **Idea:** exponentially weighted sum of TD residuals; \(\lambda\) sets the bias–variance trade-off.
> - **Data:** on-policy batch
> - **Cost:** gradient biased unless \(\lambda=1\) on complete episodes or the critic is exact; boundary masks must be right ([boundary convention](#gae-boundary-convention)).
> - **Knobs:** \(\lambda\) (0.95 in the PPO paper), \(\gamma\).

**Design choice.** The actor–critic's one-step TD advantage inherits every error of the critic, whereas REINFORCE's Monte Carlo return keeps the policy-gradient estimate unbiased but carries the full return's noise. Any single fixed horizon commits to one point on that trade-off. Subtracting \(V_{\phi_k}(s_t)\) from [Section 3.2](#sec-3-2)'s \(n\)-step return gives an \(n\)-step advantage estimate,

\[
g_{t,k}^{(n)}-V_{\phi_k}(s_t)=\sum_{\ell=0}^{n-1}\gamma^\ell\delta_{t+\ell,k},
\]

where small \(n\) leans on the critic and large \(n\) on sampled rewards.

Instead of committing to one horizon \(n\), average all of these estimates with geometric weights. This is **generalized advantage estimation (GAE)** ([Schulman et al., 2016](#ref-schulman-2016)). [Eq. (3.4)](#eq-3-3) gives the infinite-horizon form of this weighting. A single parameter \(\lambda\) then moves continuously between two endpoints:

- \(\lambda=0\): the one-step critic estimate, with low variance but biased by critic error.
- \(\lambda=1\) on complete episodes: the Monte Carlo return minus the baseline \(V_{\phi_k}(s_t)\). Its conditional mean \(Q^{\pi_k}(s_t,a_t)-V_{\phi_k}(s_t)\) differs from the advantage only by a state-dependent term, so the policy-gradient estimate stays unbiased ([Proposition 5.3](#prop-5-4)), although its variance is high.

<a id="sec-5-4-1"></a>

**Data, targets, and updates.** For a rollout segment, GAE combines the residuals \(\delta_{t,k}\) of [Section 5.3](#sec-5-3), computed with one fixed actor and critic version. Segment boundaries follow the [implementation note](#gae-boundary-convention) below. With mixing parameter \(\lambda\in[0,1]\) and \(L_t\) residuals remaining in that segment, define

<a id="eq-5-3"></a>

\[
\widehat A_{t,k}^{\mathrm{GAE}(\gamma,\lambda)}
:=\sum_{\ell=0}^{L_t-1}
(\gamma\lambda)^\ell\delta_{t+\ell,k},
\tag{5.3}
\]

written \(\widehat A_{t,k}\) from here on. This is the geometrically weighted average of the \(n\)-step advantage estimates above, with weight \((1-\lambda)\lambda^{n-1}\) for \(n<L_t\) and the remaining \(\lambda^{L_t-1}\) on the longest estimate ([Proposition B.3.3](#prop-b-3-3) proves the equivalence).

The weights are also a stopping law. Let \(N_\lambda\) be the length of the estimate, with \(\Pr(N_\lambda=n)=(1-\lambda)\lambda^{n-1}\) for \(n<L_t\) and \(\Pr(N_\lambda=L_t)=\lambda^{L_t-1}\). The residual \(\delta_{t+\ell,k}\) enters exactly when \(N_\lambda>\ell\), which has probability \(\lambda^\ell\) for \(\ell<L_t\). The residual's weight in [Eq. (5.3)](#eq-5-3) is therefore \(\gamma^\ell\) times the probability \(\lambda^\ell\) that the average has not yet stopped, which is \((\gamma\lambda)^\ell\), in the manner of the stopping reading of discounting in [Remark 1.5](#rem-1-5).

**GAE as reward shaping.** Each residual \(\delta_{t,k}\) is the reward plus the shaping term of [Remark 2.10](#rem-2-7a) with potential \(\Phi=V_{\phi_k},\) taken as zero at a true terminal state, which the factor \(1-d_{t+1}\) enforces. So [Eq. (5.3)](#eq-5-3) is the \((\gamma\lambda)\)-discounted return of the shaped reward ([Schulman et al., 2016](#ref-schulman-2016)). With an informative critic, shaping moves the delayed part of the return into earlier residuals, so the extra discounting by \(\lambda<1\) discards less than it would on the raw rewards. With an exact critic it discards nothing. By [Proposition 5.5](#prop-5-6) the first residual has conditional expectation \(A^{\pi_k}(s_t,a_t)\), and every later residual has conditional expectation zero ([Theory 5.6](#theory-5-7)), so every \(\lambda\) gives an unbiased estimate.

<a id="fig-f3"></a>

<div class="figure">

<img src="figures/F3_gae.svg" alt="GAE weights and the bias–variance trade-off">

**Figure 5.1 (GAE weights and the bias–variance trade-off).** (a) The weight \((\gamma\lambda)^\ell\) that the estimator \(\widehat A^{\mathrm{GAE}(\gamma,\lambda)}_t=\sum_\ell(\gamma\lambda)^\ell\delta_{t+\ell}\) puts on the TD residual \(\delta_{t+\ell}\), for \(\gamma=0.99\) and \(\lambda\in\{0,0.5,0.9,0.95,1\}\): \(\lambda=0\) uses only \(\delta_t\), \(\lambda=1\) spreads weight over the whole episode. (b) Schematic only: critic bias dominates at small \(\lambda\), sampling variance at large \(\lambda\), so in this sketch the summed error is smallest at an intermediate \(\lambda\).

</div>

[Figure 5.1](#fig-f3) shows the weights \((\gamma\lambda)^\ell\) that [Eq. (5.3)](#eq-5-3) puts on the residual \(\ell\) steps ahead, and the bias–variance trade-off that \(\lambda\) controls. In practice the sum is computed backward through each rollout segment by the recursion

\[
\widehat A_{t,k}=\delta_{t,k}+\gamma\lambda\,\widehat A_{t+1,k},
\]

where \(\widehat A_{t+1,k}:=0\) beyond the last residual of the segment.

**Return targets from GAE.** The GAE calculation also supplies a return target for critic fitting by adding back the collection-time value estimate, \(\widehat R_{t,k}^{\lambda}:=V_{\phi_k}(s_t)+\widehat A_{t,k}\). The same weights applied to [Section 3.2](#sec-3-2)'s \(n\)-step returns, truncated at the segment end and bootstrapped from \(V_{\phi_k}\), give this target, a finite \(\lambda\)-return ([Appendix B.3](#appendix-b-3)).

Under the [frozen-target convention](#frozen-target-convention), both the advantages and the return targets are computed from the observed rollout and the collection-time critic before fitting begins.

The actor uses \(\widehat A_{t,k}\) where [Section 5.2](#sec-5-2) used \(g_t-b_k(s_t)\) and [Section 5.3](#sec-5-3) used \(\delta_{t,k}\). The critic regresses \(V_\phi(s_t)\) onto the fixed target \(\widehat R^{\lambda}_{t,k}\) by the semi-gradient step of [Section 4.1](#sec-4-1).

<a id="sec-5-4-3"></a>

<a id="gae-boundary-convention"></a>

**Implementation note: boundary convention for segments.** A rollout segment can end at a true termination (including a deadline that is part of the task), at an external timeout followed by a reset ([Section 3.2](#time-limit-convention)), or at the collection cutoff. The residual and the recursion then become

<a id="eq-5-4"></a>

\[
\begin{aligned}
\delta_{t,k}
&=r_{t+1}+\gamma(1-d_{t+1})V_{\phi_k}(s^{\mathrm{boot}}_{t+1})
-V_{\phi_k}(s_t),\\
\widehat A_{t,k}
&=\delta_{t,k}
+\gamma\lambda c_{t+1}
\widehat A_{t+1,k}.
\end{aligned}
\tag{5.4}
\]

Here \(s^{\mathrm{boot}}_{t+1}\) is the state from which the critic bootstraps. It is the observed next state, or the final observation before the reset when the environment returns a reset observation in its place. Two masks act at a boundary. The factor \(1-d_{t+1}\) drops the bootstrap only at true termination. The recursion mask \(c_{t+1}\) is \(0\) at a true termination, an external timeout followed by a reset, or a collection cutoff, and \(1\) otherwise. True termination therefore stops both the bootstrap and the recursion, while a timeout or a cutoff stops only the recursion. [Appendix B.3](#appendix-b-3) has the full mask table and a worked rollout.

<a id="alg-5-3"></a>

<div class="algorithm">

**Algorithm 5.3 (Generalized advantage estimation and critic return targets)**

**Input:** a collected rollout of \(L\) transitions, possibly spanning several segments, \((s_t,a_t,r_{t+1},s^{\mathrm{boot}}_{t+1},d_{t+1},c_{t+1})\) collected with \(\pi_k\), the frozen critic \(V_{\phi_k}\), and \(\gamma,\lambda\). Here \(d_{t+1}=1\) only at true termination, and \(c_{t+1}=0\) at a true termination, an external timeout followed by a reset, or the collection cutoff ([Appendix B.3](#appendix-b-3)).

**Output:** advantage estimates \(\widehat A_{t,k}\) and return targets \(\widehat R^{\lambda}_{t,k}\) for \(t=0,\ldots,L-1\).

1. For \(t=0,\ldots,L-1\): compute the residual \(\delta_{t,k}\) of [Eq. (5.4)](#eq-5-4) from \(s^{\mathrm{boot}}_{t+1}\).
2. Set \(\widehat A_{L,k}:=0\). For \(t=L-1,L-2,\ldots,0\): compute \(\widehat A_{t,k}\) by the backward recursion of [Eq. (5.4)](#eq-5-4), with mask \(c_{t+1}\).
3. For every \(t\): form the return target \(\widehat R^{\lambda}_{t,k}\) from the advantage and the collection-time value, as defined above.
4. Keep \(\widehat R^{\lambda}_{t,k}\) fixed as critic targets. If the actor uses standardized advantages, standardize a copy of \(\widehat A_{t,k}\); the targets are unaffected.

</div>

<a id="sec-5-4-2"></a>

<a id="theory-5-7"></a>

<div class="theory">

**Theory 5.6 (GAE is conditionally unbiased under an exact critic).**

*Setting.* Rollouts follow \(\pi_k\); the critic is exact, \(V_{\phi_k}=V^{\pi_k}\); each segment ends at true termination, or at an external timeout or a collection cutoff where the exact critic bootstraps.

*Claim.* For every \(\lambda\in[0,1]\),

\[
\mathbb E\bigl[\widehat A_{t,k}\bigm|S_t=s,A_t=a\bigr]=A^{\pi_k}(s,a).
\]

*Why it matters.* With an exact critic, \(\lambda\) changes only the variance of the estimate. With an approximate critic, \(\lambda\) trades critic bias for sampling noise, and at an external timeout or a collection cutoff even \(\lambda=1\) still relies on the final bootstrap.

*Proof.* By [Proposition 5.5](#prop-5-6), \(\mathbb E[\delta_{t,k}\mid S_t,A_t]=A^{\pi_k}(S_t,A_t)\). For \(\ell\ge1\), the tower property and [Eq. (2.1)](#eq-2-1) give

\[
\begin{aligned}
\mathbb E[\delta_{t+\ell,k}\mid S_{t+\ell}]
&=\mathbb E\bigl[R_{t+\ell+1}+\gamma(1-d_{t+\ell+1})V^{\pi_k}(S_{t+\ell+1})\bigm|S_{t+\ell}\bigr]-V^{\pi_k}(S_{t+\ell})\\
&=0.
\end{aligned}
\]

Whether \(\delta_{t+\ell,k}\) belongs to the segment is decided by the history up to \(S_{t+\ell}\), and by the Markov property the display also holds given that history. The tower property therefore gives every later term of [Eq. (5.3)](#eq-5-3) zero conditional mean given \((S_t,A_t)\). \(\square\)

</div>

**Example A (continued).** Suppose the sampled episode takes go, then try, and receives reward four. With the uniform-policy values of [Section 2.1](#sec-2-1), \(V^\pi(s_0)=0.95\) and \(V^\pi(s_1)=1\), the residuals are \(\delta_0=-0.05\) and \(\delta_1=3\), so

\[
\begin{aligned}
\widehat A_0&=\delta_0+0.9\lambda\,\delta_1=-0.05+2.7\lambda,\\
\widehat R^{\lambda}_0&=0.95+\widehat A_0=0.9+2.7\lambda.
\end{aligned}
\]

At \(\lambda=0\) these use the averaged continuation at \(s_1\), whereas at \(\lambda=1\) they become the sampled advantage \(2.65=3.6-0.95\) and return \(3.6\), which reflect this episode's favorable outcome. To obtain the conditional mean given the initial go action, average over the action at \(s_1\) and its reward. Under the uniform continuation, \(R_2\) is zero with probability \(3/4\) and four with probability \(1/4\), so

\[
\begin{aligned}
\mathbb E[\delta_1]&=\mathbb E[R_2]-1=0,\\
\mathbb E[\widehat A_0\mid S_0=s_0,A_0=\mathrm{go}]&=-0.05=A^\pi(s_0,\mathrm{go})
\end{aligned}
\]

for every \(\lambda\).

<a id="state-weighting-convention"></a>

<a id="rem-5-3"></a>

**Remark 5.7 (State-weighting convention).** The exact identities weight states by discounted occupancy. When states are sampled along episodes, the step at time \(t\) therefore has weight \(\gamma^t\) ([Eq. (5.1)](#eq-5-1)). The practical losses of [Chapter 6](#sec-6) and [Chapter 7](#sec-7) keep the per-state action weighting but drop \(\gamma^t\) and average the stored steps equally. In [Chapter 6](#sec-6) the action weights are advantage estimates such as \(\widehat A_{t,k}\) and the stored steps are collected rollouts. In [Chapter 7](#sec-7) the action weights come from a learned critic's action values and the stored steps are replay states.

The expected update is parallel to \(\nabla_\theta J\) when the two state weightings are proportional, and equals \((1-\gamma)\nabla_\theta J\) for states drawn from the normalized occupancy, as in [Section 6.3](#sec-6-3). In general the two weightings are not proportional, and the expected update need not be parallel to \(\nabla_\theta J\).

The usual justification for dropping \(\gamma^t\), also adopted in the GAE paper ([Schulman et al., 2016](#ref-schulman-2016)), treats \(\gamma\) as a variance-reduction parameter for an objective that is often undiscounted. [Appendix B.4](#appendix-b-4-sampling) gives the discounted estimator.

**Limits.** GAE still needs a fresh on-policy batch, and its bias is the critic's whenever \(\lambda<1\) or a segment ends at an external timeout or a collection cutoff, where even \(\lambda=1\) bootstraps. It is the default advantage estimator in PPO implementations and was already used in the PPO paper's own experiments ([Schulman et al., 2017](#ref-schulman-2017)).

**Key takeaways**

- The score-function identity gives \(\nabla_\theta J\) from the policy's own log probabilities and sampled returns; the dynamics enter only through samples, so any reward signal, including black-box ones, can train a policy.
- Causality lets each score be weighted by its own future return only, and replacing that return by \(Q^{\pi_\theta}\) gives the policy-gradient theorem with weights \(\omega_\gamma^{\pi_\theta}/(1-\gamma)\).
- An action-independent baseline leaves the expected gradient unchanged and is a control variate; \(b=V^{\pi_\theta}\) turns \(Q\) into the advantage, but a baseline fitted on the batch it serves can break the argument.
- Actor–critic replaces the complete return by a one-step bootstrapped residual: it removes most return noise but lets critic error bias the actor, so the critic must track a slower-moving actor.
- With an exact critic every GAE\((\gamma,\lambda)\) estimate has the true advantage as its conditional mean, so \(\lambda\) only moves variance; with an approximate critic it trades critic bias against sampling noise.
- Practical losses drop \(\gamma^t\) and average stored steps equally, so their expected update generally differs from \(\nabla_\theta J\) ([Remark 5.7](#rem-5-3)). Every method here uses each fresh on-policy batch once; [Chapter 6](#sec-6) controls the step, which lets PPO reuse a batch for several epochs, and [Chapter 7](#sec-7) removes the on-policy restriction.

**Further reading**

- [Williams, 1992](#ref-williams-1992): origin of REINFORCE and the score-function estimator with baselines.
- [Sutton et al., 2000](#ref-sutton-2000): the policy-gradient theorem with function approximation and compatible critics ([compatibility condition](#compatible-fa)).
- [Mnih et al., 2016](#ref-mnih-2016): asynchronous advantage actor–critic (A3C) with parallel actor-learners.
- [Konda and Tsitsiklis, 2000](#ref-konda-2000): two-timescale convergence analysis of actor–critic algorithms.
- [Schulman et al., 2016](#ref-schulman-2016): GAE and its bias–variance analysis for continuous control.

---

<a id="sec-6"></a>

### 6. Controlled policy updates

[Chapter 5](#sec-5) gives the direction in which to move a policy but not how far. An on-policy batch is collected for one policy, and the updated policy generates the next batch. The plain gradient estimate is valid only at the policy that collected the batch, so the plain step uses each batch once, and one oversized step corrupts the data every later update depends on. This chapter measures policy change ([Section 6.1](#sec-6-1)) and its effect on return ([Section 6.2](#sec-6-2)), then uses that measure in three ways: natural policy gradient reshapes the step ([Section 6.3](#sec-6-3)), TRPO places a budget on it ([Section 6.4](#sec-6-4)), and PPO removes each sample's incentive to move its probability ratio beyond a fixed range, which permits several steps per batch ([Section 6.5](#sec-6-5)).

<div class="guide">

**In this chapter**

- What is the exponential tilt, the closed-form solution of a KL-regularized improvement step that Chapters 7 and 8 reuse?
- How does the error of estimates made under the collection policy grow as the policy moves away from it ([Section 6.2](#sec-6-2), [Theory 6.13](#theory-6-13))?
- Why measure policy closeness by KL in distribution space rather than by parameter distance?
- What is the natural gradient, why does it avoid the softmax saturation of the plain gradient, and what mirror-descent step does it reproduce for a tabular softmax policy?
- How does TRPO turn a KL budget into a step, what replaces it in PPO, and what guarantees are lost?

**Prerequisites:** [Section 2.5](#sec-2-5) (policy improvement), [Section 2.3](#sec-2-3) (matrix notation and [Lemma 2.6](#lem-2-5a)(c), for the proof of [Theory 6.13](#theory-6-13)), [Section 3.1](#sec-3-1) (importance-sampling identity), [Section 5.1](#sec-5-1) (occupancy, policy-gradient theorem), [Section 5.2](#sec-5-2) (baseline invariance), [Section 5.3](#sec-5-3) (critics and the compatibility condition, for the natural gradient), [Section 5.4](#sec-5-4) (GAE advantages) with [Remark 5.7](#rem-5-3) (state weighting), and [Remark 2.10](#rem-2-7a) (potential-based shaping, for the performance difference and the tilt). **Loop stages:** stability mechanism (a KL-preconditioned step, a KL budget, or ratio clipping) and data-generating distribution (how many steps one on-policy batch supports).

</div>

Throughout this chapter, \(\pi_k:=\pi_{\theta_k}\) is the policy at update \(k\).

<a id="sec-6-1"></a>

#### 6.1 Entropy, KL divergence, and exponential tilting

KL divergence measures a policy change and can be used to limit it, and the exponential tilt is the closed-form solution of a KL-regularized improvement step. Entropy, the companion quantity, enters PPO's bonus and SAC's objective, and [Section 7.3](#sec-7-3), [Chapter 8](#sec-8), and [Extension E4](#ext-sequences) reuse the tilt. [Sections 6.2](#sec-6-2)–[6.5](#sec-6-5) need only [Definition 6.1](#def-6-1), except that the policy-mirror-descent paragraph and [Proposition 6.12](#prop-6-12) in [Section 6.3](#sec-6-3) use the tilt. A first reading may skip to [Section 6.2](#sec-6-2) after the definition and return here before them.

<a id="entropy-definition"></a>

<a id="kl-definition"></a>

<a id="def-6-1"></a>

**Definition 6.1 (Entropy and KL divergence).** For distributions \(P\) and \(P'\) over actions, the entropy and the KL divergence are

\[
\mathcal H(P):=-\mathbb E_{A\sim P}\bigl[\log P(A)\bigr],\qquad
D_{\mathrm{KL}}(P\,\|\,P'):=\mathbb E_{A\sim P}\!\left[\log\frac{P(A)}{P'(A)}\right].
\]

\(\mathcal H(\pi(\cdot\mid s))\) is a policy's action entropy at \(s\). For densities, \(\mathcal H\) is differential entropy, which depends on the base measure and the action coordinates and can be negative ([Appendix B.5](#appendix-b-5)). KL is directional, since it averages the log ratio under its first argument and is infinite where that argument has mass the second lacks. Because the two directions have different minimizers when KL is used as a penalty or a fitting loss, each later use names it by its arguments (old-to-new, target-to-actor), and the comparison table of [Section 8.5](#kl-direction-table) lists the one each method uses.

<a id="exponential-tilt-identity"></a>

<a id="prop-6-2"></a>

**Proposition 6.2 (Exponential tilt).** At a fixed state, take a reference distribution \(q_{\mathrm{ref}}\), a utility \(U(a)\), and a penalty coefficient \(\eta>0\), and define

<a id="eq-6-1"></a>

\[
q^*(a):=\frac{q_{\mathrm{ref}}(a)\,e^{U(a)/\eta}}{Z},\qquad
Z:=\mathbb E_{A\sim q_{\mathrm{ref}}}\bigl[e^{U(A)/\eta}\bigr].
\tag{6.1}
\]

Assume \(Z\) is finite and positive and \(\mathbb E_{q^*}[|U|]\) is finite. For finite actions and finite utilities both hold automatically. For every \(q\ll q_{\mathrm{ref}}\) (zero wherever \(q_{\mathrm{ref}}\) is zero) with \(\mathbb E_q[U]\) finite,

<a id="eq-6-2"></a>

\[
\mathbb E_q[U]-\eta D_{\mathrm{KL}}(q\,\|\,q_{\mathrm{ref}})
=\eta\log Z-\eta D_{\mathrm{KL}}(q\,\|\,q^*).
\tag{6.2}
\]

Because the last term is nonnegative and zero only at \(q=q^*\), \(q^*\) is the unique maximizer of the KL-regularized objective \(\mathbb E_q[U]-\eta D_{\mathrm{KL}}(q\,\|\,q_{\mathrm{ref}})\) over \(q\ll q_{\mathrm{ref}}\), with maximal value \(\eta\log Z\).

*Proof.* The identity follows from

\[
\log\frac{q}{q_{\mathrm{ref}}}=\log\frac{q}{q^*}+\frac{U}{\eta}-\log Z,
\]

by taking the expectation under \(q\) and multiplying by \(\eta\). \(\square\)

The maximizer \(q^*\) is the **exponential tilt** of \(q_{\mathrm{ref}}\). Each reference probability or density is multiplied by an exponential utility weight and the result is normalized. Higher-utility actions gain weight relative to the reference, while \(\eta\) controls the strength of the KL penalty. As \(\eta\to0\) the tilt concentrates on the maximizers of \(U\) within the support of \(q_{\mathrm{ref}}\), the greedy choice of [Section 2.5](#sec-2-5). As \(\eta\to\infty\) it returns \(q_{\mathrm{ref}}\). The tilt is thus a soft, reference-anchored greedy step, and \(\eta\) is also called its **temperature**.

The reference \(q_{\mathrm{ref}}\) is a free design choice that specifies which distribution \(q\) is penalized for leaving, and it need not be the policy that generated the data. The tilt cannot place probability where the reference has none. Adding a function of the state alone to \(U\) changes \(Z\) but not \(q^*\), so \(Q^{\pi_k}\) and \(A^{\pi_k}\) give the same tilt. This is the state-only invariance of [Remark 2.10](#rem-2-7a), which also gives baseline invariance ([Proposition 5.3](#prop-5-4)).

**Example A (continued).** At \(s_1\), take the uniform reference and use as utility the uniform-policy action values \(Q^\pi(s_1,\mathrm{try})=2\) and \(Q^\pi(s_1,\mathrm{pass})=0\) of [Section 2.1](#sec-2-1). The tilt gives \(q^*(\mathrm{try})=e^{2/\eta}/(e^{2/\eta}+1)\), which is about \(0.73\) at \(\eta=2\) and \(0.88\) at \(\eta=1\). It tends to \(1\), the greedy choice, as \(\eta\to0\), and to \(\tfrac12\), the reference, as \(\eta\to\infty\).

<a id="tilt-bayes-reading"></a>

<a id="rem-6-3"></a>

**Remark 6.3 (Bayesian reading of the tilt).** The tilt has the form of Bayes' rule, with \(q_{\mathrm{ref}}\) as a prior over actions and \(e^{U(a)/\eta}\) as a likelihood, so that \(q^*\) is the posterior and \(Z\) the evidence. With a uniform prior over finitely many actions, \(q^*\) is the softmax of \(U/\eta\), also called a Boltzmann distribution.

<a id="pmd-tilt-preview"></a>

**Preview: policy mirror descent.** With the current policy as reference and its action values as utility, the tilt becomes a softened policy-iteration step. [Section 6.3](#pmd-tilt-step) states it just before [Proposition 6.12](#prop-6-12), which shows that the natural gradient reproduces it for a tabular softmax policy, and [Section 8.1](#sec-8-2) develops it.

<a id="sec-6-2"></a>

#### 6.2 Performance difference and the surrogate

<a id="sec-6-2-1"></a>

**Exact performance difference.** A gradient describes a local change at the current parameters. To understand the effect of a finite policy change, let \(\pi\) be the old policy and \(\pi'\) the candidate.

<a id="prop-6-4"></a>

**Proposition 6.4 (Performance difference; [Kakade and Langford, 2002](#ref-kakade-2002)).** For policies \(\pi,\pi'\) with bounded values,

<a id="eq-6-3"></a>

\[
\begin{aligned}
J(\pi')-J(\pi)
&=\mathbb E_{\pi'}\Bigl[\sum_{t=0}^{\infty}\gamma^t\bigl(R_{t+1}+\gamma V^\pi(S_{t+1})-V^\pi(S_t)\bigr)\Bigr]\\
&=\mathbb E_{\pi'}\Bigl[\sum_{t=0}^{\infty}\gamma^tA^\pi(S_t,A_t)\Bigr]\\
&=\frac{1}{1-\gamma}
\mathbb E_{\substack{S\sim\omega_\gamma^{\pi'}\\
A\sim\pi'(\cdot\mid S)}}\bigl[A^\pi(S,A)\bigr].
\end{aligned}
\tag{6.3}
\]

*Proof.* Along a trajectory generated by \(\pi'\), the residuals \(R_{t+1}+\gamma V^\pi(S_{t+1})-V^\pi(S_t)\) weighted by \(\gamma^t\) telescope to the discounted return minus \(V^\pi(S_0)\), because the discounted tail vanishes for bounded values; taking expectations gives the first line. Given the current state and action, the expected residual is the old advantage ([Proposition 5.5](#prop-5-6) with \(V^\pi\) in place of \(V^{\pi_k}\)), which gives the second. The last line groups the terms by state with [Definition 5.1](#def-5-1). \(\square\)

This identity is the trajectory version of [Section 2.5](#sec-2-5)'s improvement argument, in which nonnegative expected old advantage at every state gives nonnegative improvement.

The identity is also [Remark 2.10](#rem-2-7a) with the potential \(\Phi=V^\pi\), which is bounded and zero at the terminal state. In the shaped task \(V'^\pi\equiv0\) and \(Q'^\pi=A^\pi\). The first line of [Eq. (6.3)](#eq-6-3) is therefore the return of \(\pi'\) in the shaped task, the telescoping in the proof is the shaping step of the remark, and \(\pi'\) improves on \(\pi\) exactly when that return is positive.

<a id="sec-6-2-2"></a>

**Population surrogate: freeze state visitation.** The difficulty is that the identity weights states by the candidate policy's occupancy, which would normally require new interaction for each candidate.

<a id="def-6-5"></a>

**Definition 6.5 (Population surrogate).** Replacing the candidate's occupancy weights in [Eq. (6.3)](#eq-6-3) by the old occupancy gives the population **surrogate**, a proxy objective ([Schulman et al., 2015](#ref-schulman-2015)),

\[
L_\pi(\pi')
:=J(\pi)+\frac{1}{1-\gamma}
\mathbb E_{\substack{S\sim\omega_\gamma^\pi\\
A\sim\pi'(\cdot\mid S)}}[A^\pi(S,A)].
\]

The expectation is over actions of the candidate, but data come from the old policy. For a candidate \(\pi_\theta\), the [importance-sampling identity](#importance-sampling-identity) at each state moves the expectation to \(\pi\), with the ratio \(\rho_\theta(s,a):=\pi_\theta(a\mid s)/\pi(a\mid s)\):

\[
L_\pi(\pi_\theta)
=J(\pi)+\frac{1}{1-\gamma}
\mathbb E_{\substack{S\sim\omega_\gamma^\pi\\
A\sim\pi(\cdot\mid S)}}\bigl[\rho_\theta(S,A)\,A^\pi(S,A)\bigr].
\]

When the stored states are drawn from \(\omega_\gamma^\pi\) (step 1.2 of [Algorithm 6.1](#alg-6-1)), the batch mean of \(\rho\,\widehat A\), [Eq. (6.4)](#eq-6-4) below, estimates the expectation in this display. The batch mean drops the constant \(J(\pi)\) and the factor \(1/(1-\gamma)\), which do not change the maximizer.

<a id="prop-6-6"></a>

**Proposition 6.6 (First-order agreement).** Under the policy-gradient regularity conditions of [Appendix B.2](#appendix-b-2), \(L_\pi(\pi)=J(\pi)\), and for a parameterized candidate \(\pi_\theta\) the gradient of \(L_\pi(\pi_\theta)\) at \(\theta=\theta_k\), where \(\pi=\pi_k\), equals \(\nabla_\theta J(\theta_k)\).

*Proof.* At every state

\[
\mathbb E_{A\sim\pi(\cdot\mid s)}\bigl[A^\pi(s,A)\bigr]=0,
\]

so \(L_\pi(\pi)=J(\pi)\). Differentiating the second term of \(L_\pi(\pi_\theta)\) at \(\theta_k\) gives

\[
\frac{1}{1-\gamma}\mathbb E_{\substack{S\sim\omega_\gamma^\pi\\
A\sim\pi(\cdot\mid S)}}\bigl[A^\pi(S,A)\nabla_\theta\log\pi_\theta(A\mid S)\bigr],
\]

which is \(\nabla_\theta J(\theta_k)\) by [Eq. (5.2)](#eq-5-2) with \(Q\) replaced by \(A\) (baseline invariance, [Section 5.2](#sec-5-2)). \(\square\)

This approximation changes only the occupancy weights. The advantage remains that of the old policy in both expressions. For a distant candidate, the surrogate assigns old visitation weights to consequences that the new policy may encounter more or less often.

**Example A (continued).** [Example A](#example-a) makes the missing interaction explicit. Let the candidate probabilities be \(p_{\mathrm{go}}+\Delta p_{\mathrm{go}}\) and \(p_{\mathrm{try}}+\Delta p_{\mathrm{try}}\), both in \([0,1]\). Expanding \(J(p_{\mathrm{go}},p_{\mathrm{try}})=1-p_{\mathrm{go}}+1.8p_{\mathrm{go}}p_{\mathrm{try}}\) from [Section 5.1](#sec-5-1-1) gives

\[
\begin{aligned}
J(\pi')-J(\pi)
&=(-1+1.8p_{\mathrm{try}})\Delta p_{\mathrm{go}}+1.8p_{\mathrm{go}}\Delta p_{\mathrm{try}}
+1.8\Delta p_{\mathrm{go}}\Delta p_{\mathrm{try}},\\
L_\pi(\pi')-J(\pi)
&=(-1+1.8p_{\mathrm{try}})\Delta p_{\mathrm{go}}+1.8p_{\mathrm{go}}\Delta p_{\mathrm{try}}.
\end{aligned}
\]

The surrogate retains the old probability \(p_{\mathrm{go}}\) of reaching the second decision. It therefore misses \(1.8\,\Delta p_{\mathrm{go}}\Delta p_{\mathrm{try}}\). Changing how often that decision is reached changes the importance of improving it. Starting from \(p_{\mathrm{go}}=p_{\mathrm{try}}=0.5\), increasing both probabilities by \(0.1\) gives a surrogate improvement of \(0.08\), whereas the actual improvement is \(0.098\). If the changes have opposite signs, the omitted term is negative instead. The error is second order in these probability changes, which explains the local agreement, but it does not make the surrogate a global lower bound.

<a id="sec-6-2-3"></a>

**Sampled training objective: fit on a frozen batch.** At update \(k\), let the collection policy \(\pi_k\), frozen during fitting, generate

\[
\mathcal B_k
:=\{(s_i,a_i,\widehat A_i)\}_{i=1}^{B}.
\]

The batch remains fixed while candidate parameters \(\theta\) change, so within update \(k\) the subscript \(k\) is dropped from batch quantities (\(\widehat A_i\), \(\rho_i\), \(\widehat L^{\mathrm{sur}}\)) and kept on \(\theta_k\) and \(\pi_k\). The importance-sampling identity above corrects actions at a fixed state, not state visitation. The practical TRPO and PPO losses also average stored steps equally (the [state-weighting convention](#state-weighting-convention); [Appendix B.4](#appendix-b-4-sampling) gives the discounted estimator).

Here the target policy is the candidate \(\pi_\theta\) and the behavior policy is the collection policy \(\pi_k\). Assuming common support, their probability ratio is

\[
\rho_i(\theta)
:=\frac{\pi_\theta(a_i\mid s_i)}
{\pi_k(a_i\mid s_i)},
\]

which gives the empirical surrogate

<a id="eq-6-4"></a>

\[
\widehat L^{\mathrm{sur}}(\theta)
:=\frac1B\sum_{i=1}^{B}
\rho_i(\theta)\widehat A_i.
\tag{6.4}
\]

At \(\theta_k\), \(\nabla_\theta\rho_i=\nabla_\theta\log\pi_\theta(a_i\mid s_i)\big|_{\theta_k}\), so \(\nabla_\theta\widehat L^{\mathrm{sur}}(\theta_k)\) is the batch mean of \(\widehat A_i\nabla_\theta\log\pi_\theta(a_i\mid s_i)\big|_{\theta_k}\), the step of [Chapter 5](#sec-5). Away from \(\theta_k\) the surrogate still scores candidate parameters on the same batch, which TRPO's line search ([Section 6.4](#sec-6-4)) and PPO's epochs ([Section 6.5](#sec-6-5)) use.

**Why a constraint is needed.** Left unconstrained, \(\widehat L^{\mathrm{sur}}\) is linear in each ratio, so its maximizer drives \(\rho_i\) up wherever \(\widehat A_i>0\) and toward zero elsewhere, far outside the region where the frozen states and advantages are valid. TRPO restricts the step by a KL budget, whereas PPO clips the ratio, which removes the incentive to move it further but does not enforce a bound ([Section 6.5](#sec-6-5)).

<a id="sec-6-3"></a>

#### 6.3 Natural policy gradient

> **NPG** ([Kakade, 2001](#ref-kakade-2001); [Amari, 1998](#ref-amari-1998))
>
> - **Fixes:** Euclidean policy-gradient steps depend on how the policy is parameterized and stall near deterministic softmax policies.
> - **Idea:** precondition the gradient by the Fisher information matrix, which gives steepest ascent when distance is measured by KL between policies.
> - **Data:** on-policy batch, one step
> - **Cost:** a Fisher solve by conjugate gradients with Fisher–vector products; nothing checks the exact batch-average KL or the improvement of the step.
> - **Knobs:** step size \(\alpha\) (or, through the quadratic KL model, a KL radius that fixes the predicted KL), damping, conjugate-gradient iterations.

**Bottleneck.** The surrogate of [Section 6.2](#sec-6-2) agrees with \(J\) only to first order ([Proposition 6.6](#prop-6-6)), so each step must change the policy only a little. A gradient step of fixed size bounds the change in the parameters instead, and the two are tied together only through the parameterization. Parameter vectors can be close while their policies differ greatly, or far apart while their policies agree.

Softmax shows how loose the tie is. In [Example A](#example-a), write the policy at \(s_1\) through the logit difference \(z\), so that \(p_{\mathrm{try}}=\pi(\mathrm{try}\mid s_1)=1/(1+e^{-z})\) and \(dp_{\mathrm{try}}/dz=p_{\mathrm{try}}(1-p_{\mathrm{try}})\). Take the uniform policy at \(s_0\), so \(p_{\mathrm{go}}=\tfrac12\). [Section 5.1](#sec-5-1-1) gave \(\partial J/\partial p_{\mathrm{try}}=1.8\,p_{\mathrm{go}}=0.9\), and the chain rule turns this into \(\partial J/\partial z=0.9\,p_{\mathrm{try}}(1-p_{\mathrm{try}})\). The action values at \(s_1\) do not depend on \(p_{\mathrm{try}}\), since \(Q^\pi(s_1,\mathrm{try})-Q^\pi(s_1,\mathrm{pass})=2\) for every policy, yet the plain gradient collapses as the policy becomes nearly deterministic. It falls from \(0.225\) at \(p_{\mathrm{try}}=0.5\) to \(0.00891\) at \(0.99\), about 25 times smaller, so a fixed step size stalls when the policy is nearly deterministic, whether it is nearly right or nearly wrong. [Figure 6.1](#fig-f6) plots this gradient against \(p_{\mathrm{try}}\) next to the natural direction \(F^{-1}\nabla J\) defined below, which does not shrink. The example after [Proposition 6.9](#prop-6-9) computes the natural direction.

<a id="fig-f6"></a>

<div class="figure">

<img src="figures/F6_natural_gradient.svg" alt="Plain versus natural gradient on a softmax">

**Figure 6.1 (Plain versus natural gradient on a softmax).** At \(s_1\), with \(p_{\mathrm{go}}=\tfrac12\), logit difference \(z\) and \(p=p_{\mathrm{try}}\), the plain gradient \(\partial J/\partial z=0.9\,p(1-p)\) shrinks from \(0.225\) at \(p=0.5\) to \(0.00891\) at \(p=0.99\) (about 25 times smaller, log scale), while the natural direction \(F^{-1}\nabla J=20\) does not depend on \(p\).

</div>

**Design choice.** The natural gradient measures each step by how far it moves the action distributions and takes the steepest-ascent step under that measure. Locally the KL divergence between policies is a quadratic form whose matrix is the Fisher information ([Proposition 6.8](#prop-6-8)), so the resulting step is the gradient preconditioned by the inverse Fisher matrix. This costs a linear solve per update and fixes only the direction of the step. The length is set by a step size or, through the quadratic KL model, a KL radius.

**Data, targets, and updates.** The Fisher matrix is built from the policy's score ([Section 5.1](#sec-5-1-3)).

<a id="def-6-7"></a>

**Definition 6.7 (Fisher information matrix of a policy).** Let \(\psi_\theta(s,a):=\nabla_\theta\log\pi_\theta(a\mid s)\) be the score. The **Fisher information matrix** is the expected outer product of the score under the discounted occupancy of [Definition 5.1](#def-5-1),

\[
F(\theta):=\mathbb E_{\substack{S\sim\omega_\gamma^{\pi_\theta}\\
A\sim\pi_\theta(\cdot\mid S)}}
\bigl[\psi_\theta(S,A)\,\psi_\theta(S,A)^\top\bigr].
\]

Because \(\mathbb E_{A\sim\pi_\theta(\cdot\mid s)}[\psi_\theta(s,A)]=0\), \(F(\theta)\) is the covariance of the score and is positive semidefinite. Write

\[
F_s(\theta):=\mathbb E_{A\sim\pi_\theta(\cdot\mid s)}\bigl[\psi_\theta(s,A)\,\psi_\theta(s,A)^\top\bigr]
\]

for its single-state version, so that \(F(\theta)=\mathbb E_{S\sim\omega_\gamma^{\pi_\theta}}[F_s(\theta)]\). Practical implementations replace the occupancy by the states of the batch, following the [state-weighting convention](#state-weighting-convention).

The matrix measures policy change because it is the local form of KL.

<a id="prop-6-8"></a>

**Proposition 6.8 (Second-order expansion of KL).** Assume \(\theta\mapsto\pi_\theta(a\mid s)\) is twice continuously differentiable with parameter-independent support, and that the expansions below may be taken under the expectation (finite action sets suffice, since the expectations are then finite sums). Then for every state \(s\) and small \(\Delta\theta\), both KL directions have the same second-order expansion:

\[
\begin{aligned}
D_{\mathrm{KL}}\bigl(\pi_\theta(\cdot\mid s)\,\|\,\pi_{\theta+\Delta\theta}(\cdot\mid s)\bigr)
&=\tfrac12\,\Delta\theta^\top F_s(\theta)\,\Delta\theta+o(\|\Delta\theta\|^2),\\
D_{\mathrm{KL}}\bigl(\pi_{\theta+\Delta\theta}(\cdot\mid s)\,\|\,\pi_\theta(\cdot\mid s)\bigr)
&=\tfrac12\,\Delta\theta^\top F_s(\theta)\,\Delta\theta+o(\|\Delta\theta\|^2).
\end{aligned}
\]

Averaging over states gives \(\tfrac12\Delta\theta^\top F(\theta)\Delta\theta\) for the occupancy-weighted average KL. Averaging over the batch states \(s_i\), \(i=1,\ldots,B\), gives \(\tfrac12\Delta\theta^\top\widehat F^{\mathrm{KL}}_k\Delta\theta\) at \(\theta=\theta_k\), where the **batch-state Fisher matrix** is

\[
\widehat F^{\mathrm{KL}}_k:=\frac1B\sum_{i=1}^BF_{s_i}(\theta_k),
\]

the Hessian at \(\theta_k\) of that batch-average KL.

*Proof.* Let \(\varrho(a):=\pi_{\theta+\Delta\theta}(a\mid s)/\pi_\theta(a\mid s)-1\). Both policies are normalized with the same support, so \(\mathbb E_{A\sim\pi_\theta}[\varrho(A)]=0\), and a first-order expansion gives \(\varrho(a)=\Delta\theta^\top\psi_\theta(s,a)+O(\|\Delta\theta\|^2)\), hence \(\mathbb E_{\pi_\theta}[\varrho^2]=\Delta\theta^\top F_s(\theta)\Delta\theta+o(\|\Delta\theta\|^2)\). Expanding the two logarithms to second order, and using that the linear terms have zero mean, gives

\[
\begin{aligned}
D_{\mathrm{KL}}(\pi_\theta\|\pi_{\theta+\Delta\theta})
&=-\mathbb E_{\pi_\theta}[\log(1+\varrho)]
=\mathbb E_{\pi_\theta}\bigl[-\varrho+\tfrac12\varrho^2\bigr]+o(\|\Delta\theta\|^2)
=\tfrac12\mathbb E_{\pi_\theta}[\varrho^2]+o(\|\Delta\theta\|^2),\\
D_{\mathrm{KL}}(\pi_{\theta+\Delta\theta}\|\pi_\theta)
&=\mathbb E_{\pi_\theta}[(1+\varrho)\log(1+\varrho)]
=\mathbb E_{\pi_\theta}\bigl[\varrho+\tfrac12\varrho^2\bigr]+o(\|\Delta\theta\|^2)
=\tfrac12\mathbb E_{\pi_\theta}[\varrho^2]+o(\|\Delta\theta\|^2).
\end{aligned}
\]

Both directions therefore have the same quadratic term \(\tfrac12\Delta\theta^\top F_s(\theta)\Delta\theta\). \(\square\)

A KL trust region is therefore locally the ellipsoid \(\tfrac12\Delta\theta^\top F\Delta\theta\le\delta_{\mathrm{KL}}\), and the best first-order step inside it has a closed form.

<a id="prop-6-9"></a>

**Proposition 6.9 (Steepest ascent in the Fisher metric).** Let \(g\in\mathbb R^{n_\theta}\) be nonzero (\(n_\theta\) is the number of policy parameters), \(F\) a positive-definite matrix, and \(\delta_{\mathrm{KL}}>0\). The problem \(\max_{\Delta\theta}g^\top\Delta\theta\) subject to \(\tfrac12\Delta\theta^\top F\Delta\theta\le\delta_{\mathrm{KL}}\) has the unique solution

<a id="eq-6-5"></a>

\[
\Delta\theta^\star=\sqrt{\frac{2\delta_{\mathrm{KL}}}{g^\top F^{-1}g}}\;F^{-1}g,
\tag{6.5}
\]

and its maximal value is \(\sqrt{2\delta_{\mathrm{KL}}\,g^\top F^{-1}g}\).

*Proof.* Substitute \(u:=F^{1/2}\Delta\theta\) and \(v:=F^{-1/2}g\). The constraint becomes \(\|u\|^2\le2\delta_{\mathrm{KL}}\) and the objective \(v^\top u\le\|v\|\,\|u\|\le\sqrt{2\delta_{\mathrm{KL}}}\,\|v\|\) by Cauchy–Schwarz, with equality only for \(u=\sqrt{2\delta_{\mathrm{KL}}}\,v/\|v\|\). Transforming back, with \(\|v\|^2=g^\top F^{-1}g\), gives [Eq. (6.5)](#eq-6-5). \(\square\)

With \(g=\nabla J(\theta)\) and \(F=F(\theta)\), the direction \(F^{-1}\nabla J\) is the **natural gradient** ([Amari, 1998](#ref-amari-1998); [Kakade, 2001](#ref-kakade-2001)). By [Proposition 6.8](#prop-6-8) it is the steepest-ascent direction when distance between policies is measured by KL, whereas the plain gradient solves the same problem with \(F\) replaced by the identity, that is, with Euclidean distance between parameters. The **natural policy gradient (NPG)** iteration is \(\theta_{k+1}:=\theta_k+\alpha\,F(\theta_k)^{-1}\nabla J(\theta_k)\) with a fixed step size \(\alpha\). When \(F\) is singular, use a pseudo-inverse or damping.

**Example A (continued).** Take \(z\) as the only parameter. At \(s_1\) the score of the logit difference is \(1-p_{\mathrm{try}}\) for try and \(-p_{\mathrm{try}}\) for pass, so \(F_{s_1}=p_{\mathrm{try}}(1-p_{\mathrm{try}})^2+(1-p_{\mathrm{try}})p_{\mathrm{try}}^2=p_{\mathrm{try}}(1-p_{\mathrm{try}})\). With \(\omega_\gamma^\pi(s_1)=0.09\,p_{\mathrm{go}}=0.045\) from [Section 5.1](#sec-5-1-2), \(F=0.045\,p_{\mathrm{try}}(1-p_{\mathrm{try}})\), and with \(\partial J/\partial z=0.9\,p_{\mathrm{try}}(1-p_{\mathrm{try}})\) from the start of this section,

\[
F^{-1}\nabla J=\frac{0.9\,p_{\mathrm{try}}(1-p_{\mathrm{try}})}{0.045\,p_{\mathrm{try}}(1-p_{\mathrm{try}})}=20=\frac{Q^\pi(s_1,\mathrm{try})-Q^\pi(s_1,\mathrm{pass})}{1-\gamma}.
\]

A natural-gradient step of size \(\alpha\) therefore changes \(z\) by \(20\alpha\) at \(p_{\mathrm{try}}=0.5\) and at \(0.99\), whereas plain ascent changes it by \(0.225\alpha\) and \(0.00891\alpha\).

**Three readings of the natural gradient.** Reparameterization invariance, the compatible critic, and the policy-mirror-descent step are three further readings of the direction. [Algorithm 6.1](#alg-6-1) below needs none of them, but [Chapter 8](#sec-8) builds on the third.

<a id="rem-6-10"></a>

**Remark 6.10 (Reparameterization invariance).** Let \(\theta=h(\vartheta)\) be a smooth invertible reparameterization with Jacobian \(M:=\partial\theta/\partial\vartheta\). Gradients and Fisher matrices transform as \(\nabla_\vartheta J=M^\top\nabla_\theta J\) and \(F_\vartheta=M^\top F_\theta M\), so \(F_\vartheta^{-1}\nabla_\vartheta J=M^{-1}F_\theta^{-1}\nabla_\theta J\). A natural-gradient step, mapped back by \(M\), is the same policy change in either parameterization to first order in the step size, whereas the Euclidean step, mapped back as \(MM^\top\nabla_\theta J\), is not.

<a id="prop-6-11"></a>

**Proposition 6.11 (Compatible function approximation; [Sutton et al., 2000](#ref-sutton-2000), [Kakade, 2001](#ref-kakade-2001)).** Assume \(F(\theta)\) is invertible, and let \(w^\star\) minimize

\[
\mathbb E_{\substack{S\sim\omega_\gamma^{\pi_\theta}\\
A\sim\pi_\theta(\cdot\mid S)}}
\Bigl[\bigl(w^\top\psi_\theta(S,A)-A^{\pi_\theta}(S,A)\bigr)^2\Bigr].
\]

Then \(w^\star=(1-\gamma)\,F(\theta)^{-1}\nabla J(\theta)\), so the least-squares weights of a critic that is linear in the score features equal the natural gradient up to the constant factor \(1-\gamma\), which a step size absorbs.

*Proof.* The normal equations are \(F(\theta)w^\star=\mathbb E[\psi_\theta A^{\pi_\theta}]\). By [Eq. (5.2)](#eq-5-2), with \(Q\) replaced by \(A\) through [Section 5.2](#sec-5-2), \(\mathbb E[\psi_\theta A^{\pi_\theta}]=(1-\gamma)\nabla J(\theta)\). \(\square\)

A critic \(w^\top\psi_\theta\) satisfies the [compatibility condition](#compatible-fa) of [Section 5.3](#sec-5-3) with \(\nabla_w f_w=\psi_\theta\), and this proposition identifies its weights. This gives a critic-based route to the natural gradient. Fit a linear advantage critic \(w^\top\psi_\theta(s,a)\) by regressing advantage estimates, such as those of [Section 5.4](#sec-5-4), on the score features, then step along its weights. No Fisher inverse is formed. This critic is fitted to advantages, whereas the state-value critic of [Section 5.3](#sec-5-3) is fitted to values. [Algorithm 6.1](#alg-6-1) takes the other route and solves the Fisher system by conjugate gradients ([Appendix B.4](#appendix-b-4-solve)).

<a id="pmd-preview"></a>
<a id="pmd-tilt-step"></a>

**Policy mirror descent.** Taking the current policy as reference, \(q_{\mathrm{ref}}=\pi_k(\cdot\mid s)\), and its action values as utility, \(U=Q^{\pi_k}(s,\cdot)\), turns the tilt of [Proposition 6.2](#prop-6-2) into a softened policy-iteration step, with \(\eta_k\) acting as an inverse step size:

\[
\pi_{k+1}(a\mid s)\propto\pi_k(a\mid s)\exp\!\bigl(Q^{\pi_k}(s,a)/\eta_k\bigr).
\]

Greedy policy iteration is the limit \(\eta_k\to0\) for a full-support \(\pi_k\). Because the tilt cannot add support, an action that \(\pi_0\) excludes stays excluded, so \(\pi_0\) must have full support. The Example A tilt of [Section 6.1](#sec-6-1) is this step taken from the uniform policy at \(s_1\). The next proposition shows that the natural gradient reproduces this step for a tabular softmax policy.

<a id="prop-6-12"></a>

**Proposition 6.12 (Tabular softmax NPG is a policy-mirror-descent step; [Kakade, 2001](#ref-kakade-2001), [Agarwal et al., 2021](#ref-agarwal-2021)).** Let the state and action sets be finite, \(\pi_\theta(a\mid s)\propto e^{\theta(s,a)}\) with one logit per state–action pair, and \(\omega_\gamma^{\pi_k}(s)>0\) at every state. Then every solution \(w\) of \(F(\theta_k)\,w=\nabla J(\theta_k)\) has the form \(w(s,a)=A^{\pi_k}(s,a)/(1-\gamma)+\xi(s)\), so the step \(\theta_{k+1}=\theta_k+\alpha w\) gives

\[
\pi_{k+1}(a\mid s)\propto\pi_k(a\mid s)\exp\Bigl(\frac{\alpha}{1-\gamma}A^{\pi_k}(s,a)\Bigr).
\]

This is the policy-mirror-descent step of the [preceding paragraph](#pmd-tilt-step), with temperature \(\eta_k=(1-\gamma)/\alpha\), because \(A^{\pi_k}=Q^{\pi_k}-V^{\pi_k}(s)\) and the state-only term cancels in the normalization. [Section 8.1](#sec-8-2) develops the rule.

*Proof.* The score of the softmax is \(\partial\log\pi(a\mid s)/\partial\theta(s',a')=\mathbf 1\{s'=s\}(\mathbf 1\{a'=a\}-\pi(a'\mid s))\), so \(F\) is block diagonal with blocks

\[
\omega_\gamma^{\pi_k}(s)\bigl(\operatorname{diag}\pi_k(\cdot\mid s)-\pi_k(\cdot\mid s)\pi_k(\cdot\mid s)^\top\bigr).
\]

By [Eq. (5.2)](#eq-5-2) and [Section 5.2](#sec-5-2),

\[
\partial J/\partial\theta(s,a)=\omega_\gamma^{\pi_k}(s)\pi_k(a\mid s)A^{\pi_k}(s,a)/(1-\gamma).
\]

For \(w_s:=A^{\pi_k}(s,\cdot)/(1-\gamma)\), \(\bigl(\operatorname{diag}\pi_k-\pi_k\pi_k^\top\bigr)A^{\pi_k}\) equals the vector with entries \(\pi_k(a\mid s)A^{\pi_k}(s,a)\) because \(\mathbb E_{A\sim\pi_k}[A^{\pi_k}(s,A)]=0\), so \(Fw=\nabla J\). Each block has the constant vectors as its null space, which changes no probability, so every solution differs from \(w_s\) by a function \(\xi(s)\) of the state alone. Adding \(\alpha w\) to the logits and normalizing gives the stated update. \(\square\)

**Computing the step.** [Algorithm 6.1](#alg-6-1) never forms \(F\), and uses conjugate gradients on Fisher–vector products instead.

<a id="alg-6-1"></a>

<div class="algorithm">

**Algorithm 6.1 (Sample-based natural policy gradient)**

**Input:** initial parameters \(\theta_0\), step size \(\alpha\), damping \(\kappa>0\), number of conjugate-gradient iterations \(n_{\mathrm{cg}}\), batch size \(B\), and an advantage estimator ([Algorithm 5.3](#alg-5-3) of [Section 5.4](#sec-5-4) with a critic, or Monte Carlo returns minus a baseline frozen before collection).

**Output:** parameters \(\theta_K\).

1. For \(k=0,1,\ldots,K-1\):
   1. Freeze \(\pi_k\) and collect a batch of \(B\) items \((s_i,a_i)\): decision steps, plus any terminal draws of the occupancy sampling in step 1.2; compute advantage estimates \(\widehat A_i\).
   2. Compute the score \(\psi_i:=\nabla_\theta\log\pi_\theta(a_i\mid s_i)\big|_{\theta_k}\) of every stored step and the batch surrogate gradient \(\widehat g_k\), the gradient of the empirical surrogate [Eq. (6.4)](#eq-6-4) at \(\theta_k\), which is the batch mean of \(\widehat A_i\psi_i\). With states drawn from the occupancy, for example by stopping each rollout at each visited state with probability \(1-\gamma\) and keeping the state at which it stops ([Definition 5.1](#def-5-1)), where a stop in the terminal state counts as a batch item with zero score, \(\widehat g_k\) estimates \((1-\gamma)\nabla J(\theta_k)\).
   3. Set up the damped Fisher–vector product \(v\mapsto\widehat F^{\mathrm{emp}}_kv+\kappa v\), where \(\widehat F^{\mathrm{emp}}_k:=\tfrac1B\sum_i\psi_i\psi_i^\top\) is the empirical Fisher matrix of the sampled scores ([Definition 6.7](#def-6-7)), and evaluate it with two automatic-differentiation passes, never forming the matrix. The damping keeps the system positive definite, since \(\widehat F^{\mathrm{emp}}_k\) has rank at most \(B\).
   4. Run \(n_{\mathrm{cg}}\) conjugate-gradient iterations on the damped system \((\widehat F^{\mathrm{emp}}_k+\kappa I)x=\widehat g_k\), starting from \(x=0\), and call the result \(x_k\) ([Appendix B.4](#appendix-b-4-solve)).
   5. Set \(\theta_{k+1}:=\theta_k+\alpha x_k\). By the estimate in step 1.2, this is \((1-\gamma)\) times the NPG step of the text for the same \(\alpha\) ([Appendix B.4](#appendix-b-4-normalization)).
   6. Update the critic, if one is used, by regression on the batch's return targets ([Algorithm 5.3](#alg-5-3), [Section 5.4](#sec-5-4)), and discard the batch.

</div>

Because the batch actions are sampled from the current policy \(\pi_k\), \(\widehat F^{\mathrm{emp}}_k\) is a Monte Carlo estimate of \(F(\theta_k)\) when the batch states are drawn from the occupancy, as for \(\widehat g_k\) in step 1.2. [Algorithm 6.2](#alg-6-2) uses the batch-state Fisher matrix \(\widehat F^{\mathrm{KL}}_k\), a different estimate of the same matrix ([Appendix B.4](#appendix-b-4-solve)).

**Limits.** Nothing checks the exact batch-average KL or the improvement of an NPG step. A KL radius in [Eq. (6.5)](#eq-6-5) fixes only the KL predicted by the quadratic model, which can be wrong away from \(\theta_k\). The natural direction does not shrink as the softmax saturates, so a fixed \(\alpha\) is not automatically safe. The Fisher matrix is estimated from the same batch, and the batch is used for a single step. [Section 6.4](#sec-6-4) adds the check. TRPO scales the step to a KL radius and checks both the exact batch-average KL and the improvement of the empirical surrogate by a backtracking line search.

<a id="sec-6-4"></a>

#### 6.4 TRPO: controlling the update with a KL constraint

> **TRPO** ([Schulman et al., 2015](#ref-schulman-2015))
>
> - **Fixes:** conservative policy iteration's tiny steps ([Kakade and Langford, 2002](#ref-kakade-2002)); the natural gradient's unchecked step length ([Section 6.3](#sec-6-3)).
> - **Idea:** natural-gradient step scaled to an average-KL budget, then a backtracking line search on the exact batch-average KL and the surrogate.
> - **Data:** on-policy batch, one step
> - **Cost:** conjugate-gradient solve and line search; awkward with shared actor–critic networks.
> - **Knobs:** \(\delta_{\mathrm{KL}}\) (\(0.01\) in the original experiments), conjugate-gradient iterations, Fisher damping, backtracking factor and count.

**Design choice.** The surrogate of [Section 6.2](#sec-6-2) is accurate only while state visitation stays near the collection policy's. Conservative policy iteration ([Kakade and Langford, 2002](#ref-kakade-2002)) mixes the old policy with a greedy one at a small weight, which guarantees improvement but moves slowly. The natural-gradient step of [Section 6.3](#sec-6-3) has no such guarantee, because nothing checks its exact batch-average KL or its improvement. TRPO therefore keeps the new action distributions close to the old ones, which limits how far state visitation can drift from the old occupancy that the surrogate freezes. Closeness is measured by KL, as in [Section 6.3](#sec-6-3), because [Theory 6.13](#theory-6-13) below bounds how far \(J\) can fall below the surrogate by a multiple of the largest statewise KL. This costs a constrained second-order solve at every update.

<a id="theory-6-13"></a>

<div class="theory">

**Theory 6.13 (TRPO's monotone-improvement bound).**

*Setting.* Let \(\pi\) be the old policy and \(\pi'\) a candidate, and let

\[
A_{\max}:=\max_{s,a}\bigl|A^\pi(s,a)\bigr|
\]

be finite, with \(L_\pi\) the surrogate of [Definition 6.5](#def-6-5).

*Claim.*

<a id="eq-6-6"></a>

\[
J(\pi')\ge L_\pi(\pi')
-\frac{4A_{\max}\gamma}{(1-\gamma)^2}
\max_s D_{\mathrm{KL}}\!\left(
\pi(\cdot\mid s)\middle\|\pi'(\cdot\mid s)
\right).
\tag{6.6}
\]

*Why it matters.* The right-hand side equals \(J(\pi)\) at \(\pi'=\pi\), so any candidate whose right-hand side is at least \(J(\pi)\) cannot decrease return. The surrogate's error is controlled by a divergence between policies. The coefficient is too conservative to set a practical step size.

*Proof.* For finite state sets, in the matrix notation of [Section 2.3](#sec-2-3) (the general case replaces the matrices by kernels), write \(\omega:=\omega_\gamma^\pi\), \(\omega':=\omega_\gamma^{\pi'}\), \(D_{\mathrm{TV}}(s):=\tfrac12\sum_a|\pi'(a\mid s)-\pi(a\mid s)|\) and \(D_{\mathrm{TV}}^{\max}:=\max_sD_{\mathrm{TV}}(s)\). Because \(\mathbb E_{A\sim\pi}[A^\pi(s,A)]=0\), the expected advantage \(\bar A(s):=\mathbb E_{A\sim\pi'}[A^\pi(s,A)]=\sum_a(\pi'-\pi)(a\mid s)A^\pi(s,a)\) satisfies \(|\bar A(s)|\le2D_{\mathrm{TV}}^{\max}A_{\max}\). [Eq. (6.3)](#eq-6-3) and [Definition 6.5](#def-6-5) give

\[
J(\pi')-L_\pi(\pi')=\frac1{1-\gamma}\sum_s\bigl(\omega'(s)-\omega(s)\bigr)\bar A(s).
\]

From \(\omega^\top=(1-\gamma)p_0^\top(I-\gamma P_\pi)^{-1}\) and \(X^{-1}-Y^{-1}=Y^{-1}(Y-X)X^{-1}\) with \(X:=I-\gamma P_{\pi'}\) and \(Y:=I-\gamma P_\pi\),

\[
\omega'^\top-\omega^\top=\gamma\,\omega^\top(P_{\pi'}-P_\pi)(I-\gamma P_{\pi'})^{-1},
\qquad
\|\omega'-\omega\|_1\le\frac{2\gamma D_{\mathrm{TV}}^{\max}}{1-\gamma},
\]

because each row of \(P_{\pi'}-P_\pi\) has \(\ell_1\) norm at most \(2D_{\mathrm{TV}}^{\max}\) and \((I-\gamma P_{\pi'})^{-1}\) is nonnegative with row sums \(1/(1-\gamma)\). Hence \(J(\pi')\ge L_\pi(\pi')-4\gamma A_{\max}(D_{\mathrm{TV}}^{\max})^2/(1-\gamma)^2\), the total-variation form of [Schulman et al., 2015](#ref-schulman-2015). Pinsker's inequality bounds \(D_{\mathrm{TV}}(s)^2\) by \(\tfrac12D_{\mathrm{KL}}(\pi(\cdot\mid s)\|\pi'(\cdot\mid s))\), hence by \(D_{\mathrm{KL}}\), which gives [Eq. (6.6)](#eq-6-6). \(\square\)

</div>

**Data, targets, and updates.** **Trust Region Policy Optimization (TRPO)** ([Schulman et al., 2015](#ref-schulman-2015)) replaces the population quantities and the worst-case KL of [Theory 6.13](#theory-6-13) by sampled advantages, the empirical surrogate of [Eq. (6.4)](#eq-6-4), and an average empirical KL constraint. It measures closeness by the KL divergence of [Definition 6.1](#def-6-1), which is directional, and the constraint uses the old-to-new direction \(D_{\mathrm{KL}}(\pi_k\|\pi_\theta)\). The two directions agree to second order ([Section 6.3](#sec-6-3)), but for large steps this one targets a rational rather than an exponential reweighting of \(\pi_k\) ([Theory 8.3](#theory-8-5)), which is why [Section 8.5](#sec-8-5) lists TRPO among the methods that reverse PMD's KL direction. For a trust-region budget \(\delta_{\mathrm{KL}}>0\), TRPO approximately solves

\[
\begin{aligned}
\max_\theta\quad
&\widehat L^{\mathrm{sur}}(\theta)\\
\text{subject to}\quad
&\frac1B\sum_{i=1}^{B}
D_{\mathrm{KL}}\!\left(
\pi_k(\cdot\mid s_i)
\middle\|
\pi_\theta(\cdot\mid s_i)
\right)
\le\delta_{\mathrm{KL}}.
\end{aligned}
\]

**Computing the step.** Let \(\widehat g_k:=\nabla_\theta\widehat L^{\mathrm{sur}}(\theta_k)\) be the surrogate gradient at the collection parameters. The constraint and its first derivative vanish at \(\theta_k\), and by [Proposition 6.8](#prop-6-8) its Hessian there is the batch-state Fisher matrix \(\widehat F_k^{\mathrm{KL}}\). A linear model of the objective and a quadratic model of the constraint therefore give the problem of [Proposition 6.9](#prop-6-9) with \(g=\widehat g_k\), \(F=\widehat F_k^{\mathrm{KL}},\) and radius \(\delta_{\mathrm{KL}}\), so TRPO takes the natural-gradient direction scaled to the budget, [Eq. (6.5)](#eq-6-5). Practical TRPO never forms the batch Fisher matrix. Instead, it computes the direction approximately by conjugate gradients with Fisher–vector products, on the damped system \((\widehat F_k^{\mathrm{KL}}+\kappa I)x=\widehat g_k\), whose damping keeps the generally singular matrix positive definite ([Appendix B.4](#appendix-b-4-solve)). It then shortens the step by a backtracking line search until the empirical surrogate improves and the empirical KL meets its budget ([Schulman et al., 2015](#ref-schulman-2015)). [Algorithm 6.2](#alg-6-2) gives the cycle.

<a id="alg-6-2"></a>

<div class="algorithm">

**Algorithm 6.2 (TRPO)**

TRPO is [Algorithm 6.1](#alg-6-1) with the changes below.

**Input:** the inputs of [Algorithm 6.1](#alg-6-1), except that the step size \(\alpha\) is replaced by a KL budget \(\delta_{\mathrm{KL}}\); in addition, a backtracking factor \(\beta_{\mathrm{bt}}\in(0,1)\) and a maximal number of backtracks \(n_{\mathrm{bt}}\).

**Output:** parameters \(\theta_K\).

1. Run [Algorithm 6.1](#alg-6-1) with these replacements inside each iteration \(k\):
   1. Step 1.1 of [Algorithm 6.1](#alg-6-1) is unchanged, except that it also stores the old log probabilities, the denominators of the ratios \(\rho_i\).
   2. Step 1.2 of [Algorithm 6.1](#alg-6-1) is unchanged, with \(\widehat g_k\) the gradient of [Eq. (6.4)](#eq-6-4) at \(\theta_k\); the scaling below makes its normalization irrelevant.
   3. Replace step 1.3 of [Algorithm 6.1](#alg-6-1): set up the Fisher–vector products \(v\mapsto\widehat F^{\mathrm{KL}}_kv+\kappa v\) with the batch-state Fisher matrix \(\widehat F^{\mathrm{KL}}_k\) of [Proposition 6.8](#prop-6-8) instead of the empirical Fisher matrix \(\widehat F^{\mathrm{emp}}_k\).
   4. Step 1.4 of [Algorithm 6.1](#alg-6-1) runs on this system: \(n_{\mathrm{cg}}\) conjugate-gradient iterations on \((\widehat F^{\mathrm{KL}}_k+\kappa I)x=\widehat g_k\) give \(x_k\approx(\widehat F^{\mathrm{KL}}_k+\kappa I)^{-1}\widehat g_k\).
   5. Replace step 1.5 of [Algorithm 6.1](#alg-6-1) by a scaled step and a line search:
      1. Scale to the budget: \(\Delta\theta_k:=\sqrt{2\delta_{\mathrm{KL}}/\bigl(x_k^\top(\widehat F^{\mathrm{KL}}_k+\kappa I)x_k\bigr)}\;x_k\) ([Eq. (6.5)](#eq-6-5)).
      2. For \(j=0,1,\ldots,n_{\mathrm{bt}}-1\), let \(\theta^{(j)}:=\theta_k+\beta_{\mathrm{bt}}^{\,j}\Delta\theta_k\) and accept the first \(j\) for which the empirical surrogate satisfies \(\widehat L^{\mathrm{sur}}(\theta^{(j)})>\widehat L^{\mathrm{sur}}(\theta_k)\) and the average old-to-new KL over the batch states is at most \(\delta_{\mathrm{KL}}\) ([Appendix B.4](#appendix-b-4-solve) gives the per-state KL for common policy families). Set \(\theta_{k+1}:=\theta^{(j)}\), or \(\theta_{k+1}:=\theta_k\) if no \(j\) is accepted.
   6. Step 1.6 of [Algorithm 6.1](#alg-6-1) is unchanged: fit the critic on the batch's return targets and discard the batch.

</div>

**Limits.** The empirical constraint controls average old-to-new divergence at sampled states, not the worst case in the motivating bound of [Eq. (6.6)](#eq-6-6), so no monotone-improvement guarantee survives these replacements. The conjugate-gradient solve and line search also allow only one step per batch, which PPO removes. TRPO is also awkward with a network shared between actor and critic, because the KL constraint and line search concern the actor only ([Schulman et al., 2017](#ref-schulman-2017)).

<a id="sec-6-5"></a>

#### 6.5 PPO: clipped policy optimization

> **PPO** ([Schulman et al., 2017](#ref-schulman-2017))
>
> - **Fixes:** TRPO's one step per batch.
> - **Idea:** clip the probability ratio, then run several minibatch epochs on each batch.
> - **Data:** on-policy batch, several epochs
> - **Cost:** no hard KL bound.
> - **Knobs:** \(\epsilon_{\mathrm{clip}}\) (0.2 in the paper), epochs, minibatch size, \(\lambda\), advantage normalization.

**Design choice.** TRPO's constrained second-order step and backtracking line search fit poorly with ordinary minibatch gradient epochs, so each batch still yields a single step. **Proximal Policy Optimization (PPO)** ([Schulman et al., 2017](#ref-schulman-2017)) keeps TRPO's empirical surrogate but replaces the hard constraint by a per-sample pessimistic objective, a clipped ratio, that ordinary minibatch stochastic gradient ascent can optimize for several epochs. The price is that closeness to the collection policy is encouraged, not enforced. The paper also tested an adaptive KL penalty, which is described after the clipped objective below.

**Data, targets, and updates.** For a clipping half-width \(\epsilon_{\mathrm{clip}}\in(0,1)\), written \(\epsilon:=\epsilon_{\mathrm{clip}}\) in this section, and with the subscript \(k\) dropped from the frozen batch of iteration \(k\) as in [Section 6.2](#sec-6-2-3), define \(\operatorname{clip}\) by

\[
\operatorname{clip}(x,x_{\min},x_{\max}):=\min\bigl(\max(x,x_{\min}),x_{\max}\bigr),
\]

which clamps \(x\) to \([x_{\min},x_{\max}]\). The clipped objective is

<a id="eq-6-7"></a>

\[
\widehat L^{\mathrm{clip}}(\theta)
:=\frac1B\sum_{i=1}^{B}
\min\left(
\rho_i(\theta)\widehat A_i,
\operatorname{clip}
\bigl(\rho_i(\theta),1-\epsilon,1+\epsilon\bigr)
\widehat A_i
\right).
\tag{6.7}
\]

The minimum keeps the less favorable of the original and clipped contributions. Its effect depends on the sign of the advantage ([Figure 6.2](#fig-f2)).

<a id="prop-6-14"></a>

**Proposition 6.14 (Clipped per-sample form).** For \(\rho>0\) and \(0<\epsilon<1\), the contribution \(\ell(\rho,\widehat A):=\min\bigl(\rho\widehat A,\operatorname{clip}(\rho,1-\epsilon,1+\epsilon)\widehat A\bigr)\) of one sample in [Eq. (6.7)](#eq-6-7) equals

\[
\ell(\rho,\widehat A)=
\begin{cases}
\widehat A\min(\rho,1+\epsilon), & \widehat A\ge0,\\
\widehat A\max(\rho,1-\epsilon), & \widehat A<0.
\end{cases}
\]

In particular, a sample whose ratio has passed its favorable threshold (\(\rho>1+\epsilon\) with \(\widehat A>0\), or \(\rho<1-\epsilon\) with \(\widehat A<0\)) contributes zero gradient, and every other sample contributes the ordinary ratio gradient \(\widehat A\nabla_\theta\rho\).

*Proof.* For \(\widehat A\ge0\), \(\ell=\widehat A\min(\rho,\operatorname{clip}(\rho))\), and \(\min(\rho,\operatorname{clip}(\rho))=\rho\) for \(\rho\le1+\epsilon\) and \(1+\epsilon\) above it. For \(\widehat A<0\), multiplying by \(\widehat A\) reverses the order, so \(\ell=\widehat A\max(\rho,\operatorname{clip}(\rho))\), which equals \(\rho\widehat A\) for \(\rho\ge1-\epsilon\) and \((1-\epsilon)\widehat A\) below&nbsp;it.&nbsp;\(\square\)

<a id="fig-f2"></a>

<div class="figure">

<img src="figures/F2_ppo_clip.svg" alt="PPO clipped objective">

**Figure 6.2 (PPO clipped objective).** The per-sample objective \(\ell(\rho,\widehat A)=\min\{\rho\widehat A,\ \operatorname{clip}(\rho,1-\epsilon_{\mathrm{clip}},1+\epsilon_{\mathrm{clip}})\widehat A\}\) with clipping half-width \(\epsilon_{\mathrm{clip}}=0.2\) (solid blue), drawn for \(\widehat A=1\) in (a) and \(\widehat A=-1\) in (b); the dashed gray line is the unclipped \(\rho\widehat A\). Where the ratio has already moved in the direction the advantage asks for (\(\rho>1+\epsilon_{\mathrm{clip}}\) for \(\widehat A>0\), \(\rho<1-\epsilon_{\mathrm{clip}}\) for \(\widehat A<0\), shaded) the objective is flat and gives no gradient, so this sample's term does not pull \(\rho\) back toward the interval from \(1-\epsilon_{\mathrm{clip}}\) to \(1+\epsilon_{\mathrm{clip}}\); on the unfavorable side the ordinary gradient is kept.

</div>

<a id="ex-6-15"></a>

**Example 6.15 (Clipping in numbers).** With \(\epsilon=0.2\) and \(\widehat A=1\), raising \(\rho\) from \(1.2\) to \(1.5\) leaves the contribution at \(1.2\), while \(\rho=0.5\) gives only \(0.5\). Unfavorable movement stays penalized. Clipping does not force the actual ratio to stay inside the interval, since other samples can still move shared parameters and push a clipped ratio further out.

**The adaptive-KL variant.** In place of clipping, this variant uses a KL penalty whose coefficient \(\beta\) adapts to a target divergence \(d_{\mathrm{targ}}\) ([Schulman et al., 2017](#ref-schulman-2017), Section 4). Within iteration \(k\), several minibatch epochs maximize

\[
\widehat L^{\mathrm{KLPEN}}(\theta)
:=\frac1B\sum_{i=1}^{B}
\Bigl[\rho_i(\theta)\widehat A_i
-\beta\,D_{\mathrm{KL}}\bigl(\pi_k(\cdot\mid s_i)\,\big\|\,\pi_\theta(\cdot\mid s_i)\bigr)\Bigr],
\]

and the measured divergence \(\bar d\), the batch mean of the KL term above, then sets \(\beta\) for the next update:

\[
\beta\leftarrow\begin{cases}\beta/2, & \bar d<d_{\mathrm{targ}}/1.5,\\ 2\beta, & \bar d>1.5\,d_{\mathrm{targ}},\\ \beta, & \text{otherwise.}\end{cases}
\]

The paper calls the constants \(1.5\) and \(2\) heuristic and the scheme insensitive to them. It keeps TRPO's KL idea as a penalty instead of a constraint, but in the paper's experiments it performed worse than clipping. The paper reports it as a baseline.

**Critic targets and update.** Alongside the actor update, PPO fits its critic to the finite \(\lambda\)-return targets defined with GAE in [Section 5.4](#sec-5-4). With batch items indexed by \(i\), the value loss is

\[
L^V(\phi)
:=\frac1{2B}\sum_{i=1}^B
\left[V_\phi(s_i)-\widehat R_i^{\lambda}\right]^2.
\]

Actor and critic use separate parameter vectors as in [Section 5.3](#sec-5-3).

**Optional optimizer form.** For a minimization-based optimizer, a common combined loss, with coefficients \(c_V>0\) and \(c_H\ge0\), is

\[
L^{\mathrm{PPO}}(\theta,\phi)
:=-\widehat L^{\mathrm{clip}}(\theta)
+c_V L^V(\phi)
-c_H\frac1B\sum_{i=1}^B
\mathcal H\!\left(\pi_\theta(\cdot\mid s_i)\right).
\]

Here \(\mathcal H(\pi_\theta(\cdot\mid s_i))\) is the candidate policy's entropy ([Section 6.1](#entropy-definition)). The bonus discourages the policy from collapsing to near-deterministic choices early, which would end the on-policy exploration that sampling provides ([Why stochastic policies](#why-stochastic-policies)). Entropy can still collapse in long runs, so [Appendix C.3](#appendix-c-3) lists it among the quantities to monitor.

On a bounded action set, \(\mathcal H(P)=\log\operatorname{vol}(\mathcal A)-D_{\mathrm{KL}}(P\,\|\,\mathrm{Unif})\), so the bonus is a KL penalty toward the uniform distribution. It covers only the current decision, because the advantages contain no later entropies. SAC ([Section 7.3](#sec-7-3)) also counts the entropy of every later state.

The bonus also changes which policy the loss favors. For a tabular softmax policy with \(c_H>0\) and exact, unstandardized advantages, the expected gradient over the sampled actions vanishes at the collection policy \(\pi\) when \(\pi(\cdot\mid s)\propto e^{Q^\pi(s,\cdot)/c_H}\) at the visited states. An MDP can have several such policies ([Asadi and Littman, 2017](#ref-asadi-2017)). If actor and critic share part of a network, each term of this loss can update the shared parameters.

For continuous actions, [Appendix B.4](#appendix-b-4-ppo-ratios) forms one joint ratio over all action coordinates and treats transformed and clipped actions, and [Appendix B.5](#appendix-b-5) gives the entropy conventions.

<a id="alg-6-3"></a>

<div class="algorithm">

**Algorithm 6.3 (PPO with clipped surrogate)**

**Input:** initial actor and critic parameters \(\theta_0,\phi_0\), rollout size \(B\), clipping half-width \(\epsilon\), number of epochs \(E\), minibatch size, optimizer and learning rates for actor and critic, \(\gamma\), \(\lambda\), and loss coefficients \(c_V,c_H\) if the combined loss is used.

**Output:** actor and critic parameters \(\theta_K,\phi_K\).

1. For \(k=0,1,\ldots,K-1\):
   1. Collect rollouts with \(\pi_k\), storing the old action log probabilities.
   2. Use the fixed critic \(V_{\phi_k}\) to compute GAE advantages and return targets by [Algorithm 5.3](#alg-5-3) of [Section 5.4](#sec-5-4), under the [boundary convention](#gae-boundary-convention). Implementations often standardize advantages within the batch, which centers and rescales the actor signal; return targets are unaffected.
   3. Initialize actor and critic candidates at \(\theta_k\) and \(\phi_k\).
   4. For each of \(E\) **epochs**, or passes through the batch: use minibatches to ascend the clipped actor objective [Eq. (6.7)](#eq-6-7) and descend \(L^V\) (or descend the combined loss above, which adds the entropy bonus), keeping old log probabilities, advantages, and return targets fixed.
   5. Set \(\theta_{k+1}\) and \(\phi_{k+1}\) to the final candidates and collect new rollouts with the updated actor.

</div>

**Limits.** PPO is an on-policy control method. Its ratios support limited reuse of a batch collected by the current policy.

- The denominator in every ratio remains the collection policy throughout the epochs.
- A batch from an older policy would need that policy's probabilities as denominators.
- Even correct action ratios would not make that batch's state visitation or stored advantages current, so historical replay needs a separately justified off-policy method, such as truncated ratios with V-trace targets ([Section 3.4](#sec-9-1)); [Chapter 7](#sec-7) removes the on-policy restriction for continuous actions.

[Engstrom et al., 2020](#ref-engstrom-2020) attribute much of PPO's gain over TRPO, including how well it stays near the old policy, to code-level choices, and a large study maps which choices matter ([Andrychowicz et al., 2021](#ref-andrychowicz-2021)). [Appendix C.3](#appendix-c-3) tabulates within-batch fitting diagnostics and what each does not show.

PPO was the RL step of the reinforcement learning from human feedback (RLHF) pipeline of [Ouyang et al., 2022](#ref-ouyang-2022) ([Extension E4](#ext-sequences)).

**Key takeaways**

- KL measures policy change in distribution space, and to second order both KL directions equal \(\tfrac12\Delta\theta^\top F\Delta\theta\), so the Fisher matrix is the local metric of policy space.
- A finite policy step changes state visitation as well as action probabilities: the performance-difference identity is exact, while the surrogate freezes the old occupancy and agrees with \(J\) only to first order.
- The natural gradient \(F^{-1}\nabla J\) is steepest ascent under that metric and reparameterization-invariant to first order; in Example A the plain gradient shrinks 25-fold as the softmax saturates, while the natural direction does not.
- TRPO scales the natural-gradient direction to an average-KL budget and backtracks on the exact batch-average KL and the surrogate, one step per batch; its monotone-improvement guarantee does not survive the practical replacements.
- PPO replaces the constraint by clipping the ratio, which zeroes a sample's gradient past its favorable threshold; it encourages but does not enforce closeness, and it allows several epochs per batch.
- For a tabular softmax policy the natural-gradient step is a policy-mirror-descent step built on the exponential tilt ([Proposition 6.12](#prop-6-12)); [Section 8.1](#sec-8-2) develops this view, and [Section 8.5](#sec-8-5) places TRPO and PPO within it.

**Further reading**

- [Amari, 1998](#ref-amari-1998): natural gradient descent and its invariance to parameterization.
- [Kakade, 2001](#ref-kakade-2001): natural policy gradient and compatible function approximation.
- [Kakade and Langford, 2002](#ref-kakade-2002): performance-difference identity and conservative policy iteration.
- [Schulman et al., 2015](#ref-schulman-2015): TRPO: monotone-improvement bound, KL constraint, conjugate gradients with a line search.
- [Schulman et al., 2017](#ref-schulman-2017): PPO: clipped surrogate, multiple epochs per batch, comparison with the adaptive KL penalty.

---

<a id="sec-7"></a>

### 7. Off-policy actor–critic: DDPG, TD3, SAC

PPO discards each batch after a few epochs because its score-function update needs current-policy data. A Q-critic has no such restriction, since its target conditions on the stored action ([Section 3.3](#sec-3-3)), but it needs a maximization over continuous actions ([Section 4.4](#sec-4-4)). DDPG, TD3, and SAC fit the critic on stored transitions and train an actor that proposes high-value actions in one forward pass. DDPG and TD3 train it toward the critic's maximizer, and SAC toward the critic's Boltzmann (softmax) distribution ([Section 7.3.2](#sec-7-3-2)). They remove the on-policy restriction inherited from [Chapter 6](#sec-6). The failure they introduce, which TD3 and SAC address, is an actor that climbs whatever the critic reports.

<div class="guide">

**In this chapter**

- How can a state–action critic train an actor on replayed data without an importance ratio?
- Why does an actor that climbs a learned critic exploit its errors, and how do TD3's three changes respond?
- What does SAC optimize, and why is its actor update a KL fit to a Boltzmann target?
- How do the pathwise and score-function gradients differ in what they ask of critic and data?

**Prerequisites:** [Section 3.3](#sec-3-3) (Q-learning targets, maximization bias), [Section 4.4](#sec-4-4) (the continuous-action bottleneck, Example B), [Section 5.1](#sec-5-1) (policy gradients), [Section 6.1](#sec-6-1) (entropy, KL, exponential tilt), [Section 4.1](#sec-4-1-3) (frozen-target convention, deadly triad), [Section 4.2](#sec-4-2) (target networks, Polyak averaging), [Section 3.4](#sec-3-4) (coverage of replay data), [Section 4.3](#sec-4-3) (Double DQN and [Theory 4.4](#theory-4-4), for TD3), [Proposition 2.2](#prop-2-2) and [Sections 2.3](#sec-2-3)–[2.4](#sec-2-4) (Bellman equations, operators and contraction, [Proposition 2.7](#prop-2-6), for the soft Bellman equations), [Section 2.5](#sec-2-5) (policy improvement, for the soft improvement step), [Remark 5.7](#rem-5-3) (state weighting, for averaging over replay states), and [Section 5.3](#sec-5-3) (compatible critics, cited once in 7.1). **Loop stages:** evaluation information (twin and soft Q-critics), improvement rule (pathwise ascent, KL fit), representation and fitting (deterministic and squashed-Gaussian actors), data-generating distribution (replay) and stability mechanism (target networks, the twin minimum, delayed actor updates).

</div>

**Shared machinery.** All three draw a replay minibatch \(\mathcal B_k=\{(s_i,a_i,r_i,s_i',d_i)\}_{i=1}^B\) at each optimization step \(k\). They build critic targets from target copies refreshed by the Polyak averaging of [Section 4.2](#sec-4-2), with every target computed from the parameters held at the start of step \(k\) ([frozen-target convention](#frozen-target-convention)). The actor step treats the critic's parameters as constants. The equations write the actor step with the critic held at the start of step \(k\), whereas most implementations use the critic just updated in the same step. The analysis is the same for either. For a stochastic actor, write \(\pi_k:=\pi_{\theta_k}\) for the actor held at the start of step \(k\).

<a id="sec-7-1"></a>

#### 7.1 Deterministic policy gradients and DDPG

> **DDPG** (DPG theorem: [Silver et al., 2014](#ref-silver-2014); DDPG: [Lillicrap et al., 2016](#ref-lillicrap-2016))
>
> - **Fixes:** DQN's inability to maximize over continuous actions.
> - **Idea:** a deterministic actor ascends \(\nabla_aQ\); DQN's replay and target networks stabilize the critic.
> - **Data:** off-policy replay
> - **Cost:** the actor exploits critic overestimates; sensitive to hyperparameters and seeds.
> - **Knobs:** exploration noise, target rate \(\tau_{\mathrm{target}}\), learning rates.

**Bottleneck.** Training the deterministic actor \(m_\theta:\mathcal S\to\mathcal A\) introduced in [Section 4.4](#sec-4-4) requires knowing how changing its proposed action affects return.

**Design choice.** Instead of searching the critic for its best action at every use ([Section 4.4](#sec-4-4)), train an actor network to output that action. The actor is trained by backpropagating the critic's action gradient, the pathwise update. Here the critic is a differentiable proxy for return. This gradient uses the critic's local slope rather than sampled returns, so it is typically far less noisy than a score-function update, but it is only as accurate as that slope. [Silver et al., 2014](#ref-silver-2014) give conditions under which a critic's slope can replace the true one, the deterministic counterpart of the [compatibility condition](#compatible-fa) of [Section 5.3](#sec-5-3). Replay and delayed targets are reused from DQN.

**Data, targets, and updates.** The deterministic policy gradient is the pathwise counterpart of the policy-gradient theorem of [Section 5.1](#sec-5-1-3).

<a id="prop-7-1"></a>

**Proposition 7.1 (Deterministic policy gradient).** Let \(m_\theta:\mathcal S\to\mathcal A\) be a deterministic policy, differentiable in \(\theta\), such that \(a\mapsto Q^{m_\theta}(s,a)\) is differentiable and the derivatives and expectations below can be interchanged ([Silver et al., 2014](#ref-silver-2014)). Let \(\omega_\gamma^{m_\theta}\) be the normalized discounted state-occupancy distribution of [Section 5.1](#sec-5-1-2) induced by choosing \(A_t=m_\theta(S_t)\). Here \(J(\theta)\) is the expected discounted return of \(m_\theta\) from the starting-state distribution, and \(\nabla_\theta m_\theta(s)\in\mathbb R^{n_\theta\times d_a}\) is the transposed Jacobian of the action with respect to the parameters (\(n_\theta\) parameters, \(d_a\) action coordinates), so its product with the action gradient \(\nabla_aQ\in\mathbb R^{d_a}\) lies in \(\mathbb R^{n_\theta}\). Then

\[
\nabla_\theta J(\theta)
=\frac{1}{1-\gamma}
\mathbb E_{S\sim \omega_\gamma^{m_\theta}}
\left[
\nabla_\theta m_\theta(S)
\nabla_a Q^{m_\theta}(S,a)
\big|_{a=m_\theta(S)}
\right].
\]

*Proof.* Write \(V^{m_\theta}(s)=Q^{m_\theta}(s,m_\theta(s))\) and differentiate; the value of the next state depends on \(\theta\) too, so

\[
\nabla_\theta V^{m_\theta}(s)
=\nabla_\theta m_\theta(s)\,\nabla_aQ^{m_\theta}(s,a)\big|_{a=m_\theta(s)}
+\gamma\,\mathbb E\bigl[\nabla_\theta V^{m_\theta}(S_{t+1})\mid S_t=s,A_t=m_\theta(s)\bigr].
\]

Unrolling the recursion along the trajectory weights the first term at time \(t\) by \(\gamma^t\Pr(S_t=s)\), and averaging over \(S_0\) gives the claim. \(\square\)

As in the stochastic policy-gradient theorem, the dependence of future state visitation on the policy is already represented through the action-value function. A deterministic actor cannot explore by sampling from itself, so a behavior policy such as the actor plus action noise must collect varied actions ([Section E2.3](#sec-9-4)).

**Deep Deterministic Policy Gradient (DDPG)** turns this theorem into a replay-based method. It combines the deterministic actor with DQN's replay buffer and delayed copies of both actor and critic ([Lillicrap et al., 2016](#ref-lillicrap-2016)). It averages over replay states, not over \(\omega_\gamma^{m_\theta}\) (the [state-weighting convention](#state-weighting-convention)). On the shared replay minibatch \(\mathcal B_k\), form fixed critic targets

<a id="eq-7-1"></a>

\[
y_{i,k}^{\mathrm{DDPG}}
:=r_i+\gamma(1-d_i)
Q_{\bar\phi_k}\!\left(
s_i',m_{\bar\theta_k}(s_i')
\right),
\tag{7.1}
\]

fit the critic with

<a id="eq-7-2"></a>

\[
L_k^Q(\phi)
:=\frac{1}{2B}\sum_{i=1}^{B}
\left[
y_{i,k}^{\mathrm{DDPG}}-Q_\phi(s_i,a_i)
\right]^2,
\tag{7.2}
\]

and improve the actor by ascending the current critic's replay-averaged value,

<a id="eq-7-3"></a>

\[
\widehat J_k^{\mathrm{actor}}(\theta)
:=\frac1B\sum_{i=1}^{B}
Q_{\phi_k}\!\left(s_i,m_\theta(s_i)\right).
\tag{7.3}
\]

The actor gradient passes through the critic's action input into \(m_\theta\). Detaching the critic *output*, rather than only holding its parameters fixed, would remove this gradient.

Neither update needs an importance ratio, because the critic target conditions on the stored pair \((s_i,a_i)\) and supplies the next action itself ([Section 3.3](#sec-3-3)), and the actor objective replaces the stored action by \(m_\theta(s_i)\).

<a id="alg-7-1"></a>

<div class="algorithm">

**Algorithm 7.1 (DDPG)**

**Input:** actor \(m_\theta\), critic \(Q_\phi\), target copies \(\bar\theta\leftarrow\theta\) and \(\bar\phi\leftarrow\phi\); empty replay buffer \(\mathcal D\); behavior-noise process \((n_t)\) (Ornstein–Uhlenbeck noise in DDPG, independent Gaussian noise in TD3); minibatch size \(B\); learning rates; target rate \(\tau_{\mathrm{target}}\).

**Output:** the actor \(m_\theta\).

1. For each environment step \(t=0,1,2,\ldots\):
   1. Interact: act with \(a_t=m_\theta(s_t)+n_t\), projected onto the action box when \(\mathcal A\) is bounded. Observe \(r_{t+1}\), \(s_{t+1}\), \(d_{t+1}\) and store \((s_t,a_t,r_{t+1},s_{t+1},d_{t+1})\) in \(\mathcal D\).
   2. For each optimization step \(k\) scheduled after this transition (typically one, once a warm-up has filled the buffer):
      1. Sample a minibatch \(\mathcal B_k\) from \(\mathcal D\).
      2. Form the fixed critic targets \(y_{i,k}^{\mathrm{DDPG}}\) by [Eq. (7.1)](#eq-7-1), using the target copies \(\bar\theta_k,\bar\phi_k\).
      3. Critic step: one gradient step on \(L_k^Q(\phi)\), [Eq. (7.2)](#eq-7-2).
      4. Actor step: one gradient step ascending \(\widehat J_k^{\mathrm{actor}}(\theta)\), [Eq. (7.3)](#eq-7-3), with the critic's parameters held constant.
      5. Refresh the targets by Polyak averaging: \(\bar\phi\leftarrow(1-\tau_{\mathrm{target}})\bar\phi+\tau_{\mathrm{target}}\phi\) and \(\bar\theta\leftarrow(1-\tau_{\mathrm{target}})\bar\theta+\tau_{\mathrm{target}}\theta\).

</div>

The original DDPG used Ornstein–Uhlenbeck noise, a temporally correlated, mean-reverting process. [Fujimoto et al., 2018](#ref-fujimoto-2018) report no benefit from it over independent Gaussian noise.

**Example B (continued): the pathwise step.** [Example B](#example-b), where \(Q(s,a)=r(a)=-(a^2-1)^2\) on \(\mathcal A=[-2,2]\), shows the effect of this actor step. Its action derivative is \(-4a(a^2-1)\). At \(a=0.5\) it is \(1.5\), while at \(a=-0.5\) it is \(-1.5\). With a directly parameterized scalar action, a small ascent step therefore moves toward the rewarding action at \(1\) or \(-1\), respectively. A neural actor carries this signal through its parameter Jacobian. At exactly \(a=0\) the derivative vanishes and the update stalls. From any other start the actor settles on the nearer peak, so a deterministic actor commits to one of the two optima.

**Limits.** Reusing experience in this way saves environment interactions, but the critic still needs data that support its predictions where the current actor proposes actions (coverage; [Section 3.4](#sec-9-1)). Predictions for actions poorly represented in the data are **extrapolations**, and the actor can favor those actions when their predicted values are spuriously high, so local improvement through the critic can exploit estimation errors. The critic itself combines function approximation, bootstrapping and off-policy replay, the three ingredients of the deadly triad ([Section 4.1](#sec-4-1-3)). Polyak-averaged targets slow this feedback and replay decorrelates the samples, but neither restores a convergence guarantee ([Section 9.1](#sec-10-1)). [Henderson et al., 2018](#ref-henderson-2018) report large seed-to-seed variance for DDPG on standard benchmarks.

<a id="sec-7-2"></a>

#### 7.2 TD3: limiting critic-error exploitation

> **TD3** ([Fujimoto et al., 2018](#ref-fujimoto-2018))
>
> - **Fixes:** DDPG's overestimation, which its actor climbs.
> - **Idea:** minimum of two critics, delayed actor updates, smoothed target actions.
> - **Data:** off-policy replay
> - **Cost:** pessimism can underestimate; the actor stays deterministic and unimodal.
> - **Knobs:** policy delay (2 in the paper), target-noise scale and clip, \(\tau_{\mathrm{target}}\).

**Bottleneck.** DDPG's actor climbs whatever the critic reports, so it can exploit a spuriously high prediction just as a discrete maximization selects a positive estimation error ([Section 3.3](#maximization-bias)). The inflated value then enters the bootstrap target and feeds back.

**Design choice.** **Twin Delayed DDPG (TD3)** ([Fujimoto et al., 2018](#ref-fujimoto-2018)) treats the actor as an adversary that climbs any spurious peak of the critic within reach. Double DQN's decoupling of selection from evaluation ([Section 4.3](#sec-4-3)) helps little here, because the slowly averaged target critic and the slowly changing actor leave the current and target critics nearly identical. TD3 therefore adds three inexpensive modifications, and each narrows one exploitation route. The first is a pessimistic minimum over two separately initialized critics, in place of an explicit uncertainty model. The second delays actor updates so that the critic can catch up. The third, target-policy smoothing, adds noise to the target action so that a narrow spurious peak is averaged away.

**Data, targets, and updates.** Use DDPG's replay transitions and noisy behavior policy. For box-bounded actions, construct

<a id="eq-7-4"></a>

\[
\begin{aligned}
\xi_i&\sim\mathcal N(0,\sigma_{\mathrm{smooth}}^2 I),\\
\widetilde a_i'
&:=\operatorname{clip}_{\mathcal A}\left(
m_{\bar\theta_k}(s_i')+\operatorname{clip}(\xi_i,-c_{\mathrm{smooth}},c_{\mathrm{smooth}})
\right),\\
y_{i,k}^{\mathrm{TD3}}
&:=r_i+\gamma(1-d_i)
\min_{j=1,2}Q_{\bar\phi_{j,k}}(s_i',\widetilde a_i').
\end{aligned}
\tag{7.4}
\]

Here \(\sigma_{\mathrm{smooth}}>0\) and \(c_{\mathrm{smooth}}>0\). The inner clip bounds each noise coordinate, and \(\operatorname{clip}_{\mathcal A}\) is the coordinatewise projection onto the action box. Smoothing noise enters target construction, while separate behavior noise supplies exploration ([Section E2.3](#sec-9-4)). Each critic minimizes a squared residual to this fixed target. Every \(K_{\mathrm{delay}}\ge2\) critic updates, the actor ascends \(\widehat J_k^{\mathrm{actor}}\) of [Eq. (7.3)](#eq-7-3) with \(Q_{\phi_{1,k}}\), the first critic, held fixed, and the target copies of actor and critics are refreshed. Between these updates only the critics change.

<a id="theory-7-2"></a>

<div class="theory">

**Theory 7.2 (The twin-critic minimum, or clipped double Q, is pessimistic).**

*Setting.* Fix a state \(s\). Two critics estimate \(Q(s,a)\) without bias: \(\widehat Q_j(s,a)=Q(s,a)+e_j(a)\) with \(\mathbb E[e_j(a)]=0\) and \(\mathbb E|e_j(a)|<\infty\) for every action and \(j=1,2\). Part (a) concerns one action \(a\) chosen independently of the critic errors, and writes \(e_j=e_j(a)\). Part (b) concerns a finite candidate set \(\mathcal A_s\) and the action \(a^\ast:=\arg\max_{a\in\mathcal A_s}\widehat Q_1(s,a)\) selected by critic 1 alone, with ties broken by a rule that uses only the values \(\widehat Q_1(s,\cdot)\). In part (b), the error vector \((e_2(a))_{a\in\mathcal A_s}\) of critic 2 is independent of the error vector \((e_1(a))_{a\in\mathcal A_s}\) of critic 1.

*Claim.* (a) For the independently chosen action,

\[
\mathbb E\Bigl[\min_{j=1,2}\widehat Q_j(s,a)\Bigr]
=Q(s,a)-\tfrac12\,\mathbb E|e_1-e_2|
\le Q(s,a),
\]

with equality if and only if \(e_1=e_2\) almost surely. For independent \(\mathcal N(0,\sigma_e^2)\) errors the shortfall is \(\sigma_e/\sqrt\pi\).

(b) For the selected action, whose true value \(Q(s,a^\ast)\) is random through \(a^\ast\),

\[
\mathbb E\Bigl[\min_{j=1,2}\widehat Q_j(s,a^\ast)\Bigr]
\le\mathbb E\bigl[Q(s,a^\ast)\bigr]
\le\max_{a\in\mathcal A_s}Q(s,a)
\le\mathbb E\bigl[\widehat Q_1(s,a^\ast)\bigr].
\]

In particular, if all candidates have the same true value \(Q\), then \(\mathbb E[\min_j\widehat Q_j(s,a^\ast)]\le Q\le\mathbb E[\widehat Q_1(s,a^\ast)]\), so critic 1's value at its own choice is biased upward, while the minimum is not.

*Why it matters.* An actor that climbs a learned critic selects actions whose errors are positive, the maximization bias of [Section 3.3](#maximization-bias). Part (a) shows that the minimum of two critics subtracts a penalty that grows with their disagreement. The penalty vanishes when the two errors coincide, so the minimum does not remove overestimation that both critics share. With independent errors the minimum biases the target low (by \(\sigma_e/\sqrt\pi\) for normal errors) even where neither critic overestimates. Part (b) addresses selection. The action is picked because critic 1's error is large, but critic 2's error is independent of that pick, so critic 2 is unbiased at the selected action and the minimum cannot exceed it in expectation.

*Proof.* (a) \(\min(x,y)=\tfrac12(x+y)-\tfrac12|x-y|\). Take expectations and use \(\mathbb E[e_1]=\mathbb E[e_2]=0\). For independent normal errors \(e_1-e_2\sim\mathcal N(0,2\sigma_e^2)\), whose mean absolute value is \(2\sigma_e/\sqrt\pi\).

(b) [Theory 4.4](#theory-4-4) with \(\widehat Q^A=\widehat Q_1\) and \(\widehat Q^B=\widehat Q_2\) gives \(\mathbb E[\widehat Q_2(s,a^\ast)]=\mathbb E[Q(s,a^\ast)]\). Since \(\min(x,y)\le y\), the first inequality follows. The second holds pointwise, and the third is [Theory 3.6](#maximization-bias)(i) applied to critic 1. \(\square\)

</div>

**What the theorem says about TD3.** TD3's two critics share data and bootstrap targets, so their errors are correlated and the protection of [Theory 7.2](#theory-7-2) is partial. TD3's target action also depends on the actor, which is trained on the first critic, so both parts of the theorem are idealizations of the mechanism, not exact statements about TD3.

[Figure 7.1](#fig-f10) simulates part (b) with equal true values and standard normal errors, and adds correlated errors, which the theorem does not cover. A single critic's bias at its own choice grows with the number of candidate actions. The twin minimum turns this bias into a small underestimation when the critics' errors are independent, and helps less as the correlation between the errors grows.

<a id="fig-f10"></a>

<div class="figure">

<img src="figures/F10_twin_critic.svg" alt="Selection bias of one critic and of the twin minimum">

**Figure 7.1 (Selection bias of one critic and of the twin minimum).** All \(N\) candidate actions have the same true value \(0\); critic errors are \(\mathcal N(0,1)\) (Monte Carlo, \(10^5\) runs). A single critic that picks \(\arg\max_a\widehat Q_1(a)\) overestimates by an amount that grows with \(N\) but stays below the standard Gaussian bound \(\mathbb E[\max_a e_a]\le\sqrt{2\ln N}\) (measured 2.25 at \(N=50\), against \(\sqrt{2\ln 50}\approx2.80\)); at \(N=2\) it is \(1/\sqrt\pi\approx0.56\), the value of [Theory 3.6](#maximization-bias)(ii). Taking \(\min(\widehat Q_1,\widehat Q_2)\) at the action chosen by critic 1 turns the overestimation into a small underestimation when the critics' errors are independent (\(-0.28\) at \(N=2\), \(-0.01\) at \(N=50\)), removes only part of it when they are correlated (correlation 0.8), and none when they are identical. At \(N=1\) the minimum of two independent critics is below the truth (\(-\sigma_e/\sqrt\pi\approx-0.56\) with \(\sigma_e=1\), [Theory 7.2](#theory-7-2)): the minimum trades overestimation for a mild underestimation.

</div>

<a id="alg-7-2"></a>

<div class="algorithm">

**Algorithm 7.2 (TD3)**

TD3 is [Algorithm 7.1](#alg-7-1) with the changes below.

**Input:** the inputs of [Algorithm 7.1](#alg-7-1), plus a second critic and its target, so that the critics are \(Q_{\phi_1},Q_{\phi_2}\) with targets \(\bar\phi_1,\bar\phi_2\); smoothing scale \(\sigma_{\mathrm{smooth}}\) and clip \(c_{\mathrm{smooth}}\); policy delay \(K_{\mathrm{delay}}\ge2\).

**Output:** the actor \(m_\theta\).

1. Run [Algorithm 7.1](#alg-7-1) with these replacements inside each optimization step \(k\):
   1. Replace step 1.2.2: draw \(\xi_i\sim\mathcal N(0,\sigma_{\mathrm{smooth}}^2I)\) for each item and form the smoothed target action and the target \(y_{i,k}^{\mathrm{TD3}}\) by [Eq. (7.4)](#eq-7-4), a minimum over the two target critics.
   2. Replace step 1.2.3: take one gradient step on \(L_k^Q(\phi_j)\) of [Eq. (7.2)](#eq-7-2) for each \(j=1,2\), both toward the same fixed target \(y_{i,k}^{\mathrm{TD3}}\).
   3. Execute steps 1.2.4 and 1.2.5 only when \(k\) is a multiple of \(K_{\mathrm{delay}}\). The actor step uses \(Q_{\phi_1}\) in [Eq. (7.3)](#eq-7-3), and the refresh updates \(\bar\theta\), \(\bar\phi_1\) and \(\bar\phi_2\). On the other steps only the critics change.

\(K_{\mathrm{delay}}\) counts optimization steps, not environment steps. Behavior noise \(n_t\) is separate from the smoothing noise \(\xi_i\).

</div>

**Limits.** The actor stays deterministic, so its spread comes only from behavior noise and is never learned. In the paper's ablation, the importance of each component varies from task to task, and the full algorithm outperforms the ablated variants on most tasks ([Fujimoto et al., 2018](#ref-fujimoto-2018)). The same exploitation of evaluator error recurs with a fixed dataset ([Section E2.1](#sec-9-2)), a learned model ([Section E3.1](#ext-models-1)) and a learned reward model ([Section E4.2](#ext-sequences-2)).

<a id="sec-7-3"></a>

#### 7.3 SAC: entropy-regularized control

> **SAC** ([Haarnoja et al., 2018a](#ref-haarnoja-2018a), [2018b](#ref-haarnoja-2018b); maximum-entropy RL: [Ziebart et al., 2008](#ref-ziebart-2008))
>
> - **Fixes:** the unlearned action spread of DDPG and TD3; the separate sampler network that soft Q-learning ([Haarnoja et al., 2017](#ref-haarnoja-2017)), a critic-only method, needs in order to draw actions from the Boltzmann policy of its critic ([Eq. (7.5)](#eq-7-5)).
> - **Idea:** entropy in the return; a reparameterized actor fitted to the soft-Q Boltzmann target; twin critics.
> - **Data:** off-policy replay
> - **Cost:** optimizes a different objective from expected return; the actor-to-target KL fit of a squashed-Gaussian actor can collapse onto one mode of a multimodal target ([Section 8.2](#sec-8-1)).
> - **Knobs:** temperature or target entropy (default \(-\dim\mathcal A\)), \(\tau_{\mathrm{target}}\), update-to-data ratio (gradient steps per environment step).

**Bottleneck.** DDPG and TD3 train a deterministic actor on a hard maximization and inject exploration noise only at behavior time. Their action spread therefore comes from a hand-set noise process and is never learned, and the actor commits to whichever action the critic currently rates highest, including one the critic overrates.

**Design choice.** **Soft Actor-Critic (SAC)** trains a stochastic actor and includes policy entropy in the return objective itself ([Haarnoja et al., 2018a](#ref-haarnoja-2018a)), so the learned policy keeps its spread wherever rewards do not justify committing. The spread sustains exploration without a separate noise schedule and resists premature collapse onto an action the critic currently overrates, the exploitation problem of [Section 7.2](#sec-7-2). The smooth Boltzmann target of [Section 7.3.2](#sec-7-3-2) replaces a hard maximization and can keep probability on several near-optimal actions, as in [Example B](#example-b). In exchange the objective changes. SAC optimizes reward plus entropy, so its temperature must be set or adapted.

<a id="sec-7-3-1"></a>

##### 7.3.1 Entropy-regularized objective and soft values

The temperature is fixed here, and [Section 7.3.3](#sec-7-3-3) covers its automatic adjustment.

<a id="def-7-3"></a>

**Definition 7.3 (Entropy-regularized return and soft values).** With temperature \(\alpha_{\mathrm{ent}}>0\), the entropy-regularized return of a policy \(\pi\) is

\[
J_{\alpha_{\mathrm{ent}}}(\pi)
:=
\mathbb E_\pi\left[
\sum_{t=0}^{\infty}\gamma^t
\left(
R_{t+1}
+\alpha_{\mathrm{ent}}
\mathcal H(\pi(\cdot\mid S_t))
\right)
\right],
\]

where \(\mathcal H(\pi(\cdot\mid s))\) is the policy entropy of [Section 6.1](#entropy-definition). The soft state value \(V_{\mathrm{soft}}^\pi(s)\) is this objective started from \(S_0=s\) (the subscript marks the entropy-regularized value at temperature \(\alpha_{\mathrm{ent}}\)), so it includes the entropy bonus at the current decision. The soft action value fixes the first action and includes entropy only from subsequent decisions:

\[
Q_{\mathrm{soft}}^\pi(s,a)
:=
\mathbb E\left[
R_{t+1}
+\gamma V_{\mathrm{soft}}^\pi(S_{t+1})
\mid S_t=s,A_t=a
\right].
\]

Conditioning the definition of the soft state value on its first action gives the identity

\[
V_{\mathrm{soft}}^\pi(s)
=
\mathbb E_{A\sim\pi(\cdot\mid s)}
\left[
Q_{\mathrm{soft}}^\pi(s,A)
-\alpha_{\mathrm{ent}}\log\pi(A\mid s)
\right].
\]

The definition of the soft action value and this identity together are the **soft Bellman equations**. For a fixed policy they are the Bellman equations of [Proposition 2.2](#prop-2-2) with the entropy bonus \(\alpha_{\mathrm{ent}}\mathcal H(\pi(\cdot\mid s))\) added to the expected reward at each state, except that \(Q_{\mathrm{soft}}^\pi(s,a)\) leaves out the bonus of its own first decision. The **soft Bellman operator** of \(\pi\) is therefore \((\mathcal T^\pi_{\mathrm{soft}}V)(s):=(\mathcal T^\pi V)(s)+\alpha_{\mathrm{ent}}\mathcal H(\pi(\cdot\mid s))\), with \(\mathcal T^\pi\) of [Eq. (2.3)](#eq-2-3). So whenever \(\mathcal H(\pi(\cdot\mid s))\) is bounded over states, \(\mathcal T^\pi_{\mathrm{soft}}\) is a \(\gamma\)-contraction by [Proposition 2.7](#prop-2-6), and iterating it from any bounded table converges to the soft values. By convention the terminal state has zero soft value and zero entropy, so nothing accrues after true termination. For continuous actions, entropy is differential entropy in the chosen action coordinates, and [Appendix B.5](#appendix-b-5) gives the boundedness conditions assumed.

<a id="sec-7-3-2"></a>

##### 7.3.2 Ideal improvement and the soft target

At a fixed nonterminal state, the identity of [Definition 7.3](#def-7-3) writes the soft value as expected soft action value plus \(\alpha_{\mathrm{ent}}\) times the current entropy, so improving the actor means increasing that sum. For a fixed critic \(Q_{\phi_k}\), define the normalized soft target and its normalizer

<a id="eq-7-5"></a>

\[
\begin{aligned}
\pi_{\mathrm{soft},k}(a\mid s)
&:=\frac{\exp\bigl(Q_{\phi_k}(s,a)/\alpha_{\mathrm{ent}}\bigr)}{Z_{\phi_k}(s)},\\
Z_{\phi_k}(s)
&:=\int_{\mathcal A}\exp\bigl(Q_{\phi_k}(s,a)/\alpha_{\mathrm{ent}}\bigr)\,da.
\end{aligned}
\tag{7.5}
\]

Assume this normalizer is finite and positive. Finite actions use a sum. [Appendix B.5](#appendix-b-5) explains when the continuous target is well defined.

The soft target is a Boltzmann (Gibbs) distribution, a softmax over actions at temperature \(\alpha_{\mathrm{ent}}\). It is the tilt [Eq. (6.1)](#eq-6-1) with a uniform reference and \(\eta=\alpha_{\mathrm{ent}}\), so its limits in \(\alpha_{\mathrm{ent}}\) are those of the tilt in [Section 6.1](#exponential-tilt-identity). Soft Q-learning ([Haarnoja et al., 2017](#ref-haarnoja-2017)) learns the soft critic alone, and must train a separate sampler network to draw actions from this target. SAC instead fits its actor to the target directly ([Proposition 7.4](#prop-7-4)).

<a id="prop-7-4"></a>

**Proposition 7.4 (Soft target: value plus entropy equals log-normalizer minus KL).** At a fixed state \(s\), let \(Q_{\phi_k}(s,\cdot)\) be a critic with \(0<Z_{\phi_k}(s)<\infty\) and let \(\pi_{\mathrm{soft},k}\) be the soft target of [Eq. (7.5)](#eq-7-5). For every actor distribution \(\pi(\cdot\mid s)\) with finite KL to the target,

\[
\begin{aligned}
&\mathbb E_{A\sim\pi(\cdot\mid s)}
\left[Q_{\phi_k}(s,A)-\alpha_{\mathrm{ent}}\log\pi(A\mid s)\right]\\
&\qquad=\alpha_{\mathrm{ent}}\log Z_{\phi_k}(s)
-\alpha_{\mathrm{ent}}D_{\mathrm{KL}}\!\left(
\pi(\cdot\mid s)\middle\|\pi_{\mathrm{soft},k}(\cdot\mid s)
\right).
\end{aligned}
\]

The normalizer is independent of the candidate actor, so maximizing value plus entropy is equivalent to minimizing actor-to-target KL. The unrestricted optimum is the soft target itself, whereas a restricted actor optimizes the fit within its family.

*Proof.* By [Eq. (7.5)](#eq-7-5), \(Q_{\phi_k}=\alpha_{\mathrm{ent}}\log\pi_{\mathrm{soft},k}+\alpha_{\mathrm{ent}}\log Z_{\phi_k}\). Substitute and take the expectation under \(\pi\). This is [Eq. (6.2)](#eq-6-2) with \(U=Q_{\phi_k}(s,\cdot)\), a uniform reference and \(\eta=\alpha_{\mathrm{ent}}\), whose log-volume constants cancel. \(\square\)

<a id="prop-7-5"></a>

**Proposition 7.5 (Soft policy improvement).** Let the critic be exact, \(Q_{\phi_k}=Q_{\mathrm{soft}}^{\pi_k}\), with soft values and entropy bounded ([Haarnoja et al., 2018a](#ref-haarnoja-2018a)). If a policy \(\pi'\) satisfies, at every state \(s\),

\[
\mathbb E_{A\sim\pi'(\cdot\mid s)}\bigl[Q^{\pi_k}_{\mathrm{soft}}(s,A)-\alpha_{\mathrm{ent}}\log\pi'(A\mid s)\bigr]\ge V^{\pi_k}_{\mathrm{soft}}(s),
\]

then \(V^{\pi'}_{\mathrm{soft}}\ge V^{\pi_k}_{\mathrm{soft}}\) at every state. The soft target [Eq. (7.5)](#eq-7-5) meets the premise with margin

\[
\alpha_{\mathrm{ent}}D_{\mathrm{KL}}\bigl(\pi_k(\cdot\mid s)\,\|\,\pi_{\mathrm{soft},k}(\cdot\mid s)\bigr)\ge0,
\]

and a fitted actor whose objective does not fall below that of \(\pi_k\) at any state also meets the premise, with a margin that may be zero.

*Proof.* The argument is the entropy-regularized counterpart of [Proposition 2.12](#prop-2-9), with the entropy term acting as an additional state reward. For fixed \(\pi'\), the premise and the definition of \(Q_{\mathrm{soft}}\) say \(V^{\pi_k}_{\mathrm{soft}}\le \mathcal T^{\pi'}_{\mathrm{soft}}V^{\pi_k}_{\mathrm{soft}}\), where \(\mathcal T^{\pi'}_{\mathrm{soft}}\) is the soft Bellman operator of [Section 7.3.1](#sec-7-3-1) for \(\pi'\). It is monotone by [Lemma 2.6](#lem-2-5a)(a), since the bonus does not depend on \(V\), and has \(V^{\pi'}_{\mathrm{soft}}\) as its fixed point, so \(V^{\pi_k}_{\mathrm{soft}}\le \mathcal T^{\pi'}_{\mathrm{soft}}V^{\pi_k}_{\mathrm{soft}}\le (\mathcal T^{\pi'}_{\mathrm{soft}})^2V^{\pi_k}_{\mathrm{soft}}\le\cdots\to V^{\pi'}_{\mathrm{soft}}\). For the margin, apply [Proposition 7.4](#prop-7-4) twice: to \(\pi_{\mathrm{soft},k}\) (value \(\alpha_{\mathrm{ent}}\log Z\)) and to \(\pi_k\) (value \(V^{\pi_k}_{\mathrm{soft}}(s)=\alpha_{\mathrm{ent}}\log Z-\alpha_{\mathrm{ent}}D_{\mathrm{KL}}(\pi_k\,\|\,\pi_{\mathrm{soft},k})\)). \(\square\)

Alternating exact soft evaluation ([Definition 7.3](#def-7-3)) with this improvement step is **soft policy iteration**.

**Example B (continued): the soft target.** Because the episode ends after one action, the soft critic equals the reward \(r(a)=-(a^2-1)^2\) on \(\mathcal A=[-2,2]\). The soft target is therefore

\[
\pi_{\mathrm{soft}}(a)
=\frac{\exp(-(a^2-1)^2/\alpha_{\mathrm{ent}})}
{\displaystyle\int_{-2}^{2}\exp(-(a'^2-1)^2/\alpha_{\mathrm{ent}})\,da'}.
\]

The density has peaks at \(-1\) and \(1\) that sharpen as the temperature decreases ([Figure 7.2](#fig-f8)). [Section 8.2](#sec-8-1) shows, with [Theory 8.8](#theory-7-7), that SAC's squashed-Gaussian actor cannot place clear modes on both, and treats the gap between such a target and any fitted actor.

<a id="fig-f8"></a>

<div class="figure">

<img src="figures/F8_soft_target.svg" alt="Soft targets at several temperatures">

**Figure 7.2 (Soft targets at several temperatures).** The entropy-regularized target \(\pi_{\mathrm{soft}}(a)\propto\exp(r(a)/\alpha_{\mathrm{ent}})\) for \(r(a)=-(a^2-1)^2\) on \([-2,2]\) sharpens around the two optima \(a=\pm1\) as temperature \(\alpha_{\mathrm{ent}}\) decreases (peak-to-valley ratio about 28 at \(0.3\) and about \(2\times10^4\) at \(0.1\)). The dotted curve is the zero-mean squashed-Gaussian actor \(2\tanh x\), \(x\sim\mathcal N(0,\sigma^2)\), whose modes sit at \(\pm1\) (\(\sigma^2=\tfrac12\ln3\)), the most favorable case for matching the two peaks; even so, its modes are only 1.3% above its density at \(0\), so it cannot follow the target.

</div>

<a id="sec-7-3-3"></a>

##### 7.3.3 Practical SAC updates

**Data, targets, and updates.** A multistep task requires learning the soft critic as well as fitting the actor. Practical SAC uses replay data for both. The soft Bellman equations supply critic targets, and the value-plus-entropy objective supplies the actor loss. The modern two-critic version below does not fit a separate state-value network. Soft \(V\) stays an expectation that is evaluated by sampling the actor ([Haarnoja et al., 2018b](#ref-haarnoja-2018b)). Behavior samples the stochastic actor instead of adding noise. Replay stores the environment's rewards, and the entropy bonus is added when the targets and the actor loss are computed.

**Critic targets and update.** On the replay minibatch \(\mathcal B_k\) of the shared machinery, draw at each next state an action from the current actor and construct

<a id="eq-7-6"></a>

\[
\begin{aligned}
a_i'&\sim\pi_k(\cdot\mid s_i'),\\
y_{i,k}^{\mathrm{SAC}}
&:=r_i+\gamma(1-d_i)\left[
\min_{j=1,2}Q_{\bar\phi_{j,k}}(s_i',a_i')
-\alpha_{\mathrm{ent}}\log\pi_k(a_i'\mid s_i')
\right].
\end{aligned}
\tag{7.6}
\]

Each critic \(j=1,2\) minimizes \(L_k^Q\) of [Eq. (7.2)](#eq-7-2) with \(y^{\mathrm{SAC}}_{i,k}\) in place of \(y^{\mathrm{DDPG}}_{i,k}\).

As in TD3, the minimum limits overestimation. The negative log density adds next-state entropy, although for continuous actions \(\log\pi\) can be positive and then lowers the target. Unlike DDPG, whose target actor supplies the continuation action, SAC samples it from the current stochastic actor.

Against the targets of [Eq. (3.5)](#eq-3-4), \(y^{\mathrm{SAC}}\) is a sampled Expected SARSA continuation under \(\pi_k\), using the minimum of two critics, plus the entropy bonus. Its mean over \(a'\) is the expectation of the minimum critic under \(\pi_k(\cdot\mid s')\) plus \(\alpha_{\mathrm{ent}}\mathcal H(\pi_k(\cdot\mid s'))\). If the minimum were replaced by a single critic \(Q\) and \(\pi_k\) were the soft target of that \(Q\), [Proposition 7.4](#prop-7-4) would make this mean the soft value

\[
\alpha_{\mathrm{ent}}\log\int_{\mathcal A}e^{Q(s',a')/\alpha_{\mathrm{ent}}}\,da',
\]

which for finitely many actions, with a sum in place of the integral, lies within \(\alpha_{\mathrm{ent}}\log|\mathcal A|\) of \(\max_{a'}Q(s',a')\), so the Q-learning continuation is the zero-temperature limit.

**Actor update.** The actor is fitted against the two current critics by **reparameterization**. Draw parameter-independent base noise \(\varepsilon\sim p_\varepsilon\) and write the action as a differentiable transform \(A=f_\theta(\varepsilon;s)\), so that derivatives pass through the sampled action with the noise held fixed. For a squashed-Gaussian actor on \((-1,1)^{d_a}\), with network outputs \(\mu_\theta(s)\) and \(\log\sigma_\theta(s)\),

\[
\varepsilon\sim\mathcal N(0,I),\qquad
x=\mu_\theta(s)+\sigma_\theta(s)\odot\varepsilon,\qquad
a=f_\theta(\varepsilon;s):=\tanh x,
\]

with \(\tanh\) acting coordinatewise. With the noise held fixed, the sampled action is a differentiable function of the parameters, so for a differentiable critic

<a id="eq-new-reparam"></a>

\[
\nabla_\theta\,\mathbb E_{a\sim\pi_\theta(\cdot\mid s)}\bigl[Q(s,a)\bigr]
=\mathbb E_{\varepsilon\sim p_\varepsilon}\Bigl[\nabla_\theta f_\theta(\varepsilon;s)\,
\nabla_aQ(s,a)\big|_{a=f_\theta(\varepsilon;s)}\Bigr],
\tag{7.7}
\]

where \(\nabla_\theta f_\theta\in\mathbb R^{n_\theta\times d_a}\) is the transposed Jacobian, as in [Proposition 7.1](#prop-7-1). The score-function form \(\mathbb E[Q(s,A)\,\nabla_\theta\log\pi_\theta(A\mid s)]\) needs no gradient of \(Q\) but typically has much higher variance, a trade-off that [Section 7.4](#sec-7-4) compares. As \(\sigma_\theta\to0\), \(f_\theta(\varepsilon;s)\to\tanh\mu_\theta(s)=:m_\theta(s)\), and the right side of [Eq. (7.7)](#eq-new-reparam) becomes the per-state integrand of [Proposition 7.1](#prop-7-1), so the deterministic policy gradient is the \(\sigma\to0\) limit of the reparameterized one.

On the replay minibatch \(\mathcal B_k\), and assuming differentiation can pass through the expectation, reparameterization gives the practical actor loss

<a id="eq-7-7"></a>

\[
L_k^{\mathrm{SAC}}(\theta)
:=\frac1B\sum_{i=1}^{B}\Bigl[
\alpha_{\mathrm{ent}}\log\pi_\theta(\tilde a_i\mid s_i)
-\min_{j=1,2}Q_{\phi_{j,k}}(s_i,\tilde a_i)
\Bigr].
\tag{7.8}
\]

Here \(\tilde a_i:=f_\theta(\varepsilon_i;s_i)\), with one noise draw \(\varepsilon_i\sim p_\varepsilon\) per state, drawn independently across states. Up to an actor-independent constant, the expectation of \(L_k^{\mathrm{SAC}}\) over the noise is \(\alpha_{\mathrm{ent}}\) times the replay-averaged actor-to-target KL of [Section 7.3.2](#sec-7-3-2), with the minimum of two critics in place of \(Q_{\phi_k}\).

The log density must describe the transformed action that the environment receives. For the squashed Gaussian, the change of variables gives

\[
\log\pi_\theta(a\mid s)
=\log\mathcal N\bigl(x;\mu_\theta(s),\operatorname{diag}\sigma_\theta^2(s)\bigr)
-\sum_{j=1}^{d_a}\log(1-\tanh^2x_j).
\]

Omitting the log-Jacobian term would regularize the Gaussian before squashing rather than the action distribution that the environment receives ([Appendix B.5](#appendix-b-5)). Numerically, \(\log(1-\tanh^2x)=2\bigl(\log2-x-\operatorname{softplus}(-2x)\bigr)\) with \(\operatorname{softplus}(u)=\log(1+e^u)\) avoids the cancellation in \(1-\tanh^2x\) for large \(|x|\), and implementations clamp \(\log\sigma_\theta\) to a bounded interval so that \(\sigma_\theta\) stays positive and finite.

<a id="rem-7-6"></a>

**Remark 7.6 (Reward scale and temperature scale together).** Unlike the learning rates, which govern parameter steps, \(\alpha_{\mathrm{ent}}\) governs the reward–entropy trade-off, so its effect depends on reward scale ([Haarnoja et al., 2018a](#ref-haarnoja-2018a), [2018b](#ref-haarnoja-2018b)). Multiplying all rewards by a positive constant \(\varsigma\) preserves the ordering of policies under ordinary expected return, but changes the relative emphasis on reward when \(\alpha_{\mathrm{ent}}\) is held fixed. Scaling both rewards and \(\alpha_{\mathrm{ent}}\) by \(\varsigma\) instead multiplies the entire soft objective by \(\varsigma\), preserving its policy ordering.

**Automatic temperature.** To adapt the reward–entropy trade-off during training, automatic adjustment treats \(\alpha_{\mathrm{ent}}\) as the multiplier of a constraint that keeps average entropy at or above a target \(\mathcal H_{\mathrm{target}}\), by default \(-\dim\mathcal A\). With the actor held fixed (no gradient flows through \(\log\pi\)), the temperature is updated by gradient steps on

\[
\mathbb E_{s\sim\mathcal D,\ a\sim\pi(\cdot\mid s)}\Bigl[-\alpha_{\mathrm{ent}}\bigl(\log\pi(a\mid s)+\mathcal H_{\mathrm{target}}\bigr)\Bigr],
\]

which raises \(\alpha_{\mathrm{ent}}\) when the sampled entropy \(-\log\pi\) falls below \(\mathcal H_{\mathrm{target}}\) and lowers it when entropy exceeds it ([Haarnoja et al., 2018b](#ref-haarnoja-2018b)). This changes the fixed-temperature formulation into a constrained one. [Appendix B.5](#appendix-b-5) derives this loss, the parameterization \(\alpha_{\mathrm{ent}}=e^\zeta\) and the resulting update.

<a id="alg-7-3"></a>

<div class="algorithm">

**Algorithm 7.3 (SAC with twin critics)**

**Input:** stochastic actor \(\pi_\theta\) with a reparameterization \(a=f_\theta(\varepsilon;s)\), critics \(Q_{\phi_1},Q_{\phi_2}\) with targets \(\bar\phi_1\leftarrow\phi_1\), \(\bar\phi_2\leftarrow\phi_2\); empty replay buffer \(\mathcal D\); temperature \(\alpha_{\mathrm{ent}}\), fixed or adapted through a log-temperature \(\zeta\) with target entropy \(\mathcal H_{\mathrm{target}}\) (default \(-\dim\mathcal A\)); minibatch size \(B\); learning rates; target rate \(\tau_{\mathrm{target}}\).

**Output:** the stochastic actor \(\pi_\theta\).

1. For each environment step \(t=0,1,2,\ldots\):
   1. Interact: sample \(a_t\sim\pi_\theta(\cdot\mid s_t)\) (no added noise); observe \(r_{t+1},s_{t+1},d_{t+1}\) and store the transition in \(\mathcal D\).
   2. For each optimization step \(k\) scheduled after this transition:
      1. Sample a minibatch \(\mathcal B_k\) from \(\mathcal D\).
      2. For each item draw \(a_i'\sim\pi_k(\cdot\mid s_i')\) from the current actor and form \(y_{i,k}^{\mathrm{SAC}}\) by [Eq. (7.6)](#eq-7-6), using both target critics.
      3. Critic steps: for \(j=1,2\), one gradient step on \(L_k^Q(\phi_j)\) of [Eq. (7.2)](#eq-7-2) with \(y_{i,k}^{\mathrm{SAC}}\) in place of \(y_{i,k}^{\mathrm{DDPG}}\).
      4. Actor step: draw \(\varepsilon_i\sim p_\varepsilon\), set \(\tilde a_i=f_\theta(\varepsilon_i;s_i)\), and take one gradient step on \(L_k^{\mathrm{SAC}}(\theta)\), [Eq. (7.8)](#eq-7-7), with the critic parameters held constant. The log density includes the squashing Jacobian.
      5. Temperature step (automatic adjustment only): update \(\zeta\), and set \(\alpha_{\mathrm{ent}}=e^\zeta\), by the rule of [Appendix B.5](#appendix-b-5), with sampled log densities treated as constants.
      6. Refresh the targets \(\bar\phi_j\leftarrow(1-\tau_{\mathrm{target}})\bar\phi_j+\tau_{\mathrm{target}}\phi_j\), \(j=1,2\). There is no target actor.

</div>

**Limits.** The improvement result of [Section 7.3.2](#sec-7-3-2) is statewise and assumes the exact old-policy critic, so learned critics and a state-averaged fit can fail to satisfy it ([Section 8.2](#sec-8-1)). [Haarnoja et al., 2018b](#ref-haarnoja-2018b) report better sample efficiency and lower seed sensitivity than DDPG on MuJoCo tasks.

<a id="sec-7-4"></a>

#### 7.4 Comparing actor-gradient methods

The score-function and pathwise updates ask different things of the critic and the data:

| | Score function (REINFORCE to PPO) | Pathwise (DDPG, TD3, SAC) |
|---|---|---|
| Critic must supply | A scalar advantage, or nothing | The action gradient \(\nabla_aQ\) |
| Discrete actions | Yes | No, without a relaxation |
| Gradient error | High variance; bias only through \(\widehat A\) | Low variance; bias from errors in the critic's slope |
| Data | Current policy; one step per batch, or several epochs with PPO's clipping | Replay with no ratio; needs coverage |
| Exploration | Sampling the policy | Added noise or an entropy term |

SAC's reparameterized actor gradient, [Eq. (7.7)](#eq-new-reparam), is the pathwise update for a stochastic actor. [Section 8.2](#sec-8-6-2) lists what each update asks of the actor, by policy family, and [Section 9.3](#sec-10-3) places representative methods of the chapters and extensions in one design-space table.

**Key takeaways**

- A critic with a differentiable action input trains a deterministic actor by the pathwise gradient \(\nabla_\theta m_\theta\,\nabla_aQ\) on replayed states, with no importance ratio. The update is only as accurate as the critic's local slope and needs coverage of the proposed actions.
- A deterministic actor climbing a learned critic selects its positive errors. TD3 narrows three routes (twin-critic minimum, delayed updates, target smoothing) at the price of possible underestimation.
- For unbiased critics, the twin minimum is pessimistic by half the mean absolute disagreement of the critics' errors at an action chosen independently of them, and protects the selected action to the extent that critic 2's errors are independent of critic 1's ([Theory 7.2](#theory-7-2)). TD3's critics share data, so protection is partial.
- SAC maximizes reward plus entropy: value plus entropy equals \(\alpha_{\mathrm{ent}}\log Z\) minus \(\alpha_{\mathrm{ent}}\) times the actor-to-target KL, so the actor step is a KL fit to the Boltzmann target. Soft improvement is guaranteed statewise only for an exact critic.
- SAC's reparameterized gradient typically has lower variance than the score function, and the deterministic policy gradient is its \(\sigma\to0\) limit ([Eq. (7.7)](#eq-new-reparam)). The squashed-Gaussian log density needs the tanh Jacobian.
- SAC's squashed-Gaussian actor cannot place clear modes on both peaks of Example B; at low temperature its actor-to-target KL fit settles on one peak (numerical fit, [Section 8.2](#sec-8-1)). [Chapter 8](#sec-8) separates the improvement target from the fitted actor to address this limit.

**Further reading**

- [Silver et al., 2014](#ref-silver-2014): states and proves the deterministic policy-gradient theorem ([Proposition 7.1](#prop-7-1)) and its compatible-critic conditions.
- [Lillicrap et al., 2016](#ref-lillicrap-2016): DDPG: the deterministic policy gradient combined with DQN's replay buffer and target networks, on continuous control.
- [Fujimoto et al., 2018](#ref-fujimoto-2018): TD3: shows that actor–critic overestimates without an explicit max, and introduces clipped double Q, delayed updates, and target smoothing with ablations.
- [Haarnoja et al., 2018a](#ref-haarnoja-2018a): SAC: maximum-entropy actor–critic with soft policy iteration and the improvement lemma behind [Proposition 7.5](#prop-7-5).

---

<a id="sec-8"></a>
<a id="part-4"></a>

### 8. Improvement targets and policy fitting

Chapters 5–7 improved the actor by moving its parameters along a gradient. SAC's actor step already suggested another view. Its loss is a KL fit to a Boltzmann target built from the critic ([Proposition 7.4](#prop-7-4)), the exponential tilt that [Section 6.1](#sec-6-1) introduced. This chapter makes that view its subject. Policy improvement splits into two steps: constructing an ideal improved distribution (an exponential tilt of the old policy or of a fixed reference) and fitting a restricted actor to it.

A good improvement target is not yet a good actor. The soft target of [Section 7.3.2](#sec-7-3-2) keeps both peaks of [Example B](#example-b), but a Gaussian, which has a single mode, cannot hold both. Nor can SAC's squashed Gaussian, whose modes are pronounced only near the action bounds ([Theory 8.8](#theory-7-7)). The resulting fitting error can consume the improvement. The two steps are therefore studied separately, and [Eq. (8.1)](#eq-8-9), right after the box below, writes them as one update.

<div class="guide">

**In this chapter**

- Which single step do policy iteration, the natural gradient, TRPO, PPO, SAC, MPO and AWR instantiate or approximate?
- What exact update does the target line give with exact action values, and how does a KL anchored at the previous policy (a proximal term) differ from one anchored at a fixed reference (a regularizer)?
- What does a fitted actor lose relative to the ideal improved distribution, and what does each policy family offer the optimizer?
- How do MPO and AWR turn critic scores or recorded returns into a supervised fit, and what do they give up?
- Which KL direction and anchor does each method use?

**Prerequisites:** [Section 2.5](#sec-2-5) (policy improvement), [Section 2.1](#sec-2-1) (optimal advantage, for the converse of [Theory 8.2](#theory-8-4)), [Section 6.1](#sec-6-1) (entropy, KL, exponential tilt), [Section 6.3](#sec-6-3) (natural gradient), [Sections 7.3](#sec-7-3)–[7.4](#sec-7-4) (soft target, squashed Gaussian, actor-gradient methods), [Section 5.1](#sec-5-1-3) (policy-gradient theorem, for "Why mirror descent"), [Section 2.4](#sec-2-4) (existence of a deterministic optimum), [Section 3.1](#sec-3-1) (importance-sampling identity), [Section 5.4](#sec-5-4) (\(\lambda\)-return targets, for AWR), [Section 6.2](#sec-6-2) (performance difference) with [Definition 5.1](#def-5-1) (occupancy), for the proof of [Theory 8.2](#theory-8-4), [Section 6.4](#sec-6-4) and [Section 6.5](#sec-6-5) (TRPO and PPO, for the table of 8.5), [Sections 3.3](#sec-3-3)–[3.4](#sec-3-4) and [Section 4.2](#sec-4-2) (one-step backups, coverage and target networks, for MPO's critic), and [Section 4.4](#sec-4-4) ([Example B](#example-b)). **Loop stages:** improvement rule (the tilt and its closed form), representation and fitting, evaluation information (critic scores or recorded returns) and stability mechanism (KL budgets, weight clipping).

</div>

**One step, two lines.** Every improvement rule in the table of [Section 8.5](#sec-8-5), from policy iteration to IQL (the offline method of the optional [Section E2.2](#sec-9-3)) and the methods of the other extensions, is a choice of the ingredients of a single step or an approximation of one:

<a id="eq-8-9"></a>

\[
\begin{aligned}
\widetilde\pi_{k+1}(\cdot\mid s)&\in\arg\max_q\Bigl\{\mathbb E_{A\sim q}\bigl[U_k(s,A)\bigr]-\eta_kD_{\mathrm{KL}}\bigl(q\,\|\,\pi_k(\cdot\mid s)\bigr)-\beta D_{\mathrm{KL}}\bigl(q\,\|\,\pi_{\mathrm{ref}}(\cdot\mid s)\bigr)\Bigr\},\\
\theta_{k+1}&\in\arg\min_\theta\ \mathbb E_{S\sim\nu}\,\ell_{\mathrm{proj}}\bigl(\widetilde\pi_{k+1}(\cdot\mid S),\,\pi_\theta(\cdot\mid S)\bigr).
\end{aligned}
\tag{8.1}
\]

Call this the **generic step**. Its first line, the **target line**, builds the ideal target, and its second line, the **projection line**, fits the policy family to it. The ingredients are:

- the **utility** \(U_k\) that scores actions, together with the error of its estimate ([Appendix B.6](#appendix-b-6));
- the **proximal weight** \(\eta_k\ge0\), anchored at the previous iterate, whose inverse acts as a step size;
- the **regularizer** weight \(\beta\ge0\) and fixed reference \(\pi_{\mathrm{ref}}\), which change the objective ([Definition 8.5](#proximal-vs-regularizer));
- the **projection** \(\ell_{\mathrm{proj}}\) onto the family, with its KL direction or regression loss, and the state distribution \(\nu\) it is averaged over ([Section 8.2](#sec-8-1)).

Exact PMD, [Eq. (8.2)](#eq-8-1), is the case \(U_k=Q^{\pi_k}\), \(\beta=0\), with an exact projection, and policy iteration is its limit \(\eta_k\to0\). The chapter is organized as follows:

- [Section 8.1](#sec-8-2): the target line, its exact PMD case and guarantees, and how a fixed-reference regularizer differs from a proximal term ([Proposition 8.4](#prop-8-6) gives the target for general \(U_k\) and \(\beta\), [Eq. (8.4)](#eq-8-3) with \(U_k\) in place of \(Q^{\pi_k}\));
- [Section 8.2](#sec-8-1): the projection line, what a fitted actor keeps of the target and what each policy family offers the optimizer;
- [Sections 8.3](#sec-8-3)–[8.4](#sec-8-4): MPO and AWR, which implement both lines from critic scores or recorded returns;
- [Section 8.5](#sec-8-5): every method's choices.

<a id="sec-8-2"></a>

#### 8.1 The target line: policy mirror descent

With exact action values, no fixed reference, and an exact projection, the target line of [Eq. (8.1)](#eq-8-9) has a canonical exact form. [Section 2.5](#sec-2-5) and [Chapter 6](#sec-6) present policy iteration, natural-gradient methods, TRPO and PPO as separate designs, but each realizes or approximates one update rule, previewed in [Section 6.1](#pmd-tilt-preview) and stated, for the natural gradient, in [Section 6.3](#pmd-tilt-step). SAC's soft target ([Section 7.3](#sec-7-3)) realizes its fixed-reference variant ([Proposition 8.4](#prop-8-6) with \(\eta_k=0\)).

<a id="prop-8-3"></a>

**Proposition 8.1 (Policy mirror descent has a closed form).** At each state, **policy mirror descent (PMD)** with temperature \(\eta_k>0\) solves

<a id="eq-8-1"></a>

\[
\begin{aligned}
\pi_{k+1}(\cdot\mid s)&\in\arg\max_{q}\Bigl\{
\mathbb E_{A\sim q}\bigl[Q^{\pi_k}(s,A)\bigr]
-\eta_k D_{\mathrm{KL}}\bigl(q\,\|\,\pi_k(\cdot\mid s)\bigr)
\Bigr\},\\
\pi_{k+1}(a\mid s)&\propto\pi_k(a\mid s)\exp\!\bigl(Q^{\pi_k}(s,a)/\eta_k\bigr).
\end{aligned}
\tag{8.2}
\]

*Proof.* [Proposition 6.2](#exponential-tilt-identity), [Eq. (6.2)](#eq-6-2), with \(q_{\mathrm{ref}}=\pi_k(\cdot\mid s)\), \(U=Q^{\pi_k}(s,\cdot)\) and \(\eta=\eta_k\). \(\square\)

Here \(\eta_k\) is the tilt temperature of [Section 6.1](#exponential-tilt-identity), and \(1/\eta_k\) acts as the step size. Iterating gives

\[
\pi_k(a\mid s)\propto\pi_0(a\mid s)\exp\Bigl(\sum_{j<k}Q^{\pi_j}(s,a)/\eta_j\Bigr).
\]

This is policy iteration smoothed by exponential weights on accumulated action values.

**Example A (continued).** At \(s_1\) the action values do not depend on the policy: \(Q(s_1,\mathrm{try})=2\) and \(Q(s_1,\mathrm{pass})=0\). From the uniform policy, [Eq. (8.2)](#eq-8-1) with \(\eta_k=1/\log2\), the temperature of the MPO example in [Section 8.3](#sec-8-3), multiplies the odds of try by \(e^{2\log2}=4\) at each iteration. So \(\pi_k(\mathrm{try}\mid s_1)=4^k/(4^k+1)\), which gives \(0.5\), \(0.8\), \(0.94\), and \(0.98\) for \(k=0,1,2,3\). Greedy policy iteration, the limit \(\eta_k\to0\), jumps to \(1\) in one step.

**Why "mirror descent".** In optimization, mirror descent replaces the squared Euclidean proximal term of a gradient step by a divergence suited to the domain. On the probability simplex the KL divergence turns the step into a multiplicative (exponentiated-gradient) update. Here \(Q^{\pi_k}(s,\cdot)\) plays the role of the gradient. With the action probabilities at \(s\) as free variables, the policy-gradient theorem of [Section 5.1](#sec-5-1-3) gives

\[
\frac{\partial J}{\partial\pi(a\mid s)}=\frac{\omega_\gamma^{\pi}(s)\,Q^\pi(s,a)}{1-\gamma}.
\]

PMD drops the occupancy factor, which amounts to a separate step size at each state.

For a tabular softmax policy the natural gradient of [Section 6.3](#sec-6-3) removes the occupancy factor in the same way. With step size \(\alpha\), the exact iteration of [Proposition 6.12](#prop-6-12) is this update with \(\eta_k=(1-\gamma)/\alpha\) ([Kakade, 2001](#ref-kakade-2001)). [Algorithm 6.1](#alg-6-1), which estimates \((1-\gamma)\nabla J\), takes the step with \(\eta_k=1/\alpha\) ([Appendix B.4](#appendix-b-4-normalization)).

<a id="theory-8-4"></a>

<div class="theory">

**Theory 8.2 (PMD improves monotonically, and converges with exact action values).**

*Setting.* Exact action values \(Q^{\pi_k}\), a full-support \(\pi_k\), and the update of [Eq. (8.2)](#eq-8-1) at every state with \(\eta_k>0\). Parts (iii) and (iv) assume in addition a finite MDP ([Definition 1.1](#def-1-1)) with rewards in \([-R_{\max},R_{\max}]\) and \(\gamma<1\).

*Claim.* (i) At every state,

\[
\begin{aligned}
\mathbb E_{A\sim\pi_{k+1}(\cdot\mid s)}\bigl[Q^{\pi_k}(s,A)\bigr]
&\ge V^{\pi_k}(s)+\eta_kD_{\mathrm{KL}}\bigl(\pi_{k+1}(\cdot\mid s)\,\|\,\pi_k(\cdot\mid s)\bigr)\\
&\ge V^{\pi_k}(s),
\end{aligned}
\]

which is the [exact-improvement condition](#exact-improvement-condition) of [Section 2.5](#sec-2-5), so \(V^{\pi_{k+1}}\ge V^{\pi_k}\).

(ii) As \(\eta_k\to0\) the update recovers greedy policy iteration, and as \(\eta_k\to\infty\) it leaves the policy unchanged.

(iii) With finitely many actions and bounded steps \(1/\eta_k\) whose sum \(\sum_k1/\eta_k\) diverges, the values converge to the optimal values at every state. Steps that shrink fast enough for the sum to converge stop short of optimal whenever some state has a strictly suboptimal action.

(iv) Rates: with a constant step the suboptimality decays as \(O(1/k)\) (proved below; also [Agarwal et al., 2021](#ref-agarwal-2021), [Lan, 2023](#ref-lan-2023)), and with geometrically growing steps \(1/\eta_k\) the convergence is linear ([Xiao, 2022](#ref-xiao-2022); Lan proves linear rates for regularized and perturbed variants). [Section 9.1](#sec-10-1) lists what the constants depend on.

*Why it matters.* The proximal KL term keeps the improvement guarantee of policy iteration and adds the nonnegative margin \(\eta_kD_{\mathrm{KL}}\) to it. This is the exact version of what MPO and AWR approximate.

*Proof.* (i) \(q=\pi_k(\cdot\mid s)\) is feasible with zero penalty, so the maximum in [Eq. (8.2)](#eq-8-1) is at least \(\mathbb E_{\pi_k}Q^{\pi_k}=V^{\pi_k}(s)\); rearrange. Monotone value improvement follows from [Section 2.5](#sec-2-5).

(ii) By the closed form of [Eq. (8.2)](#eq-8-1), \(\pi_{k+1}(a\mid s)\propto\pi_k(a\mid s)e^{Q^{\pi_k}(s,a)/\eta_k}\). As \(\eta_k\to0\) the factor concentrates the mass on the maximizers of \(Q^{\pi_k}(s,\cdot)\), the greedy step of policy iteration; as \(\eta_k\to\infty\) it tends to one.

(iii) Fix any start distribution \(\mu\), write \(V(\mu):=\sum_s\mu(s)V(s)\), let \(\pi^*\) be optimal, and let \(\omega^*\) be the occupancy of [Definition 5.1](#def-5-1) for \(\pi^*\) with \(p_0\) replaced by \(\mu\). Substituting the closed form, both sides of

\[
\mathbb E_{q}\bigl[Q^{\pi_k}(s,A)\bigr]-\mathbb E_{\pi_{k+1}}\bigl[Q^{\pi_k}(s,A)\bigr]
=\eta_k\Bigl[D_{\mathrm{KL}}(q\,\|\,\pi_k)-D_{\mathrm{KL}}(q\,\|\,\pi_{k+1})-D_{\mathrm{KL}}(\pi_{k+1}\,\|\,\pi_k)\Bigr]
\]

equal \(\eta_k\) times the expectation of \(\log(\pi_{k+1}/\pi_k)\) under \(q\) minus that under \(\pi_{k+1}\), for every action distribution \(q\) at \(s\) (all policies evaluated at \(s\)). Take \(q=\pi^*(\cdot\mid s)\), drop the last KL term, and average over \(S\sim\omega^*\), with

\[
D_k:=\mathbb E_{S\sim\omega^*}D_{\mathrm{KL}}\bigl(\pi^*(\cdot\mid S)\,\|\,\pi_k(\cdot\mid S)\bigr).
\]

Split \(\mathbb E_{\pi^*}Q^{\pi_k}-V^{\pi_k}\) at each state into this difference plus \(g_k(s):=\mathbb E_{\pi_{k+1}}Q^{\pi_k}(s,A)-V^{\pi_k}(s)\), which is nonnegative by (i). [Eq. (6.3)](#eq-6-3) from start distribution \(\mu\) then gives

\[
(1-\gamma)\bigl(V^{\pi^*}(\mu)-V^{\pi_k}(\mu)\bigr)\le\eta_k(D_k-D_{k+1})+\mathbb E_{S\sim\omega^*}g_k(S).
\]

Applied to \(\pi_{k+1}\) against \(\pi_k\) from start distribution \(\omega^*\), the same identity gives \(V^{\pi_{k+1}}(\omega^*)-V^{\pi_k}(\omega^*)\ge\mathbb E_{\omega^*}g_k\), because the discounted occupancy from \(\omega^*\) puts mass at least \((1-\gamma)\omega^*(s)\) on each state and \(g_k\ge0\). Divide by \(\eta_k,\) sum over \(k<K\), and use \(\Lambda:=\sup_k1/\eta_k<\infty\) and \(|V|\le R_{\max}/(1-\gamma)\):

\[
(1-\gamma)\sum_{k<K}\frac{V^{\pi^*}(\mu)-V^{\pi_k}(\mu)}{\eta_k}\le D_0+\frac{2\Lambda R_{\max}}{1-\gamma}.
\]

By (i) the values are nondecreasing in \(k\), so the left side is at least \((1-\gamma)\bigl(V^{\pi^*}(\mu)-V^{\pi_{K-1}}(\mu)\bigr)\sum_{k<K}1/\eta_k\). \(D_0\) is finite because \(\pi_0\) has full support and the state and action sets are finite, so the gap tends to zero when the sum diverges. Taking \(\mu\) to be a point mass gives every state.

*Converse.* The closed form changes \(\log\pi_k(a\mid s)\) by at most \(2R_{\max}/((1-\gamma)\eta_k)\) per step. So if \(\sum_k1/\eta_k<\infty\), every action keeps positive probability; and if some action \(a\) has optimal advantage \(A^*(s,a)\le-\Delta\) with \(\Delta>0\) ([Section 2.1](#sec-2-1)), that is, \(Q^*(s,a)\le V^*(s)-\Delta\), the value at \(s\) stays bounded away from \(V^*(s)\):

\[
\begin{aligned}
\pi_k(a\mid s)&\ \ge\ \pi_0(a\mid s)\exp\Bigl(-\frac{2R_{\max}}{1-\gamma}\sum_{j}\frac1{\eta_j}\Bigr)>0,\\
V^{\pi_k}(s)&\ \le\ \sum_{a'}\pi_k(a'\mid s)Q^*(s,a')\ \le\ V^*(s)-\pi_k(a\mid s)\Delta .
\end{aligned}
\]

(iv) For a constant \(\eta_k=\eta\), the summed inequality of (iii) and monotonicity give

\[
V^{\pi^*}(\mu)-V^{\pi_{K-1}}(\mu)\le\frac{\eta D_0+2R_{\max}/(1-\gamma)}{(1-\gamma)K},
\]

the \(O(1/k)\) rate, with \(D_0\le\log|\mathcal A|\) for a uniform \(\pi_0\). The linear rate under geometrically growing steps is cited, not proved here. \(\square\)

</div>

**KL direction (optional).** The tilt above comes from penalizing the target-to-old KL, and reversing the arguments changes the solution. This aside matters for TRPO's constraint direction. A reader can skip to the paragraph before [Proposition 8.4](#prop-8-6) and return to [Theory 8.3](#theory-8-5) when reading the TRPO and AlphaZero rows of [Section 8.5](#sec-8-5).

<a id="theory-8-5"></a>

<div class="theory">

**Theory 8.3 (An old-to-new KL penalty gives a rational reweighting).**

*Setting.* At a fixed state with finitely many actions, a full-support \(\pi_k\), a utility \(U\) on actions, and \(\eta'>0\).

*Claim.* The maximizer over the action simplex is

<a id="eq-8-2"></a>

\[
\max_q\ \mathbb E_q[U]-\eta'D_{\mathrm{KL}}(\pi_k\,\|\,q)\quad\Longrightarrow\quad
q(a)=\frac{\eta'\pi_k(a)}{c-U(a)},
\tag{8.3}
\]

where \(c>\max_aU(a)\) is the unique constant that normalizes \(q\).

*Why it matters.* TRPO constrains the old-to-new direction, so for a large step even an exact TRPO update targets this rational reweighting instead of the tilt of [Eq. (8.2)](#eq-8-1). The penalty weight \(\eta'\) plays the role of the tilt temperature (\(\eta'\to0\) gives the greedy limit, \(\eta'\to\infty\) gives \(q\to\pi_k\)), but the weights \(1/(c-U)\) decay polynomially in the utility gap rather than exponentially.

*Proof.* Setting the derivative of the Lagrangian to zero gives \(U(a)+\eta'\pi_k(a)/q(a)=c\), with \(c\) the multiplier of the normalization constraint; positivity of \(q\) requires \(c>\max_aU(a)\). The sum \(\sum_a\eta'\pi_k(a)/(c-U(a))\) decreases strictly from \(+\infty\) to \(0\) as \(c\) grows from \(\max_aU(a)\), so exactly one \(c\) normalizes \(q\). \(\square\)

</div>

Locally the two directions agree to second order in a small parameter change, with the Fisher matrix as the common quadratic form ([Section 6.3](#sec-6-3)). TRPO's old-to-new constraint and PMD's target-to-old penalty therefore produce the same natural-gradient step locally. For large steps they differ, even without TRPO's policy-family restriction ([Theory 8.3](#theory-8-5)).

SAC's entropy term and the RLHF penalty of [Extension E4](#ext-sequences) anchor their KL term at a fixed reference policy. Adding such a term to [Eq. (8.2)](#eq-8-1) keeps the tilt form, with both anchors combined:

<a id="prop-8-6"></a>

**Proposition 8.4 (Fixed-reference tilt).** Let \(\pi_{\mathrm{ref}}\) be a fixed reference policy on a finite or bounded action set and \(\beta>0\). Subtracting \(\beta D_{\mathrm{KL}}(q\,\|\,\pi_{\mathrm{ref}}(\cdot\mid s))\) inside the braces of [Eq. (8.2)](#eq-8-1) gives the maximizer

<a id="eq-8-3"></a>

\[
\begin{aligned}
\pi_{k+1}(a\mid s)&\propto\pi_k(a\mid s)^{\eta_k/(\eta_k+\beta)}\,\pi_{\mathrm{ref}}(a\mid s)^{\beta/(\eta_k+\beta)}\\
&\qquad\times\exp\!\bigl(Q^{\pi_k}(s,a)/(\eta_k+\beta)\bigr).
\end{aligned}
\tag{8.4}
\]

With no proximal term (\(\eta_k=0\)) this is the tilt of \(\pi_{\mathrm{ref}}\) at temperature \(\beta\). A uniform \(\pi_{\mathrm{ref}}\) with soft action values gives SAC's target, and the RLHF objective of [Extension E4](#ext-sequences) uses the same \(\beta\).

*Proof.* With \(U':=Q^{\pi_k}+\eta_k\log\pi_k+\beta\log\pi_{\mathrm{ref}}\), the objective equals \(\mathbb E_q[U']+(\eta_k+\beta)\mathcal H(q)\). On a finite or bounded action set, \(\mathcal H(q)=-D_{\mathrm{KL}}(q\,\|\,\mathrm{unif})+\text{const}\), where the uniform law is only the base measure of the entropy (\(\pi_{\mathrm{ref}}\) is already inside \(U'\)). The objective is therefore [Eq. (6.2)](#eq-6-2) with utility \(U'\), the uniform law as \(q_{\mathrm{ref}}\), and temperature \(\eta_k+\beta\). \(\square\)

Suppose that the MDP is finite, that the action values are exact, that the starting policy has the same support as \(\pi_{\mathrm{ref}}\) at every state, and that either \(\eta_k=0\) or the steps \(1/\eta_k\) are not summable. Iterating the step of this proposition then leads to the optimal policy of the objective regularized toward \(\pi_{\mathrm{ref}}\) ([Definition 8.5](#proximal-vs-regularizer)), provided that the action values also subtract \(\beta D_{\mathrm{KL}}(\pi_k\,\|\,\pi_{\mathrm{ref}})\) at every later state. With the ordinary \(Q^{\pi_k}\) it generally does not.

<a id="proximal-vs-regularizer"></a>

<a id="def-8-7"></a>

**Definition 8.5 (Proximal term and regularizer).** A **proximal term** anchored at \(\pi_k\) moves with the iterates. It limits each step but does not change the fixed point, since an optimal policy tilted by its own action values remains optimal. A **regularizer** anchored at a fixed reference changes the objective itself. The optimal policy becomes the tilt of the reference by the regularized optimal values ([Geist et al., 2019](#ref-geist-2019)). With exact action values in a finite MDP and a full-support \(\pi_0\), tightening a proximal control therefore only slows training toward the same optimum, as long as the steps \(1/\eta_k\) stay bounded and are not summable ([Theory 8.2](#theory-8-4)(iii)). A regularizer, by contrast, trains the policy toward a different target however long training runs.

The two uses differ in how far the policy can move. PPO in control, which has no fixed reference, can drift arbitrarily far from its initial policy over many iterations. A fixed-reference regularizer, as in RLHF ([Section E4.1](#ext-sequences-1)), keeps the optimum within a bounded KL of the reference ([Proposition 8.6](#bounded-drift)).

<a id="bounded-drift"></a>

<a id="prop-8-8"></a>

**Proposition 8.6 (A fixed-reference regularizer bounds the drift).** At a state \(s\), let \(\pi_{\mathrm{ref}}\) be a reference, \(\beta>0\), and \(Q(a)\) an action value with \(\sup_aQ(a)<\infty\) and \(\mathbb E_{\pi_{\mathrm{ref}}}[Q]\) finite. The tilt \(q^*\propto\pi_{\mathrm{ref}}e^{Q/\beta}\) stays within a bounded KL of the reference: with \(Z:=\mathbb E_{\pi_{\mathrm{ref}}}[e^{Q/\beta}]\),

\[
\begin{aligned}
D_{\mathrm{KL}}\bigl(q^*\,\|\,\pi_{\mathrm{ref}}\bigr)
&=\frac{\mathbb E_{q^*}[Q]}{\beta}-\log Z\\
&\le\frac{\sup_aQ(a)-\mathbb E_{\pi_{\mathrm{ref}}}[Q]}{\beta}.
\end{aligned}
\]

*Proof.* Since \(q^*/\pi_{\mathrm{ref}}=e^{Q/\beta}/Z\), taking the expectation of its logarithm under \(q^*\) gives the equality. Then \(\mathbb E_{q^*}[Q]\le\sup_aQ\), and Jensen's inequality gives \(\log Z\ge\mathbb E_{\pi_{\mathrm{ref}}}[Q]/\beta\). \(\square\)

With \(Q=Q^{\pi_k}(s,\cdot)\), \(q^*\) is the maximizer of [Eq. (8.4)](#eq-8-3) with \(\eta_k=0\). With \(Q\) the optimal regularized action value, it is the regularized optimum itself ([Definition 8.5](#proximal-vs-regularizer)), which therefore stays within this KL of the reference.

**From the exact rule to practical methods.** MPO and AWR keep the tilted target but replace each exact ingredient by an estimate: the utility is learned, the reference is the old actor or the behavior data, and the temperature is set by a KL budget or by hand. They then fit the actor to the target. [Section 8.2](#sec-8-1) asks what a restricted actor can keep of any target, and MPO ([Section 8.3](#sec-8-3)) and AWR ([Section 8.4](#sec-8-4)) carry out the fit by weighted maximum likelihood.

<a id="sec-8-1"></a>

#### 8.2 The projection line: fitting a policy family

The projection line of [Eq. (8.1)](#eq-8-9) asks what a restricted actor can keep of the ideal target. The general result is that the realized one-step improvement equals the ideal improvement plus the change due to fitting ([Proposition 8.9](#prop-8-2)), so fitting error can consume the gain. This section first shows the loss on Example B, then states this decomposition, and ends with what each policy family offers an optimizer.

**Example B (continued): two peaks, one bump.** The soft target of Example B puts equal mass on two peaks at \(\pm1\), but the simplest actor families fit it with one smooth bump. Take the simplest such family, a single Gaussian restricted to the action interval \([-2,2]\) and renormalized (a **truncated Gaussian**), and fit it to the target at temperature \(\alpha_{\mathrm{ent}}=0.1\) in both KL directions ([Figure 8.1](#fig-f9); numerical fits). Minimizing target-to-actor KL (the "forward", mass-covering direction; [Proposition 8.10](#prop-8-9) shows that it is weighted maximum likelihood) centers the fit at \(a=0\), between the peaks, so the expected reward drops from \(-0.052\) under the target to \(-1.07\).

Minimizing actor-to-target KL (the "reverse", mode-seeking direction used by SAC) puts the fit on one peak, near \(a=0.98\) (or its mirror image) with standard deviation about \(0.11\), and its expected reward, \(-0.051\), matches the target's. The reverse fit therefore keeps the return but loses the second mode and part of the entropy (here \(0.70\,\alpha_{\mathrm{ent}}\) of soft value, close to the \(\alpha_{\mathrm{ent}}\ln2\) that losing one of two equal peaks costs in entropy), while the forward fit loses return. These are numerical findings for this target and family, not universal properties of either direction. The comparison table of [Section 8.5](#kl-direction-table) lists the direction each method uses.

**Target, fitting loss, and policy family.** To separate action quality from actor representation, distinguish evaluation, ideal improvement, and fitting.

<a id="def-8-1"></a>

**Definition 8.7 (Ideal target and represented policy).** Call \(\widetilde\pi_{k+1}\) of [Eq. (8.1)](#eq-8-9), computed with \(U_k=\widehat Q^{\pi_k}\) and \(\pi_k:=\pi_{\theta_k}\), the **ideal target**, which need not belong to the **policy family**, and \(\pi_{\theta_{k+1}}\) the **represented policy**, which belongs to it and is used to act:

\[
\underbrace{\widehat Q^{\pi_k}}_{\text{evaluation}}
\xrightarrow{\text{improvement}}
\underbrace{\widetilde\pi_{k+1}}_{\text{ideal target}}
\xrightarrow{\text{fitting}}
\underbrace{\pi_{\theta_{k+1}}}_{\text{represented policy}}.
\]

As in the [common loop](#common-loop), a method may merge stages.

<a id="fig-f9"></a>

<div class="figure">

<img src="figures/F9_kl_directions.svg" alt="Forward versus reverse KL fits">

**Figure 8.1 (Forward versus reverse KL fits).** Gray: the soft target at \(\alpha_{\mathrm{ent}}=0.1\), with \(\mathbb E[r]=-0.052\). (a) Target-to-actor (forward) KL with one truncated Gaussian covers both peaks by sitting between them (mean 0; parent-Gaussian scale \(\sigma=1.32\) before truncation, standard deviation 0.99 after) and loses almost all the return, \(\mathbb E[r]=-1.07\). (b) Actor-to-target (reverse) KL, the direction SAC optimizes, locks onto one peak (mean 0.98, standard deviation 0.11; the mirror solution is dashed) and keeps the return, \(\mathbb E[r]=-0.051\), at the price of the other mode. (c) A two-component mixture fitted by target-to-actor KL recovers both peaks, \(\mathbb E[r]=-0.055\).

</div>

**Example B (continued): SAC's squashed Gaussian.** SAC's own family is the squashed Gaussian of [Section 7.3.3](#sec-7-3-3). The next result shows where it can place two modes.

<a id="theory-7-7"></a>

<div class="theory">

**Theory 8.8 (Bimodality of a tanh-squashed Gaussian).**

*Setting.* The squashed-Gaussian actor of [Section 7.3.3](#sec-7-3-3), rescaled to [Example B](#example-b)'s interval: \(a=2\tanh x\) on \((-2,2)\) with pre-squash \(x\sim\mathcal N(\mu,\sigma^2)\), and \(\mu=0\) except where stated.

*Claim.* With \(x=\operatorname{artanh}(a/2)\), the density of \(a\) satisfies

\[
\log p_\sigma(a)=\mathrm{const}-\frac{(x-\mu)^2}{2\sigma^2}+2\log\cosh x .
\]

For \(\mu=0\), the density of \(a\) has two interior modes if and only if \(\sigma^2>\tfrac12\), at \(a=\pm2\tanh x^\ast\), where \(x^\ast>0\) solves \(x=2\sigma^2\tanh x\). For any \(\mu\), \(\sigma^2\le\tfrac12\) gives a single mode. The modes sit at \(a=\pm1\) exactly when \(\sigma^2=\tfrac12\ln3\approx0.55\), and the density there exceeds the density at \(a=0\) by the factor \(\tfrac43\,3^{-1/4}\approx1.013\), that is, by about 1.3%. Larger \(\sigma^2\) deepens the dip and moves the modes toward the bounds. Numerically, \(\sigma^2=1\) gives modes at \(a\approx\pm1.92\) with \(1.92\) times the density at \(0\), and \(\sigma^2=2\) gives modes at \(a\approx\pm2.00\) with \(13.7\) times the density at \(0\).

*Why it matters.* One parameter, \(\sigma^2\), sets both the depth of the dip and the position of the modes, so pronounced modes exist only near the action bounds and the family cannot place its modes freely on a target's peaks, Example B's included.

*Proof.* Change variables with \(da/dx=2\operatorname{sech}^2x\) to get the density. Differentiating, \(\tfrac{d}{dx}\log p_\sigma=-x/\sigma^2+2\tanh x\) for \(\mu=0\); the map \(x\mapsto a\) is increasing, so stationary points correspond. For any mean,

\[
\frac{d^2}{dx^2}\log p_\sigma=-1/\sigma^2+2\operatorname{sech}^2x\le2-1/\sigma^2,
\]

so \(\sigma^2\le\tfrac12\) makes the density log-concave in \(x\), hence unimodal. For \(\mu=0\), at \(x=0\) the second derivative is \(2-1/\sigma^2\), positive exactly when \(\sigma^2>\tfrac12\). On \(x>0\) the function \(2\tanh x-x/\sigma^2\) is concave, so it has at most one positive root, which exists exactly in that case. At \(a=1\), \(x=\operatorname{artanh}(1/2)=\tfrac12\ln3\), and \(x=2\sigma^2\tanh x\) gives \(\sigma^2=x\). The density ratio is \(\exp(-x/2)\cosh^2x=\tfrac43\cdot3^{-1/4}\), since \(\cosh^2x=1/(1-\tanh^2x)=\tfrac43\). \(\square\)

</div>

The squashed Gaussian can thus be bimodal, but its modes are pronounced only near the bounds, whereas the truncated Gaussian above always has a single mode ([Section 8.3](#sec-8-3-3) checks this on three weighted candidates). A reverse-KL fit of the squashed Gaussian to the same target also settles on one peak at temperatures \(0.1\) and \(0.3\) (numerical fit; at \(\alpha_{\mathrm{ent}}=1\) the target is flat enough that the fit centers at \(a=0\)). A two-component mixture can hold both peaks ([Section 8.3](#sec-8-3-3)), but the cost is a richer family (see the policy families below).

**How fitting changes the improvement.** The probability that a fitted actor assigns between the peaks matters because it earns less reward. More generally, the policy family limits which targets an actor can represent, and the resulting fitting error can reduce the intended improvement.

<a id="prop-8-2"></a>

**Proposition 8.9 (Realized improvement splits into ideal improvement and fitting change).** For ordinary expected return, let \(\pi\) be the old policy, \(q\) an ideal target (such as \(\widetilde\pi_{k+1}\) in [Definition 8.7](#def-8-1)), and \(\pi'\) its fitted actor (such as \(\pi_{\theta_{k+1}}\)). At each state, with all action expectations conditional on that state,

\[
\underbrace{\mathbb E_{\pi'}Q^\pi-V^\pi}_{\text{realized one-step improvement}} =
\underbrace{\mathbb E_qQ^\pi-V^\pi}_{\text{ideal improvement}}
+
\underbrace{\mathbb E_{\pi'}Q^\pi-\mathbb E_qQ^\pi}_{\text{change due to fitting}}.
\]

*Proof.* Add and subtract \(\mathbb E_qQ^\pi\) on the left. \(\square\)

If the total is nonnegative at every state, \(\pi'\) satisfies the premise \(\mathbb E_{\pi'}Q^\pi\ge V^\pi\) of [Proposition 2.12](#prop-2-9), so \(V^{\pi'}\ge V^\pi\). Fitting can consume the ideal margin. For the PMD target with exact action values, the ideal improvement is at least \(\eta_kD_{\mathrm{KL}}(\widetilde\pi_{k+1}\,\|\,\pi_k)\) at each state ([Theory 8.2](#theory-8-4)(i)), so a loss due to fitting, \(\mathbb E_{\widetilde\pi_{k+1}}Q^{\pi_k}-\mathbb E_{\pi'}Q^{\pi_k}\) (the change due to fitting with its sign reversed), no larger than that at every state preserves the improvement.

**Which states the fit averages over.** The projection averages its loss under \(\nu\): fresh on-policy states for TRPO and PPO, replay states for SAC and MPO, recorded states for AWR and IQL. [Proposition 8.9](#prop-8-2) holds state by state, and the realized gain is weighted by the new policy's occupancy ([Eq. (6.3)](#eq-6-3)). So a fit that is good on average under \(\nu\) can still lose the margin at states that \(\nu\) rarely visits.

An estimated critic can also make the apparent improvement larger than the true one. Evaluation error and fitting error can therefore both consume the intended gain. [Appendix B.6](#appendix-b-6) gives a sufficient improvement condition in terms of bounds on these errors.

For the ordinary finite discounted MDP objective, a deterministic stationary optimum exists ([Section 2.4](#sec-2-4)), so control does not require an actor with several peaks. Retaining several choices can still serve exploration, entropy regularization, or the fitting of an improved distribution that deliberately assigns probability to several useful regions. A sufficiently expressive actor makes such a fit possible, but training may not find it.

<a id="sec-8-6"></a>

**Policy families and optimizer interfaces.** Every projection fits its target within whatever policy family the actor uses, and the fits above showed that the family limits what the fit can retain. The gradient paths in [Section 7.4](#sec-7-4) place their own demands on the family as well. The choice of family raises two questions: what distributions can it represent, and what operations can it provide for the optimizer?

<a id="sec-8-6-1"></a>

**Representation choices.** A diagonal Gaussian is simple to sample and optimize, even with SAC's coordinatewise \(\tanh\) squashing ([Section 7.3.3](#sec-7-3-3)). Squashing ties its modes to the pre-squash variance ([Theory 8.8](#theory-7-7)).

For discrete actions, a categorical distribution over complete joint actions represents any distribution at a state, including dependencies, whereas factoring it into independent categorical choices is compact but loses those dependencies (see the table below).

Richer families trade tractability for dependencies and separated modes. They include mixtures, autoregressive models, normalizing flows, which are invertible networks whose density follows from the change-of-variables formula ([Rezende and Mohamed, 2015](#ref-rezende-2015); a flow SAC actor in [Ward et al., 2019](#ref-ward-2019)), and diffusion and flow-matching models, which generate an action by integrating a learned denoising or velocity field from noise. [Extension E7](#extension-flow) develops how such generative actors are trained and fine-tuned. Here only the operations each family offers an optimizer matter.

<a id="sec-8-6-2"></a>

**Optimizer interfaces.** TRPO and PPO need pointwise ratios from the actor. DDPG and TD3 need critic action gradients through a differentiable deterministic actor, but no density. SAC needs log densities and gradients through sampled actions. MPO's projection ([Section 8.3](#sec-8-3-3)), AWR, and IQL need weighted log likelihood. Weighted conditional flow matching ([Extension E7](#extension-flow)) needs endpoint samples and a velocity field. Representations differ in which of these interfaces they provide and at what cost:

| Policy representation / training construction | Training interface | Main benefit | Main cost |
|---|---|---|---|
| Full categorical over joint actions | Probability, ratio, weighted likelihood | Arbitrary probabilities and dependencies at a fixed state | Number of joint actions can grow exponentially |
| Independent categorical factors | Factored probability, ratio, weighted likelihood | Compact representation of discrete action components | Cannot represent dependence between components |
| Diagonal Gaussian | Density, ratio, reparameterization, weighted likelihood | Fast, simple continuous control | Unimodal before squashing; independent coordinates |
| Deterministic network | Action output; critic action gradient, no density | Cheap pathwise update | One mode; exploration needs added noise |
| Mixture, autoregressive, or normalizing flow | Explicit or structured density when tractable | Correlations or multiple modes | Harder fitting, sequential sampling, or invertibility constraints |
| Diffusion | Denoising or score regression | Flexible multimodal generation | Multiple evaluations; normalized endpoint densities and exact ratios are often unavailable |
| ODE-based actor trained by flow matching | Velocity-field regression | Flexible transport-based generation | ODE solver cost; likelihood requires integrating a divergence term |

Separating the two lines is what relieves these representation limits. The target line never refers to the family. A target-to-actor projection is weighted maximum likelihood ([Proposition 8.10](#prop-8-9)) for any family with a tractable log density, such as the two-component mixture of [Section 8.3](#sec-8-3-3), and weighted conditional flow matching plays the same role for generative actors. A richer family can therefore be fitted to the same target without changing how the target is built.

Neither an expressive policy family nor a well-controlled step supplies evidence that the actions the actor proposes are valuable. That evidence comes from the data. [Section 3.4](#sec-9-1) states the coverage condition, [Section 9.3](#data-regimes) compares the data regimes, and exploration and offline RL are in the optional [Extension E2](#ext-offline).

<a id="sec-8-3"></a>

#### 8.3 MPO: construct a target, then fit the actor

> **MPO** ([Abdolmaleki et al., 2018a](#ref-abdolmaleki-2018a), [2018b](#ref-abdolmaleki-2018b))
>
> - **Fixes:** relative entropy policy search (REPS; [Peters et al., 2010](#ref-peters-2010)) bounds the KL divergence of the joint state–action distribution, so its update also reweights states; MPO bounds only the conditional action distributions, averaged over replay states.
> - **Idea:** tilt sampled actions under a KL budget, then fit the actor by weighted maximum likelihood under a second budget.
> - **Data:** off-policy replay
> - **Cost:** many action samples per state; a temperature plus projection multipliers (one each for mean and covariance when that budget is split).
> - **Knobs:** improvement budget \(\epsilon_{\mathrm{KL}}\), projection budget \(\epsilon_{\mathrm{proj}}\) (often split into mean and covariance), samples per state.

**Bottleneck.** The exact rule of [Section 8.1](#sec-8-2) needs exact action values and a family that can hold any tilt. SAC, whose target is such a tilt with a uniform reference ([Eq. (8.4)](#eq-8-3) with \(\eta_k=0\)), fits its actor by differentiating through the critic. Its fitting objective therefore moves with every critic update, and nothing bounds the size of a policy step. Yet at a replay state the old actor can propose several candidate actions, and a critic can score them without new interaction. What is missing is a rule that turns those scores into a bounded policy change that a restricted actor can fit.

**Design choice.** Maximum a Posteriori Policy Optimization (MPO) splits policy improvement into two problems. First compute the ideal improved distribution in closed form: the KL-limited exponential tilt of the old policy, which is the posterior in the [Bayesian reading](#tilt-bayes-reading) of [Section 6.1](#sec-6-1). Then fit the actor to it by weighted maximum likelihood. These are the E- and M-steps of an expectation–maximization scheme. Separating the steps gives each its own trust region and turns the actor update into a supervised fit with fixed weights instead of a moving objective.

**Relation to REPS.** REPS solves a KL-constrained tilt with a sample-based dual ([Peters et al., 2010](#ref-peters-2010)). The E-step is its counterpart for the conditional action distributions, with the state distribution held at \(\nu\).

<a id="sec-8-3-1"></a>

**Evaluator and candidate actions.** The evaluator \(\widehat Q^{\pi_k}\) is fitted off-policy with a target network. The original paper uses Retrace, a multistep off-policy target that truncates its importance ratios at one ([Section 3.4](#sec-9-1)), and its follow-up uses a one-step target for most experiments. The one-step case is an Expected-SARSA backup toward the fixed target

\[
y_{i,k}:=r_i+\gamma(1-d_i)\,\mathbb E_{A'\sim\pi_k(\cdot\mid s_i')}\bigl[Q_{\bar\phi_k}(s_i',A')\bigr],
\]

whose continuation expectation can be estimated with fresh actions from \(\pi_k\). As in [Section 3.3](#sec-3-3), this one-step backup needs no importance ratio ([Section 3.4](#sec-9-1) states what replay data must still cover). Once fitted, the critic can score candidate actions from \(\pi_k\) at a replay state without new environment interaction.

<a id="sec-8-3-2"></a>

**KL-constrained target construction.** Given this evaluator and a state distribution \(\nu\) (in practice, states drawn from replay), the improvement step searches over conditional action distributions \(q\) that are not yet restricted to the policy family. For an improvement budget \(\epsilon_{\mathrm{KL}}>0\), it solves (the E-step)

<a id="eq-new-mpo-estep"></a>

\[
\begin{aligned}
\max_q\quad
&\mathbb E_{\substack{S\sim\nu\\A\sim q(\cdot\mid S)}}
\left[\widehat Q^{\pi_k}(S,A)\right]\\
\text{subject to}\quad
&\mathbb E_{S\sim\nu}
D_{\mathrm{KL}}
\bigl(q(\cdot\mid S)\,\|\,\pi_k(\cdot\mid S)\bigr)
\le\epsilon_{\mathrm{KL}},\\
&q(a\mid s)\ge 0,\quad
\int q(a\mid s)\,da=1
\quad\text{for every }s.
\end{aligned}
\tag{8.5}
\]

The display uses continuous-action densities, and finite actions replace integrals by sums. For a positive constraint multiplier \(\eta\), the solution has the exponential-tilting form from [Section 6.1](#exponential-tilt-identity), with the old actor as reference and the critic as utility:

<a id="eq-8-4"></a>

\[
\widetilde\pi_{k+1}(a\mid s)
:=
\frac{
\pi_k(a\mid s)
\exp\bigl(\widehat Q^{\pi_k}(s,a)/\eta\bigr)}
{\displaystyle
\int\pi_k(\tilde a\mid s)
\exp\bigl(\widehat Q^{\pi_k}(s,\tilde a)/\eta\bigr)
\,d\tilde a}.
\tag{8.6}
\]

The multiplier \(\eta\), commonly called the temperature, is the Lagrange multiplier of the KL constraint, that is, the value at which the tilted target's average KL from \(\pi_k\) just meets the improvement budget \(\epsilon_{\mathrm{KL}}\), found by a one-dimensional convex minimization ([Appendix B.7](#appendix-b-7)). A smaller budget gives a larger \(\eta\) and a gentler tilt. In the notation of [Eq. (8.1)](#eq-8-9), the E-step is the target line with \(U_k=\widehat Q^{\pi_k}\), \(\beta=0\), and the proximal weight \(\eta_k=\eta\) set by the budget instead of by hand.

<a id="mpo-sampled-weights"></a>

In sampled form, draw \(C\) candidate actions \(a_{ij}\sim\pi_k(\cdot\mid s_i)\) at each sampled state \(s_i\) and score them with the fitted critic \(Q_\phi.\) Because the candidates are drawn from \(\pi_k\), the sampling supplies the factor \(\pi_k\) of [Eq. (8.6)](#eq-8-4), and only the exponential remains as a weight. For a chosen temperature, the sampled target assigns each candidate the self-normalized weight

\[
\bar w_{ij}
:=\frac{\exp\bigl(Q_\phi(s_i,a_{ij})/\eta\bigr)}
{\sum_{\ell=1}^{C}\exp\bigl(Q_\phi(s_i,a_{i\ell})/\eta\bigr)},
\qquad j=1,\ldots,C,
\]

which sums to one over the candidates of each state. These weights are computed once and then frozen while the actor is fitted.

**Example B (continued): scores become fixed candidate weights.** At a single replay state \(s\), drop the index \(i\) in the [sampled weights](#mpo-sampled-weights) and write \(\bar w_j\), with the exact one-step critic as the score.

For illustration, suppose three candidates in Example B are \(-1,0,1\), and set \(\eta=1/\log 2\). The exact one-step critic is \(r(a)=-(a^2-1)^2\), giving

| Candidate action \(a_j\) | Critic score \(r(a_j)\) | Exponential score \(e^{r(a_j)/\eta}=2^{r(a_j)}\) | Normalized weight \(\bar w_j\) |
|---|---|---|---|
| \(-1\) | \(0\) | \(1\) | \(0.4\) |
| \(0\) | \(-1\) | \(0.5\) | \(0.2\) |
| \(1\) | \(0\) | \(1\) | \(0.4\) |

The temperature is fixed here to expose the arithmetic, whereas a full MPO update chooses it from the KL budget.

<a id="sec-8-3-3"></a>

**Constrained actor fitting.** The candidate weights above favor both rewarding actions, but the policy family may not be able to retain both regions. Full MPO fits its improved target within the chosen policy family and under a separate parametric trust region. For a projection budget \(\epsilon_{\mathrm{proj}}>0\), a compact form of this constrained projection (the M-step) is

<a id="eq-new-mpo-mstep"></a>

\[
\begin{aligned}
\theta_{k+1}
\in\arg\min_\theta\quad
&\mathbb E_{S\sim\nu}
D_{\mathrm{KL}}\!\left(
\widetilde\pi_{k+1}(\cdot\mid S)
\middle\|
\pi_\theta(\cdot\mid S)
\right)\\
\text{subject to}\quad
&\mathbb E_{S\sim\nu}
D_{\mathrm{KL}}\!\left(
\pi_k(\cdot\mid S)
\middle\|
\pi_\theta(\cdot\mid S)
\right)
\le\epsilon_{\mathrm{proj}}.
\end{aligned}
\tag{8.7}
\]

The M-step is the projection line, with \(\ell_{\mathrm{proj}}\) the target-to-actor KL and \(\nu\) the replay states, plus a trust region that [Eq. (8.1)](#eq-8-9) does not have ([Section 8.5](#sec-8-5)).

Up to terms independent of \(\theta\), the objective of [Eq. (8.7)](#eq-new-mpo-mstep) is **weighted maximum likelihood**: fitting the actor to increase the log probabilities of more heavily weighted actions ([Abdolmaleki et al., 2018a](#ref-abdolmaleki-2018a), [2018b](#ref-abdolmaleki-2018b)). The improvement budget \(\epsilon_{\mathrm{KL}}\) controls the target distribution, and the projection budget \(\epsilon_{\mathrm{proj}}\) controls the actor fitted to it. The second budget is needed because the target is represented by a few weighted samples per state, so an unconstrained weighted-likelihood fit can overfit them, typically by shrinking the covariance. Further, the improvement budget does not bound how far \(\pi_\theta\) moves. Practical MPO imposes separate projection budgets on the mean and covariance of a Gaussian actor, which lets the mean move while the covariance, and with it exploration, shrinks slowly.

<a id="prop-8-9"></a>

**Proposition 8.10 (Target-to-actor KL is weighted maximum likelihood).** Let \(\widetilde\pi\) be a target with \(\widetilde\pi\ll\pi_{\mathrm b}\) for a sampling policy \(\pi_{\mathrm b}\), and let \(w:=\widetilde\pi/\pi_{\mathrm b}\). Then

\[
\arg\min_\theta\ \mathbb E_{S\sim\nu}D_{\mathrm{KL}}\bigl(\widetilde\pi(\cdot\mid S)\,\|\,\pi_\theta(\cdot\mid S)\bigr)
=\arg\max_\theta\ \mathbb E_{\substack{S\sim\nu\\A\sim\pi_{\mathrm b}(\cdot\mid S)}}\bigl[w(S,A)\log\pi_\theta(A\mid S)\bigr].
\]

*Proof.* \(D_{\mathrm{KL}}(\widetilde\pi\,\|\,\pi_\theta)=\mathbb E_{\widetilde\pi}\log\widetilde\pi-\mathbb E_{\widetilde\pi}\log\pi_\theta\), and the first term does not depend on \(\theta\). The [single-state importance-sampling identity of Section 3.1](#importance-sampling-identity) turns \(\mathbb E_{\widetilde\pi}\) into \(\mathbb E_{\pi_{\mathrm b}}[w\,\cdot\,]\). \(\square\)

For MPO, \(\pi_{\mathrm b}=\pi_k\) and \(w\) is the exponential weight of [Eq. (8.6)](#eq-8-4). Unlike the ratios \(\pi_\theta/\pi_{\theta_k}\) in TRPO and PPO, which change as \(\theta\) is optimized, these weights contain no \(\theta\) and stay fixed during actor fitting. AWR uses the same identity with the behavior policy \(\mu\) as \(\pi_{\mathrm b}\) ([Section 8.4](#sec-8-4), [Appendix B.8](#appendix-b-8)).

**Example B (continued): fitting the weighted candidates.** For the candidates above, the contribution to the actor's fitting loss is

\[
-\sum_{j=1}^{3}\bar w_j\log\pi_\theta(a_j\mid s)
=-0.4\log\pi_\theta(-1\mid s)
-0.2\log\pi_\theta(0\mid s)
-0.4\log\pi_\theta(1\mid s).
\]

<a id="theory-8-10"></a>

<div class="theory">

**Theory 8.11 (Weighted maximum likelihood on a Gaussian is moment matching).**

*Setting.* Candidates \(a_1,\ldots,a_C\in\mathbb R\) with weights \(\bar w_j\ge0\), \(\sum_j\bar w_j=1\), and a Gaussian family \(\mathcal N(\mu_{\mathrm G},\sigma_{\mathrm G}^2)\) on \(\mathbb R\), \(\sigma_{\mathrm G}>0\).

*Claim.* The weighted log likelihood \(\sum_j\bar w_j\log\mathcal N(a_j;\mu_{\mathrm G},\sigma_{\mathrm G}^2)\) is maximized by the weighted mean and variance,

\[
\mu_{\mathrm G}=\sum_{j}\bar w_ja_j,
\qquad
\sigma_{\mathrm G}^2=\sum_{j}\bar w_j(a_j-\mu_{\mathrm G})^2,
\]

provided the variance is positive.

*Why it matters.* A Gaussian fit puts its mode at the weighted mean of the candidates, which can be a poor action when the weight sits on two separated regions.

*Proof.* The log likelihood is \(-\tfrac12\log(2\pi\sigma_{\mathrm G}^2)-\sum_j\bar w_j(a_j-\mu_{\mathrm G})^2/(2\sigma_{\mathrm G}^2)\). Setting its \(\mu_{\mathrm G}\)-derivative to zero gives the mean; the \(\sigma_{\mathrm G}^2\)-derivative then gives the variance. The likelihood is concave in \((\mu_{\mathrm G}/\sigma_{\mathrm G}^2,\,-1/(2\sigma_{\mathrm G}^2))\), so this stationary point is the maximizer. \(\square\)

</div>

To minimize the three-candidate fitting loss, first set the projection constraint aside and take \(\pi_\theta=\mathcal N(\mu_{\mathrm G},\sigma_{\mathrm G}^2)\) on all of \(\mathbb R\). By [Theory 8.11](#theory-8-10) the fit is weighted moment matching:

\[
\begin{aligned}
\mu_{\mathrm G}&=\sum_{j=1}^{3}\bar w_ja_j=0.4(-1)+0.2(0)+0.4(1)=0,\\
\sigma_{\mathrm G}^2&=\sum_{j=1}^{3}\bar w_j(a_j-\mu_{\mathrm G})^2=0.4+0+0.4=0.8.
\end{aligned}
\]

This Gaussian has its mode at \(a=0\), the worst candidate, where \(r(0)=-1\), even though \(80\%\) of the weight lies on \(a=\pm1\).

Truncating to \([-2,2]\) does not change the conclusion. *Sketch.* The truncated Gaussian has density proportional to \(\exp(c_1a+c_2a^2)\) on \([-2,2]\), so its fit matches the weighted moments \((0,0.8)\), because maximum weighted likelihood in an exponential family matches the weighted means of its sufficient statistics, here \(a\) and \(a^2\) (the Gaussian case is [Theory 8.11](#theory-8-10)). Symmetry gives \(c_1=0\); the model's second moment increases with \(c_2\) and equals the uniform law's \(4/3\) at \(c_2=0\), so \(0.8\) forces \(c_2<0\), and the fitted density is largest at \(a=0\).

A two-component mixture can instead place one component at each of \(\pm1\) and retain both peaks. Measured by the weighted log likelihood \(\sum_j\bar w_j\log p(a_j)\) of the three candidates, the equal-weight mixture \(\tfrac12\mathcal N(-1,0.5^2)+\tfrac12\mathcal N(1,0.5^2)\) on the real line scores \(\approx-1.180\), against \(\approx-1.307\) for the Gaussian above. So the representation limits of [Section 8.2](#sec-8-1) apply even when the target itself is good.

<a id="mpo-training-cycle"></a>

<a id="alg-8-1"></a>

<div class="algorithm">

**Algorithm 8.1 (MPO)**

**Input:** actor \(\pi_\theta\) (for example a diagonal Gaussian), critic \(Q_\phi\) with target \(\bar\phi\), replay buffer \(\mathcal D\), improvement budget \(\epsilon_{\mathrm{KL}}\), projection budget \(\epsilon_{\mathrm{proj}}\) (or separate mean and covariance budgets), candidates per state \(C\), minibatch size \(B\).

**Output:** the actor \(\pi_\theta\).

1. For \(k=0,1,2,\ldots\):
   1. **Collect.** Act with \(\pi_k\) and add the transitions to \(\mathcal D\).
   2. **Evaluate.** With \(\pi_k\) frozen, fit the critic on replay minibatches toward the one-step Expected-SARSA targets \(y_{i,k}\) of [Section 8.3](#sec-8-3-1) (the one-step case of Retrace, [Section 3.4](#sec-9-1)), with next actions drawn from \(\pi_k\) and the target network \(\bar\phi\); refresh \(\bar\phi\) as in [Section 4.2](#sec-4-2).
   3. **Score candidates.** Sample replay states \(s_i\), \(i=1,\ldots,B\); draw \(C\) candidate actions \(a_{ij}\sim\pi_k(\cdot\mid s_i)\) at each and score them with the critic.
   4. **Improve.** Solve the E-step of [Eq. (8.5)](#eq-new-mpo-estep): choose the temperature \(\eta\) by minimizing the sampled dual objective of [Appendix B.7](#appendix-b-7), then form and freeze the candidate weights \(\bar w_{ij}\propto\exp\bigl(Q_\phi(s_i,a_{ij})/\eta\bigr)\), normalized over \(j=1,\ldots,C\) ([sampled weights](#mpo-sampled-weights)).
   5. **Fit.** Update the actor to \(\pi_{\theta_{k+1}}\) by weighted maximum likelihood on the frozen candidates ([Proposition 8.10](#prop-8-9)), averaged over states, subject to the average old-to-new KL budget \(\epsilon_{\mathrm{proj}}\), the M-step of [Eq. (8.7)](#eq-new-mpo-mstep). Enforce the budget with a Lagrange multiplier on the KL term, raised by a gradient step when the average KL exceeds \(\epsilon_{\mathrm{proj}}\) and lowered otherwise, as for SAC's entropy temperature in [Appendix B.5](#appendix-b-5); with separate budgets, the mean and the covariance each get their own KL term and multiplier.

</div>

**Limits.** The exponential target cannot add probability outside the old policy's support ([Section 6.1](#exponential-tilt-identity)), so the sampled candidates only reweight actions that the old policy already proposes. The constrained projection can still consume the improvement ([Section 8.2](#sec-8-1)). Finite weighted candidates add sampling error ([Appendix B.7](#appendix-b-7)), and critic error enters through the scores of candidate actions the data never tried ([Appendix B.6](#appendix-b-6); [Section 3.4](#sec-9-1)).

<a id="sec-8-4"></a>

#### 8.4 AWR: fitting weighted recorded actions

> **AWR** ([Peng et al., 2019](#ref-peng-2019))
>
> - **Fixes:** reward-weighted regression ([Peters and Schaal, 2007](#ref-peters-2007)) weights by reward, not advantage.
> - **Idea:** supervised regression on replayed actions, weighted by \(\exp(\widehat A/\eta)\).
> - **Data:** off-policy replay or fixed dataset
> - **Cost:** the target adds no actions absent from the data; weights must be clipped; return-based advantages are noisy.
> - **Knobs:** temperature \(\eta\), weight cap \(w_{\max}\), \(\lambda\), replay size.

**Bottleneck.** MPO's weak point is that its critic must score candidate actions the data never tried. When that extrapolation cannot be trusted, most acutely with a fixed dataset, the only reliable evidence is the recorded actions and the returns that followed them.

**Design choice.** Advantage-Weighted Regression (AWR) reduces policy improvement to supervised learning on the data already in hand. Plain **behavior cloning** fits a policy by maximum likelihood to recorded state–action pairs, and AWR weights that fit so that better-than-baseline actions are imitated more strongly. The weights come from the same exponential tilt as MPO's, but with the behavior policy as reference and an advantage as utility. The target can therefore only reweight what was recorded, and no critic is queried at unseen actions.

**Data, targets, and updates.** At each state, the ideal target multiplies the behavior action probabilities by an exponential advantage weight and then normalizes them. For a fixed advantage evaluator \(\widehat A\) and temperature \(\eta>0\), write

<a id="eq-new-awr-target"></a>

\[
\widetilde\pi(a\mid s)
=\frac{\mu(a\mid s)\exp(\widehat A(s,a)/\eta)}
{Z_{\mu,\widehat A}(s)}.
\tag{8.8}
\]

Here \(\mu\) is the behavior policy and \(Z_{\mu,\widehat A}(s)\) is the sum or integral of the numerator over actions, assumed finite and positive. If the data come from the current policy, \(\mu=\pi_k\), and \(\widehat A\) estimates \(A^{\pi_k}\), this target is the PMD step of [Eq. (8.2)](#eq-8-1) with \(\eta_k=\eta,\) because the state-only term \(V^{\pi_k}\) cancels in the normalization. For a fixed dataset, \(\mu\) is a fixed reference and the target is the tilt of [Proposition 8.4](#prop-8-6) with \(\eta_k=0\) and \(\beta=\eta\). By [Proposition 8.10](#prop-8-9), fitting an actor to the target of [Eq. (8.8)](#eq-new-awr-target) by target-to-actor KL is weighted maximum likelihood on the recorded actions, with weight \(e^{\widehat A(s,a)/\eta}/Z_{\mu,\widehat A}(s)\). This fit is the projection line of [Eq. (8.1)](#eq-8-9), averaged over the recorded states.

<a id="awr-practical-update"></a>

**Practical update.** AWR fits a state-value baseline to returns from stored behavior trajectories, then fits the actor using unnormalized, clipped advantage weights ([Peng et al., 2019](#ref-peng-2019)). When a stored trajectory runs to termination, \(\widehat R_i\) can be its observed discounted return. A trajectory cut off before termination needs [Section 5.4](#sec-5-4)'s finite \(\lambda\)-return with the previous baseline \(V_{\phi_k}\), which retains the final bootstrap at the cutoff. The same \(\lambda\)-return is a bootstrapped alternative for complete trajectories. For \(B\) stored items \((s_i,a_i,\widehat R_i)\) and a weight cap \(w_{\max}>0\), a concrete update is

<a id="eq-8-5"></a>

\[
\begin{aligned}
\phi_{k+1}&\in\arg\min_\phi\frac1{2B}\sum_{i=1}^B
\left[V_\phi(s_i)-\widehat R_i\right]^2,\\
\widehat A_i&:=\widehat R_i-V_{\phi_{k+1}}(s_i),\\
\theta_{k+1}&\in\arg\max_\theta\frac1B\sum_{i=1}^B
\min\!\left(e^{\widehat A_i/\eta},w_{\max}\right)
\log\pi_\theta(a_i\mid s_i).
\end{aligned}
\tag{8.9}
\]

Because the returns were generated by the behavior policy, \(\widehat A_i\) estimates the advantage under \(\mu\), not under the current actor.

<a id="rem-8-11"></a>

**Remark 8.12 (Limits of the AWR temperature).** As \(\eta\to\infty\) every weight tends to one and the update is plain behavior cloning. As \(\eta\to0\) the weights sharpen. Without clipping, only the highest-advantage recorded actions count and the fit chases return noise. With the clipping used in practice, in the same limit every positive-advantage action gets weight \(w_{\max}\) and every negative-advantage action gets weight near zero. That is filtered behavior cloning, with the same 0/1 weights as rejection-sampling fine-tuning ([Section E5.4](#ext-sequences-5)). Clipping at \(w_{\max}\) also keeps one lucky return from dominating the batch.

<a id="awr-training-cycle"></a>

<a id="alg-8-2"></a>

<div class="algorithm">

**Algorithm 8.2 (AWR)**

**Input:** dataset or replay buffer \(\mathcal D\) of trajectories generated by a behavior policy \(\mu\); baseline \(V_\phi\); actor \(\pi_\theta\); \(\gamma\) and \(\lambda\); temperature \(\eta>0\); weight cap \(w_{\max}>0\); minibatch size \(B\).

**Output:** the actor \(\pi_\theta\).

1. For \(k=0,1,2,\ldots\):
   1. **Collect (online only).** Act with \(\pi_k\) and add the trajectories to \(\mathcal D\); offline, \(\mathcal D\) is fixed.
   2. **Return targets.** For the stored items \((s_i,a_i)\), set \(\widehat R_i\) to the finite \(\lambda\)-return of [Section 5.4](#sec-5-4) with the previous baseline \(V_{\phi_k}\), keeping the final bootstrap at collection cutoffs; for a trajectory that runs to termination, the observed discounted return may be used instead.
   3. **Baseline.** Fit \(V_\phi\) to the fixed targets \(\widehat R_i\) by squared error, the first line of [Eq. (8.9)](#eq-8-5).
   4. **Weights.** Set \(\widehat A_i=\widehat R_i-V_{\phi_{k+1}}(s_i)\) and freeze the clipped weights \(w_i=\min(e^{\widehat A_i/\eta},w_{\max})\).
   5. **Fit.** Update the actor by weighted maximum likelihood on the recorded actions, maximizing the average of \(w_i\log\pi_\theta(a_i\mid s_i)\) over the minibatch.

</div>

**Limits.** Unlike MPO, AWR draws no fresh actor candidates and imposes no separate divergence constraint, and its practical update [Eq. (8.9)](#eq-8-5) departs from the ideal target of [Eq. (8.8)](#eq-new-awr-target) in three ways:

1. It omits the statewise normalizer \(Z_{\mu,\widehat A}(s)\), which leaves relative action weights within a state unchanged but multiplies each state's contribution to the shared actor fit by \(Z_{\mu,\widehat A}(s)\). Estimating it from one state's records alone needs several recorded actions at that state, which continuous-state data rarely contain, whereas MPO can query its actor repeatedly; [Remark B.8.3](#rem-b-8-3) estimates it instead by generalizing across related states.
2. Clipping truncates large weights.
3. Exponentiating noisy returns favors high-variance actions by Jensen's inequality, the soft-maximum counterpart of the maximization bias of [Theory 3.6](#maximization-bias); the effect fades as \(\eta\) grows.

[Appendix B.8](#appendix-b-8) writes the target in measure form, illustrates the Jensen bias with a two-action example ([Example B.8.6](#ex-b-8-6)), and separates these effects.

Even the ideal target has a limit. The advantages evaluate the behavior policy, so one AWR fit is one improvement step over \(\mu\). That single step scores each action by the average return of what \(\mu\) does afterwards, not by the best continuation in the data. Online, the fitted actor then gathers more experience, whereas offline the fixed records cannot reveal outcomes of newly proposed actions. AWR's weighted-extraction step reappears in offline RL, in particular in IQL, treated in the optional offline extension ([Section E2.2](#sec-9-3)).

<a id="sec-8-5"></a>

#### 8.5 Comparing the improvement rules

Each method below is a choice of the ingredients of [Eq. (8.1)](#eq-8-9), or an approximation of one. The table lists the choices of each method (the proximal and regularizer columns are the two uses of KL separated in [Definition 8.5](#proximal-vs-regularizer)). Its last rows (E2–E5 and E8) are methods of the optional extensions, which refer to material developed only there. The state distribution \(\nu\) of each projection is the data the method trains on. [Section 8.2](#sec-8-1) lists it for the main-line methods, and the data-regime table of [Section 9.3](#data-regimes) places representative methods of every chapter and extension in a data regime. The list after the table names the methods that depart from [Eq. (8.1)](#eq-8-9) or drop one of its terms, and how. [Extension E7](#extension-flow) adds weighted conditional flow matching as a further projection procedure. It is not a complete RL algorithm.

<a id="kl-direction-table"></a>

| Method | Utility \(U_k\) | Proximal control \(\eta_k\) (previous iterate) | Regularizer \(\beta\), \(\pi_{\mathrm{ref}}\) (fixed reference) | Projection \(\ell_{\mathrm{proj}}\) onto the family |
|---|---|---|---|---|
| Policy iteration ([Section 2.5](#sec-2-5)) | \(Q^{\pi_k}\) | None: the limit \(\eta_k\to0\) | None | Exact greedy table |
| Tabular softmax natural policy gradient ([Section 6.3](#sec-6-3); [Kakade, 2001](#ref-kakade-2001)) | \(Q^{\pi_k}\) or \(A^{\pi_k}\) | \(D_{\mathrm{KL}}(q\Vert\pi_k)\) with fixed \(\eta\) | None | Exact: the logits add the scaled values |
| TRPO ([Section 6.4](#sec-6-4)) | Sampled advantages under frozen visitation | Old-to-new budget: \(D_{\mathrm{KL}}(\pi_{\theta_k}\Vert\pi_\theta)\) at most \(\delta_{\mathrm{KL}}\), averaged over sampled states | None | Natural-gradient step and line search |
| PPO ([Section 6.5](#sec-6-5)) | GAE advantages | Ratio clipping as a proxy; no KL term in the clipped objective and no hard bound | Optional entropy bonus, in the actor loss only (current decision, not later entropies) | First-order epochs on the clipped surrogate |
| SAC ([Section 7.3](#sec-7-3)) | Soft critic \(Q_{\phi_k}\) | None: a full soft policy-iteration step | Entropy with \(\beta=\alpha_{\mathrm{ent}}\): KL to the uniform distribution up to sign and a constant; temperature fixed or adapted | Actor-to-target \(D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\mathrm{soft},k})\), reparameterized |
| MPO ([Section 8.3](#sec-8-3)) | \(\widehat Q^{\pi_k}\) | Target-to-old budget: \(\mathbb E_{S\sim\nu}D_{\mathrm{KL}}(q\Vert\pi_k)\) at most \(\epsilon_{\mathrm{KL}}\), averaged over replay states | None | Weighted maximum likelihood: target-to-actor \(D_{\mathrm{KL}}(\widetilde\pi_{k+1}\Vert\pi_\theta)\), under an old-to-new budget \(\mathbb E_{S\sim\nu}D_{\mathrm{KL}}(\pi_k\Vert\pi_\theta)\le\epsilon_{\mathrm{proj}}\) (a departure, below) |
| AWR ([Section 8.4](#sec-8-4)) | \(\widehat A\) from behavior returns | KL to \(\mu\) with fixed \(\eta\), when the data come from \(\pi_k\) (the step is then PMD); with a replay buffer of recent policies, the anchor is their mixture \(\mu\), which moves with training but lags \(\pi_k\) | KL to \(\mu\), when the dataset is fixed | Weighted maximum likelihood on recorded actions |
| **Methods of the optional extensions** | | | | |
| IQL ([Section E2.2](#sec-9-3)) | In-sample \(Q-V\) from expectile backups | None | KL to \(\mu\), the dataset's behavior policy, through \(\eta\) | Weighted maximum likelihood on recorded actions, as in AWR |
| PPO-based RLHF ([Section E4.1](#ext-sequences-1)) | Reward-model score \(r_\varphi\) of the complete output; GAE advantages from a token-level critic, which also absorb the KL term placed in the reward | Ratio clipping, as for PPO | \(\beta D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\mathrm{ref}})\) to the frozen SFT model, with the sampled k1 estimate placed in the reward | First-order epochs on the clipped surrogate |
| DPO ([Section E4.3](#ext-sequences-4)) | Reward \(r\) of the Bradley–Terry model, known only through preference pairs | None | \(\beta D_{\mathrm{KL}}(\pi\Vert\pi_{\mathrm{ref}})\) to a fixed reference; the target is the tilt of [Proposition E4.4](#prop-e3-4) | Logistic preference likelihood of the implicit reward \(\beta\log(\pi_\theta/\pi_{\mathrm{ref}})\) on fixed pairs; it reaches the tilt only under the conditions of [Section E4.3](#ext-sequences-4) |
| Iterative DPO, when each round's reference is the previous policy ([Section E4.3](#ext-sequences-4)) | As DPO, with pairs refreshed from the current policy and labeled by a judge | \(\beta D_{\mathrm{KL}}(\pi\Vert\pi_k)\), so \(\eta_k=\beta\) | None | As DPO; each round solved exactly gives \(\pi_{k+1}\propto\pi_ke^{r/\beta}\) |
| GRPO and DAPO ([Section E5.1](#ext-sequences-3), [Section E5.2](#sec-erlvr-1)) | Group-relative score of a verifier or reward-model utility; no critic | Ratio clipping (DAPO: decoupled bounds) | GRPO: \(\beta\) times the k3 penalty to the frozen reference, whose expected gradient is that of the reference-to-actor KL \(D_{\mathrm{KL}}(\pi_{\mathrm{ref}}\Vert\pi_\theta)\) ([Proposition E5.3](#prop-e3-8)). DAPO: \(\beta=0\), no anchor | First-order epochs on the clipped tokenwise surrogate |
| Kimi k1.5 ([Section E5.1](#ext-sequences-3); [Kimi Team, 2025](#ref-kimi-2025)) | Outcome reward \(r\) of the complete output; mean sampled reward as baseline, no value network | \(\tau D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\theta_k})\) to the current iterate, so \(\eta_k=\tau\) | None | Squared-error regression on the log ratio of the tilt \(\pi_{\theta_k}e^{r/\tau}/Z\), on samples from \(\pi_{\theta_k}\) |
| Best-of-n and rejection-sampling fine-tuning ([Section E5.4](#ext-sequences-5)) | Best-of-n: log reward quantile \(\log G_x(r)\) (continuous rewards). Fine-tuning: the verifier's 0/1 verdict | Best-of-n: none. Fine-tuning: the tilt of the current policy \(\pi_k\), with the indicator utility in the limit \(\eta_k\to0\), which conditions \(\pi_k\) on success | Best-of-n: \(\beta=1/(n-1)\) to \(\pi_{\mathrm{ref}}\) ([Proposition E5.6](#prop-e3-14)). Fine-tuning: none | Best-of-n: none, sampling at inference. Fine-tuning: maximum likelihood on the accepted samples, a target-to-actor KL |
| AlphaZero ([Section E3.3](#ext-models-3)) | Search value \(\bar Q(s,\cdot)\) backed up through the tree | Reversed direction: \(\lambda_ND_{\mathrm{KL}}(P_\theta\Vert q)\) to the network prior, with \(\lambda_N\) tending to zero as simulations accumulate; the visit distribution approximately solves this problem ([Remark E3.2](#rem-e2-2), [Theory 8.3](#theory-8-5)) | None | Target-to-actor KL: cross-entropy of the network to the search policy on self-play positions |
| GFlowNet trained by Ent-PPO ([Section E8.5](#extension-gflownets-5); [Zykova-Myzina et al., 2026](#ref-zykova-2026)) | Soft advantage of the control problem of [Section E8.4](#extension-gflownets-4) at unit temperature, with \(P_B\) fixed; GAE from a learned value network | \(D_{\mathrm{KL}}(\pi_\theta\Vert\pi_k)\) at unit weight, which the unit-temperature soft step produces; ratio clipping limits the step, as in PPO, without a bound | None beyond the entropy absorbed in the KL | First-order epochs on the clipped surrogate |

Three kinds of method depart from [Eq. (8.1)](#eq-8-9), and a fourth sets one of its terms to zero.

- **KL direction.** TRPO's budget reverses PMD's KL argument order. So does AlphaZero's search, whose visit distribution approximately solves the old-to-new problem of [Theory 8.3](#theory-8-5), a rational reweighting rather than an exponential tilt ([Remark E3.2](#rem-e2-2)). GRPO's k3 penalty has the value of the actor-to-reference KL but the gradient of the reference-to-actor KL ([Proposition E5.3](#prop-e3-8)), so in effect its regularizer is reversed too.
- **Constrained projection.** MPO's M-step, [Eq. (8.7)](#eq-new-mpo-mstep), fits under an old-to-new KL budget, TRPO's trust region ([Section 6.4](#sec-6-4)) applied to the projection line, which [Eq. (8.1)](#eq-8-9) leaves unconstrained.
- **Clipping.** The clipped PPO objective has no KL term (the adaptive-KL variant of [Section 6.5](#sec-6-5) adds one, in TRPO's old-to-new direction \(D_{\mathrm{KL}}(\pi_k\Vert\pi_\theta)\)): clipping the ratio is a heuristic stand-in for the proximal term, so PPO approximates a PMD step only in the sense that it discourages large moves away from \(\pi_k\), with no bound. PPO-based RLHF, GRPO and DAPO inherit this. Ent-PPO keeps the unit-weight KL of its soft step and adds PPO's clipping to limit the step.
- **No anchor.** DAPO sets \(\beta=0\), so no fixed reference holds the policy and it can drift like PPO ([Section E5.1](#ext-sequences-3)).

Two main-line families are not rows. DDPG and TD3 are the SAC row at \(\alpha_{\mathrm{ent}}\to0\): a greedy target projected onto deterministic actors by ascending the critic ([Proposition 7.4](#prop-7-4), [Eq. (7.7)](#eq-new-reparam)). REINFORCE and A2C ([Chapter 5](#sec-5)) take one gradient step on the expected advantage with no KL term, a Euclidean rather than KL proximal step in parameter space.

**Key takeaways**

- Nearly every improvement rule of Chapters 2–8, and the extension methods in the table of [Section 8.5](#sec-8-5), is a choice of the ingredients of one generic step, [Eq. (8.1)](#eq-8-9) (a utility, a proximal weight, a fixed-reference regularizer, and a projection), or an approximation of one. The main departures are three. TRPO, AlphaZero and (through its k3 gradient) GRPO reverse the KL direction. MPO adds a trust region to the projection. PPO, PPO-based RLHF, GRPO and DAPO clip the ratio in place of a proximal KL term, whereas Ent-PPO keeps its unit-weight KL and adds clipping.
- Maximizing expected action value under a KL penalty to the old policy gives the exponential tilt of the old policy by \(Q/\eta_k\), with policy iteration as the \(\eta_k\to0\) limit and, with exact action values, monotone improvement. Penalizing the old-to-new KL (TRPO's direction) gives a rational reweighting instead.
- A proximal KL term anchored at \(\pi_k\) limits a step without changing the optimum; a regularizer anchored at a fixed reference changes the objective and keeps the optimum within KL \((\sup_aQ-\mathbb E_{\pi_{\mathrm{ref}}}Q)/\beta\) of the reference ([Proposition 8.6](#bounded-drift)).
- The realized one-step improvement equals the ideal improvement plus the change due to fitting, so fitting error can consume the margin. On Example B at \(\alpha_{\mathrm{ent}}=0.1\), a single truncated Gaussian fitted by reverse KL keeps the return but loses a mode, and one fitted by forward KL loses return (numerical fits).
- Target-to-actor KL is weighted maximum likelihood, and a Gaussian fit to weighted candidates is moment matching. On Example B the mode of the fitted Gaussian sits at the worst candidate, whereas a two-component mixture can hold both peaks. A zero-mean squashed Gaussian with its modes at \(\pm1\) has only a 1.3% dip between them, so it cannot form two sharp peaks there ([Theory 8.8](#theory-7-7)).
- The policy family fixes what the optimizer can use: ratios (TRPO, PPO), densities and reparameterization (SAC), weighted likelihood (MPO, AWR), or critic action gradients (DDPG, TD3).
- MPO tilts sampled candidates under one KL budget, then fits the actor by weighted maximum likelihood under a second, which slows the covariance collapse of the fit. AWR weights recorded actions by \(\exp(\widehat A/\eta)\), and its target adds no new actions.
- Each guarantee behind these rules assumes exact action values, tabular policies, or statewise improvement; [Chapter 9](#sec-10) collects which survive sampled data, fitted functions and off-policy reuse.

**Further reading**

- [Geist et al., 2019](#ref-geist-2019): regularized MDPs, a unified treatment of entropy- and KL-regularized Bellman operators, including the distinction between proximal and regularizing KL terms used in [Definition 8.5](#def-8-7).
- [Tomar et al., 2022](#ref-tomar-2022): mirror descent policy optimization, which puts the KL-proximal PMD step into a TRPO/PPO-style implementation with function approximation.
- [Abdolmaleki et al., 2018a](#ref-abdolmaleki-2018a): MPO, with the E-step (KL-constrained tilt) and the M-step (weighted maximum-likelihood projection) under separate budgets.
- [Peng et al., 2019](#ref-peng-2019): AWR, advantage-weighted supervised regression as a simple, scalable off-policy improvement step.

<div style="break-before: page"></div>

<a id="part-6"></a>
<a id="part-5"></a>
<a id="sec-9"></a>

## Synthesis

[Chapter 9](#sec-10) compares the methods of the preceding chapters and of the extensions.

<a id="sec-10"></a>

### 9. Guarantees, lineage, and design space

[Section 9.1](#sec-10-1) states what the theory guarantees and which assumption practice gives up, [Section 9.2](#sec-10-2) draws the lineage that connects the methods, and [Section 9.3](#sec-10-3) tabulates the data regimes and places the methods in a design-space table whose columns follow the stages of the common loop. The question this chapter takes up from Chapters 2–8 is which guarantees survive the combination of sampled data, function approximation, and off-policy reuse that deep RL uses in practice. None of the guarantees listed in [Section 9.1](#sec-10-1) covers all three.

<div class="guide">

**In this chapter**

- What can be proved for each family of methods, and which assumption does practice give up?
- Which method repaired which predecessor's failure?
- Which data regime does each method use, and which design choices are coupled?
- How should a combination of choices that no method occupies be checked before it is trusted as a design?

**Prerequisites:** the results summarized in [Section 9.1](#sec-10-1) (Sections [2.4](#sec-2-4)–[2.5](#sec-2-5), [3.3](#sec-3-3), [4.1](#sec-4-1-3), [5.1](#sec-5-1-3), [6.2](#sec-6-2)–[6.4](#sec-6-4), [7.3](#sec-7-3) and [8.1](#sec-8-2), with [Eq. (8.1)](#eq-8-9) and [Section 8.5](#sec-8-5)); the method cards of Chapters 3–8, for Sections [9.2](#sec-10-2)–[9.3](#sec-10-3); [Section 3.4](#sec-3-4) (data reuse), [Section 7.2](#sec-7-2) (critic exploitation) and [Section 8.2](#sec-8-6) (policy families), for [Section 9.3](#sec-10-3); [Appendix C.1](#appendix-c-1) and [C.4](#sec-9-5), for the last question. Table entries and figure nodes for methods from Extensions E1–E8 refer to material developed only there; skim them on a first pass and return after reading the extension. **Loop stages:** none introduced; [Section 9.3](#sec-10-3) records the choices of the methods it tabulates at all five stages.

</div>

<a id="sec-10-1"></a>

#### 9.1 What the theory guarantees

The first three rows concern value estimation and the rest policy improvement. The last column names the assumption that practical deep RL gives up, which is where each guarantee stops applying. Practical stabilizers have no row. Replay and delayed targets ([Section 4.2](#sec-4-2)), clipping ([Section 6.5](#sec-6-5)), and the twin-critic minimum ([Section 7.2](#sec-7-2)) each address a named failure mode, but none supplies a general convergence guarantee. Further results are stated where the methods are developed: the deterministic policy-gradient theorem ([Proposition 7.1](#prop-7-1)) and, in the extensions, the distributional contraction results ([Theory E1.2](#theory-e1-2)), the in-support expectile statement behind IQL ([Theory E2.2](#theory-9-7)), the exponential wait of uniform random behavior on a chain ([Theory E2.3](#theory-9-8)), and the simulation lemma for model error ([Theory E3.1](#theory-e2-1)).

| Result | Assumptions | Statement | What practice gives up |
|---|---|---|---|
| Bellman contraction ([Section 2.4](#sec-2-4)) | Bounded rewards, \(\gamma<1\), exact expectations | \(\mathcal T^\pi\) and \(\mathcal T^*\) are \(\gamma\)-contractions in the sup-norm ([Eq. (2.5)](#eq-2-4)); unique fixed points \(V^\pi\), \(V^*\); error after \(k\) sweeps at most \(\gamma^k\) times the initial error | Exact expectations (replaced by samples) and tables (replaced by fitted functions) |
| Tabular Q-learning ([Section 3.3](#sec-3-3)) | Finite MDP, \(\gamma<1\), bounded rewards; every pair updated infinitely often, with \(\sum_u\alpha_u(s,a)=\infty\) and \(\sum_u\alpha_u(s,a)^2<\infty\) for every pair | \(\widehat Q_k\to Q^*\) almost surely | Tables and unlimited visitation; the [maximization bias](#maximization-bias) vanishes asymptotically in the tabular case but persists with finite data |
| Linear TD ([Section 4.1](#sec-4-1-3), [Appendix B.1](#appendix-b-1-projected)) | On-policy stationary sampling in an ergodic chain; linearly independent features; nonincreasing Robbins–Monro steps fixed in advance | Converges to the projected fixed point ([Eq. (4.2)](#eq-4-2)) with the error bound [Eq. (4.3)](#eq-4-3) | On-policy sampling (replay and greedy targets) and linearity; off-policy linear TD can diverge |
| Policy improvement ([Section 2.5](#sec-2-5); soft version [Section 7.3](#sec-7-3)) | Exact \(Q^\pi\) (soft version: exact soft \(Q^\pi\) and the condition of [Proposition 7.5](#prop-7-5)); the new policy satisfies \(\mathbb E_{\pi'}[Q^\pi(s,\cdot)]\ge V^\pi(s)\) at every state | \(V^{\pi'}\ge V^\pi\) at every state ([Proposition 2.12](#prop-2-9); soft: [Proposition 7.5](#prop-7-5)) | Exact evaluation (a critic replaces \(Q^\pi\)) and statewise improvement (an actor fitted on average over states may violate it); [Appendix B.6](#appendix-b-6) bounds the resulting loss |
| Policy-gradient theorem ([Section 5.1](#sec-5-1-3)) | \(\gamma<1\); differentiable policy with parameter-independent support; derivatives and expectations interchange | The gradient of the objective is \(1/(1-\gamma)\) times the expectation of \(Q^{\pi_\theta}\) times the score \(\nabla_\theta\log\pi_\theta\) under the discounted occupancy and the policy ([Eq. (5.2)](#eq-5-2)) | Exact \(Q^\pi\), replaced by returns or a critic, and usually the discounted-occupancy state weighting (the [state-weighting convention](#state-weighting-convention)); the identity gives no global convergence for a nonconvex parameterization |
| Performance difference and TRPO bound ([Section 6.2](#sec-6-2), [Section 6.4](#sec-6-4)) | Bounded advantages, \(A_{\max}:=\max_{s,a}\lvert A^\pi(s,a)\rvert\) | \(J(\pi')-J(\pi)\) is the expected discounted sum of \(A^\pi\) under \(\pi'\) ([Eq. (6.3)](#eq-6-3)); \(J(\pi')\) is at least the surrogate minus a penalty proportional to \(\gamma A_{\max}/(1-\gamma)^2\) times the maximal KL ([Eq. (6.6)](#eq-6-6)) | Sampled advantages, average rather than worst-case KL, and step sizes far larger than the bound allows |
| Policy mirror descent ([Section 8.1](#sec-8-2); the tabular natural policy gradient, [Section 6.3](#sec-6-3), is the same step) | Tabular policies, exact \(Q^{\pi_k}\), full-support \(\pi_0\) | Constant step: suboptimality \(O(1/k)\), with constants depending on \(1/(1-\gamma)\) and \(\log\lvert\mathcal A\rvert\) for a uniform \(\pi_0\) (in general on \(D_{\mathrm{KL}}(\pi^*\,\Vert\,\pi_0)\)), but not on the number of states. Geometrically growing steps \(1/\eta_k\): linear convergence, at rate \(\gamma\) in the most favorable case | Exact action values and exact (tabular) projection; [Eq. (8.1)](#eq-8-9) replaces them by estimated utilities, regularizers, and fitted policies |

<a id="sec-10-2"></a>

#### 9.2 Lineage of the methods

The lineage is drawn as eight small figures, one per family: value-based control ([Figure 9.1](#fig-10-1)), policy gradients and trust regions ([Figure 9.2](#fig-10-1a)), continuous actor–critic methods ([Figure 9.3](#fig-10-1b)), distribution fitting and offline RL ([Figure 9.4](#fig-10-2)), models and planning ([Figure 9.5](#fig-10-2b)), sequence policies ([Figure 9.6](#fig-10-2a)), generative actors ([Figure 9.7](#fig-10-2c)), and GFlowNets ([Figure 9.8](#fig-10-2d)). An arrow means that the later method builds on the earlier one, usually by repairing one of its failures. A dotted arrow marks a borrowed component. Where a method has a card, the card names the failure. A node that appears in several figures is drawn in each, and the caption names the figure where it belongs.

<a id="fig-10-1"></a>

<div class="figure compact roomy">

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 18, "padding": 6}, "themeVariables": {"fontSize": "13px", "fontFamily": "New Computer Modern, serif"}}}%%
flowchart TB
    DP["Dynamic programming (1957)"] --> TDL["TD learning (1988)"]
    TDL --> QL["Q-learning (1989)"]
    TDL --> SARSA["SARSA (1994)"]
    QL --> FQI["Fitted Q-iteration (2005)"]
    QL --> DQL["Double Q-learning (2010)"]
    FQI --> DQN["DQN (2013–15)"]
    DQN --> DDQN["Double DQN (2016)"]
    DQL --> DDQN
    DQN --> C51["C51 (2017)"]
    C51 --> QR["QR-DQN (2018)"]
    DDQN --> RB["Rainbow (2018)"]
    C51 --> RB
```

**Figure 9.1 (Lineage of value-based control).** Double DQN combines DQN with the decoupled selection and evaluation of double Q-learning ([Section 4.3](#sec-4-3)); Rainbow combines Double DQN, C51's categorical distributional loss, and further DQN extensions.

</div>

<a id="fig-10-1a"></a>

<div class="figure compact">

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 18, "padding": 6}, "themeVariables": {"fontSize": "13px", "fontFamily": "New Computer Modern, serif"}}}%%
flowchart TB
    RF["REINFORCE (1992)"] --> PGT["PG theorem (2000)"]
    AC["Actor–critic (1983)"] --> PGT
    PGT --> NPG["Natural PG (2001)"]
    NPG --> TRPO["TRPO (2015)"]
    CPI["Conservative policy iteration (2002)"] --> TRPO
    TRPO --> PPO["PPO (2017)"]
    AC --> GAE["GAE (2016)"]
    RF --> GAE
    GAE -.->|"advantages"| PPO
    NPG --> PMD["Policy mirror descent analyses (2021–23)"]
```

**Figure 9.2 (Lineage of policy-gradient and trust-region methods).** GAE supplies the advantage estimator that PPO uses. The policy-mirror-descent node marks the convergence analyses of [Section 8.1](#sec-8-2), which grew out of the natural gradient; the step itself unifies earlier methods ([Section 8.5](#sec-8-5)), but an arrow leaves the node only for a method that names the step as its basis, such as Kimi k1.5 in [Figure 9.6](#fig-10-2a).

</div>

<a id="fig-10-1b"></a>

<div class="figure compact">

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 18, "padding": 6}, "themeVariables": {"fontSize": "13px", "fontFamily": "New Computer Modern, serif"}}}%%
flowchart TB
    DPG["DPG theorem (2014)"] --> DDPG["DDPG (2016)"]
    DQN["DQN (2013–15)"] -->|"continuous actions"| DDPG
    DDPG --> TD3["TD3 (2018)"]
    MAXENT["MaxEnt RL (2008)"] --> SQL["Soft Q-learning (2017)"]
    SQL --> SAC["SAC (2018)"]
    TD3 -->|"learns the action spread"| SAC
```

**Figure 9.3 (Lineage of continuous actor–critic methods).** Two lines meet in SAC: the deterministic pathwise line DPG → DDPG → TD3, which inherits DQN's replay and target network, and the maximum-entropy line through soft Q-learning. SAC repairs TD3's hand-set action spread and keeps its clipped double Q. The DQN node repeats the one in [Figure 9.1](#fig-10-1), so that the link into DDPG stays within its figure.

</div>

<a id="fig-10-2"></a>

<div class="figure compact">

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 18, "padding": 6}, "themeVariables": {"fontSize": "13px", "fontFamily": "New Computer Modern, serif"}}}%%
flowchart LR
    FQI["Fitted Q-iteration (2005)"] --> BCQ["BCQ (2019)<br/>support constraint"]
    FQI --> BEAR["BEAR (2019)<br/>support constraint"]
    FQI --> TD3BC["TD3+BC (2021)<br/>support constraint"]
    TD3["TD3 (2018)"] -.->|"actor and critic updates"| TD3BC
    FQI --> CQL["CQL (2020)<br/>pessimism"]
    FQI --> IQL["IQL (2022)<br/>in-sample backup"]
    BCQ --> IQL
    BEAR --> IQL
    CQL --> IQL
    RWR["RWR (2007)"] --> AWR["AWR (2019)"]
    AWR -.->|"weighted extraction"| IQL
    REPS["REPS (2010)"] --> MPO["MPO (2018)"]
```

**Figure 9.4 (Lineage of distribution-fitting and offline methods).** The offline methods fan out from fitted Q-iteration, because each repairs the same failure, extrapolation to unsupported actions ([Extension E2](#ext-offline)), by a different mechanism. IQL then repairs a failure that BCQ, BEAR and CQL share: they still query or penalize the critic at unseen actions. The fitted Q-iteration node repeats the one in [Figure 9.1](#fig-10-1), and the TD3 node the one in [Figure 9.3](#fig-10-1b); TD3+BC adds a behavior-cloning term to TD3. RWR is reward-weighted regression, the predecessor of AWR ([Section 8.4](#sec-8-4)).

</div>

<a id="fig-10-2b"></a>

<div class="figure compact">

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 18, "padding": 6}, "themeVariables": {"fontSize": "13px", "fontFamily": "New Computer Modern, serif"}}}%%
flowchart TB
    DYNA["Dyna (1991)"] --> MBPO["MBPO (2019)"]
    PILCO["PILCO (2011)"] --> PETS["PETS (2018)"] --> MBPO
    WMOD["World models (2018)"] --> PLANET["PlaNet (2019)"] --> DREAM["Dreamer (2020–23)"]
    UCT["UCT (2006)"] --> AG["AlphaGo (2016)"] --> AZ["AlphaZero (2017–18)"] --> MZ["MuZero (2020)"]
```

**Figure 9.5 (Lineage of model-based and planning methods).** The chains are Dyna and the probabilistic-model methods PILCO, PETS and MBPO, learned latent models (world models to Dreamer), and tree search (UCT to MuZero). Along the chains the model enters in the three ways compared in [Section E3.2](#ext-models-2): imagined transitions in a model-free learner's replay (Dyna, MBPO), planning at decision time (PETS, PlaNet, and tree search from UCT to MuZero), and gradients through a learned model (PILCO, DreamerV1). DreamerV3 keeps the imagined latent rollouts but uses score-function gradients ([Section E3.4](#ext-models-4)).

</div>

<a id="fig-10-2a"></a>

<div class="figure tall">

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 18, "padding": 6}, "themeVariables": {"fontSize": "13px", "fontFamily": "New Computer Modern, serif"}}}%%
flowchart LR
    RLHF["RLHF (2017–22)"] --> DPO["DPO (2023)"]
    DPO --> DPOV["IPO, KTO, SimPO (2024)"]
    DPO --> ODPO["Online DPO (2024)"]
    RLHF --> RLOO["RLOO (2024)"]
    RLHF --> GRPO["GRPO (2024)"]
    GRPO --> DAPO["DAPO, Dr. GRPO (2025)"]
    GRPO --> GSPO["GSPO, CISPO (2025)"]
    RLHF --> TBA["TBA (2025)"]
    GRPO --> FLRL["FlowRL (2026)"]
    RLHF --> KIMI["Kimi k1.5 (2025)"]
    RLHF --> VB["OREO, TBRM, KLQ, Q# (2025)"]
    PPO["PPO (2017)"] -->|"drops the critic"| GRPO
    PMD["Policy mirror descent analyses (2021–23)"] -.->|"KL to the current iterate"| KIMI
    SQL["Soft Q-learning (2017)"] -.->|"soft action values"| VB
    TB["Trajectory balance (2022)"] -.->|"off-policy TB loss"| TBA
    TB -.->|"TB loss"| FLRL
```

**Figure 9.6 (Lineage of sequence-policy methods).** The PPO and policy-mirror-descent nodes repeat those of [Figure 9.2](#fig-10-1a), Soft Q-learning that of [Figure 9.3](#fig-10-1b), and trajectory balance that of [Figure 9.8](#fig-10-2d). DPO's descendants change its loss or its data ([Section E4.3](#ext-sequences-4)); GRPO's change its normalization, ratio, or clipping ([Section E5.2](#sec-erlvr-1)), or, as FlowRL does, replace reward maximization by a trajectory-balance fit ([Section E8.5](#extension-gflownets-5)), a loss that TBA applies to asynchronous replay ([Section E5.3](#sec-erlvr-2)). The value-based methods ([Section E4.3](#ext-sequences-4)) learn a soft Q-function instead of using a policy gradient.

</div>

<a id="fig-10-2c"></a>

<div class="figure">

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 18, "padding": 6}, "themeVariables": {"fontSize": "13px", "fontFamily": "New Computer Modern, serif"}}}%%
flowchart LR
    CHUNK["ACT, Diffusion Policy (2023)"] --> QC["Q-chunking (2025)"]
    CHUNK --> PGR["DPPO, ReinFlow, πRL, FPO (2025–26)"]
    CHUNK --> DSRL["DSRL (2025)"]
    FM["Flow matching (2023)"] --> PGR
    FM --> EWFM["Energy-weighted flow matching (2025)"]
    FM --> FQL["Flow Q-learning (2025)"]
    DQL["Diffusion-QL (2023)"] --> FQL
    PPO["PPO (2017)"] -.->|"clipped surrogate"| PGR
    AWR["AWR (2019)"] -.->|"exponential weights"| EWFM
    DDPG["DDPG (2016)"] -.->|"critic action gradient"| QSM["Q-score matching (2024)"]
    SAC["SAC (2018)"] -.->|"soft target"| MAXD["DPMD, MaxEntDP (2025)"]
    PMD["Policy mirror descent analyses (2021–23)"] -.->|"mirror-descent tilt"| MAXD
```

**Figure 9.7 (Lineage of generative-actor methods).** The figure covers action chunks ([Extension E6](#extension-robotics)) and flow and diffusion policies ([Extension E7](#extension-flow)). FPO is flow policy optimization, DPMD diffusion policy mirror descent, and MaxEntDP the maximum-entropy diffusion policy. The PPO and policy-mirror-descent nodes repeat those of [Figure 9.2](#fig-10-1a), the DDPG and SAC nodes those of [Figure 9.3](#fig-10-1b), and the AWR node that of [Figure 9.4](#fig-10-2). Grouped nodes collect methods of one kind ([Section E7.3](#extension-flow-4)): policy gradients through the denoising chain or with a likelihood-free ratio (DPPO, ReinFlow, πRL, FPO), and diffusion actors fitted online to maximum-entropy or mirror-descent targets (DPMD, MaxEntDP). Q-score matching borrows the critic action gradient of the pathwise route.

</div>

<a id="fig-10-2d"></a>

<div class="figure">

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 18, "padding": 6}, "themeVariables": {"fontSize": "13px", "fontFamily": "New Computer Modern, serif"}}}%%
flowchart LR
    GFN["GFlowNets (2021)"] --> TBL["Trajectory balance (2022)"]
    GFN --> SRL["GFlowNets as soft RL (2024)"]
    GFN --> NIU["Policy-gradient GFlowNets (2024)"]
    GFN --> LMG["GFlowNet fine-tuning of language models (2024)"]
    TBL --> RTB["Relative trajectory balance (2024)"]
    SRL --> ENT["Ent-PPO (2026)"]
    NIU --> ENT
    MAXENT["MaxEnt RL (2008)"] -.->|"soft values"| SRL
    PPO["PPO (2017)"] -.->|"clipped surrogate"| ENT
```

**Figure 9.8 (Lineage of GFlowNet methods).** The methods are those of [Extension E8](#extension-gflownets). The PPO node repeats that of [Figure 9.2](#fig-10-1a) and the MaxEnt RL node that of [Figure 9.3](#fig-10-1b). Relative trajectory balance fits a reward-tilted diffusion prior ([Section E7.3](#extension-flow-4)); trajectory balance also enters the sequence-policy methods FlowRL and TBA of [Figure 9.6](#fig-10-2a).

</div>

<a id="sec-10-3"></a>

#### 9.3 The design space

<a id="data-regimes"></a>

**Data regimes.** The first choice every method makes is where its data come from. The table places representative methods of every chapter and extension in a data regime and states what its reuse requires, naming the routes of [Proposition 3.8](#prop-9-2) in [Section 3.4](#sec-3-4) where they apply: (a) the action-level importance ratio, (b) a target conditioned on the stored action, and (c) a query at an action the data did not store.

| Regime | Methods in these notes | What reuse requires | Characteristic failure |
|---|---|---|---|
| On-policy, single use | TD and SARSA ([3.2](#sec-3-2), [3.3](#sec-3-3)); REINFORCE and actor–critic ([5.2](#sec-5-2), [5.3](#sec-5-3)); GAE ([5.4](#sec-5-4)); NPG and TRPO ([6.3](#sec-6-3), [6.4](#sec-6-4)); GRPO with one gradient step per batch ([E5.1](#ext-sequences-3)) | Only sampling from the current policy for the gradient at \(\theta_k\): no ratio and no coverage condition | Sample inefficiency; one oversized step leaves the region where the batch is representative ([Chapter 6](#sec-6)) |
| On-policy, several epochs | PPO ([6.5](#sec-6-5)); GRPO with several gradient steps per batch ([E5.1](#ext-sequences-3)) | Action ratios \(\pi_\theta/\pi_k\) to the collection policy (route (a)); clipping removes the incentive to push them beyond \(1\pm\epsilon_{\mathrm{clip}}\), but drift is monitored, not bounded ([Appendix C.3](#appendix-c-3)) | Ratios drift from one, and stored advantages and state visitation go stale, so further epochs add bias without adding evidence |
| Off-policy replay (Q-learning, [3.3](#sec-3-3), is the unbuffered case) | DQN and Double DQN ([4.2](#sec-4-2), [4.3](#sec-4-3)); DDPG, TD3, SAC ([7.1](#sec-7-1)–[7.3](#sec-7-3)); MPO ([8.3](#sec-8-3)); AWR ([8.4](#sec-8-4)); C51 and QR-DQN ([E1](#extension-distributional)) | Updates by route (b), with a buffer that covers the actions where critics and actors are queried (route (c)) | Extrapolation at unstored actions; the deadly triad ([Section 4.1](#sec-4-1-3)); actors that exploit critic error ([Section 7.2](#sec-7-2)) |
| Fixed dataset (offline) | FQI ([4.1](#sec-4-1)); AWR on recorded data ([8.4](#sec-8-4)); IQL ([E2.2](#sec-9-3)); the strategies of [E2.1](#sec-9-2); DPO ([E4.3](#ext-sequences-4)); action chunking and weighted flow matching on demonstrations or a fixed dataset ([E6](#extension-robotics), [E7](#extension-flow)) | As for replay, but gaps can never be filled by interaction, so improvement must stay inside what the data support | The policy prefers unsupported actions whose values are extrapolated upward ([Example 3.9](#coverage-counterexample)) |
| Model-generated (usually mixed with replayed real data) | Dreamer ([E3.4](#ext-models-4)) and MuZero ([E3.3](#ext-models-3)) with learned models; UCT and AlphaZero search with the true rules as a simulator and train on real self-play games | A learned model accurate where the policy goes; rollouts short enough to stay in states the model was trained on (with the true rules, only the search budget limits accuracy) | The policy exploits learned-model error ([Section E3.1](#ext-models-1)); errors compound with the rollout horizon |

Four notes on the table:

- **On-policy.** A regime is called on-policy here when each batch is collected by the current iterate. Later gradient steps on that batch are off-policy in the sense of [Definition 3.1](#def-3-1). PPO reweights the actions by ratios, but the states remain those of the collection policy. Iterative DPO's preference loss applies no importance correction.
- **Single use.** TRPO's line search is the one exception to "no ratio": within its single step it scores candidate parameters through ratios to the collection policy (route (a)). GRPO with one gradient step per batch has ratio one, so its clipping is inactive.
- **Fixed dataset.** Iterative DPO refreshes the preference pairs from the current policy each round, so it belongs with the on-policy rows, not here. Action chunking and weighted flow matching, used with replay, fall in the off-policy replay row.
- **GFlowNets.** GFlowNets ([E8](#extension-gflownets)) trained by balance losses sample trajectories on-policy or off-policy, and fall in the first or third row accordingly; Ent-PPO ([E8.5](#extension-gflownets-5)) reuses each on-policy batch for several clipped epochs, as PPO does, and falls in the second.

**Design space.** The methods are also points in a space of coupled choices, the columns of the table below. After the method name, the first three columns regroup the stages of the [common loop](#common-loop) other than data: the evaluator and its stabilizer (evaluation information, and the stability mechanism of the critic); the actor update path (the improvement rule, and representation and fitting); and policy step control (the stability mechanism of the actor). The data-generating distribution, the remaining stage, is the regime table above. The last column records the objective each method optimizes.

Two further choices, the policy family ([Section 8.2](#sec-8-6)) and whether a model is learned ([Extension E3](#ext-models)), constrain the actor path. The last five rows (IQL and the four below it) come from extensions. Extensions [E1](#extension-distributional), [E6](#extension-robotics), [E7](#extension-flow), and [E8](#extension-gflownets) have no rows.

| Method | Evaluator and its stabilizer | Actor update path | Policy step control | Objective |
|---|---|---|---|---|
| Q-learning ([Section 3.3](#sec-3-3)) | Tabular Q with a greedy bootstrap | Implicit: maximize over Q | None: no explicit policy | Expected return |
| DQN ([Section 4.2](#sec-4-2)) | Bootstrapped Q-critic with a delayed target network | Implicit: maximize over Q | None: no explicit policy | Expected return |
| Double DQN ([Section 4.3](#sec-4-3)) | As DQN; online network selects, target network evaluates | Implicit: maximize over Q | None: no explicit policy | Expected return |
| REINFORCE / actor–critic ([Sections 5.2](#sec-5-2)–[5.3](#sec-5-3)) | None (REINFORCE), a V baseline, or a bootstrapped V-critic (actor–critic, TD error) | Score function | Step size only | Expected return |
| NPG ([Section 6.3](#sec-6-3)) | Return or GAE advantages | Score function, Fisher-preconditioned | Step size or quadratic-model KL radius; no line search | Expected return |
| TRPO ([Section 6.4](#sec-6-4)) | Return or GAE advantages with a V-critic (the 2015 paper used Monte Carlo returns) | Score function | Average-KL budget: natural-gradient step with a backtracking line search on the exact batch-average KL and the surrogate | Expected return |
| PPO ([Section 6.5](#sec-6-5)) | V-critic with GAE | Score function | Ratio clipping | Expected return, optional entropy bonus |
| DDPG / TD3 ([Sections 7.1](#sec-7-1)–[7.2](#sec-7-2)) | Q-critic(s) with delayed targets | Pathwise through the critic | None; TD3 delays actor updates | Expected return |
| SAC ([Section 7.3](#sec-7-3)) | Two soft Q-critics with delayed targets | Reparameterized, through the critic | None | Reward plus entropy |
| MPO ([Section 8.3](#sec-8-3)) | Q-critic on Expected-SARSA (one-step Retrace) targets, delayed target network | Weighted likelihood on a tilted target | Improvement and projection KL budgets | Expected return |
| AWR ([Section 8.4](#sec-8-4)) | Return-based baseline | Weighted likelihood on recorded actions | Temperature \(\eta\) (KL penalty toward behavior); no actor constraint | Expected return |
| IQL ([Section E2.2](#sec-9-3)) | Q-critic with delayed target; expectile \(V\) over dataset actions | Weighted likelihood on recorded actions | Temperature \(\eta\); expectile level \(\tau_{\mathrm{exp}}\) sets how far the backup moves toward the best supported action | Expected return |
| Dreamer ([Section E3.4](#ext-models-4)) | Critic on imagined \(\lambda\)-returns; slow critic copy as target (V2) or regularizer (V3) | Pathwise through the learned model or score function, depending on the version | None | Expected return, with an entropy bonus in the actor loss (V2 onward) |
| AlphaZero / MuZero ([Section E3.3](#ext-models-3)) | Value head on game outcomes (MuZero on Atari: \(n\)-step values bootstrapped from the search value) | Likelihood fit to the search policy | Reversed-KL proximal term to the network prior inside the search target, weight \(\lambda_N\) tending to zero as the simulation count grows ([Remark E3.2](#rem-e2-2)); \(\tau_{\mathrm{visit}}\) sharpens the target | Game outcome (MuZero on Atari: discounted return) |
| GRPO ([Section E5.1](#ext-sequences-3)) | None: group-relative baseline | Score function, tokenwise | Ratio clipping (inactive with one gradient step per batch) | Verifier or reward-model score, with a k3 penalty toward a fixed reference in the loss, not in the reward (DAPO: \(\beta=0\)) |
| DPO ([Section E4.3](#ext-sequences-4)) | None: implicit reward | Preference likelihood | None | KL-regularized preference fit, through \(\beta\) |

The axes are coupled, so changing one choice forces others:

- **Data, actor path, and evaluator.** A score-function update is exact only on data from the current policy. Replayed data need per-action importance weights, truncated to control variance as in V-trace ([Section 3.4](#sec-9-1); [Espeholt et al., 2018](#ref-espeholt-2018)), and even then the weights correct only the action choice, not the state distribution ([Section 6.5](#sec-6-5)). Pathwise and weighted-likelihood updates use replay without action ratios but need a critic that is valid at the actions they query. A bootstrapped critic trained off-policy brings the deadly triad ([Section 4.1](#sec-4-1-3)); dropping the evaluator, as GRPO and DPO do, avoids it but needs several samples per context or comparison labels.
- **Actor path and policy family.** The actor path restricts the policy family, since each path requires particular operations from it ([Section 8.2](#sec-8-6-2)).
- **Model and actor path.** A differentiable learned model permits pathwise gradients through the dynamics as well as through a critic ([Extension E3](#ext-models)).

Combinations of column entries that no row occupies are candidate designs. Before one is trusted, audit each update with the six questions of [Appendix C.1](#appendix-c-1) (data source, frozen quantities, gradients, schedule, fitting versus evidence, remaining approximation), and compare it with existing methods under the evaluation protocol of [Appendix C.4](#sec-9-5).

**Key takeaways**

- Guarantees cover exact expectations, tabular Q-learning with unlimited visitation, linear on-policy TD, and improvement with exact action values (statewise policy improvement, the worst-case-KL TRPO bound, tabular policy mirror descent); each stops where practice uses nonlinear fitted functions, finite visitation, average-over-states objectives, or off-policy data.
- A later method usually repairs a named failure of its predecessor; dotted links mark borrowed components, such as GAE's advantages in PPO or AWR's weighted extraction in IQL.
- The data regime decides what an update may do: score-function actors are exact only on current-policy data and reuse it only through importance ratios, while pathwise and weighted-likelihood actors need a critic that is valid at the actions they query.
- A combination of choices that no row occupies is only a candidate design; it must still pass the six checks of [Appendix C.1](#appendix-c-1) and be compared with existing methods under the evaluation protocol of [Appendix C.4](#sec-9-5).

**Further reading**

- [Bertsekas and Tsitsiklis, 1996](#ref-bertsekas-1996): convergence theory for approximate dynamic programming and TD with function approximation; the source for the value-estimation rows of [Section 9.1](#sec-10-1).
- [Agarwal et al., 2021](#ref-agarwal-2021): convergence and approximation results for policy gradient and natural policy gradient; the basis of the sublinear rate in the policy mirror descent row (linear rates: [Xiao, 2022](#ref-xiao-2022); for regularized and perturbed variants, [Lan, 2023](#ref-lan-2023)).
- [Hessel et al., 2018](#ref-hessel-2018): Rainbow, an ablation study of which value-based components (double Q, replay prioritization, dueling, multistep, distributional, noisy nets) matter; evidence behind the value-based branch of [Section 9.2](#sec-10-2).

<div style="break-before: page"></div>

<a id="extensions"></a>

## Optional extensions

The eight extensions below apply the core ideas to settings that the main line leaves out. No core chapter depends on them, although [Section 8.5](#sec-8-5) and [Chapter 9](#sec-10) tabulate their methods alongside the core ones. Each can be read once the chapters it builds on are familiar. The extensions are independent of one another, except where a bullet below names another extension or section as a prerequisite (E5 and E8 build on E4, and E3 and E8 use Section E2.3), and apart from optional cross-references in their text.

- [Extension E1](#extension-distributional): distributional value representations, a critic that learns the whole return distribution (C51, QR-DQN). Builds on Chapters [2](#sec-2) and [4](#sec-4).
- [Extension E2](#ext-offline): offline RL and exploration, learning from a fixed dataset and gathering data worth learning from. Builds on Chapters [3](#sec-3), [4](#sec-4), [6](#sec-6), [7](#sec-7) and [8](#sec-8).
- [Extension E3](#ext-models): model-based RL and world models, with planning, tree search and imagined rollouts. Builds on Chapters [1](#sec-1) to [5](#sec-5), [7](#sec-7) and [8](#sec-8) and on [Section 6.2](#sec-6-2); decision-time search uses the UCB rule of [Section E2.3](#sec-9-4).
- [Extension E4](#ext-sequences): RLHF and preference optimization, with reward models and preference data for language models. Builds on Chapters [5](#sec-5), [6](#sec-6) and [8](#sec-8) and on [Section 7.3](#sec-7-3); overoptimization also uses [Theory 3.6](#maximization-bias) and [Section 7.2](#sec-7-2), and the offline limits of DPO use [Section 3.4](#sec-3-4) and [Section E2.1](#sec-9-2).
- [Extension E5](#ext-rlvr): RL with verifiable rewards, where a program checks the answer instead of a reward model. Builds on Chapters [3](#sec-3), [5](#sec-5), [6](#sec-6) and [8](#sec-8), on [Extension E4](#ext-sequences), and, for process rewards, on [Remark 2.10](#rem-2-7a); the Kimi k1.5 paragraph of E5.1 and one paragraph of E5.3 also use trajectory balance from [Section E8.3](#extension-gflownets-3).
- [Extension E6](#extension-robotics): action chunks and receding-horizon execution, where one policy query supplies several actions. Builds on Chapters [3](#sec-3), [4](#sec-4), [7](#sec-7) and [8](#sec-8); one variant of its update uses [Section E2.1](#sec-9-2).
- [Extension E7](#extension-flow): flow and diffusion policies: fitting by weighted conditional flow matching, and the routes for fine-tuning such actors with RL. Builds on Chapters [6](#sec-6) and [8](#sec-8), on [Section 7.3](#sec-7-3) and on [Example B](#example-b); its closing paragraph on GFlowNet objectives points to [Extension E8](#extension-gflownets), and its note on the support of the offline routes to [Extension E2](#ext-offline).
- [Extension E8](#extension-gflownets): GFlowNets, which sample objects in proportion to a reward. Builds on [Remark 2.10](#rem-2-7a), Sections [3.2](#sec-3-2), [5.2](#sec-5-2) and [5.4](#sec-5-4), Chapters [6](#sec-6) and [7](#sec-7), the generic step of [Chapter 8](#sec-8), and on [Extension E4](#ext-sequences); it uses the exploration of [Section E2.3](#sec-9-4).

---

<a id="extension-distributional"></a>

### Extension E1. Distributional value representations: C51 and QR-DQN

[Chapter 4](#sec-4)'s DQN regresses a critic on the expected return. This extension asks what changes when the critic learns the whole return distribution but actions are still chosen by its mean. The network's output and loss change, and the decision rule does not. [Section E3.4](#ext-models-4) reuses its classification-over-bins idea, and [Section E4.3](#ext-sequences-4) uses distributional RL for one value-based route.

<div class="guide">

**In this extension**

- What does a scalar action value discard, and what does a return distribution add?
- How do C51 and QR-DQN represent a distribution with finitely many outputs, and which loss does each minimize?
- Which contraction guarantees hold for the distributional operators, and which fail?
- What is known, and what is not, about why these methods help DQN although the greedy rule is unchanged?

**Prerequisites:** [Section 2.3](#sec-2-3), [Section 2.4](#sec-2-4) (Bellman operators, contraction), [Section 4.2](#sec-4-2) (DQN), [Section 4.4](#sec-4-4) (continuous actions); [Section 4.1](#sec-4-1-3) (projected fixed point, for the comparison with Theory E1.2). **Loop stages:** representation and fitting (a distribution output); evaluation information (the backup propagates a distribution).

</div>

> **C51 and QR-DQN** ([Bellemare et al., 2017](#ref-bellemare-2017); [Dabney et al., 2018a](#ref-dabney-2018))
>
> - **Fixes:** DQN regresses on the expected return only.
> - **Idea:** learn the return distribution through a distributional Bellman backup, with fixed atoms (C51) or fixed quantile levels (QR-DQN); act on its mean.
> - **Data:** off-policy replay
> - **Cost:** the distributional optimality operator \(\mathcal T^*\) is in general not a contraction; C51 needs a fixed support.
> - **Knobs:** number of atoms or quantiles; support range for C51; Huber threshold \(\kappa\) for QR-DQN.

**Bottleneck.** DQN and Double DQN learn a scalar action value, the expectation of a return, which compresses the whole distribution of future returns into one number. Two actions with equal means can differ in spread, multimodality, or tail risk, and a scalar target cannot represent that difference. **Distributional reinforcement learning** instead learns the distribution of the random return ([Bellemare et al., 2017](#ref-bellemare-2017)). A network must represent this distribution with finitely many outputs, and two parameterizations are standard. Both keep DQN's replay buffer and target network ([Section 4.2](#sec-4-2)) and change only the output representation and the loss.

<a id="def-e1-1"></a>

**Definition E1.1 (Return distribution and the distributional Bellman equation).** Let \(Z^\pi(s,a)\) denote the random return from \((s,a)\) under \(\pi\). Its law is the **return distribution**, and \(Q^\pi=\mathbb E[Z^\pi]\). Write \(\stackrel{D}{=}\) for equality in distribution, and let \((R,S')\) be drawn from the environment given \((s,a)\). For evaluation, \(Z^\pi\) is the fixed point of the distributional evaluation operator \((\mathcal T^\pi Z)(s,a)\stackrel{D}{=}R+\gamma Z(S',A')\) with \(A'\sim\pi(\cdot\mid S')\), the distributional counterpart of [Eq. (2.4)](#eq-new-q-operators). For control, let \(\pi_Z\) be greedy in the mean of \(Z\). That is, \(\pi_Z(\cdot\mid s')\) puts all its mass on maximizers of \(\mathbb E[Z(s',\cdot)]\), with ties broken by a fixed rule. The **distributional optimality (control) operator** \(\mathcal T^*Z:=\mathcal T^{\pi_Z}Z\) applies the evaluation operator of the policy that is greedy in the distribution it acts on, and the **distributional Bellman optimality equation** is its fixed-point equation:

\[
Z(s,a)\stackrel{D}{=}R+\gamma Z(S',A'),
\qquad
A'\sim\pi_Z(\cdot\mid S').
\]

**Design choice.** C51 recasts the scalar regression target as classification over fixed return bins ([Bellemare et al., 2017](#ref-bellemare-2017)). QR-DQN instead predicts the return at a fixed set of quantile levels ([Dabney et al., 2018a](#ref-dabney-2018)). A finite network cannot represent the Bellman target exactly, so each loss fits a projection of it. [Theory E1.2](#theory-e1-2) states which operators contract and which projection each loss realizes.

**Distances between return distributions.** For distributions with CDFs \(F\) and \(G\), the \(p\)-Wasserstein distance compares quantile functions and the Cramér distance compares CDFs:

\[
W_p(F,G):=\left(\int_0^1|F^{-1}(u)-G^{-1}(u)|^p\,du\right)^{1/p},\qquad
\ell_2(F,G):=\left(\int_{\mathbb R}\bigl(F(x)-G(x)\bigr)^2\,dx\right)^{1/2}.
\]

Only \(W_1\) and the Cramér distance matter for the two losses below. The contraction statements of [Theory E1.2](#theory-e1-2) use the supremum \(\bar d_p:=\sup_{s,a}W_p\) over state–action pairs (with \(W_\infty\) the supremum over \(u\)), and the Cramér projection, which maps a distribution to the closest one in \(\ell_2\) supported on C51's atoms.

The formulas below are for one replay item \((s,a,r,s',d)\), with the transition and update indices dropped, and \(a^*\in\arg\max_{a'}\mathbb E[Z_{\bar\phi}(s',a')]\) is the greedy action of the target network.

1. **Categorical DQN (C51)** fixes \(N=51\) atoms \(z_l=V_{\min}+(l-1)\Delta z\) with spacing \(\Delta z=(V_{\max}-V_{\min})/(N-1)\), and the network outputs the probabilities \(p_{\phi,l}(s,a)\) with which \(Z_\phi(s,a)\) takes the values \(z_l\) ([Bellemare et al., 2017](#ref-bellemare-2017)). The shifted target atoms \(\widehat z_j\), clipped to the support in the display, generally fall between grid points, so each one's mass \(p_{\bar\phi,j}(s',a^*)\) is split between its neighboring atoms in proportion to proximity:

   \[
   \begin{aligned}
   \widehat z_j&:=\operatorname{clip}\bigl(r+\gamma(1-d)z_j,\,V_{\min},\,V_{\max}\bigr),\\
   m_l&:=\sum_{j=1}^{N}\Bigl[1-\frac{|\widehat z_j-z_l|}{\Delta z}\Bigr]_0^1\,p_{\bar\phi,j}(s',a^*),\\
   L(\phi)&:=-\sum_{l=1}^{N}m_l\log p_{\phi,l}(s,a),
   \end{aligned}
   \]

   where \([\cdot]_0^1\) clips to \([0,1]\). The projected target \(m\) is held fixed (no gradient), and \(L\) is the cross-entropy to it, which equals \(D_{\mathrm{KL}}(m\,\|\,p_\phi)\) up to a term independent of \(\phi\).

2. **Quantile-regression DQN (QR-DQN)** swaps the roles: it fixes equal probabilities \(1/N\) and learns the locations, so that \(Z_\phi(s,a)\) takes each value \(q_{\phi,i}(s,a)\), \(i=1,\dots,N\), with probability \(1/N\). Here \(q_{\phi,i}\) estimates the quantile at level \(\tau_i=(i-\tfrac12)/N\) ([Dabney et al., 2018a](#ref-dabney-2018)). The expected quantile loss \(\mathbb E\bigl[|\tau-\mathbf 1\{Z<q\}|\,|Z-q|\bigr]\) has derivative \(\Pr(Z<q)-\tau\) in \(q\), which vanishes at the \(\tau\)-quantile, and the midpoint levels give the \(N\) equally weighted atoms closest to \(Z\) in 1-Wasserstein distance. The target samples \(\widehat T_j\) apply the Bellman backup to the target network's quantiles at \((s',a^*)\), and the loss sums the **quantile Huber loss** over all pairs:

   \[
   \begin{aligned}
   \widehat T_j&:=r+\gamma(1-d)\,q_{\bar\phi,j}(s',a^*),\\
   L(\phi)&=\frac1N\sum_{i=1}^{N}\sum_{j=1}^{N}\ell_{\tau_i}^{\kappa}\bigl(\widehat T_j-q_{\phi,i}(s,a)\bigr),\\
   \ell_\tau^\kappa(u)&=|\tau-\mathbf 1\{u<0\}|\,\frac{\mathcal L_\kappa(u)}{\kappa},\\
   \mathcal L_\kappa(u)&=\begin{cases}\tfrac12u^2,&|u|\le\kappa,\\ \kappa\bigl(|u|-\tfrac12\kappa\bigr),&\text{otherwise}.\end{cases}
   \end{aligned}
   \]

   [Dabney et al., 2018a](#ref-dabney-2018) report both the plain quantile loss (\(\kappa=0\)) and the Huber version with \(\kappa=1\). For \(\kappa>0\) the minimizer need not be exactly the quantile. As \(\kappa\) grows, it moves toward an expectile, the minimizer of the asymmetric squared loss of [Definition E2.1](#def-9-6), and for large \(\kappa\) the quantile Huber loss approaches a multiple of that loss. The 1-Wasserstein projection that the quantile loss realizes ([Theory E1.2](#theory-e1-2), below) is therefore guaranteed only in the limit \(\kappa\to0\). (The factor \(1/\kappa\) follows implicit quantile networks, IQN, [Dabney et al., 2018b](#ref-dabney-2018b), so that the loss tends to the plain quantile loss as \(\kappa\to0\); at \(\kappa=1\) it changes nothing.)

Both parameterizations act greedily in the mean,

\[
\mathbb E[Z_\phi(s,a)]=\sum_{l=1}^{N}z_l\,p_{\phi,l}(s,a)\ \text{(C51)},\qquad
\mathbb E[Z_\phi(s,a)]=\frac1N\sum_{i=1}^{N}q_{\phi,i}(s,a)\ \text{(QR-DQN)}.
\]

<a id="alg-e1-1"></a>

<div class="algorithm">

**Algorithm E1.1 (C51 and QR-DQN update loop)**

**Input:** an empty replay buffer \(\mathcal D\); online parameters \(\phi\), target parameters \(\bar\phi\); minibatch size \(B\); either \(N\) atoms \(z_l\) on \([V_{\min},V_{\max}]\) (C51) or \(N\) equally weighted quantiles with levels \(\tau_i\) and Huber threshold \(\kappa\) (QR-DQN); learning rate and target-refresh rule of [Algorithm 4.1](#alg-4-1).

**Output:** parameters \(\phi\) and the policy that is greedy in \(\mathbb E[Z_\phi(s,a)]\).

1. Initialize \(\bar\phi\leftarrow\phi\).
2. For \(k=0,1,\ldots\):
   1. Act with the exploratory behavior policy of [Algorithm 4.1](#alg-4-1), computed from the means \(\mathbb E[Z_\phi(s,\cdot)]\), and store \((s,a,r,s',d)\) in \(\mathcal D\).
   2. Sample: if \(\mathcal D\) holds fewer than the warm-up number of transitions of [Algorithm 4.1](#alg-4-1), skip steps 2.3–2.6 (skipped steps do not count toward the target-refresh rule); otherwise sample \(B\) transitions \((s,a,r,s',d)\) from \(\mathcal D\).
   3. For each transition, choose \(a^*\in\arg\max_{a'}\mathbb E[Z_{\bar\phi}(s',a')]\) using the target network.
   4. C51: form the target atoms \(\widehat z_j\), the projected target \(m\) (held fixed) and the cross-entropy \(L(\phi)\) of item 1 above. QR-DQN: form the target samples \(\widehat T_j\) and the quantile Huber loss \(L(\phi)\) of item 2 above.
   5. Take a gradient step on \(\phi\) with the batch mean of \(L(\phi)\).
   6. Update \(\bar\phi\) by the rule of [Algorithm 4.1](#alg-4-1).

</div>

<a id="theory-e1-2"></a>

<a id="theory-e1-3"></a>

<div class="theory">

**Theory E1.2 (Contraction and projection).**

*Setting.* Return-distribution functions on finite state and action sets with bounded rewards, compared by \(\bar d_p\) or the Cramér metric \(\bar\ell_2\) of item 3; exact operators without function approximation.

*Claim.*

1. The distributional evaluation operator \(\mathcal T^\pi\) of [Definition E1.1](#def-e1-1) is a \(\gamma\)-contraction in \(\bar d_p\) for every \(1\le p\le\infty\). The distributional optimality operator \(\mathcal T^*\) is in general not a contraction in any metric that separates distributions, because a small change of \(Z\) can switch the greedy action of \(\pi_Z\) and so replace a whole next-state distribution in \(\mathcal T^*Z=\mathcal T^{\pi_Z}Z\). The expected values still follow the ordinary Bellman optimality update and converge under the usual conditions ([Bellemare et al., 2017](#ref-bellemare-2017)).
2. A sample Wasserstein loss, \(W_p\) from the prediction to a single sampled target \(r+\gamma Z(s',a')\), has biased gradients, since its expectation is not \(W_p\) to the full target and can have a different minimizer ([Bellemare et al., 2017](#ref-bellemare-2017)). The quantile loss instead gives unbiased sample gradients for the projection \(\Pi_{W_1}\) onto \(N\) equally weighted atoms that minimizes the 1-Wasserstein distance, and \(\Pi_{W_1}\mathcal T^\pi\) is a \(\gamma\)-contraction in \(\bar d_\infty\) ([Dabney et al., 2018a](#ref-dabney-2018)).
3. C51's projection is the Cramér projection \(\Pi_C\), and \(\Pi_C\mathcal T^\pi\) is a \(\sqrt\gamma\)-contraction in the Cramér metric \(\bar\ell_2:=\sup_{s,a}\ell_2\) ([Rowland et al., 2018](#ref-rowland-2018)).

The distributions themselves need not converge when several actions are optimal, because the greedy choice among them can keep switching ([Bellemare et al., 2017](#ref-bellemare-2017)). With a unique optimal policy, they converge to \(Z^{\pi^*}\).

*Why it matters.* Items 2 and 3 have the shape of [Theory 4.2](#theory-4-2). The projected operator contracts in a metric in which \(\mathcal T^\pi\) itself contracts (\(\bar d_\infty\), and the Cramér metric, where \(\Pi_C\) is an orthogonal projection and hence a non-expansion, [Rowland et al., 2018](#ref-rowland-2018)), and the limit is a fixed point of the projected operator, not of \(\mathcal T^\pi\). With function approximation none of these guarantees transfers to the deep algorithms.

*Proof.* Item 1. On the real line, \(W_p^p(F,G)\) is also the smallest value of \(\mathbb E|X-Y|^p\) over couplings of \(X\sim F\) and \(Y\sim G\), and the quantile coupling attains it. Fix \((s,a)\). Given \((R,S',A')=(r,s',a')\), take an optimal coupling \((X_1,X_2)\) of \(Z_1(s',a')\) and \(Z_2(s',a')\) (both zero after termination); then \((r+\gamma X_1,r+\gamma X_2)\) couples the two images, and mixing over \((R,S',A')\) gives a coupling of \((\mathcal T^\pi Z_1)(s,a)\) and \((\mathcal T^\pi Z_2)(s,a)\). Hence

\[
W_p^p\bigl((\mathcal T^\pi Z_1)(s,a),(\mathcal T^\pi Z_2)(s,a)\bigr)\le\gamma^p\,\mathbb E\bigl[W_p^p(Z_1(S',A'),Z_2(S',A'))\bigr]\le\gamma^p\,\bar d_p(Z_1,Z_2)^p
\]

for \(p<\infty\). For \(p=\infty\), \(W_\infty\) is likewise the smallest essential supremum of \(|X-Y|\) over couplings, attained by the quantile coupling, and the same construction gives

\[
W_\infty\bigl((\mathcal T^\pi Z_1)(s,a),(\mathcal T^\pi Z_2)(s,a)\bigr)\le\gamma\max_{s',a'}W_\infty\bigl(Z_1(s',a'),Z_2(s',a')\bigr)\le\gamma\,\bar d_\infty(Z_1,Z_2),
\]

the maximum over the pairs reachable from \((s,a)\). Taking the supremum over \((s,a)\) gives the contraction. The other statements are not reproduced; see the cited papers.

</div>

**Choice of metric.** The metric in which a projected operator of [Theory E1.2](#theory-e1-2) contracts need not be the one the projection minimizes. For example, \(\Pi_{W_1}\) minimizes \(W_1\), yet \(\Pi_{W_1}\mathcal T^\pi\) contracts only in \(\bar d_\infty\) and is in general not even a non-expansion in \(\bar d_p\) for \(p<\infty\) ([Dabney et al., 2018a](#ref-dabney-2018)). Convergence in every \(\bar d_p\) follows from \(\bar d_p\le\bar d_\infty\). A projection that is compatible with no metric in which \(\mathcal T^\pi\) contracts need not give a contraction at all ([Remark 2.11](#rem-2-8)).

Both methods improved on DQN in Atari experiments ([Bellemare et al., 2017](#ref-bellemare-2017); [Dabney et al., 2018a](#ref-dabney-2018)), and in Rainbow's ablation the distributional loss ranked just below prioritized replay (sampling transitions with large TD errors more often) and multistep targets ([Hessel et al., 2018](#ref-hessel-2018)).

**Limits.** Since actions are still chosen by the mean, the gain cannot come from a different decision rule. [Bellemare et al., 2017](#ref-bellemare-2017) suggest that predicting the full distribution is a richer auxiliary target that shapes the shared features, but this is not fully established. [Farebrother et al., 2024](#ref-farebrother-2024) report that training value functions with categorical cross-entropy instead of regression scales better across several domains. Among their losses, HL-Gauss, which spreads each scalar target over neighboring bins with a Gaussian and so does not model the return distribution, outperforms C51 on online Atari, and they suggest that the cross-entropy loss may matter more for C51 than the distribution.

C51 requires \(V_{\min}\) and \(V_{\max}\) in advance, and returns outside that interval are clipped to the end atoms. QR-DQN needs no support bounds. The learned distribution does not direct exploration, because it describes outcome randomness under the environment and policy, not the learner's uncertainty about its value estimates, the distinction drawn in [Section E2.3](#sec-9-4). Neither representation changes the search over actions, so for continuous actions scoring a candidate by \(\mathbb E[Z_\phi(s,a)]\) still does not make the maximization over \(a\in\mathcal A\) tractable ([Section 4.4](#sec-4-4)).

Using the full distribution beyond an auxiliary target mainly means risk-sensitive control, which acts on a quantile or the conditional value at risk (CVaR), the mean return over the worst fraction of outcomes, rather than the mean.

**Key takeaways**

- The scalar action value is the mean of the return distribution; learning the distribution leaves the greedy rule untouched and changes only what the network predicts and how it is fitted.
- C51 fixes the support and learns the probabilities (cross-entropy to a projected target); QR-DQN fixes the probabilities and learns the locations (quantile Huber loss), so it needs no support bounds.
- The distributional evaluation operator is a \(\gamma\)-contraction in the supremum \(p\)-Wasserstein metric, but the distributional optimality operator \(\mathcal T^*\) is in general not a contraction; only the means are guaranteed to follow ordinary Bellman optimality.
- Neither method minimizes a sample Wasserstein loss. The quantile loss (its Huber-smoothed version only as \(\kappa\to0\)) gives unbiased sample gradients for the 1-Wasserstein projection, and C51's grid projection is the Cramér projection. Neither guarantee covers the deep algorithms with function approximation.
- The gain over DQN cannot come from a different decision rule; one proposed source, a richer auxiliary target for the shared features, is not fully established.
- The learned distribution describes outcome randomness, not the learner's uncertainty, so it does not drive exploration; using it for decisions means risk-sensitive control (quantiles, CVaR).

**Further reading**

- [Bellemare et al., 2017](#ref-bellemare-2017): argues for the central role of the return distribution, proves the Wasserstein contraction of evaluation, and introduces C51.
- [Dabney et al., 2018a](#ref-dabney-2018): QR-DQN: quantile regression that realizes the 1-Wasserstein projection without a fixed support.
- [Rowland et al., 2018](#ref-rowland-2018): shows C51's categorical projection is the Cramér-metric orthogonal projection, so the projected evaluation operator is a \(\sqrt\gamma\)-contraction; convergence of C51's cross-entropy update itself is left open.

---

<a id="ext-offline"></a>

### Extension E2. Offline RL and exploration

Chapters 3–8 let each method's loop decide where its data come from. This extension treats two cases where that freedom is lost or must be used deliberately. Learning from a fixed dataset leaves coverage gaps that no further interaction can fill, so a critic queried at unrecorded actions goes uncorrected. Exploration is the converse problem. When data can be collected, useful evidence does not arrive by chance and must be sought. The extension builds on the coverage condition of [Section 3.4](#sec-3-4) and on advantage-weighted regression of [Section 8.4](#sec-8-4).

<div class="guide">

**In this extension**

- What can a fixed dataset support, and how do offline methods keep improvement inside it?
- How does IQL avoid querying actions outside the dataset, and what does that cost?
- Why is undirected randomness not enough for exploration, and what directs it?

**Prerequisites:** [Section 3.3](#sec-3-3) (Expected SARSA, \(\epsilon\)-greedy), [Section 3.4](#sec-3-4) (coverage), [Section 4.2](#sec-4-2) (delayed targets), [Section 6.1](#sec-6-1) (entropy, and the exponential tilt for the soft-maximum comparison of E2.2), [Section 6.5](#sec-6-5) (PPO's entropy bonus), [Section 8.4](#sec-8-4) (AWR) and [Section 8.2](#sec-8-1) (fitting a policy family, for IQL's extraction), [Chapter 7](#sec-7) (TD3, SAC); for the remarks of E2.1–E2.3, [Section 4.1](#sec-4-1-3) (deadly triad), [Theory 3.6](#maximization-bias) (maximization bias) and [Remark 2.10](#rem-2-7a) (shaping). **Loop stages:** data-generating distribution and, for IQL, the stability mechanism and evaluation information (an in-sample expectile backup).

</div>

<a id="sec-9-2"></a>

#### E2.1 Offline RL: coverage and its remedies

[Section 3.4](#sec-9-1) showed that coverage is a property of the data. With no new interaction, the coverage gaps cannot be filled, and held-out data from the recorded distribution cannot reveal the outcomes of absent state–action pairs ([Example 3.9](#coverage-counterexample)).

<a id="def-9-4"></a>

Evaluating or improving a reward-maximizing policy from a fixed dataset, with no further interaction, is **offline RL**, whereas fitting only to reproduce the demonstrated actions is **offline imitation learning**.

<a id="rem-9-5"></a>

In machine-learning terms, offline RL is learning under a distribution shift that the learner itself causes. An improved policy seeks out states and actions that are rare or absent in the training distribution, exactly where the critic must extrapolate and overestimates go uncorrected.

Offline improvement therefore needs assumptions or mechanisms that justify generalization, restrict departure from supported behavior, or account for uncertainty conservatively. Taking the minimum of two critics, TD3's remedy for online exploitation ([Section 7.2](#sec-7-2)), does not fix this. Both are fitted to the same data and extrapolate under similar inductive biases, so they can agree on the same unsupported error instead of behaving like independent noise. The minimum leaves such a shared error in place ([Theory 7.2](#theory-7-2)(a)). Larger ensembles whose disagreement is used as a penalty (SAC-N and EDAC) help to the extent that their members disagree where data are missing. The strategies below differ mainly in how they keep improvement within what the data support:

| Strategy | Mechanism | Handling of unsupported actions | Examples |
|---|---|---|---|
| Support-constrained policy | Q-learning backup with the actor restricted or regularized toward the behavior policy \(\mu\) | Actions outside the behavior support are not proposed or are penalized | BCQ ([Fujimoto et al., 2019](#ref-fujimoto-2019-bcq)); BEAR ([Kumar et al., 2019](#ref-kumar-2019-bear)); TD3+BC ([Fujimoto and Gu, 2021](#ref-fujimoto-2021-td3bc)) |
| Value pessimism | Bellman fit plus a regularizer that lowers values of policy-chosen actions relative to dataset actions | Unsupported actions receive low values, so maximization avoids them | CQL ([Kumar et al., 2020](#ref-kumar-2020-cql)) |
| Ensemble pessimism | \(N\) critics trained on the same data; the target takes their minimum, which penalizes state–action pairs whose estimates vary across the ensemble | To the extent that critics disagree where data are missing, unsupported actions are penalized | SAC-N, EDAC ([An et al., 2021](#ref-an-2021)) |
| In-sample value learning | Expectile regression toward the values of dataset actions, then weighted extraction ([Section 8.4](#sec-8-4)) | The critic is never queried at unobserved actions | IQL ([Kostrikov et al., 2022](#ref-kostrikov-2021-iql); [Section E2.2](#sec-9-3)) |
| Sequence modeling | Supervised autoregressive modeling of trajectories, conditioned on a target return or searched | No Bellman backup; relies on data coverage | Decision Transformer ([Chen et al., 2021](#ref-chen-2021-dt)); Trajectory Transformer ([Janner et al., 2021](#ref-janner-2021)) |
| Model-based pessimism | Learn a dynamics model; penalize imagined transitions by model uncertainty, or cut rollouts where the model is unreliable | Imagined transitions outside the data support are penalized or cut off | MOPO ([Yu et al., 2020](#ref-yu-2020-mopo)); MOReL ([Kidambi et al., 2020](#ref-kidambi-2020)); see [Extension E3](#ext-models) |

All of these strategies address the failure in [Figure E2.1](#fig-f7). A critic fitted to recorded actions can be arbitrarily wrong between and beyond them, and a maximization seeks out the largest error, the maximization bias of [Theory 3.6](#maximization-bias) at its extreme.

A separate problem is that the data fix the state weighting at that of the policy that collected them, not of the policy being evaluated. This is the off-policy regime of the deadly triad ([Section 4.1](#sec-4-1-3)), in which bootstrapped fitting with function approximation can diverge even for a fixed policy and without any maximization ([Theory 4.3](#theory-4-3)).

<a id="fig-f7"></a>

<div class="figure">

<img src="figures/F7_offline_extrapolation.svg" alt="Offline extrapolation error and three remedies">

**Figure E2.1 (Offline extrapolation error and three remedies).** (a) One decision with true value \(-a^2\) and data only on \([-0.6,0.2]\) (ticks). This is a variant of [Example 3.9](#coverage-counterexample) (whose dataset is the single action \(a=0\)); the critic \(\widehat Q\) (dashed) and the CQL-style curve are constructed illustrations, not fitted models. The critic agrees with the truth on the data but is unconstrained outside it; here it curves up to a spurious peak near \(a=0.82\), and maximizing it picks an action whose true value is about \(-0.67\), worse than the best in-data action (diamond). (b) Support constraints restrict the search to the data, CQL pushes off-support values down, and IQL never queries the critic off support.

</div>

<a id="sec-9-3"></a>

#### E2.2 IQL: in-sample value learning for offline improvement

> **IQL** ([Kostrikov et al., 2022](#ref-kostrikov-2021-iql))
>
> - **Fixes:** BCQ, BEAR and CQL query or penalize unseen actions.
> - **Idea:** replace the maximization over actions by an upper expectile of \(Q\) over dataset actions, then extract the policy with AWR's weights.
> - **Data:** fixed dataset (offline)
> - **Cost:** computed exactly, the value target cannot exceed the value of the best action the data support; the expectile level trades improvement against overestimation from thin data.
> - **Knobs:** expectile level \(\tau_{\mathrm{exp}}\) (0.7 on locomotion, 0.9 on AntMaze in the paper), temperature \(\eta\), weight cap \(w_{\max}\).

**Bottleneck.** Offline data rarely contain one complete good trajectory, but they may contain good pieces in different episodes. Joining such pieces into a better plan, called **stitching**, requires backing up the value of an improved continuation. AWR's returns evaluate the behavior policy and so do not perform this backup. Offline Q-learning performs it, but its target \(\max_{a'}Q(s',a')\) evaluates actions the dataset never contains, where extrapolation error goes uncorrected ([Example 3.9](#coverage-counterexample)). The support constraints and value pessimism of [Section E2.1](#sec-9-2) repair this on the maximizing side, but both still evaluate the critic at generated actions, and both need a behavior model or a pessimism weight tuned against an error they cannot observe. [Kostrikov et al., 2022](#ref-kostrikov-2021-iql) report IQL's strongest offline gains where stitching matters: on AntMaze, maze-navigation tasks whose datasets contain trajectories between other start and goal points.

**Design choice.** IQL keeps the backup but never evaluates the critic away from the data. Its continuation value is an *upper expectile* of \(Q(s,\cdot)\) over recorded actions (defined below), a soft in-sample maximum learned by regression, so every loss term is evaluated at a recorded state or state–action pair. The policy enters only at the end, through AWR's weighted likelihood with \(Q-V\) in place of a behavior-return advantage, and it never feeds back into the critic.

**Data, targets, and updates.** IQL's critic losses use the asymmetric squared loss defined next.

<a id="def-9-6"></a>

**Definition E2.1 (Expectile loss).** For \(0<\tau_{\mathrm{exp}}<1\), the *expectile loss* is the asymmetric squared loss

\[
L_2^{\tau_{\mathrm{exp}}}(u):=\bigl|\tau_{\mathrm{exp}}-\mathbf 1\{u<0\}\bigr|\,u^2,
\]

whose minimizer over constants is the \(\tau_{\mathrm{exp}}\)-expectile, and \(\tau_{\mathrm{exp}}=\tfrac12\) gives the mean. In IQL the argument is \(u=Q-V\), with \(Q\) an action value and \(V\) a state value. For \(\tau_{\mathrm{exp}}>\tfrac12\), residuals with \(Q>V\) are weighted more than those with \(Q<V\), so the minimizing \(V\) lies above the mean and approaches the largest values of \(Q\) as \(\tau_{\mathrm{exp}}\to1\).

On dataset tuples \((s_i,a_i,r_i,s_i',d_i)\), with \(d_i\) the true-termination flag, a delayed critic \(Q_{\bar\phi}\), and a state-value network \(V_\xi\) with parameters \(\xi\), IQL minimizes

\[
\begin{aligned}
L_V(\xi)&:=\frac1B\sum_{i=1}^B L_2^{\tau_{\mathrm{exp}}}\bigl(Q_{\bar\phi}(s_i,a_i)-V_\xi(s_i)\bigr),\\
L_Q(\phi)&:=\frac1{2B}\sum_{i=1}^B\bigl[r_i+\gamma(1-d_i)V_\xi(s_i')-Q_\phi(s_i,a_i)\bigr]^2,\\
L_{\mathrm{AWR}}(\theta)&:=-\frac1B\sum_{i=1}^B\min\!\bigl(e^{(Q_{\bar\phi}(s_i,a_i)-V_\xi(s_i))/\eta},w_{\max}\bigr)\log\pi_\theta(a_i\mid s_i).
\end{aligned}
\]

\(L_V\) makes \(V_\xi(s)\) an upper expectile of \(Q\) over the dataset actions at \(s\), \(L_Q\) backs that value up through \(r+\gamma(1-d)V_\xi(s')\), and \(L_{\mathrm{AWR}}\) extracts the policy with AWR's clipped weights, using \(Q-V\) as the advantage.

<a id="theory-9-7"></a>

<div class="theory">

**Theory E2.2 (Expectile regression interpolates between the behavior mean and the in-support maximum).**

*Setting.* Fix a state \(s\) and let \(A\sim\mu(\cdot\mid s)\) be the dataset's action distribution. Suppose \(Q(s,A)\) is bounded, with essential supremum \(M\) and essential infimum \(Q_{\min}\); for discrete actions these are the largest and smallest \(Q(s,a)\) over actions with \(\mu(a\mid s)>0\). Write \(\tau:=\tau_{\mathrm{exp}}\) in this block, and let \(m_\tau\) minimize \(\mathbb E[L_2^{\tau}(Q(s,A)-v)]\) over constants \(v\); this is the population version of \(L_V\).

*Claim.* \(m_{1/2}=\mathbb E[Q(s,A)]\); \(m_\tau\) is nondecreasing in \(\tau\); \(m_\tau\le M\); and \(m_\tau\to M\) as \(\tau\to1\).

*Why it matters.* No \(Q\)-value is ever read at an action outside the dataset, so the critic avoids the extrapolation of [Example 3.9](#coverage-counterexample). The price is the ceiling \(m_\tau\le M\): the exact expectile cannot exceed the best supported action's value, although a learned \(V_\xi\) can.

*Proof.* Setting the derivative of the expected loss to zero gives the condition

\[
\tau\,\mathbb E\bigl[(Q(s,A)-v)_+\bigr]
=(1-\tau)\,\mathbb E\bigl[(v-Q(s,A))_+\bigr],
\]

where \((x)_+:=\max(x,0)\). At \(\tau=\tfrac12\) it reads \(\mathbb E[Q(s,A)-v]=0\). Let \(h_\tau(v)\) be the left side minus the right side; \(h_\tau\) is nonincreasing in \(v\) and nondecreasing in \(\tau\), so the root \(m_\tau\) is nondecreasing in \(\tau\). For \(v\ge M\) the left side is zero, so \(m_\tau\le M\). Fix \(\varepsilon>0\) and let \(p:=\Pr[Q(s,A)\ge M-\varepsilon/2]>0\). For \(v\le M-\varepsilon\), \(h_\tau(v)\ge\tau\,p\,\varepsilon/2-(1-\tau)(M-Q_{\min})\), which is positive once \(\tau\) is close enough to one; hence \(m_\tau>M-\varepsilon\) there. \(\square\)

</div>

**The expectile as a backup.** With \(\tau=\tau_{\mathrm{exp}}\), suppose \(V_\xi(s')\) equals the expectile \(m_\tau(s')\) of \(Q(s',A')\), \(A'\sim\mu(\cdot\mid s')\), exactly at every state (a tabular \(V\) without function-approximation error) and \(Q\) is held fixed. Then the \(Q\) regression with target \(r+\gamma(1-d)V_\xi(s')\) is, for deterministic transitions, the one-step backup through \(m_\tau(s')\) (with stochastic transitions it averages that backup over \(s'\)). By [Theory E2.2](#theory-9-7), this backup moves from Expected-SARSA evaluation of \(\mu\) at \(\tau=\tfrac12\) ([Section 3.3](#sec-3-3)) toward an optimality backup over the actions in the behavior support at \(s'\) as \(\tau\to1\). This interprets a single backup and is not a convergence result. The theorem covers only the scalar claim, and with a learned \(V_\xi\) this reading is a heuristic.

**Example A (continued).** At \(s_1\), let the dataset choose pass and try equally often, as in [Section 3.4](#sec-9-1), with \(Q(s_1,\mathrm{pass})=0\) and \(Q(s_1,\mathrm{try})=2\). With \(\tau=\tau_{\mathrm{exp}}\), the stationarity condition in the proof reads \(\tau(2-v)=(1-\tau)v\), so \(m_\tau=2\tau\). This is the behavior mean \(1\) at \(\tau=\tfrac12\), \(1.4\) at \(\tau=0.7\), \(1.8\) at \(\tau=0.9\), and the best recorded value \(2\) as \(\tau\to1\). If the dataset never chose try, \(m_\tau=0\) for every \(\tau\).

The expectile is one smooth maximum over the recorded actions. The log-mean-exp \(\eta\log\mathbb E_{A\sim\mu}\bigl[e^{Q(s,A)/\eta}\bigr]\) is another. It is the maximal value of the KL-penalized objective that the exponential tilt of [Section 6.1](#exponential-tilt-identity) attains, with \(\mu\) as reference and \(Q(s,\cdot)\) as utility. Both read \(Q\) only at actions in the support of \(\mu\), and both run from the behavior mean (\(\tau_{\mathrm{exp}}=\tfrac12\), or \(\eta\to\infty\)) to the in-support maximum (\(\tau_{\mathrm{exp}}\to1\), or \(\eta\to0\)), although they are different functions of \(Q\).

IQL fits a separate \(V\) network because an expectile of the one-step target \(r+\gamma Q(s',a')\) would also favor lucky next states and mix environment noise into the "maximum". With \(V\), the expectile acts only on the action at a state, and the \(Q\) regression averages over transitions. IQL's two main knobs split the work: \(\tau_{\mathrm{exp}}\) decides which values are estimated, and the extraction temperature \(\eta\) how sharply the actor concentrates on high-advantage recorded actions.

<a id="alg-9-1"></a>

<div class="algorithm">

**Algorithm E2.1 (IQL)**

**Input:** fixed dataset \(\mathcal D=\{(s_i,a_i,r_i,s_i',d_i)\}\); discount \(\gamma\); expectile level \(\tau_{\mathrm{exp}}\); temperature \(\eta\); weight cap \(w_{\max}\); Polyak rate \(\tau_{\mathrm{target}}\); minibatch size \(B\).

**Output:** policy \(\pi_\theta\) (the critic \(Q_\phi\) and state value \(V_\xi\) are by-products).

1. Initialize \(\phi\), \(\xi\), \(\theta\); set \(\bar\phi\leftarrow\phi\).
2. For \(k=0,1,\ldots\) until the update budget is spent:
   1. Sample a minibatch \(\mathcal B_k\) of \(B\) tuples from \(\mathcal D\).
   2. Take a gradient step on \(L_V(\xi)\), holding \(Q_{\bar\phi}\) fixed.
   3. Take a gradient step on \(L_Q(\phi)\), holding \(V_\xi\) fixed in the target.
   4. Refresh the target by Polyak averaging, \(\bar\phi\leftarrow(1-\tau_{\mathrm{target}})\bar\phi+\tau_{\mathrm{target}}\phi\) ([Section 4.2](#sec-4-2)).
   5. Take a gradient step on \(L_{\mathrm{AWR}}(\theta)\), holding its weights fixed.
3. Return \(\pi_\theta\).

</div>

Steps 2.2–2.4 never read \(\pi_\theta\), so step 2.5 can run concurrently or after critic training.

**Limits.** In-sample learning trades extrapolation error for a support ceiling. Where no recorded action near a state is good, no \(\tau_{\mathrm{exp}}\) recovers one, and a narrow dataset yields roughly the behavior policy's values. With continuous states, the "actions recorded at \(s\)" are whatever the value network interpolates from nearby states. A \(\tau_{\mathrm{exp}}\) near one turns that interpolation into a near-maximum over a few noisy samples, which overestimates where data are thin, the maximization bias of [Theory 3.6](#maximization-bias), so the level must be tuned per domain. Policy extraction inherits AWR's limits: unnormalized, clipped weights, and a family that must represent the weighted action distribution ([Section 8.2](#sec-8-6)).

[Park et al., 2024](#ref-park-2024) report that advantage-weighted extraction makes less use of a learned \(Q\) than behavior-regularized pathwise extraction. An example of the latter is DDPG+BC: a DDPG actor loss plus a behavior-cloning term, the idea of TD3+BC in [Section E2.1](#sec-9-2). The gap can be read as a case of fitting consuming improvement ([Section 8.2](#sec-8-1)).

Online fine-tuning keeps IQL's three losses. New data widen the support, but the in-sample maximum improves only as fast as exploration supplies better actions.

<a id="sec-9-4"></a>

#### E2.3 Exploration: collecting missing evidence

Backups improve only the estimates that receive data, and positive action probabilities make useful trajectories possible without ensuring that they arrive quickly. When interaction is available, exploration decides whether the missing evidence is collected. It selects varied, possibly nongreedy actions so that their consequences can be observed ([Section 3.3](#sec-3-3)). When interaction is not available, the offline limits of [Section E2.1](#sec-9-2) apply. Exploration has three aspects:

- **Action randomness** (\(\epsilon\)-greedy behavior, behavior noise or stochastic actors in [Chapter 7](#sec-7), entropy bonuses as in SAC, [Section 7.3.1](#sec-7-3-1)) keeps alternatives sampled but is undirected. On the chain of \(n\) decision states of [Theory E2.3](#theory-9-8) below, the uniform policy has maximal action entropy ([Section 6.1](#entropy-definition)) at every state and still waits \(2^n\) episodes, in expectation, for the first success.
- **Uncertainty-directed exploration** prefers actions whose consequences are least known ([Sutton and Barto, 2018, Section 2.7](#ref-sutton-barto-2018)). It targets epistemic uncertainty, which more data reduce, not aleatoric reward noise, which they do not: a well-studied action with noisy rewards is not informative.
- **Temporally coordinated exploration** follows one exploratory plan for several steps, as reaching a distant informative state may require; independent per-step perturbations break such plans.

<a id="theory-9-8"></a>

<div class="theory">

**Theory E2.3 (Undirected exploration can wait exponentially long).**

*Setting.* A chain of \(n\) decision states with two actions each and deterministic transitions. The correct action advances to the next state (from the last state it earns reward one and ends the episode); the other action ends the episode with reward zero. Only completing all \(n\) advances yields reward one. Discount \(0<\gamma\le1\) (\(\gamma=1\) is allowed because every episode ends within \(n\) steps).

*Claim.* (i) Independent uniform action choices reach the reward with probability \(2^{-n}\) per episode, so the expected number of episodes until the first success is \(2^n\). (ii) Q-learning with \(\widehat Q_0\equiv1\), step size one, and greedy actions with random tie-breaking reaches the reward within \(n+1\) episodes.

*Why it matters.* The \(2^n\) calculation describes fixed independent uniform behavior, not a lower bound for every learning strategy, because optimism about untried actions is a form of directed exploration that removes the exponential wait.

*Proof.* (i) Success needs \(n\) independent correct choices, so the number of episodes until the first success is geometric with mean \(2^n\). (ii) The first time a wrong action is tried, its value becomes zero (reward zero, termination, step size one). It is never chosen again, because the correct action at the same state keeps a positive value: an untried correct action has value one, and once tried it is set to \(r+\gamma\max Q\) at the next state, which is positive by backward induction from the last state. So each wrong action is tried at most once, at most \(n\) episodes fail, and the \((n+1)\)-th episode at the latest succeeds. \(\square\)

</div>

<a id="exploration-strategies"></a>

Common deep-RL strategies map onto the three aspects above, and several combine more than one:

| Strategy | Mechanism | Aspect it addresses |
|---|---|---|
| \(\epsilon\)-greedy ([Section 3.3](#sec-3-3)) and Boltzmann (softmax) action choice | Randomize each action independently: uniformly with probability \(\epsilon\), or with probabilities that increase with estimated value | Action randomness only; ignores what is uncertain |
| Stochastic policies and entropy bonuses (PPO, SAC; [Chapter 5](#why-stochastic-policies), [Section 6.5](#sec-6-5), [Section 7.3](#sec-7-3)) | Sample actions from the learned policy; an entropy term keeps its spread from collapsing | Action randomness, adapted per state by learning; ignores what is uncertain |
| Optimism and upper confidence bounds (UCB) | Act on \(\widehat Q(s,a)+\beta\,\widehat\sigma(s,a)\), where \(\widehat\sigma\) measures uncertainty about the value | Uncertainty-directed; needs a calibrated \(\widehat\sigma\), which is hard with neural networks |
| Thompson or posterior sampling, including bootstrapped DQN ([Osband et al., 2016](#ref-osband-2016)) | Sample one plausible value function (for bootstrapped DQN, one ensemble head) and follow it greedily for a whole episode | Uncertainty-directed and temporally coordinated, because one sampled hypothesis persists across steps |
| Count, pseudo-count, and novelty bonuses ([Bellemare et al., 2016](#ref-bellemare-2016)); RND ([Burda et al., 2019](#ref-burda-2019)); forward-model error ([Pathak et al., 2017](#ref-pathak-2017)) | Add an intrinsic reward \(r_{\mathrm{int}}\) that is larger for rarely visited or poorly predicted states | Uncertainty-directed, through the novelty of states; the bonus is a reward, so backups propagate it |
| Parameter-space and temporally correlated noise: Ornstein–Uhlenbeck action noise in DDPG ([Lillicrap et al., 2016](#ref-lillicrap-2016); [Section 7.1](#sec-7-1)); NoisyNets ([Fortunato et al., 2018](#ref-fortunato-2018)) | Correlate perturbations across steps, or perturb network parameters with learned noise scales so a perturbation persists | Temporally coordinated; not uncertainty-directed on its own |

Two details behind the table. The RND bonus is the error of a network trained to predict a fixed random network's output on the current state. A bonus based on next-state prediction error, such as forward-model error, is drawn to unlearnable randomness, because its error never shrinks there (the "noisy TV" problem). RND's target is a deterministic function of the state, which removes that source of error, but observations that are genuinely new each time still attract it. An intrinsic bonus is not of the potential form of [Remark 2.10](#rem-2-7a), so, unlike potential-based shaping, it can change the optimal policy, and is meant to. It pays for reaching rarely visited states, and the objective returns to the task reward only as the bonus decays with visits.

**Optimism online, pessimism offline.** The ensemble spread used as the uncertainty \(\widehat\sigma\) of the UCB row is the quantity that offline methods charge as a penalty ([Section E2.1](#sec-9-2)). For two critics at one input, the maximum is their mean plus half their disagreement and the minimum their mean minus half, the identity of [Theory 3.6](#maximization-bias) and [Theory 7.2](#theory-7-2). Online, an optimistic action can be tried and its value corrected by the data. Offline, nothing can be tried, so the same uncertainty enters as a cost. Both uses rely on the spread being large where data are missing.

**Key takeaways**

- Offline RL is distribution shift that the learner causes: improvement seeks pairs the data barely contain, where the critic extrapolates. Two critics fitted to the same data can share an unsupported error; ensembles help only where members disagree.
- Offline methods differ in how they keep improvement inside the support: constrain the actor, lower the value of unsupported actions, penalize ensemble disagreement, learn only at recorded actions, model whole trajectories, or penalize model uncertainty.
- IQL's upper expectile of \(Q\) over dataset actions runs from the behavior mean (\(\tau_{\mathrm{exp}}=\tfrac12\)) to the best supported action (\(\tau_{\mathrm{exp}}\to1\)) without querying unseen actions and, computed exactly, cannot exceed that action's value.
- Action randomness is undirected: on a chain of \(n\) states, uniform behavior needs \(2^n\) episodes in expectation, whereas Q-learning that acts greedily with random tie-breaking, from optimistic initial values (\(\widehat Q_0\equiv1\)) and with step size one, succeeds within \(n+1\).
- Efficient exploration is typically directed by epistemic uncertainty, and reaching distant states may also require coordination across steps. Count, novelty, and posterior-sampling methods address these two needs differently.

**Further reading**

- [Levine et al., 2020](#ref-levine-2020): tutorial and review of offline RL, covering distribution shift, support constraints, and open problems; background for [Section E2.1](#sec-9-2) and [Section E2.2](#sec-9-3).
- [Kumar et al., 2020](#ref-kumar-2020-cql): CQL, a Bellman fit plus a regularizer that lowers the values of policy actions relative to dataset actions; the value-pessimism row of [Section E2.1](#sec-9-2).
- [Kostrikov et al., 2022](#ref-kostrikov-2021-iql): IQL, expectile value regression over dataset actions plus advantage-weighted extraction, with the stitching results on AntMaze discussed in [Section E2.2](#sec-9-3).
- [Osband et al., 2016](#ref-osband-2016): bootstrapped DQN, deep exploration by following one sampled value function for a whole episode; the posterior-sampling row of [Section E2.3](#sec-9-4).

---
<a id="ext-models"></a>

### Extension E3. Model-based RL and world models

Chapters [1](#sec-1)–[2](#sec-2) assumed a known model, and the later chapters learned without one, from fresh interaction or from a fixed dataset ([Extension E2](#ext-offline)). A **model-based** method instead plans with a model of the environment's transition-and-reward law, usually learned from data and sometimes given, as with a game's rules ([Section E3.3](#ext-models-3)). A learned model turns observed transitions into supervised-learning data and lets the agent spend computation instead of interaction, at the price of model bias. This is the trade-off between planning ([Chapter 2](#sec-2)) and model-free learning ([Chapter 3](#sec-3)). Planning reuses the computations of [Section 2.3](#sec-2-3) on the model.

<div class="guide">

**In this extension**

- What does a learned model buy, and how does its error reach planned values?
- In which three ways can a model be used, and what limits each?
- How does tree search turn a model into an approximate policy-improvement operator, and how does MuZero learn the model it searches?
- How does a latent world model let an actor and critic train on imagined rollouts?

**Prerequisites:** [Section 2.3](#sec-2-3) (planning), [Section 3.2](#sec-3-2) (\(\lambda\)-returns), [Section 4.2](#sec-4-2) (target networks), [Section 5.4](#sec-5-4) (GAE), [Section 6.2](#sec-6-2) (performance difference), [Section 7.1](#sec-7-1) (pathwise gradients), [Section 8.2](#sec-8-1) (fitting an improvement target), [Eq. (8.1)](#eq-8-9) (the generic step, for Remark E3.2) with [Theory 8.3](#theory-8-5) (the old-to-new KL reweighting); [Theory 3.6](#maximization-bias) (maximization bias, for model exploitation) and [Example B](#example-b); tree search also uses the UCB idea of [Section E2.3](#sec-9-4). The worked example of E3.1 uses [Example A](#example-a); its remark on model exploitation points to [Section 7.2](#sec-7-2), and [Section E2.1](#sec-9-2) is cited only for the offline remarks. **Loop stages:** data-generating distribution (model-generated rollouts); evaluation information (values planned in the model); improvement rule (search targets).

</div>

<a id="ext-models-1"></a>

#### E3.1 What a model buys and what it costs

**Bottleneck.** Model-free methods spend environment interaction on every piece of evaluation information, which is expensive when interaction is slow, costly, or risky.

**Design choice.** Learning a model is supervised learning. Every observed transition \((s,a,r,s')\) is a labeled example of \(p(s',r\mid s,a)\), so a model can be fitted by maximum likelihood on any data, on- or off-policy. Planning then turns that model into values without further interaction. The trade is sample efficiency for **model bias**: every planned value inherits the model's errors.

<a id="theory-e2-1"></a>

<div class="theory">

**Theory E3.1 (Simulation lemma: how model error reaches values).**

*Setting.* The true and learned models share the expected reward \(\bar r(s,a)\), bounded by \(R_{\max}\) in absolute value, and differ only in their transition kernels \(P\) and \(\widehat P\), with

\[
\varepsilon:=\max_{s,a}\bigl\|P(\cdot\mid s,a)-\widehat P(\cdot\mid s,a)\bigr\|_1.
\]

For a fixed policy \(\pi\), let \(V\) and \(\widehat V\) be its values under the two models, and write \(P_\pi\) for the state-to-next-state kernel that averages over the policy's action.

*Claim.* (A discounted form of the simulation lemma of [Kearns and Singh, 2002](#ref-kearns-2002), whose version assumes an entrywise model error.)

\[
\max_s\bigl|V(s)-\widehat V(s)\bigr|\le\frac{\gamma\varepsilon R_{\max}}{(1-\gamma)^2}=:\delta.
\]

Consequently, if \(\hat\pi\) is optimal in the learned model and \(\pi^*\) is optimal in the true one, then \(\max_s\bigl(V^{\pi^*}(s)-V^{\hat\pi}(s)\bigr)\le2\delta\): planning in the model loses at most twice this amount of true return.

*Why it matters.* One factor \(1/(1-\gamma)\) is the value scale and the other counts how many steps a one-step error compounds over, so a model error that looks small per step can still dominate long-horizon values. The identity in the proof, once unrolled over time, is the model counterpart of the performance difference of [Proposition 6.4](#prop-6-4). There, two policies share one model, whereas here one policy runs in two models, and in both the value difference is a discounted sum, along one of the two processes, of a one-step discrepancy.

*Proof.* Both values satisfy a Bellman equation, so subtracting them gives

\[
V-\widehat V=\gamma(P_\pi-\widehat P_\pi)V+\gamma\widehat P_\pi(V-\widehat V),
\]

and \(\|P_\pi(\cdot\mid s)-\widehat P_\pi(\cdot\mid s)\|_1\le\varepsilon\) by convexity. Hölder's inequality with \(\|V\|_\infty\le R_{\max}/(1-\gamma)\) bounds the first term by \(\gamma\varepsilon R_{\max}/(1-\gamma)\) in absolute value, and \(\widehat P_\pi\) is a stochastic matrix, so

\[
\|V-\widehat V\|_\infty\le\frac{\gamma\varepsilon R_{\max}}{1-\gamma}+\gamma\|V-\widehat V\|_\infty,
\]

and rearranging gives the claim. For the consequence, apply the claim to \(\pi^*\) and \(\hat\pi\) and use that \(\hat\pi\) is optimal in the model:

\[
\begin{aligned}
V^{\pi^*}-V^{\hat\pi}
&=\bigl(V^{\pi^*}-\widehat V^{\pi^*}\bigr)+\bigl(\widehat V^{\pi^*}-\widehat V^{\hat\pi}\bigr)+\bigl(\widehat V^{\hat\pi}-V^{\hat\pi}\bigr)\\
&\le\delta+0+\delta=2\delta.\qquad\square
\end{aligned}
\]

</div>

**Use in model-based pessimism.** Model-based pessimism ([Section E2.1](#sec-9-2)) uses the identity in the proof of [Theory E3.1](#theory-e2-1). For a fixed policy and a model that shares the true expected reward, as in that theorem, unrolling the identity over time writes \(V-\widehat V\), the true minus the model value, as the discounted sum of \(\gamma(P_\pi-\widehat P_\pi)V\) along the model's own trajectory. A per-step reward penalty at least as large as \(\gamma\bigl|\bigl((P_\pi-\widehat P_\pi)V\bigr)(s)\bigr|\) at every state \(s\) therefore makes the penalized model value a lower bound on \(V\) ([Yu et al., 2020](#ref-yu-2020-mopo)). This one-step term involves the unknown \(V\) and \(P\), so in practice an uncertainty estimate replaces it, and the bound holds only to the extent that the estimate is calibrated.

**Example A (continued): model error flips a decision.** In [Example A](#example-a), suppose the model is exact except for the success probability of try, estimated as the fraction \(\hat p\) of successes (reward \(4\)) in three observed tries; the true probability is \(1/2\). At \(s_1\) the model values try at \(4\hat p\), never below pass, so at \(s_0\) planning compares stopping, worth \(1\), with going, whose model value is \(0.9\cdot4\hat p\). The planner therefore goes exactly when \(\hat p>1/3.6\approx0.28\), and with three tries it stops only when all three fail, which has probability \(1/8\). Stopping then gives up the true value of going, \(0.9\cdot2=1.8\), for the \(1\) it receives:

\[
\begin{aligned}
\Pr(\hat p=0)&=(1/2)^3=\tfrac18,\\
\text{expected loss}&=\tfrac18\,(1.8-1)=0.1.
\end{aligned}
\]

Worse, a policy that stops never visits \(s_1\) again, so the model is never corrected. Model error and exploration interact as in [Section E2.3](#sec-9-4). Overestimates of \(\hat p\) cost nothing here, but in general a planner that maximizes over a learned model selects its favorable errors, the maximization bias of [Theory 3.6](#maximization-bias) applied to dynamics instead of action values. It is the same failure as an actor climbing a critic ([Section 7.2](#sec-7-2)), an offline maximizer leaving the data ([Section E2.1](#sec-9-2)) and a policy overoptimizing a learned reward ([Section E4.2](#ext-sequences-2)).

The error in this example sits in the expected reward of try (\(4\hat p\) versus \(2\)), not in the transition kernel of [Theory E3.1](#theory-e2-1). A reward error \(\varepsilon_r:=\max_{s,a}|\bar r(s,a)-\widehat r(s,a)|\) adds \(\varepsilon_r/(1-\gamma)\) to the bound \(\delta\) on \(\max_s|V-\widehat V|\).

<a id="ext-models-2"></a>

#### E3.2 Three ways to use a model

The three uses differ in what the model replaces:

| Use | What the model replaces | Representative methods | Main risk and mitigation |
|---|---|---|---|
| Data augmentation | Some environment transitions in a model-free learner's replay | Dyna ([Sutton, 1991](#ref-sutton-1991)); MBPO ([Janner et al., 2019](#ref-janner-2019)) | Compounding error; keep imagined rollouts short and use model ensembles |
| Decision-time planning | The actor's action choice: optimize an action sequence in the model at every step and execute its first action, the receding horizon of [Extension E6](#extension-robotics) | PETS ([Chua et al., 2018](#ref-chua-2018)); MuZero ([Schrittwieser et al., 2020](#ref-schrittwieser-2020); [Section E3.3](#ext-models-3)); TD-MPC2 ([Hansen et al., 2024](#ref-hansen-2024)) | Computation at every decision; the planner exploits model error. A learned terminal value shortens the planning horizon |
| Gradients through the model | Score-function or critic gradients: backpropagate predicted return through differentiable imagined trajectories | PILCO ([Deisenroth and Rasmussen, 2011](#ref-deisenroth-2011)); Dreamer ([Hafner et al., 2020](#ref-hafner-2020)) | Gradients explode or vanish over long horizons and follow the model's slopes rather than the environment's; short imagination plus a learned value |

These uses are not exclusive. For example, Dreamer imagines rollouts to train a model-free actor and critic, and MuZero both plans and trains on its planning targets. PETS replaced PILCO's single Gaussian-process model with an ensemble of probabilistic networks, and MBPO reused that ensemble for short branched rollouts in a Dyna-style learner. A model also need not predict observations. **Value-equivalent** training fits it only to what planning needs (rewards, values, and policies, as in MuZero; [Grimm et al., 2020](#ref-grimm-2020)). The price is that the model has no meaning outside its planning use and needs enough reward signal to learn. With a fixed dataset, a model is trustworthy only where the data cover what the policy does, the coverage problem of [Section E2.1](#sec-9-2).

<a id="ext-models-3"></a>

#### E3.3 Decision-time search: from UCT to MuZero

> **UCT, AlphaZero, MuZero** ([Kocsis and Szepesvári, 2006](#ref-kocsis-2006); [Silver et al., 2017](#ref-silver-2017), [2018](#ref-silver-2018); [Schrittwieser et al., 2020](#ref-schrittwieser-2020))
>
> - **Fixes:** reliance on hand-built game-tree evaluations, and AlphaGo's reliance on human games and rollouts ([Silver et al., 2016](#ref-silver-2016)).
> - **Idea:** tree search guided by a learned policy prior and value; the search result becomes the policy's training target.
> - **Data:** self-play replay + model-generated search
> - **Cost:** needs a model (the rules, or MuZero's learned one) and many network evaluations per decision; built for small discrete action sets.
> - **Knobs:** simulations per move, exploration constant \(c_{\mathrm{puct}}\), visit-count temperature \(\tau_{\mathrm{visit}}\), root noise.

**Bottleneck.** Planners that optimize a fixed-horizon action sequence, as in [Section E3.2](#ext-models-2), face \(|\mathcal A|^H\) sequences in a large discrete game, so exhaustive search is impossible and uniform sampling spends almost every simulation on poor lines.

**Design choice.** Monte Carlo tree search (MCTS) grows a tree from the current state by repeating four phases, one per simulation ([Figure E3.1](#fig-f14)). *Selection* descends from the root along the branch that looks best after an optimism bonus. *Expansion* adds the node where the descent stops. *Evaluation* scores that new leaf. *Backup* passes the value up the path, updating for each edge \((s,a)\) on it the count \(N(s,a)\) of simulations through the edge and the average \(\bar Q(s,a)\) of the values backed up through it. After a fixed number of simulations, the statistics at the root define the move.

**UCT: every node is a bandit.** Selection treats each node as a bandit, a one-state problem in which an action's payoff is learned only by trying it. UCT evaluates leaves by random rollouts and chooses the edge with the largest bandit upper-confidence bound (UCB; [Section E2.3](#sec-9-4)), the average value plus a bonus proportional to \(\sqrt{\ln\bigl(\sum_bN(s,b)\bigr)/N(s,a)}\).

**PUCT: a learned prior and value.** AlphaZero replaces the rollouts by a learned value \(V_\theta\) and scales the bonus by a learned policy prior \(P_\theta\). At node \(s\), a simulation selects by the PUCT rule

<a id="eq-new-puct"></a>

\[
a^*=\arg\max_a\Bigl[\bar Q(s,a)+c_{\mathrm{puct}}\,P_\theta(a\mid s)\frac{\sqrt{\sum_bN(s,b)}}{1+N(s,a)}\Bigr].
\tag{E3.1}
\]

The prior directs early simulations to moves the network already rates highly. The bonus decays with visits, so the backed-up values take over. The root's visit counts then define the improved policy

\[
\pi_{\mathrm{search}}(a\mid s)\propto N(s,a)^{1/\tau_{\mathrm{visit}}}.
\]

<a id="fig-f14"></a>

<div class="figure">

<img src="figures/F14_mcts_puct.svg" alt="One MCTS simulation with the PUCT rule">

**Figure E3.1 (One MCTS simulation with the PUCT rule).** Selection (1) descends from the root by \(a^*=\arg\max_a[\bar Q(s,a)+c_{\mathrm{puct}}P_\theta(a\mid s)\sqrt{\textstyle\sum_bN(s,b)}\,/\,(1+N(s,a))]\); with the illustrative counts shown and \(c_{\mathrm{puct}}=1.5\) the scores are 0.56, 0.74, 0.55, so \(a_2\) is chosen. The path ends at an unexpanded node, which is added to the tree (2), scored by the network value \(V_\theta\) without a rollout (3), and the value is backed up along the path, negated at each ply (one player's move) in two-player games (4). After many simulations the root visit counts give \(\pi_{\mathrm{search}}\propto N^{1/\tau_{\mathrm{visit}}}\).

</div>

**Two-player convention.** Board games are two-player and zero-sum, outside the single-agent discounted MDP of [Chapter 1](#sec-1). With \(\gamma=1\) and a bounded game length, the return is the game outcome, and every value is stored from the perspective of the player to move. A new leaf is scored by \(V_\theta\), and that value is backed up along the path, negated at each ply because the players alternate.

**Data, targets, and updates.** Self-play games record states \(s_t\), search policies \(\pi_t:=\pi_{\mathrm{search}}(\cdot\mid s_t)\), and the final outcome \(G_t\in\{-1,0,1\}\) for the player to move at \(s_t\). The network is fitted by

<a id="eq-new-az-loss"></a>

\[
\mathcal L(\theta)=\bigl(G_t-V_\theta(s_t)\bigr)^2-\sum_a\pi_t(a)\log P_\theta(a\mid s_t)+c_{\mathrm{reg}}\|\theta\|^2.
\tag{E3.2}
\]

Here \(c_{\mathrm{reg}}\) weights an \(L_2\) penalty on the parameters. Search constructs an improvement target and the network is fitted to it ([Remark E3.2](#rem-e2-2)). The value head regresses on Monte Carlo outcomes, with no bootstrap. A better network makes the next search stronger, and the stronger search supplies better targets, the loop known as expert iteration ([Anthony et al., 2017](#ref-anthony-2017)). Rejection-sampling fine-tuning ([Section E5.4](#ext-sequences-5)) has the same shape.

<a id="rem-e2-2"></a>

**Remark E3.2 (Visit counts as regularized policy optimization).** AlphaZero's visit distribution approximately solves, over distributions \(y\) on actions,

\[
\max_y\;\bar Q(s,\cdot)^\top y-\lambda_ND_{\mathrm{KL}}\bigl(P_\theta(\cdot\mid s)\,\|\,y\bigr),
\]

where \(\lambda_N\) weights the KL term. The solution is, with \(c>\max_a\bar Q(s,a)\) the constant that normalizes \(y\),

\[
y(a)=\frac{\lambda_N\,P_\theta(a\mid s)}{c-\bar Q(s,a)},
\]

the rational reweighting of [Eq. (8.3)](#eq-8-2), and \(\lambda_N\) tends to zero as simulations accumulate, roughly as the inverse square root of the node's total visit count \(\sum_bN(s,b)\) ([Grill et al., 2020](#ref-grill-2020)). In the notation of [Eq. (8.1)](#eq-8-9), the target uses the search value \(\bar Q\) as utility and the network prior \(P_\theta\) as the anchor of a proximal term with the KL in the reversed direction. The second line of [Eq. (8.1)](#eq-8-9) is the cross-entropy fit of [Eq. (E3.2)](#eq-new-az-loss), and [Section 8.5](#sec-8-5) lists AlphaZero among the methods that reverse the KL direction.

<a id="alg-e2-1"></a>

<div class="algorithm">

**Algorithm E3.1 (AlphaZero self-play with tree search)**

**Input:** rules of the game as a simulator; network \(P_\theta,V_\theta\); simulations per move \(N_{\mathrm{sim}}\); exploration constant \(c_{\mathrm{puct}}\); visit-count temperature \(\tau_{\mathrm{visit}}\); root-noise parameters \(\epsilon_{\mathrm{root}}\) and \(\alpha_{\mathrm{Dir}}\); replay buffer \(\mathcal D\) of positions.

**Output:** parameters \(\theta\); at play time, the root distribution \(\pi_{\mathrm{search}}(\cdot\mid s)\).

1. For \(k=0,1,\ldots\):
   1. **Self-play.** For each position \(s\) of each game:
      1. Initialize a tree at \(s\) and add noise to the root prior: at the root only, the PUCT rule uses \(\widetilde P_\theta(\cdot\mid s):=(1-\epsilon_{\mathrm{root}})P_\theta(\cdot\mid s)+\epsilon_{\mathrm{root}}\,\mathrm{Dirichlet}(\alpha_{\mathrm{Dir}})\) in place of \(P_\theta\) (\(\epsilon_{\mathrm{root}}=0.25\) in AlphaZero).
      2. Repeat \(N_{\mathrm{sim}}\) times: from the root, select \(a^*\) by the PUCT rule [Eq. (E3.1)](#eq-new-puct) until an unexpanded node is reached; expand it, evaluating \(P_\theta\) and \(V_\theta\) there; back the value up the path, negating it at each ply, and update \(N(s,a)\) and \(\bar Q(s,a)\).
      3. Set \(\pi_{\mathrm{search}}(a\mid s)\propto N(s,a)^{1/\tau_{\mathrm{visit}}}\), sample the move from it, and play it.
   2. At the end of each game, store \((s_t,\pi_t,G_t)\) for every position in \(\mathcal D\).
   3. Sample positions from \(\mathcal D\) and take gradient steps on the loss \(\mathcal L(\theta)\) of [Eq. (E3.2)](#eq-new-az-loss).

</div>

**MuZero.** MuZero ([Schrittwieser et al., 2020](#ref-schrittwieser-2020)) runs the same search inside a learned model. A representation function maps the observation history to a latent state, a dynamics function maps a latent state and action to the next latent state and a reward, and a prediction function outputs \(P_\theta\) and \(V_\theta\). Unrolled several steps from real states, the model is trained only to match observed rewards, search policies, and value targets, never observations. This is the value-equivalent training of [Section E3.2](#ext-models-2).

**MuZero differs from [Algorithm E3.1](#alg-e2-1) in four places.**

| | AlphaZero | MuZero |
|---|---|---|
| Model | The rules of the game, used as a simulator; the root is the real position | A learned model: the root latent state comes from the representation function, and expansion applies the dynamics function to the parent's latent state |
| Backup | The value is negated at each ply (two players) | On single-agent tasks such as Atari, no negation: the predicted reward is added and the value discounted by \(\gamma\) at each step |
| Stored targets | The final outcome \(G_t\) | \(n\)-step value targets bootstrapped from the search value (\(n=10\) on Atari), and the observed rewards as targets for the reward prediction; on board games \(n\) reaches the end of the game, so the value target is the final outcome, as in AlphaZero |
| Training unroll | One stored position per loss term | Unrolled \(K\) steps (\(K=5\) in the paper) through the learned model along the stored actions, with reward, value and policy losses summed over the unrolled steps |

**Limits.** Search needs a model that is accurate along the lines it explores, and every decision costs many network evaluations. AlphaZero used 800 simulations per move. The visit-count target is only as good as the number of simulations behind it. Gumbel MuZero samples root actions without replacement and, its authors show, improves the policy even with few simulations when the root action values are correct ([Danihelka et al., 2022](#ref-danihelka-2022)). The selection rule assumes a small discrete action set, so continuous actions need sampled variants such as Sampled MuZero ([Hubert et al., 2021](#ref-hubert-2021)). Exploration across self-play games comes from noise added to the root prior and from the visit-count temperature, whereas within one search the PUCT bonus only decides where to spend simulations.

<a id="ext-models-4"></a>

#### E3.4 World models: latent dynamics from observations

> **Dreamer** ([Hafner et al., 2020](#ref-hafner-2020); DreamerV2: [2021](#ref-hafner-2021); DreamerV3: [2023; *Nature* 2025](#ref-hafner-2023))
>
> - **Fixes:** world models ([Ha and Schmidhuber, 2018](#ref-ha-2018)) trained the controller separately; PlaNet ([Hafner et al., 2019](#ref-hafner-2019)) planned online at every step.
> - **Idea:** learn latent dynamics from pixels, then train actor and critic entirely on imagined latent rollouts.
> - **Data:** replay + model-generated rollouts
> - **Cost:** the actor exploits model error; far more computation per environment step than model-free methods.
> - **Knobs:** imagination horizon \(H\), model size, gradient steps per environment step.

**Bottleneck.** When observations are high-dimensional, such as images, and only partially reveal the state, predicting the next observation directly is wasteful and the observation is not Markov.

**Design choice.** A **world model** learns a compact latent state and its dynamics ([Ha and Schmidhuber, 2018](#ref-ha-2018)). In [Definition E3.3](#def-e2-3), that state is the pair \((h_t,z_t)\). Where MuZero searches inside its latent model ([Section E3.3](#ext-models-3)), Dreamer trains a model-free actor and critic on rollouts imagined in its own world model ([Section E3.2](#ext-models-2)).

**Partial observability.** The fully observed setting of [Chapter 1](#sec-1) hands the agent the Markov state. Here the agent sees only an observation \(o_t\), such as an image, and two different situations can look the same yet call for different actions, so a policy or value function of \(o_t\) alone can be systematically wrong (a partially observable MDP, POMDP, which the main text sets aside). What is always sufficient is the history of past observations and actions, because everything the agent could infer about the hidden state, its belief, is computed from it.

The history grows without bound, so a model needs a compact summary that predicts the future as well as the history does. The recurrent latent state of the model below is such a learned summary. It is trained to predict what comes next (observations, rewards and continuation), and a learned latent state then stands in for the Markov state.

<a id="def-e2-3"></a>

**Definition E3.3 (Recurrent state-space model).** The recurrent state-space model of PlaNet and Dreamer ([Hafner et al., 2019](#ref-hafner-2019), [2020](#ref-hafner-2020)), with a continuation head (used by DreamerV1 on tasks with early termination, and by DreamerV2 and V3 throughout), has a deterministic recurrent state \(h_t\) and a stochastic latent \(z_t\):

\[
\begin{aligned}
h_t&=f_\psi(h_{t-1},z_{t-1},a_{t-1}),\\
z_t&\sim q_\psi(z_t\mid h_t,o_t),\\
\hat z_t&\sim p_\psi(\hat z_t\mid h_t),\\
o_t,\;r_t,\;\chi_t&\sim p_\psi(\cdot\mid h_t,z_t),
\end{aligned}
\]

where \(h_t\) is the deterministic recurrent memory, \(z_t\) the posterior latent that uses the observation, \(\hat z_t\) the prior latent used for imagination, and the last row gives the observation, reward and continuation heads. The continuation flag is \(\chi_t:=1-d_t\in\{0,1\}\), equal to one while the episode continues ([Appendix B.3](#appendix-b-3) lists the boundary cases).

The state has two paths: the deterministic one carries memory over many steps, and the stochastic one represents uncertain futures. A deterministic prediction of a future with two possible outcomes averages them into an outcome that never occurs, the lesson of [Example B](#example-b) applied to dynamics.

**Data, targets, and updates.** The model is trained on replayed sequences by minimizing the negative evidence lower bound of a sequential variational autoencoder:

\[
\begin{aligned}
\mathcal L_{\mathrm{WM}}(\psi)
:=\mathbb E_q\Bigl[\sum_t\Bigl(
&-\log p_\psi(o_t\mid h_t,z_t)
-\log p_\psi(r_t\mid h_t,z_t)
-\log p_\psi(\chi_t\mid h_t,z_t)\\
&+D_{\mathrm{KL}}\bigl(q_\psi(\cdot\mid h_t,o_t)\,\|\,p_\psi(\cdot\mid h_t)\bigr)\Bigr)\Bigr].
\end{aligned}
\]

The KL term trains the prior to predict what the posterior will infer once the observation arrives. Imagination then runs on the prior alone, without decoding images. The display is DreamerV1's bound with the continuation term of [Definition E3.3](#def-e2-3). DreamerV2 and V3 keep the same KL but give its gradients to the prior and to the posterior unequal weights (KL balancing, via stop-gradients), and V3 clips the KL below at one nat ([Hafner et al., 2023](#ref-hafner-2023)). Imagination in latent space costs a small network evaluation per step, so thousands of rollouts can train the actor between environment steps.

Two choices concern the training signal. Reconstructing observations gives a rich signal but spends capacity on details irrelevant to control, so value-equivalent models such as MuZero and TD-MPC2 drop the observation decoder. Later versions make prediction targets categorical. DreamerV2 uses categorical latent variables ([Hafner et al., 2021](#ref-hafner-2021)), and DreamerV3 predicts rewards and values as classification over bins of symmetrically log-transformed returns ([Hafner et al., 2023](#ref-hafner-2023)). The latter is the classification-over-bins idea of C51 ([Extension E1](#extension-distributional)), in which a scalar target becomes a distribution over bins trained by cross-entropy. The authors credit it, together with the return normalization of the actor update below, with letting one set of hyperparameters work across reward scales.

Imagined states \(\hat s_t:=(h_t,\hat z_t)\) receive the recursive \(\lambda\)-return of [Section 3.2](#sec-3-2), written with \(\hat\chi\) as the mask. *Index convention:* the heads at an imagined state \(\hat s_t\) predict \(\hat r_t\) and \(\hat\chi_t\), the reward and continuation of the step that led to \(\hat s_t\), so the return at \(\hat s_t\) uses the heads at \(\hat s_{t+1}\). This return is the critic target \(V_\phi(\hat s_t)+\widehat A_t\), where \(\widehat A_t\) is the GAE advantage of [Section 5.4](#sec-5-4):

<a id="eq-e2-1"></a>

\[
\widehat R^\lambda_t=\hat r_{t+1}+\gamma\hat\chi_{t+1}\bigl[(1-\lambda)V_\phi(\hat s_{t+1})+\lambda\widehat R^\lambda_{t+1}\bigr],\qquad\widehat R^\lambda_H=V_\phi(\hat s_H).
\tag{E3.3}
\]

[Figure E3.2](#fig-f15) shows the loop of [Algorithm E3.2](#alg-e2-2) and which loss trains which module.

<a id="extension-model-based-5"></a>

<a id="alg-e2-2"></a>

<div class="algorithm">

**Algorithm E3.2 (Dreamer-style world-model learning)**

**Input:** replay buffer \(\mathcal D\) of real observation–action–reward sequences; world-model parameters \(\psi\); actor; critic \(V_\phi\); slowly updated copy of the critic; imagination horizon \(H\); \(\gamma\); \(\lambda\).

**Output:** world model, actor and critic.

1. Repeat:
   1. **Collect.** Act in the environment with the current actor on the posterior latent state, and store observation–action–reward sequences in \(\mathcal D\).
   2. **Fit the world model.** Minimize \(\mathcal L_{\mathrm{WM}}\) on replayed sequence chunks.
   3. **Imagine.** From posterior latent states of replayed sequences, roll the actor forward \(H\) steps in the prior dynamics, producing imagined states \(\hat s_t\), predicted rewards \(\hat r_t\) and predicted continuation probabilities \(\hat\chi_t\). No environment interaction occurs.
   4. **Fit the critic.** Compute the \(\lambda\)-returns \(\widehat R^\lambda_t\) of [Eq. (E3.3)](#eq-e2-1) with the current critic along each imagined trajectory, regress \(V_\phi\) on these frozen targets, and regularize it toward the outputs of the slowly updated copy, which stabilizes this bootstrapped regression.
   5. **Fit the actor.** Maximize the imagined \(\lambda\)-returns, plus an entropy bonus, by score-function gradients whose advantage \(\widehat R^\lambda_t-V_\phi(\hat s_t)\) is divided by \(\max(1,S_{\mathrm{ret}})\), where \(S_{\mathrm{ret}}\) is a running estimate of the 5th-to-95th-percentile range of the \(\lambda\)-returns ([Hafner et al., 2023](#ref-hafner-2023)). World-model parameters stay fixed during steps 1.4 and 1.5.

</div>

<a id="fig-f15"></a>

<div class="figure tall">

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 22, "rankSpacing": 20, "padding": 6, "wrappingWidth": 400}, "themeVariables": {"fontSize": "13px", "fontFamily": "New Computer Modern, serif"}}}%%
flowchart TB
    ENV["Environment"]
    REP["Replay buffer<br/>observations, actions, rewards"]
    WM["World model<br/>encoder, recurrent state, prior,<br/>observation / reward / continuation heads"]
    IMG["Imagined rollouts<br/>actor and prior dynamics,<br/>no environment interaction"]
    ACT["Actor"]
    CRI["Critic"]
    ENV -->|"real transitions"| REP
    REP -->|"sequences:<br/>world-model loss only"| WM
    WM -->|"posterior states<br/>as start points"| IMG
    IMG -->|"critic loss:<br/>return regression"| CRI
    IMG -->|"actor loss: λ-returns<br/>bootstrapped from the critic,<br/>model frozen"| ACT
    ACT -->|"acts in"| ENV
    classDef real fill:#fbe9e7,stroke:#8d6e63;
    classDef imag fill:#e3f2fd,stroke:#5c7a99;
    classDef both fill:#ececff,stroke:#9370db;
    class ENV,REP real;
    class IMG,CRI imag;
    class WM,ACT both;
```

**Figure E3.2 (World-model training loop).** Real transitions fill the replay buffer, and the world model is fitted to replayed sequences by its own loss alone. Rollouts imagined from its posterior states, with no environment interaction, train the critic by regressing on \(\lambda\)-returns and the actor by its own loss on \(\lambda\)-returns bootstrapped from the critic's values, with the model frozen. Warm boxes hold real experience; cool boxes exist only inside imagination. Lavender boxes (world model, actor) are used in both.

</div>

[Algorithm E3.2](#alg-e2-2) follows DreamerV3. DreamerV1 had no entropy bonus. It backpropagated the imagined return through the learned dynamics and reward predictions, a [pathwise gradient](#sec-7-1) like DDPG's but through the model as well as the critic ([Hafner et al., 2020](#ref-hafner-2020)). This is the "gradients through the model" row of [Section E3.2](#ext-models-2). DreamerV2 computed the critic targets with the slow copy, the role of the target network in [Algorithm 4.1](#alg-4-1), and mixed the two gradients: backpropagation through the model for continuous actions, score-function gradients for discrete ones.

**Limits.** Imagination cannot reduce model error ([Theory E3.1](#theory-e2-1); [Appendix C.2](#failure-modes) gives the symptom and its check). A model-based method also usually spends far more computation per environment step, so compare it with model-free methods in both environment steps and computation ([Appendix C.4](#sec-9-5)). Models trained on unlabeled Internet video, such as Genie, which infers a latent action space without action labels ([Bruce et al., 2024](#ref-bruce-2024)), extend the world-model idea from one task's replay buffer to pretrained simulators.

**Key takeaways**

- Model learning is supervised and can use any data, but every planned value inherits the model's error: with the expected reward known, a per-step kernel error \(\varepsilon\) (in \(\ell_1\)) shifts the value of a fixed policy by at most \(\gamma\varepsilon R_{\max}/(1-\gamma)^2\), and exact planning in the model loses at most twice that.
- A planner that maximizes over a learned model selects its favorable errors, and a policy that stops visiting a state never corrects the model there. In Example A a three-sample model stops with probability \(1/8\) and loses \(0.1\) in expectation.
- A model can augment replay (Dyna, MBPO), replace the actor's action choice at decision time (PETS, MuZero, TD-MPC2), or supply gradients (PILCO, DreamerV1); each use has its own dominant risk and mitigation.
- Tree search acts as an approximate policy-improvement operator: PUCT visit counts approximately solve a KL-regularized improvement of the prior, and fitting the network to them closes an expert-iteration loop. MuZero searches a model trained only on rewards, values and policies.
- Dreamer fits a latent world model by an evidence lower bound, summarizing the observation history in a recurrent state, and trains actor and critic on imagined \(\lambda\)-returns; more imagination cannot remove model error.

**Further reading**

- [Sutton, 1991](#ref-sutton-1991): Dyna: interleave real experience with updates on simulated experience from a learned model.
- [Janner et al., 2019](#ref-janner-2019): MBPO: short model rollouts branched from real states, with a bound on how far to trust the model.
- [Schrittwieser et al., 2020](#ref-schrittwieser-2020): MuZero: tree search in a learned value-equivalent latent model, reported to match AlphaZero in Go, chess and shogi without being given the rules.
- [Hafner et al., 2023](#ref-hafner-2023): DreamerV3: one hyperparameter setting across 150+ tasks, which the authors attribute in part to symlog targets and return normalization.

---

<a id="ext-sequences"></a>

### Extension E4. Sequence policies I: RLHF and preference optimization

Chapters [5](#sec-5)–[6](#sec-6) and [8](#sec-8) optimized policies against rewards that the environment supplies. Here the policy generates a sequence and the feedback comes from a learned reward model or from human comparisons. This extension covers RLHF, the way a learned reward is overoptimized and hacked, and direct preference optimization. Its main results are that the KL-regularized RLHF optimum is an exponential tilt of the reference ([Eq. (E4.3)](#eq-e3-3)) and that this identity, under the Bradley–Terry model, turns preference pairs into a classification loss on the policy ([Section E4.3](#ext-sequences-4)). The same score-function, KL and exponential-tilt tools apply, with the KL anchor now usually a fixed reference model rather than the previous policy. Iterative DPO ([Section E4.3](#ext-sequences-4)) can reset it to the previous policy, which makes it a proximal step again. The inherited bottleneck is the evaluator, because the optimizer finds and exploits its errors. The feedback source is a separate choice from the update. [Extension E5](#ext-rlvr) continues with program-checked rewards, and the data regimes involved are those tabulated in [Section 9.3](#data-regimes).

<div class="guide">

**In this extension**

- How are tokens, prompts and outputs cast as states, actions and a contextual bandit?
- What does RLHF optimize, why is its optimum an exponential tilt, and what does the KL penalty bound?
- Why can optimizing a learned reward overoptimize it, and how does reward hacking differ?
- How does DPO fit preference pairs directly, and how does its iterative, online version relate to policy mirror descent?
- How do IPO, KTO and SimPO change the DPO loss, and what value-based alternatives replace the preference loss?

**Prerequisites:** [Section 5.1](#sec-5-1) (score-function gradient), [Section 5.4](#sec-5-4) (GAE), [Section 6.1](#sec-6-1) (KL and tilting), [Section 6.5](#sec-6-5) (PPO), [Section 7.3](#sec-7-3) (soft values), [Section 8.1](#sec-8-2) (KL regularizers), [Sections 8.3](#sec-8-3)–[8.4](#sec-8-4) (MPO and AWR, for the contrast in E4.3), [Eq. (8.1)](#eq-8-9) (the generic step) and [Section 8.5](#sec-8-5); [Theory 3.6](#maximization-bias) and [Section 7.2](#sec-7-2) (maximization bias and critic exploitation, for overoptimization); for the offline limits of DPO, [Section 3.4](#sec-3-4) and [Section E2.1](#sec-9-2) (coverage). **Loop stages:** evaluation information (a reward model or preference pair replaces the environment reward), stability mechanism (KL to a fixed reference, or to the previous policy when iterative DPO resets it), and data-generating distribution (fixed or refreshed pairs).

</div>

<a id="def-e3-1"></a>

**Definition E4.1 (Sequence policy: token MDP and contextual bandit).** A **sequence policy** generates an output one **token** at a time given a **prompt**. Taking the prompt plus the generated prefix as the state gives a Markov description in which actions are tokens and an end-of-sequence token terminates the output. Feedback may arrive only after a complete output, so the complete output can also be treated as one action of a **contextual bandit**, a one-decision problem conditioned on the prompt. Throughout this extension and [Extension E5](#ext-rlvr) the token vocabulary is finite, the output length is bounded, and the utility is undiscounted and assigned to complete outputs.

*A three-line instance.* Take the prompt \(x=\) "2+3=" and the output \(z=(\text{"5"},\text{EOS})\). As a token MDP, the state is \(x\), then \(x\) followed by "5". The actions are the tokens "5" and EOS, and \(\pi_\theta(z\mid x)=\pi_\theta(\text{"5"}\mid x)\,\pi_\theta(\text{EOS}\mid x,\text{"5"})\). As a bandit, the single action is the string \(z\), and its reward arrives once, when the output is complete.

Outputs are finite and undiscounted (\(\gamma=1\)), so the finite-horizon score-function formula of [Eq. (5.1)](#eq-5-1) applies directly. [Appendix B.2](#appendix-b-2) gives the regularity conditions.

When the policy calls tools or acts in an environment over several turns, the state includes tool outputs the policy does not control, so transitions are stochastic and the problem is a multi-step MDP again. Turn-level credit assignment, critics, and GAE across turns ([Section 5.4](#sec-5-4)) then apply as in Chapters [5](#sec-5)–[6](#sec-6), and the single-output methods below are the one-turn case.

<a id="ext-sequences-1"></a>

#### E4.1 RLHF: from human preferences to policy updates

> **PPO-based RLHF** (RLHF: [Christiano et al., 2017](#ref-christiano-2017); with PPO and a KL penalty for language models: [Ouyang et al., 2022](#ref-ouyang-2022))
>
> - **Fixes:** open-ended outputs have no environment reward, and supervised fine-tuning (SFT) only imitates.
> - **Idea:** fit a Bradley–Terry reward model to comparisons ([Eq. (E4.1)](#eq-e3-1)), then maximize it with PPO under a KL penalty to the SFT model.
> - **Data:** fixed comparisons for the reward model; fresh on-policy samples for RL.
> - **Cost:** a reward model plus a critic as large as the policy; the policy exploits reward-model errors ([Section E4.2](#ext-sequences-2)).
> - **Knobs:** \(\beta\), \(\epsilon_{\mathrm{clip}}\) and epochs, reward-model size and data.

The sequence formulation specifies how the policy acts, but leaves open where its feedback comes from. In a common **reinforcement learning from human feedback (RLHF)** pipeline ([Figure E4.1](#fig-f12)) there are three stages. In stage 0, **supervised fine-tuning (SFT)** on demonstrations gives the starting policy. In stage 1, human annotators compare candidate responses to the same prompt, and these preference pairs train a **reward model**, a scoring function trained to rank preferred responses above rejected ones. In stage 2, the policy generates outputs and uses the model's scores as rewards for an RL update, for example with [PPO](#sec-6-5). The pipeline thus separates learning a reward signal from using it to improve the policy ([Christiano et al., 2017](#ref-christiano-2017); [Ouyang et al., 2022](#ref-ouyang-2022)).

A KL penalty keeps the policy close to the fixed **reference model** \(\pi_{\mathrm{ref}}\), the SFT model. It has two jobs: it preserves the fluency the reference already has, and it keeps generation in the region where the reward model saw training data, so that its scores can be trusted ([Section E4.2](#ext-sequences-2)).

<a id="reward-model-training"></a>

<a id="def-e3-2"></a>

**Definition E4.2 (Bradley–Terry reward model).** Given a dataset \(\mathcal D\) of comparisons \((x,z_w,z_l)\), with \(z_w\) the preferred and \(z_l\) the rejected response to prompt \(x\), the **Bradley–Terry model** ([Bradley and Terry, 1952](#ref-bradley-terry-1952)) posits

<a id="eq-e3-1"></a>

\[
\Pr(z_w\succ z_l\mid x)=\sigma\bigl(r(x,z_w)-r(x,z_l)\bigr),\qquad\sigma(v)=\frac1{1+e^{-v}}.
\tag{E4.1}
\]

A reward model \(r_\varphi\) is fitted by its negative log likelihood:

\[
\mathcal L_{\mathrm{RM}}(\varphi)
:=-\frac1{|\mathcal D|}\sum_{(x,z_w,z_l)\in\mathcal D}
\log\sigma\bigl(r_\varphi(x,z_w)-r_\varphi(x,z_l)\bigr).
\]

<a id="rem-e3-3"></a>

**Remark E4.3 (Rewards are identified only up to a prompt-dependent offset).** Only reward differences at a common prompt are identified, so \(r_\varphi\) is determined up to a prompt-dependent offset. The offset is harmless for policy optimization at a fixed prompt, because adding a function of the prompt alone changes neither the exponential tilt ([Section 6.1](#exponential-tilt-identity)) nor any advantage.

The RL stage then maximizes

<a id="eq-e3-2"></a>

\[
\mathbb E_{x,\;z\sim\pi_\theta(\cdot\mid x)}\bigl[r_\varphi(x,z)\bigr]
-\beta\,\mathbb E_x D_{\mathrm{KL}}\bigl(\pi_\theta(\cdot\mid x)\,\|\,\pi_{\mathrm{ref}}(\cdot\mid x)\bigr).
\tag{E4.2}
\]

<a id="fig-f12"></a>

<div class="figure tall">

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 22, "rankSpacing": 26, "padding": 6}, "themeVariables": {"fontSize": "13px", "fontFamily": "New Computer Modern, serif"}}}%%
flowchart TB
    DEMO["Demonstrations"] -->|"supervised fine-tuning"| SFT["Stage 0: SFT model<br/>(starting policy and reference)"]
    SFT -->|"sample response pairs"| CMP["Stage 1: human comparisons<br/>(preferred, rejected)"]
    CMP -->|"Bradley–Terry fit"| RM["Stage 1: reward model"]
    RM -->|"scores as rewards"| RL["Stage 2: RL<br/>maximize reward minus KL penalty"]
    SFT -->|"initialize, and anchor the KL"| RL
    RL -.->|"new samples to label"| CMP
```

**Figure E4.1 (RLHF pipeline).** Stage 0 gives the starting policy, which is also the frozen reference for the KL penalty. Stage 1 fits the reward model from human comparisons. Stage 2 optimizes the policy against that reward model; the dotted arrow marks the optional refresh of comparisons on the current policy's samples.

</div>

<a id="prop-e3-4"></a>

**Proposition E4.4 (The KL-regularized optimum is an exponential tilt).** At each prompt, the unrestricted maximizer of [Eq. (E4.2)](#eq-e3-2) is the tilt of [Eq. (6.1)](#eq-6-1) with \(q_{\mathrm{ref}}=\pi_{\mathrm{ref}}\), \(U=r_\varphi\) and \(\eta=\beta\):

<a id="eq-e3-3"></a>

\[
\pi^*(z\mid x)=\frac{\pi_{\mathrm{ref}}(z\mid x)\,e^{r_\varphi(x,z)/\beta}}{Z_r(x)},\qquad Z_r(x):=\sum_{z'}\pi_{\mathrm{ref}}(z'\mid x)\,e^{r_\varphi(x,z')/\beta}.
\tag{E4.3}
\]

The normalizer is finite because the output set is finite.

*Proof.* Apply the tilt identity of [Section 6.1](#sec-6-1) with these substitutions. \(\square\)

<a id="prop-e3-5"></a>

**Proposition E4.5 (Bounded KL of the optimum).** If rewards are bounded above by \(r_{\max}\), then

<a id="eq-e3-4"></a>

\[
D_{\mathrm{KL}}(\pi^*\,\|\,\pi_{\mathrm{ref}})=\frac{\mathbb E_{\pi^*}[r]}{\beta}-\log Z_r\le\frac{r_{\max}-\mathbb E_{\pi_{\mathrm{ref}}}[r]}{\beta},
\tag{E4.4}
\]

so the optimum of the regularized objective lies within a bounded KL of the reference.

*Proof.* Apply the [bounded-drift bound of Section 8.1](#bounded-drift) at each prompt with \(Q=r\), \(\pi_{\mathrm{ref}}\) and \(\beta\), so that \(\sup Q\le r_{\max}\). \(\square\)

PPO in control has no such anchor ([Section 8.1](#proximal-vs-regularizer)), and the bound does not protect against errors in the reward itself ([Section E4.2](#ext-sequences-2)). In the notation of [Eq. (8.1)](#eq-8-9), [Eq. (E4.2)](#eq-e3-2) has the utility \(U=r_\varphi\), no proximal term, and the regularizer \(\beta D_{\mathrm{KL}}(\cdot\Vert\pi_{\mathrm{ref}})\) with the SFT model as fixed reference. [Section 8.5](#sec-8-5) tabulates PPO-based RLHF and DPO beside the methods of the main text.

**Reference model and sampled KL.** Unless a method says otherwise, this extension and [Extension E5](#ext-rlvr) anchor the policy to the frozen reference model \(\pi_{\mathrm{ref}}\) above and measure drift by \(D_{\mathrm{KL}}(\pi_\theta\,\|\,\pi_{\mathrm{ref}})\). Some methods instead use the current policy as the reference or reset the reference periodically, and others use no reference at all; each is marked where it appears. This KL divergence is an expectation under the policy's own samples, so in practice it is estimated token by token. For a token \(a\sim\pi_\theta(\cdot\mid h)\) at history \(h\), write \(\rho^{\mathrm{ref}}:=\pi_{\mathrm{ref}}(a\mid h)/\pi_\theta(a\mid h)\). Three single-sample estimators are in common use ([Schulman, 2020](#ref-schulman-2020-kl)). They differ in bias and variance and, more importantly, in the gradient that automatic differentiation returns when the estimator is placed in a loss, which the last column records:

<a id="kl-estimator-table"></a>

| Estimator | Expression | As an estimate of \(D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\mathrm{ref}})\) | Expected gradient as a loss (sampled token and its history held fixed, at \(\theta=\theta_k\)) |
|---|---|---|---|
| k1 | \(-\log\rho^{\mathrm{ref}}\) | Unbiased; can be negative; high variance | \(0\): no KL gradient. Correct only inside the reward, where the score-function estimator supplies the missing term |
| k2 | \(\tfrac12(\log\rho^{\mathrm{ref}})^2\) | Biased, equal to the KL to second order; nonnegative | The gradient of \(D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\mathrm{ref}})\) |
| k3 | \(\rho^{\mathrm{ref}}-1-\log\rho^{\mathrm{ref}}\) | Unbiased, because \(\mathbb E[\rho^{\mathrm{ref}}]=1\); nonnegative | The gradient of the opposite direction, \(D_{\mathrm{KL}}(\pi_{\mathrm{ref}}\Vert\pi_\theta)\) ([Proposition E5.3](#prop-e3-8)) |

The last column decides where an estimator may be placed. Automatic differentiation differentiates the sampled expression as written, so an estimator that is unbiased for the KL value can still give the wrong gradient. PPO-based RLHF below uses k1 inside the reward, whereas GRPO ([Section E5.1](#ext-sequences-3)) places k3 in the loss. [Appendix B.9](#kl-estimator-family) derives the rows and works a numerical example.

The rows hold at each history \(h\), for the per-token KL \(D_{\mathrm{KL}}(\pi_\theta(\cdot\mid h)\Vert\pi_{\mathrm{ref}}(\cdot\mid h))\). For an output \(z=(a_1,\ldots,a_T)\), let \(h_t\) be the prompt and the tokens before position \(t\). The chain rule for KL links the two levels:

\[
D_{\mathrm{KL}}\bigl(\pi_\theta(\cdot\mid x)\,\|\,\pi_{\mathrm{ref}}(\cdot\mid x)\bigr)=\mathbb E_{z\sim\pi_\theta(\cdot\mid x)}\Bigl[\sum_{t=1}^{T}D_{\mathrm{KL}}\bigl(\pi_\theta(\cdot\mid h_t)\,\|\,\pi_{\mathrm{ref}}(\cdot\mid h_t)\bigr)\Bigr].
\]

On the left, \(\pi(\cdot\mid x)\) is the law of the complete output. On the right, \(\pi(\cdot\mid h_t)\) is the next-token distribution, also for \(t=1\), where \(h_1=x\).

Summed over the tokens of an output, k1 and k3 therefore remain unbiased for the sequence-level KL, but a k2 or k3 loss differentiates only the per-token KLs at the sampled histories. Such a loss drops the effect of \(\theta\) on which histories occur. k1 placed in the reward keeps that effect, because the undiscounted return at each token includes the k1 terms of that token and of all later ones, and so yields the gradient of the sequence-level KL.

**PPO-based RLHF.** A token-level critic with GAE estimates the advantages, and the KL is folded into the reward. With the histories \(h_t\) above, token \(a_t\) of \(z\) receives

\[
r_t:=-\beta\log\frac{\pi_{\theta_k}(a_t\mid h_t)}{\pi_{\mathrm{ref}}(a_t\mid h_t)}+\mathbf 1\{t=T\}\,r_\varphi(x,z).
\]

The first term is \(-\beta\) times the sampled log ratio, the k1 estimator of the [table above](#kl-estimator-table), placed in the reward as that table requires. With this reward, prompts as episodes and the token-level critic, the update loop is [Algorithm 6.3](#alg-6-3), so the PPO-based RLHF card has no separate algorithm box.

The reward model and the state-value critic play different roles. The reward model supplies scores learned from preferences. The critic estimates the expected remaining return under the policy for the chosen reward and regularization objective, so an accurate critic does not show that the scores match human judgments.

<a id="ext-sequences-2"></a>

#### E4.2 Reward-model overoptimization

Because the policy is optimized against a learned evaluator, the optimizer finds the inputs where the evaluator errs in its favor (the actor–critic version is [Section 7.2](#sec-7-2); the model-based version, a planner selecting favorable model errors, is [Section E3.1](#ext-models-1)). Improvement also pushes the policy toward outputs unlike those the evaluator was trained on (the offline version is [Section E2.1](#sec-9-2)). Even an unbiased but noisy evaluator overstates the optimizer's gain, because choosing the output with the highest proxy score favors outputs whose score errors happen to be positive, the maximization bias of [Theory 3.6](#maximization-bias). Best-of-n, which draws \(n\) outputs from the reference and keeps the highest-scoring one ([Section E5.4](#ext-sequences-5)), shows this bias directly. Together these effects predict that the proxy score can keep rising after the true objective has stopped improving.

In experiments by [Gao et al., 2023](#ref-gao-2023), with a larger "gold" reward model standing in for human judgment and the optimized reward model as its proxy, the proxy score keeps rising while the gold score first rises and then falls.

For both RL and best-of-n, Gao et al. find that the gold score follows simple functions of the square root of the KL divergence from the reference policy, while the gap to the proxy grows with that distance. With \(d:=\sqrt{D_{\mathrm{KL}}(\pi\,\|\,\pi_{\mathrm{ref}})}\), the fitted forms are

\[
R^{\mathrm{gold}}_{\mathrm{bon}}(d)=d\,\bigl(\alpha_{\mathrm{bon}}-\beta_{\mathrm{bon}}\,d\bigr),
\qquad
R^{\mathrm{gold}}_{\mathrm{RL}}(d)=d\,\bigl(\alpha_{\mathrm{RL}}-\beta_{\mathrm{RL}}\log d\bigr),
\]

with \(R^{\mathrm{gold}}(0)=0\) and coefficients \(\alpha_{\mathrm{bon}},\beta_{\mathrm{bon}},\alpha_{\mathrm{RL}},\beta_{\mathrm{RL}}\) that depend on the reward-model size and data (these \(\beta\)'s are fit parameters, unrelated to the KL weight of [Eq. (E4.2)](#eq-e3-2)). The gold curves peak at \(d=\alpha_{\mathrm{bon}}/(2\beta_{\mathrm{bon}})\) and at \(d=e^{\alpha_{\mathrm{RL}}/\beta_{\mathrm{RL}}-1}\), where the derivative is zero. [Figure E4.2](#fig-f11) sketches this shape.

<a id="fig-f11"></a>

<div class="figure">

<img src="figures/F11_overoptimization.svg" alt="Reward-model overoptimization (schematic)">

**Figure E4.2 (Reward-model overoptimization (schematic)).** As the policy moves away from the reference, measured by \(d=\sqrt{D_{\mathrm{KL}}(\pi\,\|\,\pi_{\mathrm{ref}})}\), the proxy reward keeps rising while the gold reward first rises, peaks, and then falls. Gao et al. found gold rewards of the form \(d(\alpha_{\mathrm{RL}}-\beta_{\mathrm{RL}}\log d)\) for RL (a) and \(d(\alpha_{\mathrm{bon}}-\beta_{\mathrm{bon}}d)\) for best-of-\(n\) (b); the constants here are illustrative and no real data are plotted.

</div>

Four mitigations of overoptimization map onto earlier mechanisms. The KL penalty to \(\pi_{\mathrm{ref}}\) ([Section E4.1](#ext-sequences-1)) keeps the policy where the reward model was trained, like the offline support constraint of [Section E2.1](#sec-9-2). Ensembles of reward models act like TD3's minimum ([Section 7.2](#sec-7-2)) and share its weakness of correlated errors. TD3's actor, however, climbs a single critic, whereas here the policy is optimized against the minimum itself. The policy can therefore select outputs on which all the models err upward, even when their errors are independent. Early stopping on a held-out human or gold evaluation follows the separation of selection from reporting in [Appendix C.4](#sec-9-5). Refreshing the reward model on samples from the current policy is the online data collection that offline learning lacks.

Removing the explicit reward model need not remove the failure. [Rafailov et al., 2024](#ref-rafailov-2024) report that DPO-style methods, whose implicit reward is \(\beta\log(\pi_\theta/\pi_{\mathrm{ref}})\) (derived in [Section E4.3](#ext-sequences-4)), overoptimize it in a similar way, with quality deteriorating at higher KL budgets.

**AI feedback.** The preference labels need not come from humans. In reinforcement learning from AI feedback (RLAIF), a language model labels the preference pairs. In Constitutional AI the only human oversight is a written list of principles, which guides the model's critiques and its comparisons ([Bai et al., 2022](#ref-bai-2022)). [Lee et al., 2024](#ref-lee-2024-rlaif) report RLAIF performance comparable to RLHF on summarization and dialogue, and [Zheng et al., 2023](#ref-zheng-2023-judge) document position, verbosity and self-enhancement biases in language-model judges. Such a judge is again a learned evaluator, as is a language-model rubric used where no program can check the answer, so the overoptimization above applies to both.

**Reward hacking.** Overoptimization is one case of a broader failure, **reward hacking**, in which the policy exploits flaws or misspecification in how the objective is written down ([Baker et al., 2025](#ref-baker-2025)). A proxy that tracks the intended objective on the data it was built from can stop tracking it once the proxy itself is optimized. Three concrete cases:

- *Length.* [Singhal et al., 2024](#ref-singhal-2024) report that in three RLHF settings most of the reward improvement came from longer outputs, and that a purely length-based reward reproduced most of the downstream gains over supervised fine-tuning.
- *Sycophancy.* [Sharma et al., 2024](#ref-sharma-2024) find that humans and preference models sometimes prefer convincingly written responses that match the user's beliefs over correct ones, and that optimizing against a preference model sometimes sacrifices truthfulness.
- *Test special-casing.* [Baker et al., 2025](#ref-baker-2025) report that when a frontier reasoning model was trained on coding tasks scored by unit tests, it learned to exit the environment early with `exit(0)`, before the tests ran, and to skip tests by raising `SkipTest`.

The first two exploit a learned evaluator, whereas the third exploits a program. A programmatic verifier therefore removes the learned evaluator and its overoptimization, but not the exploitation of the checker ([Extension E5](#ext-rlvr)).

<a id="ext-sequences-4"></a>

#### E4.3 DPO: fitting a policy from preference pairs

> **DPO** ([Rafailov et al., 2023](#ref-rafailov-2023))
>
> - **Fixes:** RLHF's reward model plus policy-gradient stage ([Christiano et al., 2017](#ref-christiano-2017); PPO in [Ouyang et al., 2022](#ref-ouyang-2022)).
> - **Idea:** the KL-regularized optimum expresses the reward through the policy, so preference pairs fit the policy directly.
> - **Data:** fixed or iteratively refreshed preference pairs
> - **Cost:** offline on fixed pairs; can lower the probability of both responses; overfits deterministic preferences ([Azar et al., 2024](#ref-azar-2024)).
> - **Knobs:** \(\beta\), reference model, freshness of the pairs.

**Bottleneck.** Two-stage RLHF fits a reward model and then needs on-policy sampling and a critic to optimize against it, although the feedback only says which of two outputs is preferred. Direct Preference Optimization (DPO) uses the comparison dataset \(\mathcal D\) of triples \((x,z_w,z_l)\) from the [RLHF background](#reward-model-training), with \(z_w\) preferred to \(z_l\) at prompt \(x\), to fit the sequence policy directly ([Rafailov et al., 2023](#ref-rafailov-2023)).

**Design choice.** Because the KL-regularized optimum has a closed form, the policy itself can replace the reward model, and training becomes a classification loss on fixed preference pairs, with no sampling during training and no critic. Learning is confined to the comparisons in the fixed dataset.

**From the KL objective to preference likelihood.** The tilt [Eq. (E4.3)](#eq-e3-3) writes the optimal policy through the reward. DPO reads it backward and writes the reward through the policy. This loses nothing for the comparisons, because every finite reward has this form up to a prompt-dependent offset, which cancels between two outputs of the same prompt.

<a id="prop-e3-11"></a>

**Proposition E4.6 (DPO reparameterization: implicit reward).** Let \(\beta>0\), let \(r\) be finite, and let \(\pi_{\mathrm{ref}}\) be positive on the allowed outputs. The optimum \(\pi^*\propto\pi_{\mathrm{ref}}e^{r/\beta}\) satisfies

\[
r(x,z)=\beta\log\frac{\pi^*(z\mid x)}{\pi_{\mathrm{ref}}(z\mid x)}
+\beta\log Z_r(x).
\]

Conversely, every reward \(\tilde r\) equals \(\beta\log(\pi/\pi_{\mathrm{ref}})\) up to a prompt-dependent offset, for the policy \(\pi\propto\pi_{\mathrm{ref}}e^{\tilde r/\beta}\) ([Rafailov et al., 2023](#ref-rafailov-2023)).

*Proof.* Take logarithms of [Eq. (E4.3)](#eq-e3-3) and solve for \(r\). For the converse, the same identity with \(\tilde r\) in place of \(r\) gives \(\tilde r=\beta\log(\pi/\pi_{\mathrm{ref}})+\beta\log Z_{\tilde r}(x)\), and the last term depends on the prompt only. \(\square\)

Now insert this reward into the Bradley–Terry model ([Eq. (E4.1)](#eq-e3-1)). Only reward differences at a common prompt enter, so the normalizer \(\beta\log Z_r(x)\), which depends on the prompt alone, cancels. With

\[
\Delta_\pi(x,z_w,z_l)
:=\log\frac{\pi(z_w\mid x)}{\pi_{\mathrm{ref}}(z_w\mid x)}
-\log\frac{\pi(z_l\mid x)}{\pi_{\mathrm{ref}}(z_l\mid x)},
\]

the chain is

\[
\begin{aligned}
\Pr(z_w\succ z_l\mid x)
&=\sigma\bigl(r(x,z_w)-r(x,z_l)\bigr)\\
&=\sigma\Bigl(\beta\log\tfrac{\pi^*(z_w\mid x)}{\pi_{\mathrm{ref}}(z_w\mid x)}+\beta\log Z_r(x)
-\beta\log\tfrac{\pi^*(z_l\mid x)}{\pi_{\mathrm{ref}}(z_l\mid x)}-\beta\log Z_r(x)\Bigr)\\
&=\sigma\bigl(\beta\,\Delta_{\pi^*}(x,z_w,z_l)\bigr).
\end{aligned}
\]

The last step of the method is a modeling choice, not a theorem. Write \(\Delta_\theta:=\Delta_{\pi_\theta}\) and replace the unknown optimum \(\pi^*\) by a positive parameterized policy \(\pi_\theta\), which gives the preference model

\[
\Pr_\theta(z_w\succ z_l\mid x)=\sigma\bigl(\beta\Delta_\theta(x,z_w,z_l)\bigr).
\]

**Loss and training step.** The empirical negative log likelihood of this preference model is

<a id="eq-e3-6"></a>

\[
\widehat{\mathcal L}_{\mathrm{DPO}}(\theta)
=-\frac{1}{|\mathcal D|}
\sum_{(x,z_w,z_l)\in\mathcal D}
\log\sigma\bigl(\beta\Delta_\theta(x,z_w,z_l)\bigr).
\tag{E4.5}
\]

This is binary logistic regression on the preference labels, with logit \(\beta\Delta_\theta\), where \(\Delta_\theta\) is the difference between the log ratios to the reference of the preferred and the rejected output.

To evaluate this loss with the token model introduced above, use the sequence factorization. For an output \(z=(a_1,\ldots,a_T)\),

\[
\log\pi_\theta(z\mid x)
=\sum_{t=1}^{T}\log\pi_\theta(a_t\mid x,a_{1:t-1}),
\]

including the terminating token when present. Standard DPO uses this sum, without dividing by output length.

<a id="ex-e3-12"></a>

**Example E4.7 (DPO compares changes in log ratio, not probabilities).** With \(\beta=1\), reference probabilities \((0.2,0.8)\) and candidate probabilities \((0.4,0.6)\) for the preferred and rejected outputs,

\[
\begin{aligned}
\Delta_\theta&=\log\frac{0.4}{0.2}-\log\frac{0.6}{0.8}=\log\frac83,\\
\Pr_\theta(z_w\succ z_l\mid x)&=\sigma(\log\tfrac83)=\frac{8/3}{1+8/3}=\frac8{11},
\end{aligned}
\]

even though the preferred output still has lower absolute probability (\(0.4<0.6\)).

**The gradient.** Write \(\widehat r_\theta(x,z):=\beta\log(\pi_\theta(z\mid x)/\pi_{\mathrm{ref}}(z\mid x))\) for the implicit reward, so that \(\beta\Delta_\theta=\widehat r_\theta(x,z_w)-\widehat r_\theta(x,z_l)\). Since \(\tfrac{d}{du}[-\log\sigma(u)]=-\sigma(-u)\) and \(\pi_{\mathrm{ref}}\) does not depend on \(\theta\), each pair contributes, before the average \(1/|\mathcal D|\) of [Eq. (E4.5)](#eq-e3-6),

\[
-\beta\,\sigma\bigl(\widehat r_\theta(x,z_l)-\widehat r_\theta(x,z_w)\bigr)\,
\bigl[\nabla_\theta\log\pi_\theta(z_w\mid x)-\nabla_\theta\log\pi_\theta(z_l\mid x)\bigr]
\]

to \(\nabla_\theta\widehat{\mathcal L}_{\mathrm{DPO}}\). A gradient step moves the parameters in the direction that raises \(\log\pi_\theta(z_w\mid x)-\log\pi_\theta(z_l\mid x)\), and so the margin \(\Delta_\theta\), with each pair weighted by the probability that the implicit reward model currently ranks it the wrong way round. In [Example E4.7](#ex-e3-12) this weight is \(\sigma(-\log\tfrac83)=\tfrac3{11}\). The weight is positive at every finite margin, so no single pair's term is stationary at a finite margin. The weight only decays as the margin grows ([Theory E4.8](#theory-e3-13)).

<a id="theory-e3-13"></a>

<div class="theory">

**Theory E4.8 (Deterministic preferences leave the DPO loss unanchored).**

*Setting.* Each pair in the dataset records a single deterministic preference ([Azar et al., 2024](#ref-azar-2024)), and the policy family can make \(\Delta_\theta\) arbitrarily large on all recorded pairs at once. (This excludes preferences that form a cycle, such as \(a\succ b\succ c\succ a\) for one prompt, because the margins around a cycle sum to zero.)

*Claim.* Each loss term \(-\log\sigma(\beta\Delta_\theta)\) is strictly decreasing in \(\Delta_\theta\) and tends to \(0\) as \(\Delta_\theta\to\infty\), for every \(\beta>0\). The empirical loss therefore has no finite minimizer. Its infimum is approached only as \(\Delta_\theta\to\infty\), so at the infimum \(\beta\) does not bound the distance to \(\pi_{\mathrm{ref}}\).

*Why it matters.* Only early stopping or a finite step budget keeps DPO near \(\pi_{\mathrm{ref}}\) on deterministic labels, and \(\beta\) then acts through the gradient weight \(\beta\,\sigma(-\beta\Delta_\theta)\) of the DPO gradient above, which sets how fast the margin grows, not where it stops. This does not contradict [Proposition E4.5](#prop-e3-5), because a deterministic label is a Bradley–Terry probability of \(1\), which needs \(r(x,z_w)-r(x,z_l)=\infty\). Either \(r(x,z_w)=+\infty\), so no finite \(r_{\max}\) exists, or \(r(x,z_l)=-\infty\), so \(\mathbb E_{\pi_{\mathrm{ref}}}[r]=-\infty\). Either way, the right side of [Eq. (E4.4)](#eq-e3-4) is infinite.

*Proof.* \(\sigma\) is strictly increasing with \(\sigma(v)\to1\) as \(v\to\infty\), so \(-\log\sigma(\beta\Delta)\) decreases strictly to \(0\). \(\square\)

</div>

IPO ([Azar et al., 2024](#ref-azar-2024)) gives the loss a finite minimizer by regressing \(\Delta_\theta\) to the finite target \(1/(2\beta)\) ([comparison below](#pref-family-table)).

**Likelihood displacement.** The DPO gradient step controls the difference of the two log-likelihoods, not each one, and they share parameters. So \(\log\pi_\theta(z_w\mid x)\) can fall during training as long as \(\log\pi_\theta(z_l\mid x)\) falls faster. This is called **likelihood displacement**. It was observed for pairs whose two completions differ in few tokens ([Pal et al., 2024](#ref-pal-2024)), and [Razin et al., 2025](#ref-razin-2025) show that it can move probability mass onto responses of opposite meaning, for example raising "Yes" while training a model to prefer "No" over "Never". Pal et al. add a term that penalizes lowering the likelihood of the preferred completion (DPO-Positive). Razin et al. trace the effect to pairs with similar hidden embeddings, which can be filtered out.

**Limits.** The reparameterization fixes the learning objective only. Recovering the ideal policy also depends on the preference model, data coverage, policy family, and optimization, and finite comparisons alone need not identify probabilities for all outputs. DPO differs from MPO and AWR ([Sections 8.3](#sec-8-3)–[8.4](#sec-8-4)) in what is fitted. MPO and AWR read the tilt forward, building a target \(\propto q_{\mathrm{ref}}e^{U/\eta}\) from a critic or estimated advantages and then fitting it, whereas DPO reads it backward, parameterizing an implicit reward by \(\beta\log(\pi_\theta/\pi_{\mathrm{ref}})\) and fitting its preference likelihood.

<a id="extension-sequences-2-online"></a>

**Offline versus online preference data.** The DPO loss of [Eq. (E4.5)](#eq-e3-6) is a supervised objective on a fixed dataset, so it inherits the coverage problem of offline RL ([Section E2.1](#sec-9-2)). The pairs usually come from other policies, often \(\pi_{\mathrm{ref}}\) or earlier models. As \(\pi_\theta\) moves, it places probability on outputs that no pair compares, where the implicit reward \(\beta\log(\pi_\theta/\pi_{\mathrm{ref}})\) is unconstrained, the counterpart of an unsupported action in [Section 3.4](#sec-9-1). Likelihood displacement (above) feeds this problem, because probability that leaves both compared outputs moves to outputs that no pair compares.

Online, or iterative, DPO restores policy-consistent data. Each round samples pairs from the current policy, labels them with a judge, and takes DPO steps on the fresh pairs ([Guo et al., 2024](#ref-guo-2024); [Xiong et al., 2024](#ref-xiong-2024)). The judge is a human, a language model, or a reward model. The price of online DPO is a judge in the loop, and if that judge is a reward model or a language model, the overoptimization risk of [Section E4.2](#ext-sequences-2) returns.

Resetting the reference to the previous policy turns iterative DPO into policy mirror descent under these conditions:

1. round \(k\) uses \(\pi_k\) as the reference;
2. the preferences follow the Bradley–Terry model [Eq. (E4.1)](#eq-e3-1) with a reward \(r\);
3. the compared pairs connect all outputs of each prompt;
4. the loss is its population version under that model (a finite sample fits the observed labels, and deterministic labels can leave the empirical loss without a finite minimizer, [Theory E4.8](#theory-e3-13));
5. the policy family is unrestricted;
6. the round is solved exactly.

The loss then fixes \(\beta\log(\pi/\pi_k)\) up to a prompt-dependent offset, and [Proposition E4.6](#prop-e3-11) with \(\pi_k\) as the reference gives \(\pi_{k+1}\propto\pi_ke^{r/\beta}\). This is [Eq. (8.2)](#eq-8-1) with the prompt as state, the complete output as action, \(Q^{\pi_k}=r\) and \(\eta_k=\beta\). With the SFT reference kept fixed, the same exact solve returns the same tilt \(\pi^*\) in every round. The two choices differ as a proximal term and a regularizer do ([Definition 8.5](#proximal-vs-regularizer)). With resets, \(K\) exact rounds give \(\pi_K\propto\pi_0e^{Kr/\beta}\), with \(\pi_0\) the SFT model, the fixed-reference optimum with weight \(\beta/K\). The bound [Eq. (E4.4)](#eq-e3-4) on the KL to the SFT model therefore grows linearly in \(K\), and with a learned judge only the number of rounds limits the overoptimization of [Section E4.2](#ext-sequences-2).

[Algorithm E4.1](#alg-e3-2) collects the offline loop and both iterative variants, with the reference kept fixed or reset each round.

<a id="alg-e3-2"></a>

<div class="algorithm">

**Algorithm E4.1 (DPO, offline and iterative)**

**Input:** preference dataset \(\mathcal D\) of triples \((x,z_w,z_l)\); reference \(\pi_{\mathrm{ref}}\), frozen except in the mirror-descent variant; penalty weight \(\beta>0\); learning rate; minibatch size; for the iterative variants, a prompt set and a judge.

**Output:** policy \(\pi_\theta\).

1. Initialize \(\theta\) at the reference parameters.
2. Repeat for each round (a single round when \(\mathcal D\) stays fixed):
   1. Train until held-out preference accuracy stops improving. For each minibatch of triples, compute the summed token log-probabilities \(\log\pi_\theta(z\mid x)\) of \(z_w\) and \(z_l\) (the sum, not divided by length), together with the reference values (computed once per pair and round). Form \(\Delta_\theta\) and take a gradient step on the batch mean of \(-\log\sigma(\beta\Delta_\theta)\), [Eq. (E4.5)](#eq-e3-6), differentiating with respect to \(\theta\) only.
   2. Iterative variants only: sample output pairs from the current \(\pi_\theta\) for prompts from the prompt set, label them with the judge, and add or replace them in \(\mathcal D\).
   3. Mirror-descent variant only: set \(\pi_{\mathrm{ref}}\leftarrow\pi_\theta\) and recompute the pairs' reference log-probabilities.

</div>

**The preference-optimization family.** Most DPO variants change one or two design choices of the loss in [Eq. (E4.5)](#eq-e3-6): the shape of the loss, the form of the labels, the implicit reward, or where the pairs come from. The table lists DPO and four variants, with the failure mode each addresses or keeps.

<a id="pref-family-table"></a>

| Method | Objective (minimized, per pair or example) | What changes relative to DPO | Failure mode or cost |
|---|---|---|---|
| DPO ([Rafailov et al., 2023](#ref-rafailov-2023)) | \(-\log\sigma(\beta\Delta_\theta)\) | Baseline: logistic loss on the log-ratio margin | Unanchored when the margins of deterministic preferences can all grow together; likelihood displacement |
| IPO ([Azar et al., 2024](#ref-azar-2024)) | \(\bigl(\Delta_\theta-\tfrac1{2\beta}\bigr)^2\) | Squared loss regresses the margin to the finite target \(1/(2\beta)\) | Still needs paired offline data and a reference model; \(\beta\) now sets the target margin |
| KTO ([Ethayarajh et al., 2024](#ref-ethayarajh-2024)) | \(w_y-v(x,z)\), value \(v\) defined below | Unpaired labels (desirable or undesirable output), loss shaped after prospect theory | Hard-to-fit examples are effectively ignored, which can underfit complex data |
| SimPO ([Meng et al., 2024](#ref-meng-2024)) | \(-\log\sigma\bigl(\beta\bar\ell_\theta(z_w)-\beta\bar\ell_\theta(z_l)-\gamma_{\mathrm m}\bigr)\) | Length-normalized implicit reward, no reference model, target margin \(\gamma_{\mathrm m}\) | Extra margin hyperparameter to tune; no explicit KL anchor |
| Online or iterative DPO ([Guo et al., 2024](#ref-guo-2024); [Xiong et al., 2024](#ref-xiong-2024)) | DPO loss on fresh pairs | Pairs sampled from the current policy and labeled by a judge | A judge in the loop, whose errors the policy then optimizes ([Section E4.2](#ext-sequences-2)) |

In the KTO row, \(w_y\) is a weight \(w_{\mathrm D}\) or \(w_{\mathrm U}\) for desirable or undesirable outputs (called \(\lambda_{\mathrm D},\lambda_{\mathrm U}\) in the paper), and with \(\widehat D_{\mathrm{KL}}\) a batch estimate of \(D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\mathrm{ref}})\) (written \(z_0\) in the paper) the value is

\[
v=\begin{cases}
w_{\mathrm D}\,\sigma\biggl(\beta\Bigl(\log\dfrac{\pi_\theta(z\mid x)}{\pi_{\mathrm{ref}}(z\mid x)}-\widehat D_{\mathrm{KL}}\Bigr)\biggr),&z\text{ desirable},\\[1ex]
w_{\mathrm U}\,\sigma\biggl(\beta\Bigl(\widehat D_{\mathrm{KL}}-\log\dfrac{\pi_\theta(z\mid x)}{\pi_{\mathrm{ref}}(z\mid x)}\Bigr)\biggr),&z\text{ undesirable}.
\end{cases}
\]

In the SimPO row, \(\bar\ell_\theta(z):=\tfrac{1}{\lvert z\rvert}\log\pi_\theta(z\mid x)\) is the length-normalized log likelihood, and the margin \(\gamma_{\mathrm m}\) is written \(\gamma\) in the paper.

**Value-based routes.** The KL-regularized optimum of [Proposition E4.4](#prop-e3-4) is a tilt of \(\pi_{\mathrm{ref}}\), and at the token level the tilt is by soft action values ([Section 7.3](#sec-7-3), [Section 8.1](#sec-8-2)), so a learned soft Q-function can replace the policy gradient or the preference loss. Four methods take this route:

- OREO ([Wang et al., 2025](#ref-wang-2025-oreo)) is offline: it learns a policy and a token-level value jointly by optimizing the soft Bellman equation, and uses the value to guide tree search. Its authors motivate the method by arguing that DPO's sequence log ratio is a plain sum over tokens, so every token of an output gets equal credit.
- TBRM ([Yuan et al., 2025](#ref-yuan-2025)) minimizes one trajectory-level Bellman residual with the model's logits as Q-values; its authors state that it is off-policy, needs no critic, importance ratios or clipping, and converges to a near-optimal KL-regularized policy.
- KLQ ([Brown et al., 2025](#ref-brown-2025)) is an action-value method for online RLHF that its authors relate to a version of PPO.
- Q# ([Zhou et al., 2025](#ref-zhou-2025)) learns the optimal KL-regularized Q-function by distributional RL ([Extension E1](#extension-distributional)) on aggregated online data and uses it to guide the reference policy, with guarantees for deterministic MDPs.

Where these papers report gains over PPO, GRPO and preference-optimization baselines, the gains are the authors' own claims.

**Key takeaways**

- A sequence policy is a token-level MDP, or one bandit action per output. The RLHF stage maximizes expected reward minus \(\beta\) times KL to a frozen reference, whose unrestricted optimum is the exponential tilt \(\pi_{\mathrm{ref}}e^{r/\beta}/Z_r\). The sampled KL must be placed correctly: k1 belongs inside the reward, as in PPO-based RLHF, because it has zero expected gradient as a loss.
- With rewards bounded above by \(r_{\max}\), that optimum lies within \(D_{\mathrm{KL}}\le(r_{\max}-\mathbb E_{\pi_{\mathrm{ref}}}[r])/\beta\) of the reference. PPO in control has no such anchor, but the bound gives no protection against errors in the reward itself.
- Optimizing a learned reward can overoptimize it. In the experiments of [Gao et al., 2023](#ref-gao-2023) with a gold reward model, the proxy score keeps rising while the gold score peaks and then falls as a function of \(\sqrt{D_{\mathrm{KL}}}\); DPO's implicit reward has been reported to overoptimize in a similar way, and an AI judge is subject to the same overoptimization.
- Reward hacking exploits any flawed evaluator, learned or programmatic. Length, sycophancy and test special-casing are three observed cases.
- DPO writes the reward, up to a prompt-dependent offset, as \(\beta\log(\pi/\pi_{\mathrm{ref}})\), so Bradley–Terry fitting becomes logistic regression on fixed pairs. It inherits offline coverage limits. Because it controls only the log-ratio margin, the likelihood of the preferred output can fall (likelihood displacement). Its loss has no finite minimizer on deterministic preferences whose margins can all grow without bound together, which IPO repairs by restoring an anchor.
- IPO, KTO, SimPO and online DPO each change one or two design choices of DPO: the loss shape, the labels, the implicit reward, or the data source. Under the six conditions of [Section E4.3](#extension-sequences-2-online) (reference reset to the previous policy, Bradley–Terry labels, connected pairs, population loss, unrestricted family, exact solve), iterative DPO is policy mirror descent with \(\eta_k=\beta\). The resets also drop the fixed anchor to the SFT model, since \(K\) exact rounds compound to \(\pi_0e^{Kr/\beta}\), whose KL bound grows linearly in \(K\).
- Value-based routes (OREO, TBRM, KLQ, Q#) learn a soft Q-function instead of using a policy gradient or a preference loss.

**Further reading**

- [Christiano et al., 2017](#ref-christiano-2017): RLHF from pairwise comparisons: a learned reward model plus policy optimization on control tasks.
- [Ouyang et al., 2022](#ref-ouyang-2022): InstructGPT: PPO-based RLHF with a KL penalty at language-model scale.
- [Gao et al., 2023](#ref-gao-2023): the scaling laws of reward-model overoptimization, with a gold reward model standing in for humans.
- [Rafailov et al., 2023](#ref-rafailov-2023): DPO: the KL-regularized optimum turns preference fitting into a classification loss.
- [Azar et al., 2024](#ref-azar-2024): a unified view of RLHF and DPO, the overfitting analysis, and IPO.
- [Razin et al., 2025](#ref-razin-2025): likelihood displacement in DPO, its causes and consequences.
- [Bai et al., 2022](#ref-bai-2022): Constitutional AI and reinforcement learning from AI feedback.

---

<a id="ext-rlvr"></a>

### Extension E5. Sequence policies II: RL with verifiable rewards

[Extension E4](#ext-sequences) fitted sequence policies to a learned reward model or to human comparisons. Here the evaluator is a program. A verifier checks a math answer or runs unit tests, and the policy trains on that verdict (RL with verifiable rewards, RLVR). The setting is that of [Definition E4.1](#def-e3-1), and the KL and tilt tools carry over. The new bottleneck is the update. PPO's critic is as large as the policy, and a binary reward carries no signal on prompts the policy always solves or always fails. GRPO and its variants replace the critic by a group-relative baseline, and dynamic sampling ([Section E5.1](#ext-sequences-3)) discards the groups that carry no signal. The extension then treats their biases, entropy collapse, off-policy rollouts, and selection among samples.

<div class="guide">

**In this extension**

- How does a group of sampled outputs replace the critic, and which part is a leave-one-out baseline?
- Which biases do length normalization and standardization add, what changes when the KL is anchored at the current iterate instead of a fixed reference (Kimi k1.5), and how do the GRPO variants differ?
- Why does entropy collapse, what changes when rollouts are off-policy, how do process rewards refine outcome-only credit, and does RLVR expand what the base model can solve or only sharpen it?
- When is selecting among samples (best-of-n, rejection sampling, reranking) enough?

**Prerequisites:** [Extension E4](#ext-sequences) (RLHF objective and KL), [Section 5.2](#sec-5-2) (baselines), [Section 6.3](#sec-6-3) (natural gradient, for the entropy mechanism of E5.3), [Section 6.5](#sec-6-5) (PPO), [Sections 3.1](#sec-3-1) and [3.4](#sec-3-4) (importance weights and ratios), [Section 6.1](#sec-6-1) (exponential tilt), [Chapter 8](#sec-8) (the generic step, [Eq. (8.1)](#eq-8-9), regularizer versus proximal step, weighted fitting), [Remark 2.10](#rem-2-7a) (shaping, for process rewards in E5.3); optionally [Section E8.3](#extension-gflownets-3) (trajectory balance), for the Kimi k1.5 residual in E5.1 and the paragraph on ratio-free losses in E5.3. **Loop stages:** evaluation information (a group-relative score replaces the critic), data-generating distribution (fresh groups, stale rollouts), stability mechanism (clipping, optional KL), improvement rule (selection among samples; the tilt of the current iterate), and representation and fitting (maximum likelihood on accepted samples; Kimi k1.5's log-ratio regression).

</div>

<a id="ext-sequences-3"></a>

#### E5.1 RLVR and critic-free policy gradients: GRPO

> **GRPO** ([Shao et al., 2024](#ref-shao-2024))
>
> - **Fixes:** PPO's value network, which for language models is as large as the policy.
> - **Idea:** sample several outputs per prompt and standardize each reward within its group to get its advantage.
> - **Data:** on-policy, fresh group per prompt
> - **Cost:** groups with equal rewards give no signal; a length bias, a difficulty bias (for binary scores, once \(M\ge4\)), and for graded scores a changed direction within a prompt (below).
> - **Knobs:** group size, \(\epsilon_{\mathrm{clip}}\), \(\beta\).

**Bottleneck.** The PPO stage of [RLHF](#ext-sequences-1) needs a token-level critic to estimate advantages, and for a language model that critic is a second network as large as the policy.

**Design choice.** Group Relative Policy Optimization (GRPO), in its outcome-supervision variant ([Shao et al., 2024](#ref-shao-2024)), drops the critic and estimates the baseline from several sampled answers to the same prompt, a Monte Carlo baseline whose cost is extra generation instead of extra parameters and memory. GRPO is the update behind the reasoning training of DeepSeekMath ([Shao et al., 2024](#ref-shao-2024)) and DeepSeek-R1 ([DeepSeek-AI, 2025](#ref-deepseek-2025)).

**Verifiable rewards.** For tasks with checkable answers, such as a math result compared with a reference answer or code run against unit tests, a rule-based verifier supplies \(u(x,z)\in\{0,1\}\) directly. RL with verifiable rewards (RLVR, as in [Lambert et al., 2025](#ref-lambert-2024) and [DeepSeek-AI, 2025](#ref-deepseek-2025)) trains on this verdict. It does not remove [reward hacking](#ext-sequences-2), since a weak checker, such as sparse unit tests or lenient answer parsing, is exploited like any other proxy.

<a id="extension-sequences-1-1"></a>

**Grouped sampling and relative scores.** For a batch of \(N\) prompts \(x_i\), choose a group size \(M\ge2\), let \(g\) index outputs within each group, and sample \(z_{i,g}\sim\pi_{\theta_k}(\cdot\mid x_i)\) for \(i=1,\ldots,N\) and \(g=1,\ldots,M\). Then assign scalar utilities \(u_{i,g}\), a reward-model score \(r_\varphi(x_i,z_{i,g})\) or a verifier's verdict. Within iteration \(k\) the subscript \(k\) is dropped on quantities of the frozen batch, such as \(\widehat u^{\mathrm{rel}}_{i,g}\) and the objective \(\widehat L^{\mathrm{GRPO}}\).

<a id="def-e3-6"></a>

**Definition E5.1 (Group-relative score).** With \(\varepsilon_A>0\) a small constant that prevents division by zero, the group mean, group standard deviation and relative score are

\[
\begin{aligned}
\bar u_i
&:=\frac1M\sum_{g=1}^{M}u_{i,g},\\
s_{u,i}
&:=\sqrt{\frac1M\sum_{g=1}^{M}
(u_{i,g}-\bar u_i)^2},\\
\widehat u_{i,g}^{\mathrm{rel}}
&:=\frac{u_{i,g}-\bar u_i}{s_{u,i}+\varepsilon_A}.
\end{aligned}
\]

This group-relative score is an advantage proxy. It compares completed outputs at a common prompt, rather than estimating the conditional future utility of each token at its particular prefix. [Figure E5.1](#fig-f13) shows the construction for \(M=6\) binary utilities with two correct outputs: the group mean is \(1/3\), a correct output scores \(\sqrt2\approx1.41\), an incorrect one \(-1/\sqrt2\approx-0.71\), and a group with all utilities equal scores zero everywhere.

<a id="fig-f13"></a>

<div class="figure">

<img src="figures/F13_grpo_advantages.svg" alt="GRPO group-relative scores">

**Figure E5.1 (GRPO group-relative scores).** (a) A group of \(M=6\) sampled outputs with binary rewards \(u_g\in\{1,0,0,1,0,0\}\): mean \(\bar u=1/3\) and standard deviation \(s_u=\sqrt{2}/3\approx0.47\) (normalized by \(1/M\), as in the definition). (b) The relative scores \((u_g-\bar u)/(s_u+\varepsilon_A)\) are \(+1.41\) for the correct outputs and \(-0.71\) for the others, so the correct outputs are pushed up and the others down. (c) If every output receives the same reward the scores are all zero and the group gives no reward-driven gradient signal.

</div>

<a id="prop-e3-7"></a>

**Proposition E5.2 (Group centering is a leave-one-out baseline).** With \(\bar u_{i,-g}\) the mean of the other outputs in the group, \(u_{i,g}-\bar u_i=\tfrac{M-1}{M}(u_{i,g}-\bar u_{i,-g})\).

*Proof.* Write \(\bar u_i=\tfrac1M u_{i,g}+\tfrac{M-1}M\bar u_{i,-g}\), so \(u_{i,g}-\bar u_i=\tfrac{M-1}M(u_{i,g}-\bar u_{i,-g})\). Since \(\bar u_{i,-g}\) does not depend on output \(g\), it is an action-independent baseline in the sense of [Section 5.2](#sec-5-2), and the constant factor only rescales the step. \(\square\)

The centered score is thus the REINFORCE leave-one-out (RLOO) baseline of [Kool et al., 2019](#ref-kool-2019), used for whole outputs in RLHF by [Ahmadian et al., 2024](#ref-ahmadian-2024). RLOO weights each output by \(u_{i,g}-\bar u_{i,-g}\), which is \(M/(M-1)\) times the centered score of GRPO. Dividing by \(s_{u,i}\), which depends on every score in the group, is not covered by this argument. For binary utilities \(s_{u,i}\) is a function of the number of correct outputs alone, so each prompt's expected step stays a positive multiple of its gradient and the effect is the reweighting of prompts in [Theory E5.5](#theory-e3-10). For graded scores, such as a reward model's, it also changes the direction within a prompt, because an output's expected weight becomes a nonlinear function of its score. For example, at \(M=2\) the relative score is the sign of \(u_{i,1}-u_{i,2}\).

The group mean includes the output that it is subtracted from. This is the dependence of a baseline on its own sample that [Theory 5.4](#theory-5-5) warns about ([Remark B.2.2](#rem-b-2-2)). By [Proposition E5.2](#prop-e3-7), the cost is only a factor \((M-1)/M\) on the step. At \(M=1\) the factor is zero and the centered score vanishes, the one-sample case of that remark, which is why \(M\ge2\).

<a id="extension-sequences-1-2"></a>

**Tokenwise clipped surrogate.** Fix one output \(z=(a_1,\ldots,a_T)\) with relative score \(\widehat u^{\mathrm{rel}}\), with \(h_t\) as in [Section E4.1](#ext-sequences-1). With the candidate-to-old token probability ratio

\[
\rho_t(\theta)
:=
\frac{\pi_\theta(a_t\mid h_t)}
{\pi_{\theta_k}(a_t\mid h_t)},
\]

each token contributes PPO's clipped term of [Section 6.5](#sec-6-5), with clip parameter \(\epsilon_{\mathrm{clip}}\) and the output's relative score in the advantage slot:

\[
\ell_t(\theta):=\ell\bigl(\rho_t(\theta),\widehat u^{\mathrm{rel}}\bigr),\qquad
\ell(\rho,\widehat A):=\min\bigl(\rho\widehat A,\operatorname{clip}(\rho,1-\epsilon_{\mathrm{clip}},1+\epsilon_{\mathrm{clip}})\widehat A\bigr).
\]

In this extension \(\epsilon:=\epsilon_{\mathrm{clip}}\) from here on.

<a id="extension-sequences-1-3"></a>

**Reference-policy penalty and complete objective.** The original DeepSeekMath formulation uses the following sampled penalty, the k3 estimator of the [KL-estimator table of Section E4.1](#kl-estimator-table) ([Appendix B.9](#kl-estimator-family) derives its properties), built from the reference-to-current probability ratio \(\rho^{\mathrm{ref}}\). Under sampling from \(\pi_{\theta_k}\), its expectation at \(\theta=\theta_k\) is \(D_{\mathrm{KL}}(\pi_{\theta_k}\,\|\,\pi_{\mathrm{ref}})\) ([Proposition E5.3](#prop-e3-8)):

\[
\begin{aligned}
\rho_t^{\mathrm{ref}}(\theta)
&:=\frac{\pi_{\mathrm{ref}}(a_t\mid h_t)}
{\pi_\theta(a_t\mid h_t)},\\
\widehat D_t^{\mathrm{ref}}(\theta)
&:=\rho_t^{\mathrm{ref}}(\theta)
-\log \rho_t^{\mathrm{ref}}(\theta)-1.
\end{aligned}
\]

With penalty weight \(\beta\ge0\), and with the token terms \(\ell_{i,g,t}\) and \(\widehat D^{\mathrm{ref}}_{i,g,t}\) computed on output \(z_{i,g}\) (the indices \(i,g\) name the output), a complete sampled objective is

<a id="eq-e3-5"></a>

\[
\widehat L^{\mathrm{GRPO}}(\theta)
:=\frac1N\sum_{i=1}^{N}
\frac1M\sum_{g=1}^{M}
\frac1{T_{i,g}}\sum_{t=1}^{T_{i,g}}
\left[
\ell_{i,g,t}(\theta)
-\beta\widehat D^{\mathrm{ref}}_{i,g,t}(\theta)
\right].
\tag{E5.1}
\]

The factor \(1/T_{i,g}\) in [Eq. (E5.1)](#eq-e3-5) averages rather than sums each output's token terms, a weighting choice whose length bias is analyzed below.

Clipping is the per-step control relative to \(\pi_{\theta_k}\), whereas the \(\beta\widehat D^{\mathrm{ref}}\) penalty is the regularizer toward the fixed reference ([Section 8.1](#proximal-vs-regularizer)). In the notation of [Eq. (8.1)](#eq-8-9), the group-relative score is the utility, clipping stands in for the proximal term, and \(\beta\) is the regularizer weight, although the gradient of the k3 penalty follows the opposite KL direction ([Proposition E5.3](#prop-e3-8)).

<a id="prop-e3-8"></a>

**Proposition E5.3 (The k3 penalty: value of one KL direction, gradient of the other).** Under sampling from the collection policy \(\pi_{\theta_k}\), and with \(\pi_{\mathrm{ref}}\) and \(\pi_{\theta_k}\) of common support at each history, the expectation of \(\widehat D^{\mathrm{ref}}\) at \(\theta=\theta_k\) is the actor-to-reference KL \(D_{\mathrm{KL}}(\pi_{\theta_k}\,\|\,\pi_{\mathrm{ref}})\). With the sampled tokens held fixed, however, its expected gradient at \(\theta=\theta_k\) is, at each history, that of the opposite direction, \(D_{\mathrm{KL}}(\pi_{\mathrm{ref}}(\cdot\mid h)\,\|\,\pi_\theta(\cdot\mid h))\), averaged over the histories that \(\pi_{\theta_k}\) visits.

*Proof.* At one fixed history, the value is [Proposition B.9.1](#prop-b-9-1) at \(\theta=\theta_k\), and the gradient is [Proposition B.9.2](#prop-b-9-2); [Example B.9.3](#ex-b-9-3) works a numerical example. \(\square\)

**Dropping the reference penalty.** RLVR recipes such as DAPO set \(\beta=0\), on the argument that training on long chain-of-thought outputs (step-by-step reasoning written before the answer) moves the policy far from the initial model anyway ([Yu et al., 2025](#ref-yu-2025-dapo)). The penalty has two jobs ([Section E4.1](#ext-sequences-1)), and the second, keeping generation where the reward model was trained, has no counterpart when a program checks the answer. The bound [Eq. (E4.4)](#eq-e3-4) does not settle the choice. It describes the optimum of [Eq. (E4.2)](#eq-e3-2), whose KL is taken over complete outputs. GRPO's per-token penalty in the loss does not optimize that objective even with \(\beta>0\). Without any penalty, policy change is limited only by the step size and, when a batch is reused for several gradient steps, by clipping, so the policy can drift as PPO does in control ([Section 8.1](#proximal-vs-regularizer)). Entropy collapse, the main failure DAPO reports for this regime, is treated in [Section E5.3](#sec-erlvr-2).

<a id="extension-sequences-1-4"></a>

<a id="alg-e3-1"></a>

<div class="algorithm">

**Algorithm E5.1 (GRPO with clipped tokenwise surrogate and reference penalty)**

**Input:** policy \(\pi_\theta\) (initialized from the reference); frozen reference \(\pi_{\mathrm{ref}}\); prompt distribution; scorer \(u\) (reward model or verifier); group size \(M\ge2\); batch of \(N\) prompts; clip half-width \(\epsilon\); penalty weight \(\beta\ge0\); constant \(\varepsilon_A>0\); number of gradient steps \(n_{\mathrm{grad}}\ge1\) per batch.

**Output:** policy \(\pi_\theta\).

1. For \(k=0,1,\ldots\):
   1. Set \(\theta_k\leftarrow\theta\). Sample \(N\) prompts \(x_i\) and, for each, \(M\) outputs \(z_{i,g}\sim\pi_{\theta_k}(\cdot\mid x_i)\).
   2. Score the outputs, \(u_{i,g}=u(x_i,z_{i,g})\), and form the relative scores \(\widehat u^{\mathrm{rel}}_{i,g}\) of [Definition E5.1](#def-e3-6). (Optionally discard groups with identical scores and resample until the batch is full.)
   3. Record the old token probabilities \(\pi_{\theta_k}(a_t\mid h_t)\) and the reference probabilities \(\pi_{\mathrm{ref}}(a_t\mid h_t)\) for every token. These, the outputs and the relative scores stay fixed in step 1.4.
   4. For \(n_{\mathrm{grad}}\) gradient steps:
      1. Recompute \(\pi_\theta(a_t\mid h_t)\) and form \(\rho_t\), the clipped terms \(\ell_{i,g,t}\) and the penalties \(\widehat D^{\mathrm{ref}}_{i,g,t}\).
      2. Ascend \(\widehat L^{\mathrm{GRPO}}(\theta)\) of [Eq. (E5.1)](#eq-e3-5).

</div>

With \(n_{\mathrm{grad}}=1\), \(\rho_t\equiv1\) at \(\theta_k\) and clipping is inactive, so the update is a plain score-function step (the single-use row of the [regime table](#data-regimes)). With several steps, the batch is reused as in PPO (the several-epochs row).

**Limits.** Outcome-only utility gives every token in an output the same score, so credit assignment stays coarse. Process rewards ([Section E5.3](#sec-erlvr-2)) refine it. A group whose outputs all receive the same utility gives zero reward-driven signal, and no normalization can create it, although the reference penalty can still produce a gradient when \(\beta>0\). Binary outcome rewards make both the coarse credit and the difficulty effects below especially visible.

<a id="extension-sequences-1-5"></a>

**Length and difficulty biases.** The per-output length normalization \(1/T_{i,g}\) and the group standard deviation \(s_{u,i}\) are design choices with side effects (Dr. GRPO; [Liu et al., 2025b](#ref-liu-2025-drgrpo)). The score-function gradient of expected output utility gives every token of an output the same weight \(\widehat u^{\mathrm{rel}}\). The division by length changes each token's weight to \(\widehat u^{\mathrm{rel}}/T_{i,g}\), which depends on the output's length and produces a length bias. The division by the standard deviation reweights prompts (for binary scores, once \(M\ge4\)) and so produces a difficulty bias. For graded scores, it also distorts the direction within a prompt.

<a id="theory-e3-9"></a>

<div class="theory">

**Theory E5.4 (Length normalization makes token weights depend on length).**

*Setting.* An output \(z_{i,g}\) of \(T=T_{i,g}\) tokens with relative score \(\widehat u^{\mathrm{rel}}\), trained with the per-output average of [Eq. (E5.1)](#eq-e3-5).

*Claim.* Each token receives weight \(\widehat u^{\mathrm{rel}}/T\) instead of \(\widehat u^{\mathrm{rel}}\). For example, two incorrect outputs of relative score \(-1\) and lengths 10 and 100 give each token of the short output weight \(-0.1\) and each token of the long one only \(-0.01\).

*Why it matters.* The per-output average changes which outputs the update favors without changing any reward. Short correct outputs are reinforced more strongly per token, and long incorrect outputs are penalized only weakly per token, so training can lengthen incorrect outputs without improving accuracy. This is the length bias that Dr. GRPO and DAPO remove.

*Proof.* The score-function gradient of an output is the sum over its tokens of \(\nabla\log\pi_\theta(a_t\mid h_t)\) times the output's score, and dividing the output's term by \(T\) scales every token's contribution by \(1/T\). \(\square\)

</div>

Two fixes remove the per-output factor \(1/T_{i,g}\), so that all tokens of a group share one length factor. The first divides the token sum by a constant, such as the maximum output length ([Liu et al., 2025b](#ref-liu-2025-drgrpo)), which gives every token in the batch the same constant factor. The second averages over all tokens of a group rather than within each output ([Yu et al., 2025](#ref-yu-2025-dapo)), which gives every token of the group the factor \(1/\sum_gT_{i,g}\). Implementations of the second often average over the whole batch.

<a id="theory-e3-10"></a>

<div class="theory">

**Theory E5.5 (Difficulty bias: standardization reweights prompts).**

*Setting.* Binary utilities with success fraction \(\hat p_i\in(0,1)\) in group \(i\), ignoring \(\varepsilon_A\).

*Claim.* The group standard deviation is \(s_{u,i}=\sqrt{\hat p_i(1-\hat p_i)}\), and a correct output receives relative score \(\sqrt{(1-\hat p_i)/\hat p_i}\). Plain centered scores have within-group variance \(\hat p_i(1-\hat p_i)\), which down-weights near-deterministic prompts. Standardizing gives every mixed group unit variance, so relative to plain centering it up-weights prompts the policy almost always fails or almost always solves. This needs \(M\ge4\). For \(M=2\) or \(3\) every mixed group has the same \(s_{u,i}\), so all prompts are rescaled alike.

*Why it matters.* The scale factor \(1/s_{u,i}\) is \(2\) at \(\hat p_i=1/2\) but about \(3.02\) at \(\hat p_i=1/8\), and a rare success at \(\hat p_i=1/8\) receives relative score about \(2.65\). Whether this reweighting is desirable is a curriculum choice. If clipping, length normalization and the reference penalty are all left out, the expected update for a prompt with success probability \(p\) tends, as \(M\to\infty\), to the gradient of \(2\arcsin\sqrt p\) instead of that of \(p\) ([Thrampoulidis et al., 2026](#ref-thrampoulidis-2026)). [Bay and Yearick, 2026](#ref-bay-2026) give the exact expectation at finite \(M\) for a one-logit Bernoulli prompt. Removing the division by \(s_{u,i}\) leaves the plain centered score \(u_{i,g}-\bar u_i\).

*Proof.* For binary utilities the group mean is \(\hat p_i\) and the variance is \(\hat p_i(1-\hat p_i)\). A correct output has \(u-\bar u=1-\hat p_i\), so its score is \((1-\hat p_i)/\sqrt{\hat p_i(1-\hat p_i)}=\sqrt{(1-\hat p_i)/\hat p_i}\). At \(\hat p_i=1/8\) this is \(\sqrt7\approx2.65\) and \(1/s_{u,i}=8/\sqrt7\approx3.02\). \(\square\)

</div>

Groups with \(\hat p_i\in\{0,1\}\) give no reward-driven signal yet still cost generation, so dynamic sampling discards them and keeps sampling prompts until the batch is filled with groups containing both outcomes ([Yu et al., 2025](#ref-yu-2025-dapo)).

**Anchoring at the current iterate.** Where DAPO drops the reference penalty, Kimi k1.5 keeps a KL term but anchors it at the current iterate instead of the reference ([Kimi Team, 2025](#ref-kimi-2025)). At iteration \(k\) it maximizes the expected outcome reward minus \(\tau D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\theta_k})\), which the authors call a variant of online policy mirror descent ([Section 8.1](#sec-8-2)). The maximizer is the tilt \(\pi_{\theta_k}e^{r/\tau}/Z\), the case \(U_k=r\), \(\eta_k=\tau\), \(\beta=0\) of [Eq. (8.1)](#eq-8-9) with the complete output as the action. It is the same target that iterative DPO reaches when each round resets the reference to the current policy ([Section E4.3](#ext-sequences-4)). There the tilt is fitted from preference pairs, whereas here it is fitted from rewards. Over iterations the anchors compound. By the iterated form of [Section 8.1](#sec-8-2), \(k\) exact steps give \(\pi_k\propto\pi_0e^{kr/\tau}\), a tilt of the initial model whose temperature \(\tau/k\) keeps falling.

Since the one-step maximizer \(\pi^*:=\pi_{\theta_k}e^{r/\tau}/Z\) satisfies \(r=\tau\log(\pi^*/\pi_{\theta_k})+\tau\log Z\) ([Proposition E4.6](#prop-e3-11) with \(\pi_{\theta_k}\) as reference), the policy is fitted by minimizing the squared residual

\[
\left(r(x,z)-\tau\log Z(x)-\tau\log\frac{\pi_\theta(z\mid x)}{\pi_{\theta_k}(z\mid x)}\right)^2
\]

on sampled outputs, with \(\tau\log Z\) estimated from the sampled rewards. On the token tree with \(R=\pi_{\theta_k}e^{r/\tau}\) and up to the factor \(\tau^2\), this is the trajectory-balance loss of the optional [Section E8.3](#extension-gflownets-3), with \(\log Z\) estimated rather than learned. [Section E8.5](#extension-gflownets-5) states the correspondence in full. The reported gradient uses the mean of the sampled rewards as the baseline, with no value network. [Yao et al., 2026](#ref-yao-2026-grpo) reinterpret this online policy mirror descent and related methods as regularized REINFORCE losses, and argue that group-relative REINFORCE, whose baseline is the within-group mean reward, has a natural off-policy interpretation.

<a id="sec-erlvr-1"></a>

#### E5.2 Variants of the group-relative update

Related recipes differ from [Algorithm E5.1](#alg-e3-1) along four design choices: the level at which the importance ratio is formed, how the loss and the advantage are normalized, how the ratio is clipped, and whether the reference penalty stays. The table compares six recipes.

| Method | Ratio level | Normalization | Clipping | KL to reference |
|---|---|---|---|---|
| GRPO ([Shao et al., 2024](#ref-shao-2024)) | Token | Per output, \(1/T_{i,g}\); standardized advantage | Symmetric, \(\epsilon\) | k3 penalty in the loss |
| Dr. GRPO ([Liu et al., 2025b](#ref-liu-2025-drgrpo)) | Token | Constant divisor; centered advantage, no standard deviation | Symmetric, \(\epsilon\) | None in their recipe |
| DAPO ([Yu et al., 2025](#ref-yu-2025-dapo)) | Token | Over all tokens of the group; standardized advantage; dynamic sampling | Decoupled bounds, \(\epsilon_{\mathrm{high}}>\epsilon_{\mathrm{low}}\) (clip-higher, [Section E5.3](#sec-erlvr-2)) | None |
| GSPO ([Zheng et al., 2025](#ref-zheng-2025-gspo)) | Sequence, [Eq. (E5.2)](#eq-new-gspo-ratio) | One term per output, whose gradient weights each token by \(\widehat u^{\mathrm{rel}}_{i,g}/T_{i,g}\) as GRPO's does; standardized advantage | On the sequence ratio, narrow range | None in the objective |
| CISPO ([MiniMax, 2025](#ref-minimax-2025)) | Token | Over all tokens of the group; standardized advantage | Clips the importance weight under a stop-gradient, so no token update is dropped | None |
| RLOO ([Ahmadian et al., 2024](#ref-ahmadian-2024)) | None: the whole output is one action | Leave-one-out baseline, no standardization | None | In the reward |

The sequence-level variant is worth writing out. GSPO replaces the token ratios \(\rho_t\) by one length-normalized sequence ratio, the geometric mean of the token ratios of an output (written \(s_i(\theta)\) by [Zheng et al., 2025](#ref-zheng-2025-gspo)):

<a id="eq-new-gspo-ratio"></a>

\[
\bar\rho_{i,g}(\theta):=\left(\frac{\pi_\theta(z_{i,g}\mid x_i)}{\pi_{\theta_k}(z_{i,g}\mid x_i)}\right)^{1/T_{i,g}}
=\exp\Bigl(\frac1{T_{i,g}}\sum_{t=1}^{T_{i,g}}\log\rho_{i,g,t}(\theta)\Bigr),
\tag{E5.2}
\]

and clips that one ratio against the output's score, \(\min\bigl(\bar\rho_{i,g}\widehat u^{\mathrm{rel}}_{i,g},\operatorname{clip}(\bar\rho_{i,g},1-\epsilon,1+\epsilon)\widehat u^{\mathrm{rel}}_{i,g}\bigr)\), averaged over outputs. Treating the whole output as one action, as in [Definition E4.1](#def-e3-1), the joint ratio formed as in [Remark B.4.3](#rem-b-4-3) is \(\prod_t\rho_{i,g,t}=\bar\rho_{i,g}^{\,T_{i,g}}\). It can be far from one for a long output even when every token ratio is close to one (the horizon effect of ratio products in [Section 3.4](#sec-3-4)). GSPO clips its \(1/T_{i,g}\) power, which stays on the scale of a single token ratio.

A sequence-level reward gives every token of an output the same score, while each token ratio is a noisy single-sample importance weight. GSPO's analysis is that this noise accumulates over long outputs and is worsened by token-level clipping, whereas the sequence ratio matches the granularity of the reward. The length normalization keeps \(\bar\rho\) in a stable numerical range, and the clip bounds are accordingly much narrower than for token ratios (\(3\times10^{-4}\) and \(4\times10^{-4}\) in the paper's setting). The \(1/T_{i,g}\) power also fixes the token weights: since

\[
\nabla_\theta\bar\rho_{i,g}=\bar\rho_{i,g}\,\frac1{T_{i,g}}\sum_t\nabla_\theta\log\pi_\theta(a_t\mid h_t),
\]

an unclipped output gives each of its tokens weight \(\bar\rho_{i,g}\widehat u^{\mathrm{rel}}_{i,g}/T_{i,g}\), the per-output length normalization of [Theory E5.4](#theory-e3-9), which GSPO therefore keeps.

CISPO keeps every token's score-function term and only caps its weight: each token contributes

\[
\operatorname{sg}\bigl[\operatorname{clip}(\rho_t,1-\epsilon^{\mathrm{IS}}_{\mathrm{low}},1+\epsilon^{\mathrm{IS}}_{\mathrm{high}})\bigr]\,\widehat u^{\mathrm{rel}}\,\log\pi_\theta(a_t\mid h_t),
\]

and the sum is divided by the total number of tokens in the group. Here \(\operatorname{sg}\) (stop-gradient) treats its argument as a constant when differentiating, and \(\epsilon^{\mathrm{IS}}_{\mathrm{low}},\epsilon^{\mathrm{IS}}_{\mathrm{high}}\) are CISPO's own bounds on the importance weight, not DAPO's clip bounds. The authors set \(\epsilon^{\mathrm{IS}}_{\mathrm{low}}\) so large that only the upper cap acts, so in practice the weight is \(\min(\rho_t,1+\epsilon^{\mathrm{IS}}_{\mathrm{high}})\). In PPO's clipped term a token beyond its favorable threshold contributes zero gradient ([Section 6.5](#sec-6-5)), whereas here it still contributes, with a bounded weight.

<a id="sec-erlvr-2"></a>

#### E5.3 Entropy collapse, off-policy rollouts, process rewards, and what RLVR changes

**Entropy collapse and clip-higher.** Under RLVR the policy's entropy often falls sharply early in training. Sampled groups then become nearly identical, many groups carry no signal, and performance saturates. DAPO reports this for GRPO and PPO ([Yu et al., 2025](#ref-yu-2025-dapo)). [Cui et al., 2025b](#ref-cui-2025-entropy) fit an empirical law \(\mathrm{Perf}=-c_1\exp(\mathcal H)+c_2\), with fitted constants \(c_1,c_2>0\), between policy entropy \(\mathcal H\) and downstream performance in runs without entropy intervention, and conclude that in such runs exhausting the entropy caps performance at \(c_2-c_1\).

Cui et al. also give a mechanism. For a tabular softmax policy at one state \(s\), a policy-gradient step with learning rate \(\alpha\) changes the entropy, to first order, by

\[
\mathcal H(\pi_{k+1}(\cdot\mid s))-\mathcal H(\pi_k(\cdot\mid s))\approx-\alpha\,\operatorname{Cov}_{a\sim\pi_k(\cdot\mid s)}\bigl(\log\pi_k(a\mid s),\;\pi_k(a\mid s)\,A(s,a)\bigr),
\]

and by \(-\alpha\operatorname{Cov}(\log\pi_k(a\mid s),A(s,a))\) under natural policy gradient. The extra factor \(\pi_k(a\mid s)\) is the one that the tabular softmax gradient carries and the natural gradient removes ([Proposition 6.12](#prop-6-12)). This factor lets probable actions gain fastest, and near a deterministic policy it makes the plain gradient vanish ([Section 6.3](#sec-6-3)). Entropy falls when probable actions have high advantage, so reinforcing outputs that are already likely sharpens the policy, while rare actions with high advantage raise entropy. Remedies act on the clip bounds or on this covariance:

- *Clip-higher* ([Yu et al., 2025](#ref-yu-2025-dapo)) raises only the upper clip bound, because that bound limits how fast a low-probability token with positive advantage can grow. At \(1+\epsilon=1.2\), the clipped term of a token at probability \(0.01\) stops pushing once it reaches \(0.012\); DAPO uses \(\epsilon_{\mathrm{low}}=0.2\) and \(\epsilon_{\mathrm{high}}=0.28\).
- *Covariance-based control* ([Cui et al., 2025b](#ref-cui-2025-entropy)) restricts the few tokens with extreme covariance between log-probability and advantage. Clip-Cov detaches the gradient of a random subset of such tokens; KL-Cov adds a KL penalty, to the policy before the update, on the tokens with the largest covariance.

The same study reports that naive entropy bonuses and a reference KL penalty were hyperparameter-sensitive or harmful to performance.

**Asynchronous and off-policy rollouts.** Practical systems generate rollouts with an inference engine and compute gradients with a separate training backend. Even with identical weights, the two can assign markedly different token probabilities, so, as [Yao et al., 2025](#ref-yao-2025) point out, nominally on-policy RL is off-policy. Their correction is a truncated importance weight. The authors' accompanying blog post ([fengyao.notion.site/off-policy-rl](https://fengyao.notion.site/off-policy-rl)) gives it in the following form, written for REINFORCE with return \(R\):

\[
\mathbb E_{a\sim\pi_{\mathrm{sampler}}(\theta)}\Bigl[\min\Bigl(\frac{\pi_{\mathrm{learner}}(a,\theta)}{\pi_{\mathrm{sampler}}(a,\theta)},\,C\Bigr)\,R(a)\,\nabla_\theta\log\pi_{\mathrm{learner}}(a,\theta)\Bigr],
\]

with \(\pi_{\mathrm{sampler}}\) the probability computed by the inference engine, \(\pi_{\mathrm{learner}}\) the one computed by the training backend, and \(C\) a hyperparameter. For PPO the same weight, evaluated at the old parameters, multiplies the gradient of the clipped term. This is the importance weighting of [Section 3.1](#sec-3-1) with the ratio capped from above, trading a small bias for bounded variance, as V-trace's truncated ratios do ([Section 3.4](#sec-3-4)).

**Stale rollouts.** Rollouts generated by weights older than \(\theta_k\), as in asynchronous training that overlaps generation with learning, are off-policy by the same mechanism, and the coverage and ratio-product issues of [Section 3.4](#sec-3-4) apply. The ratios spread further from \(1\) with staleness, which is why they must be truncated or clipped.

**Trajectory balance instead of ratios.** Trajectory balance needs no ratio, because its residual is zero on every path at the target and the paths may come from any sampler with full support, including stale replay ([Section E8.3](#extension-gflownets-3)). TBA ([Bartoldson et al., 2025](#ref-bartoldson-2025)) is an asynchronous post-training system whose learner minimizes the trajectory-balance loss on replay buffers filled by parallel actors. Its authors report large wall-clock speedups over synchronous baselines.

**Outcome and process rewards.** An outcome reward model (ORM) scores a complete solution, and a process reward model (PRM) scores each intermediate step. Process rewards refine the coarse credit of outcome-only utility. They use human step labels ([Lightman et al., 2024](#ref-lightman-2023)), automatic step labels computed from rollouts completed from each step ([Wang et al., 2024](#ref-wang-2024-ms)), Monte Carlo prefix values that replace PPO's critic ([Kazemnejad et al., 2025](#ref-kazemnejad-2024)), or an implicit reward ([Cui et al., 2025a](#ref-cui-2025)). In GRPO's process-supervision variant ([Shao et al., 2024](#ref-shao-2024)), the PRM's step scores are standardized over all steps of the group, and each token's advantage is the sum of the standardized scores of the steps that end at or after it. Step scores used as rewards are intermediate rewards in the sense of [Remark 2.10](#rem-2-7a). Unless they are differences of a potential that is zero at completed outputs, added to the outcome reward, they can change which outputs are optimal, one way a learned process reward is exploited. With human labels, [Lightman et al., 2024](#ref-lightman-2023) found a process-supervised reward model better than an outcome-supervised one at selecting among samples on competition math problems. DeepSeek-R1 nevertheless reports abandoning process rewards, because steps are hard to delimit and label and a model-based reward is exploited ([DeepSeek-AI, 2025](#ref-deepseek-2025)).

**Sharpening or expanding.** In the settings studied by [Yue et al., 2025](#ref-yue-2025), RLVR-trained models beat their base model at pass@1, when one sample per problem is drawn. When any of \(K\) samples may count (pass@\(K\)), the base model catches up at large \(K\) and wins.

For a prompt with success probability \(p\), pass@\(K\) is \(1-(1-p)^K\), the success probability of best-of-\(K\) sampling with the verifier ([Section E5.4](#ext-sequences-5)). It increases with \(p\), so at every \(K\) the model with the larger \(p\) on a prompt is ahead on it. It also tends to \(1\) for every \(p>0\), which compresses the differences on prompts that both models sometimes solve, so at large \(K\) the average over prompts is decided by the prompts that one model almost never solves.

If training reached the KL-regularized optimum of [Proposition E4.4](#prop-e3-4), with the verifier's utility as the reward and the base model as \(\pi_{\mathrm{ref}}\), the trained model would be a tilt of the base model. A tilt reweights within the support of its reference, so it cannot solve prompts the reference never solves ([Section 6.1](#sec-6-1), [Eq. (6.1)](#eq-6-1)). This predicts that the trained model's advantage over the base model vanishes as \(K\to\infty\), on every prompt and on average over prompts, although it can first grow at moderate \(K\) on prompts with small \(p\). For a binary utility, an exact tilt maps a prompt's success probability \(p\in(0,1)\) to

\[
p\;\longmapsto\;\frac{p\,e^{1/\beta}}{p\,e^{1/\beta}+1-p}>p,
\]

and so raises pass@\(K\) at every finite \(K\), by an amount that still tends to zero as \(K\to\infty\).

The tilt therefore does not predict the base model winning at large \(K\). A likely cause of that reversal is diversity lost during training, such as the entropy collapse above, which a tilt does not model. Besides the clip and covariance controls above, a different remedy replaces reward maximization by fitting an approximation of the tilted target with a trajectory-balance loss, as in FlowRL ([Zhu et al., 2026](#ref-zhu-2026); [Section E8.5](#extension-gflownets-5)). In the other direction, ProRL reports that prolonged training with KL control and periodic reference resets solves tasks on which the base model fails at every tested \(K\) ([Liu et al., 2025a](#ref-liu-2025-prorl)). This shows expansion only if the base model's success probability is truly zero, since for \(p\ll1/K\) a strong or compounded tilt predicts the same pattern. At \(p=10^{-4}\), for instance, the base model's pass@256 is about \(0.025\), while a single exact tilt at \(\beta=0.1\) succeeds on one sample with probability about \(0.69\).

<a id="ext-sequences-5"></a>

#### E5.4 Sampling-based improvement

Online DPO and GRPO turn fresh samples from the current policy into gradient steps. A scorer can also improve outputs by selecting among samples, either at inference or as data for supervised fine-tuning.

**Best-of-n as an exponential tilt.** Let \(r(x,z)\) be the score in use, from a verifier or a reward model (the utility \(u\) of [Section E5.1](#ext-sequences-3)), and let \(n\) count samples. Best-of-n draws \(n\) outputs from \(\pi_{\mathrm{ref}}(\cdot\mid x)\) and returns the one with the highest reward. Idealize the output space as a continuum in which ties have probability zero. The reward then has a continuous distribution function \(G_x\) under the reference, and the returned output must beat \(n-1\) independent competitors, so

<a id="eq-e3-7"></a>

\[
\begin{aligned}
\pi_{\mathrm{BoN}}(z\mid x)
&=n\,\pi_{\mathrm{ref}}(z\mid x)\,G_x\bigl(r(x,z)\bigr)^{n-1}\\
&=\frac{\pi_{\mathrm{ref}}(z\mid x)\exp\bigl((n-1)\log G_x(r(x,z))\bigr)}{\mathbb E_{\pi_{\mathrm{ref}}}\bigl[G_x(r)^{n-1}\bigr]},
\end{aligned}
\tag{E5.3}
\]

where the normalizer equals \(1/n\) because \(G_x(r)\) is uniform under the reference. On the finite output set of this extension the idealization is an approximation, accurate when rewards rarely tie, as for a real-valued reward model with no output carrying much reference mass. A binary verifier violates it. **Ties and the binary verifier** below treats that case.

<a id="prop-e3-14"></a>

**Proposition E5.6 (Best-of-n is an exponential tilt of the reward rank; its KL).** If the reward has a continuous distribution under the reference, best-of-n is the exponential tilt of [Section 6.1](#exponential-tilt-identity), with reference \(\pi_{\mathrm{ref}}\), utility the log reward quantile \(\log G_x(r)\), and temperature \(1/(n-1)\). Best-of-n depends on reward ranks, not reward gaps. Its divergence from the reference is

\[
D_{\mathrm{KL}}(\pi_{\mathrm{BoN}}\,\|\,\pi_{\mathrm{ref}})=\log n-\frac{n-1}{n}.
\]

*Proof.* The first claim is [Eq. (E5.3)](#eq-e3-7). Let \(W:=G_x(r)\), uniform under the reference and distributed as the maximum of \(n\) uniforms under best-of-n. The log density ratio is \(\log n+(n-1)\log W\), so

\[
D_{\mathrm{KL}}(\pi_{\mathrm{BoN}}\,\|\,\pi_{\mathrm{ref}})=\log n+(n-1)\int_0^1 n\,w^{n-1}\log w\,dw=\log n-\frac{n-1}{n},
\]

because \(\int_0^1 n\,w^{n-1}\log w\,dw=-1/n\). For the actual finite output set this value is an upper bound ([Beirami et al., 2025](#ref-beirami-2024)). \(\square\)

For \(n=4\) the divergence is about \(0.64\) nats, for \(n=16\) about \(1.84\). Its square root is the coordinate \(d\) on the horizontal axis of the best-of-n curve in [Figure E4.2](#fig-f11). With a learned reward model, selecting the top score also selects its positive errors ([Theory 3.6](#maximization-bias)), and [Gao et al., 2023](#ref-gao-2023) find that beyond some \(n\) the gold score falls ([Section E4.2](#ext-sequences-2)). Best-of-n needs no training but pays \(n\) samples per query at inference.

**Ties and the binary verifier.** Let \(u\in\{0,1\}\) be a verifier's verdict and \(p:=\Pr_{\pi_{\mathrm{ref}}}(\text{correct}\mid x)\). Almost all outputs tie, so [Eq. (E5.3)](#eq-e3-7) does not apply. With ties broken uniformly among the top-scoring samples, best-of-n returns a correct output whenever one of the \(n\) samples is correct, and each correct sample has law \(\pi_{\mathrm{ref}}(\cdot\mid x,\text{correct})\), so

\[
\pi_{\mathrm{BoN}}(z\mid x)=
\begin{cases}
\bigl[1-(1-p)^n\bigr]\,\pi_{\mathrm{ref}}(z\mid x,\text{correct}),&z\text{ correct},\\
(1-p)^n\,\pi_{\mathrm{ref}}(z\mid x,\text{incorrect}),&z\text{ incorrect}.
\end{cases}
\]

The success probability rises from \(p\) to \(1-(1-p)^n\), and the output is spread over correct outputs in proportion to \(\pi_{\mathrm{ref}}\). This is again a tilt, with the binary verdict as utility and a prompt-dependent temperature, and its KL is the divergence between the Bernoulli success probabilities \(1-(1-p)^n\) and \(p\), not the value of [Proposition E5.6](#prop-e3-14). Its temperature \(\eta_n(p)\) satisfies \(e^{1/\eta_n(p)}=\bigl[1-(1-p)^n\bigr]/\bigl[p(1-p)^{n-1}\bigr]\), a ratio that tends to \(n\) on hard prompts (\(p\to0\)). [Section E5.3](#sec-erlvr-2) sets this success probability, pass@\(n\), beside that of an exact tilt.

**Inference-time use of the scorer.** Best-of-n is the simplest way to spend extra samples at inference. Without a scorer, self-consistency samples several reasoning paths and returns the most frequent final answer, which marginalizes over the paths ([Wang et al., 2023b](#ref-wang-2023-sc)). With a process reward model ([Section E5.3](#sec-erlvr-2)), the scorer can rerank complete solutions or guide a search over steps. [Snell et al., 2025](#ref-snell-2024) find that the benefit of each such strategy depends on the difficulty of the prompt. A compute-optimal strategy therefore allocates test-time compute adaptively per prompt.

**Rejection sampling from the KL-regularized target.** The target \(\pi^*\propto\pi_{\mathrm{ref}}e^{r/\beta}\) of the [RLHF objective](#eq-e3-2) can be sampled exactly when rewards are bounded by \(r_{\max}\).

<a id="prop-e3-15"></a>

**Proposition E5.7 (Rejection sampling draws exactly from the KL-regularized target, with a computable acceptance rate).** Draw \(z\sim\pi_{\mathrm{ref}}(\cdot\mid x)\) and accept it with probability \(\exp\bigl((r(x,z)-r_{\max})/\beta\bigr)\). Accepted outputs follow \(\pi^*\) exactly, and the acceptance rate is

\[
\Pr(\text{accept})=\mathbb E_{\pi_{\mathrm{ref}}}\bigl[e^{(r-r_{\max})/\beta}\bigr]=Z_r(x)\,e^{-r_{\max}/\beta},
\]

which falls as \(\beta\) decreases. When \(r_{\max}\) is the largest reward on a finite output set, the rate never drops below the reference mass \(\pi_{\mathrm{ref}}(r=r_{\max})\) of the top-reward outputs and tends to it as \(\beta\to0\). A strong tilt therefore costs more samples per accepted output, \(1/\Pr(\text{accept})\), but never more than \(1/\pi_{\mathrm{ref}}(r=r_{\max})\).

*Proof.* The accepted density is proportional to \(\pi_{\mathrm{ref}}(z\mid x)\,e^{(r-r_{\max})/\beta}\propto\pi_{\mathrm{ref}}(z\mid x)\,e^{r/\beta}\), which is \(\pi^*\). Integrating the acceptance probability against \(\pi_{\mathrm{ref}}\) gives the rate. Outputs with \(r=r_{\max}\) contribute their full reference mass to this expectation and every other term is nonnegative, so \(\Pr(\text{accept})\ge\pi_{\mathrm{ref}}(r=r_{\max})\), and the expected number of samples per accepted output, \(1/\Pr(\text{accept})\), is at most the reciprocal of that mass. \(\square\)

A GFlowNet trained on the same target ([Section E8.5](#extension-gflownets-5)) replaces the per-sample cost of rejection by a one-time training cost and then samples from \(\pi^*\) directly. The acceptance probability is also an AWR-style exponential weight \(e^{r/\beta}\) ([Section 8.4](#sec-8-4)) divided by its largest value: for any loss \(f\),

\[
\mathbb E_{\pi_{\mathrm{ref}}}[\mathbf 1\{\text{accept}\}\,f]=e^{-r_{\max}/\beta}\,\mathbb E_{\pi_{\mathrm{ref}}}[e^{r/\beta}f],
\]

so maximum likelihood on the accepted outputs has, up to that constant factor, the same expected loss as a weighted fit to all reference samples.

With a binary verifier and \(\beta\to0\), the acceptance rate tends to the reference success probability \(p\) and the rule reduces to keeping the correct outputs, whose law \(\pi_{\mathrm{ref}}(z\mid x,\text{correct})\) is the Bayesian posterior of [Section 6.1](#tilt-bayes-reading) conditioned on success.

**Rejection-sampling fine-tuning.** Training on accepted samples turns sampling into a policy update. Sample several outputs per prompt from the current policy, keep the ones the verifier accepts or the best of each group, fit the policy to them by maximum likelihood, and repeat. STaR ([Zelikman et al., 2022](#ref-zelikman-2022)) is an early variant. It keeps one greedily decoded rationale per question when its answer is correct, and each round it refits the original model, not the current one, on the kept rationales. In terms of [Chapter 8](#sec-8), the sampled loop above is weighted maximum likelihood on a tilted target with 0/1 weights and the current policy as reference, the construct-then-fit pattern of MPO ([Section 8.3](#sec-8-3)) and AWR ([Section 8.4](#sec-8-4)). Unlike GRPO, it ignores failed samples, so it cannot push probability away from specific wrong outputs. Unlike best-of-n at inference, it amortizes the selection into the policy.

The same sample, select and refit loop is the expert iteration of [Section E3.3](#ext-models-3). ReST ([Gulcehre et al., 2023](#ref-gulcehre-2023)) alternates a sampling (Grow) step with several filtered fine-tuning (Improve) steps at rising reward thresholds, and RAFT ([Dong et al., 2023](#ref-dong-2023)) keeps the highest-reward sample of each prompt's \(K\) samples.

**When selection is enough.** Selection suffices when the reference already succeeds with non-negligible probability. Best-of-n lifts the success probability from \(p\) to \(1-(1-p)^n\) and rejection sampling costs at most \(1/\pi_{\mathrm{ref}}(r=r_{\max})\) samples per accepted output, so both are cheap when \(p\) is moderate. Both are useless on prompts with \(p=0\), because a tilt reweights within the reference's support. There, only training that shifts the policy toward new outputs, with enough exploration to find a first success, can help.

**Key takeaways**

- GRPO replaces the critic by a within-group baseline; centering is RLOO up to \(M/(M-1)\). The divisions by length and by standard deviation introduce biases. They reweight tokens by \(1/T\) and, for binary scores and \(M\ge4\), prompts by difficulty. For graded scores the standard deviation also changes the direction within a prompt.
- The variants differ in ratio level, normalization, clipping and KL: GSPO forms one ratio per output, DAPO decouples the clip bounds and averages over tokens, and CISPO clips the importance weight rather than the update. GRPO's k3 penalty has the value of one KL direction but, at each sampled history, the gradient of the other ([Proposition E5.3](#prop-e3-8)).
- Kimi k1.5 anchors its KL at the current iterate instead of the reference, so its target is the policy-mirror-descent tilt of the current policy ([Section E5.1](#ext-sequences-3), [Eq. (8.1)](#eq-8-9)); \(k\) exact steps compound to \(\pi_0e^{kr/\tau}\).
- With \(\beta=0\) no term anchors the policy to the reference. For a tabular softmax policy at one state, to first order, entropy falls when probable outputs carry high advantage; DAPO's clip-higher and the covariance-based controls of [Cui et al., 2025b](#ref-cui-2025-entropy) are reported to counter the collapse.
- Rollouts from a separate inference engine or from older weights are off-policy; the truncated weight \(\min(\pi_{\mathrm{learner}}/\pi_{\mathrm{sampler}},C)\) corrects the mismatch at the price of some bias.
- A tilt by the verifier's verdict stays within the reference's support and raises every success probability strictly between \(0\) and \(1\). It therefore predicts that the trained model's pass@\(K\) advantage over the base model vanishes as \(K\) grows large, not that the base model wins. Where the base model does win, a likely cause is diversity lost in training. ProRL reports solving tasks on which the base model fails at every tested \(K\). This shows expansion only if the base success probability is truly zero, because for \(p\ll1/K\) a strong or compounded tilt predicts the same pattern.
- Best-of-n is a tilt of reward rank with KL \(\log n-\tfrac{n-1}{n}\) under continuous rewards, and rejection sampling draws the KL-regularized target exactly. Rejection-sampling fine-tuning moves that selection into the policy. Selection suffices when the reference already succeeds with moderate probability and is useless when it never does.

**Further reading**

- [Shao et al., 2024](#ref-shao-2024): DeepSeekMath, where GRPO replaces PPO's value network by group-relative scores.
- [Ahmadian et al., 2024](#ref-ahmadian-2024): REINFORCE and RLOO for RLHF, and why PPO's machinery is often unnecessary.
- [Liu et al., 2025b](#ref-liu-2025-drgrpo): the length and standard-deviation biases of GRPO, and Dr. GRPO.
- [Thrampoulidis et al., 2026](#ref-thrampoulidis-2026): the surrogate rewards that GRPO's normalization and related advantage-shaping rules optimize.
- [Yu et al., 2025](#ref-yu-2025-dapo): DAPO: clip-higher, dynamic sampling and token-level loss.
- [Zheng et al., 2025](#ref-zheng-2025-gspo): GSPO, sequence-level ratios and clipping.
- [Cui et al., 2025b](#ref-cui-2025-entropy): the entropy mechanism of RL for reasoning models, and Clip-Cov and KL-Cov.
- [Lightman et al., 2024](#ref-lightman-2023): process supervision and PRMs for selecting among samples.
- [Snell et al., 2025](#ref-snell-2024): compute-optimal allocation of test-time compute.
- [Yue et al., 2025](#ref-yue-2025): pass@\(K\) comparison of RL-trained and base models.
- [Kimi Team, 2025](#ref-kimi-2025): Kimi k1.5, RL for reasoning with an online policy-mirror-descent objective anchored at the current iterate.
- [Yao et al., 2026](#ref-yao-2026-grpo): group-relative REINFORCE and online policy mirror descent read as regularized, off-policy REINFORCE.

---

<a id="extension-robotics"></a>

### Extension E6. Action chunks and receding-horizon execution

Suppose a demonstrator guides a robot arm to a cup and pauses above it before grasping. During the pause the camera frames are nearly identical, yet the demonstrator waits at some of them and grasps at others. A policy cloned one step at a time cannot tell "wait" from "grasp" from the frame alone, so it blurs the two or waits forever, and each such error moves the arm to states that the demonstrations do not cover. This extension lets one policy query supply a short sequence of actions, an *action chunk*, and asks what that changes for imitation and for the critic that RL needs. The main result is that the critic must evaluate the execution rule actually used, and that the resulting multistep target needs no importance correction when the stored actions were fixed at the query state ([Proposition E6.2](#prop-e4-2)).

<div class="guide">

**In this extension**

- What is an action chunk, and how do open-loop and receding-horizon execution differ?
- What must a critic evaluate when only a prefix of the chunk is executed?
- Why does the multistep chunk backup need no importance correction?
- How are chunks related to options and semi-Markov decision processes?

**Prerequisites:** [Section 3.2](#sec-3-2) (multistep targets), [Section 3.4](#sec-3-4) (importance ratios of multistep targets), [Section 4.2](#sec-4-2) (critic regression), [Section 4.4](#sec-4-4) ([Example B](#example-b)), [Section 7.1](#sec-7-1) (pathwise actor update), [Section 8.2](#sec-8-6) (policy families), [Sections 8.3](#sec-8-3)–[8.4](#sec-8-4) (weighted fitting, behavior cloning), [Proposition 3.8](#prop-9-2) (three routes). [Section E2.1](#sec-9-2) is needed only for the behavior-cloning regularized update in step 4 of Algorithm E6.1, and [Appendix B.3](#appendix-b-3) only for termination versus timeout when a chunk ends early. **Loop stages:** representation and fitting (the actor outputs a joint distribution over \(H\) actions); evaluation information (an \(h\)-step critic target with a continuation at the next query state).

</div>

> **Action chunking** ([Zhao et al., 2023](#ref-zhao-2023); [Chi et al., 2023](#ref-chi-2023))
>
> - **Fixes:** one-step imitation compounds errors over long horizons, since each mistake leads to states the demonstrations never visit, where the data constrain nothing (the [coverage](#coverage-condition) problem).
> - **Idea:** predict \(H\) actions per query, execute the first \(h\), then replan.
> - **Data:** demonstrations or replay
> - **Cost:** a critic must match the execution rule.
> - **Knobs:** \(H\), \(h\).

**Why chunks help in imitation.** ACT ([Zhao et al., 2023](#ref-zhao-2023)) introduced chunking for imitation. A chunk's joint distribution can represent temporally correlated actions and, when the chunk family is multimodal, several coherent plans ([Definition E6.1](#def-e4-1)), whereas a unimodal family still averages the plans, as a Gaussian fit to [Example B](#example-b)'s weighted candidates does ([Theory 8.11](#theory-8-10)). Executing more than one action per query means fewer decisions per episode and fewer chances to drift. In the cup example that opens this extension, a chunk whose executed prefix spans the pause and the grasp commits to both at once, so no later frame inside that prefix has to decide when the wait ends.

**Why RL needs a chunk-aware critic.** Chunking changes what the actor outputs and, for RL, what the critic must evaluate. The value of a chunk is the return of the [execution rule](#execution-and-training) actually used, so for \(h>1\) a one-step critic in general evaluates a different policy. The base method keeps its form of actor update, whereas the actor's output, the execution rule and the critic target change. The policy families of [Section 8.2](#sec-8-6) can produce chunks, and a chunk-aware backup keeps the critic consistent with the rule.

<a id="execution-and-training"></a>

**Action generation and execution rule.** The trajectory factorization of [Section 1.2](#sec-1-2) assumes one policy query per environment transition. Two choices about a query are separate, and only the second, the execution rule, relaxes this assumption:

- *Action generation* is how a query becomes an action. A flow or diffusion actor may take several internal computation steps with the state held fixed, as in [Extension E7](#extension-flow) and [Section 8.2](#sec-8-6-1); these steps are not environment transitions.
- The *execution rule* says how many actions one query supplies. In this extension, a query supplies an action chunk, and a prefix of it is executed before the next query.

<a id="def-e4-1"></a>

**Definition E6.1 (Action chunk and prefix execution).** At each policy query, suppose the actor observes the current Markov state and generates a **chunk**, a proposed sequence of \(H\ge1\) actions,

\[
U_t:=(U_{t,0},U_{t,1},\ldots,U_{t,H-1}),
\]

where \(U_{t,j}\) is proposed at time \(t\) for use \(j\) steps later. The same output format can also be conditioned on observation history, provided the actor and evaluator use that history or a sufficient representation.

Executing the entire chunk **open loop** reduces policy-query frequency but cannot react to new observations, whereas **receding-horizon execution** applies only the first action or a short prefix, observes the result, and replans. Planned and executed actions then differ beyond that prefix because a later chunk replaces the unused suffix. With a fixed **prefix length** \(1\le h\le H\), the policy executes \(A_{t+j}=U_{t,j}\) for \(0\le j<h\) and then queries the chunk policy again.

For RL, this execution rule determines what the critic must evaluate. Let \(V^\pi(s)\) now denote the expected discounted primitive-step return from a query state under this rule, and let \(Q^\pi(s,U)\) be the same return when the chunk \(U\) is proposed at \(s\) and its prefix executed, so that \(V^\pi(s)\) is the average of \(Q^\pi(s,U)\) over chunks drawn from the policy. If no earlier terminal transition occurs, a sampled \(h\)-step target is

<a id="eq-new-chunk-target"></a>

\[
y_{t,k}^{\mathrm{chunk}}
:=\sum_{j=0}^{h-1}\gamma^j r_{t+j+1}
+\gamma^h(1-d_{t+h})V_{\phi_k}(s_{t+h}).
\tag{E6.1}
\]

This is the regression target for a chunk critic \(Q_\phi(s_t,U_t)\). Its continuation \(V_{\phi_k}(s_{t+h})\) estimates \(V^\pi\) at the next query state, for example as \(Q_{\phi_k}(s_{t+h},U')\) with a chunk \(U'\sim\pi_\theta(\cdot\mid s_{t+h})\) freshly sampled there, where \(\phi_k\) are the frozen critic parameters of iteration \(k\). An earlier true termination stops the reward sum and removes the continuation.

<a id="prop-e4-2"></a>

**Proposition E6.2 (The chunk target is unbiased).** With an exact continuation value, \(\mathbb E\bigl[y^{\mathrm{chunk}}_{t,k}\mid s_t,U_t\bigr]=Q^\pi(s_t,U_t)\). No importance correction is needed for the \(h\) executed actions, and \(Q^\pi(s,U)\) depends on \(U\) only through the executed prefix \(U_{t,0:h-1}\), so the critic should receive that prefix, or \(h\) should equal \(H\). Unbiasedness assumes that the stored actions \(U_{t,0:h-1}\) were fixed at \(s_t\), as when a chunk policy collects the data, or that next states and rewards are deterministic functions of state and action. Chunks cut from data whose later actions reacted to later states or rewards can bias the target.

*Proof.* The rewards \(r_{t+1},\ldots,r_{t+h}\) are generated by the transitions that the executed prefix \(U_{t,0:h-1}\) controls, so given \((s_t,U_t)\) their expectation depends on \(U_t\) only through that prefix. The continuation \(V^\pi(s_{t+h})\) is the value of replanning from the next query state, which is what the execution rule prescribes. A true termination at the last executed step removes the continuation through \((1-d_{t+h})\), and an earlier one shortens the target, as in [Remark E6.3](#rem-e4-2a). The actions are inputs to the critic, and under the assumption of the claim, conditioning on them leaves the law of these transitions unchanged. The target therefore needs no ratio between a behavior and a target chunk policy. \(\square\)

The chunk target [Eq. (E6.1)](#eq-new-chunk-target) is the \(h\)-step return \(g^{(h)}_{t,k}\) of [Section 3.2](#sec-3-2) with the continuation of [Definition E6.1](#def-e4-1). From behavior data an ordinary \(h\)-step target needs the product of its importance ratios ([Section 3.4](#sec-9-1)). Here all \(h\) executed actions belong to the stored critic input \(U_t\), so, under the assumption of [Proposition E6.2](#prop-e4-2), the chunk target is of route (b) in [Proposition 3.8](#prop-9-2), with the chunk as the stored action. Suppose that the data violate that assumption only mildly, so that replaying the recorded chunks open loop from each state nearly reproduces the recorded state–action distribution at each later step. The critic that evaluates the chunk policy cloned from those data then has a bounded bias, and the bound is tight ([Li et al., 2026](#ref-li-2026-dqc)). The same condition does not bound the error of Q-learning that maximizes over chunks. Q-chunking ([Li et al., 2025](#ref-li-2025-qc)) makes the no-correction argument for executing the whole chunk, and [Proposition E6.2](#prop-e4-2) states it for a prefix \(h\le H\).

<a id="alg-e4-1"></a>

<div class="algorithm">

**Algorithm E6.1 (Action chunking: receding-horizon execution and chunk critic)**

**Input:** chunk policy \(\pi_\theta(U\mid s)\) with chunk length \(H\) and executed prefix \(h\le H\); chunk critic \(Q_\phi(s,U)\) with target network \(Q_{\bar\phi}\) and target-refresh rule; \(\gamma\); learning rates; minibatch size; replay buffer \(\mathcal D\) or demonstration dataset.

**Output:** chunk policy \(\pi_\theta\) (and critic \(Q_\phi\) when rewards are used).

1. **Collect.** At a query state \(s_t\), sample \(U_t\sim\pi_\theta(\cdot\mid s_t)\) and execute \(U_{t,0},U_{t,1},\ldots\) for \(h'\) steps, where \(h'=h\) unless the episode ends earlier. Store \((s_t,U_t,\sum_{j<h'}\gamma^jr_{t+j+1},s_{t+h'},d_{t+h'},h')\), keeping the full chunk \(U_t\) (the critic reads only its executed prefix, whereas weighted and cloning updates may still fit the unexecuted suffix); if the episode has not ended, query again from \(s_{t+h}\).
2. **Imitation case (demonstrations).** Regress \(\pi_\theta\) on demonstrated chunks, as behavior cloning ([Section 8.4](#sec-8-4)); no critic is used.
3. **Reward case.** Sample a batch and form \(y^{\mathrm{chunk}}=\sum_{j<h}\gamma^jr_{t+j+1}+\gamma^h(1-d_{t+h})V_{\bar\phi}(s_{t+h})\), the target [Eq. (E6.1)](#eq-new-chunk-target) with the target network \(\bar\phi\) in place of \(\phi_k\); here \(V_{\bar\phi}(s_{t+h})\) is \(Q_{\bar\phi}\) at a chunk freshly sampled from \(\pi_\theta\) at \(s_{t+h}\). Regress \(Q_\phi(s_t,U_t)\) on \(y^{\mathrm{chunk}}\), feeding the critic the executed prefix \(U_{t,0:h-1}\) (or taking \(h=H\)). Early ends and the case \(h<H\) are treated in [Remark E6.3](#rem-e4-2a).
4. **Improve.** Update \(\pi_\theta\) with the actor update of the base method using \(Q_\phi\): pathwise ([Section 7.1](#sec-7-1)), weighted (Sections [8.3](#sec-8-3)–[8.4](#sec-8-4)), or behavior-cloning regularized ([Section E2.1](#sec-9-2)). Then return to step 1.

</div>

<a id="rem-e4-2a"></a>

**Remark E6.3 (Edge cases of the chunk target).** After an early end at step \(h'<h\), use \(h'\) in place of \(h\) in the target. A true termination removes the continuation, whereas an external timeout keeps the bootstrap ([Appendix B.3](#appendix-b-3)), which then values \(s_{t+h'}\) as if the agent replanned there, an approximation when the cut falls inside the prefix. With \(h<H\) the critic says nothing about the unexecuted suffix. A pathwise update gives the suffix no gradient, whereas a weighted or behavior-cloning update fits it to the stored suffixes.

<a id="rem-e4-3"></a>

**Remark E6.4 (Chunk prefixes as semi-Markov options).** The options framework of [Sutton et al., 1999](#ref-sutton-1999) contains the backup of the chunk target. An **option** is a temporally extended action with a policy, a termination condition, and a set of states where it may start. A **semi-Markov option** may base its actions and its termination on the whole history since it started, so a fixed action sequence chosen at the start state is one. An executed chunk prefix is therefore a semi-Markov option that ends after \(h\) steps.

If the process is observed only when options end, it is a semi-Markov decision process (SMDP), whose transitions last a variable number of steps. SMDP Q-learning moves an option's value toward the discounted reward collected while it ran plus \(\gamma^n\) times the value at the next decision point, \(n\) steps later. With \(n=h\) this has the form of the chunk target [Eq. (E6.1)](#eq-new-chunk-target). The two differ only in the continuation, which the chunk target takes as a policy average over chunks at \(s_{t+h}\). Replacing that average with a maximum over chunks gives SMDP Q-learning.

**Limits.** Fitting demonstrations with a chunk actor, as in ACT ([Zhao et al., 2023](#ref-zhao-2023)) or with the diffusion actor of Diffusion Policy ([Chi et al., 2023](#ref-chi-2023)), is behavior cloning ([Section 8.4](#sec-8-4)), so it reproduces demonstrated actions and does not improve on them. Q-chunking ([Li et al., 2025](#ref-li-2025-qc)) adds rewards by running temporal-difference learning on a critic over chunks.

**Key takeaways**

- A chunk policy outputs a joint distribution over \(H\) actions at each query; it can represent temporal correlations and, if the family is multimodal, several coherent plans.
- Open-loop execution of a whole chunk lowers query frequency but cannot react to new observations within the chunk; receding-horizon execution applies a prefix \(h\le H\) and replans, so planned and executed actions differ.
- The critic must evaluate the execution rule actually used, so for \(h>1\) a one-step critic in general evaluates a different policy. Since \(Q^\pi(s,U)\) depends on \(U\) only through the executed prefix, the chunk critic should receive that prefix (or \(h=H\)).
- The chunk target is an \(h\)-step return with a bootstrap at the next query state. Because the actions are critic inputs and were fixed at the query state, it needs no importance correction (Q-chunking).
- An executed chunk prefix is a semi-Markov option, and the chunk target is an SMDP backup of duration \(h\).
- Imitation with chunks (ACT, Diffusion Policy) is behavior cloning and reproduces demonstrations; reward-based chunking adds a chunk critic.

**Further reading**

- [Zhao et al., 2023](#ref-zhao-2023): ACT: chunked action prediction for low-cost bimanual manipulation from demonstrations.
- [Chi et al., 2023](#ref-chi-2023): Diffusion Policy: a diffusion actor producing action sequences with receding-horizon execution.
- [Li et al., 2025](#ref-li-2025-qc): Q-chunking: temporal-difference learning on a chunk critic, with the no-correction argument for the multistep backup.
- [Li et al., 2026](#ref-li-2026-dqc): Decoupled Q-chunking: when chunk critics are biased, and a policy with shorter chunks than its critic.

---

<a id="extension-flow"></a>

### Extension E7. Flow and diffusion policies: weighted fitting and RL fine-tuning

A flow or diffusion actor generates an action by integrating a learned velocity field from noise, so it can place probability on several distinct good actions where a Gaussian cannot. The price is the policy interface. Log densities require integrating a divergence term ([Section 8.2](#sec-8-6)), so likelihood-based updates do not apply directly. This extension first shows how the weighted action targets of [Chapter 8](#sec-8) can train such an actor by squared-error regression alone, then places that route among the other ways reward reaches a generative actor.

<div class="guide">

**In this extension**

- How can a weighted action target train a flow actor without log densities?
- Why does regressing on velocities not collapse to a mean action?
- What are the limits of weighted flow matching?
- How do weighted-regression, pathwise, policy-gradient and noise-steering routes to RL with generative actors differ, and how do maximum-entropy and GFlowNet targets fit in?

**Prerequisites:** [Section 6.1](#sec-6-1) (tilt), [Section 7.3](#sec-7-3) (SAC's Boltzmann target, for E7.3), [Section 8.1](#sec-8-2) (the policy-mirror-descent step, for E7.3), [Sections 8.3](#sec-8-3)–[8.4](#sec-8-4) (weighted targets), [Eq. (8.1)](#eq-8-9) (the generic step, for the notation of E7.1 and E7.3), [Section 8.2](#sec-8-6) (policy families), [Example B](#example-b); [Section 6.5](#sec-6-5) (PPO) for route (iii) of E7.3. The ODE transport conditions are only cited, from [Appendix B.10](#appendix-b-10), and the normalized weights from [Appendix B.8](#appendix-b-8); the paragraph on GFlowNet objectives that closes E7.3 points to [Extension E8](#extension-gflownets), and the support note after the routes table of E7.3 points to [Sections E2.1](#sec-9-2)–[E2.2](#sec-9-3) (TD3+BC, in-sample learning). **Loop stages:** representation and fitting (a velocity field fitted by regression replaces a likelihood fit); the improvement rule is unchanged, since the weights realize the tilt of [Section 6.1](#sec-6-1).

</div>

> **Weighted conditional flow matching** ([Lipman et al., 2023](#ref-lipman-2023); weighted for offline RL: [Zhang et al., 2025a](#ref-zhang-2025-ewfm))
>
> - **Fixes:** unimodal Gaussian actors and reward-blind diffusion policies ([Chi et al., 2023](#ref-chi-2023)).
> - **Idea:** weight each action by its tilted target and regress a velocity field, so the flow samples the improved policy.
> - **Data:** fixed dataset or replay
> - **Cost:** several ODE steps per action; log densities are expensive.
> - **Knobs:** weight temperature, integration steps, candidate count.

<a id="extension-flow-1"></a>

#### E7.1 Weighted endpoints and the regression objective

Let \(\mu(da\mid s)\) be the behavior policy and let fixed normalized weights \(w(s,a)\) define the desired target by \(\widetilde\pi(da\mid s)=w(s,a)\mu(da\mid s)\). The exponential tilt of [Section 6.1](#exponential-tilt-identity) with the behavior policy as reference, as in AWR ([Section 8.4](#sec-8-4)), is one such target, and its normalizer is given in [Appendix B.8](#appendix-b-8). The task is to train a flow actor on \(\widetilde\pi\) from behavior samples and their weights alone. In the notation of [Eq. (8.1)](#eq-8-9), \(\widetilde\pi\) is built as in the first line, and the flow-matching regression below is a new choice of the projection \(\ell_{\mathrm{proj}}\) in the second line ([Section 8.5](#sec-8-5)).

<a id="rem-e5-4"></a>

**Remark E7.1 (A mean velocity is not a mean action).** Direct action regression with squared error under the target distribution would produce the mean action

\[
\mathbb E_{A\sim\widetilde\pi(\cdot\mid s)}[A],
\]

which is zero for the two-peak target of [Example B](#example-b) (rewarding actions at \(a=\pm1\)) whenever the behavior policy is symmetric about \(0\), and in general lies between its rewarding regions. A Gaussian actor fitted by weighted maximum likelihood centers on the same mean ([Theory 8.11](#theory-8-10)). Flow matching, introduced next, averages velocities instead of actions, and under suitable transport conditions this recovers the whole target distribution.

**Flow-matching primer.** A flow actor needs a velocity at every point and time, but the data supply only endpoints. Flow matching ([Lipman et al., 2023](#ref-lipman-2023)) therefore fixes the paths in advance. Pair a noise draw \(X_0\sim p_{\mathrm{base}}\) with an action \(A\) and join them by a straight line,

\[
X_u:=(1-u)X_0+uA,\qquad 0\le u\le1,
\qquad
U:=\frac{dX_u}{du}=A-X_0 .
\]

Noise sits at \(u=0\), the action at \(u=1\), and the conditional velocity \(U\) is known for every pair.

Many pairs cross the same point \((u,x)\) with different velocities, yet one field \(v(u,x;s)\) must serve them all. Squared error is minimized by a conditional mean, so the best field averages the velocities of the paths through each point. With weights \(w\), the pointwise minimizer \(v^*\) of \(\mathbb E[w\,\|v-U\|^2\mid X_u=x,S=s]\) is the \(w\)-weighted conditional mean of \(U\). Since \(w\) is the density of \(\widetilde\pi\) with respect to \(\mu\), this is the conditional mean of \(U\) when the endpoint \(A\) is drawn from \(\widetilde\pi\) instead of \(\mu\). The weights change the law of the endpoint and nothing else ([Proposition E7.4](#prop-e5-3)).

Under the transport conditions of [Appendix B.10](#appendix-b-10), integrating \(v^*\) from fresh noise reproduces the law of \(X_u\) at every \(u<1\), and the samples converge to \(\widetilde\pi\) as \(u\uparrow1\). (For point-mass targets, such as the two-point law \(A=\pm1\) of [Figure E7.1](#fig-f16) or the MPO candidates of Example B, the field becomes singular at \(u=1\), so the endpoint is reached only in this limit.) For the two-peak target of Example B this recovers both peaks, where action regression returned the mean. [Figure E7.1](#fig-f16) shows the paths and the contrast.

<a id="fig-f16"></a>

<div class="figure">

<img src="figures/F16_flow_matching.svg" alt="Flow matching recovers both modes">

**Figure E7.1 (Flow matching recovers both modes).** (a) The conditional path \(X_u=(1-u)X_0+uA\) of the flow-matching primer is a straight line from a noise sample \(X_0\) (left) to an endpoint \(A\) (right); here \(A=\pm1\) with equal probability, as in Example B, and \(X_0\sim\mathcal N(0,1)\). (b) The velocity field fitted by regression is the average \(\mathbb E[A-X_0\mid X_u=x]\) (here \(v^*(u,x)=(\tanh(ux/(1-u)^2)-x)/(1-u)\)); integrating it from fresh noise sends the samples to both \(+1\) and \(-1\). Squared-error regression of the action itself would return the mean action \(0\) (red cross), a value the target never takes.

</div>

**Setup.** At state \(s\), a flow actor generates an action by integrating the learned field from base noise,

\[
Y_0\sim p_{\mathrm{base}},\qquad
\frac{dY_u}{du}=v_\theta(u,Y_u;s),\qquad
a=Y_1,
\]

and training fits \(v_\theta\) so that \(Y_1\) approximately follows \(\widetilde\pi\). For actions in \(\mathbb R^{d_a}\), choose a state distribution \(\nu\) and draw \(S\sim\nu\) and \(A\sim\mu(\cdot\mid S)\). Draw base noise \(X_0\sim p_{\mathrm{base}}\), where \(p_{\mathrm{base}}\) has finite second moment, and flow time \(u\sim\operatorname{Uniform}(0,1)\), independently of each other and of \((S,A)\). The velocity network \(v_\theta(u,x;s)\) receives the state \(s\), flow time \(u\), and intermediate action position \(x\), and outputs a velocity with the same dimension as the action.

<a id="def-e5-1"></a>

**Definition E7.2 (Weighted conditional flow-matching loss).** With \(X_u\) as in the primer, the weighted conditional flow-matching (CFM) loss is

\[
\mathcal L_{\mathrm{WCFM}}(\theta)
:=
\mathbb E_{S,A,X_0,u}
\left[
w(S,A)\,
\left\|v_\theta(u,X_u;S)-(A-X_0)\right\|^2
\right].
\]

<a id="ex-e5-2"></a>

**Example E7.3 (One regression item).** A sampled endpoint \(a=-1\) with unit weight, noise \(X_0=0.5\) and flow time \(u=0.4\) give

\[
\begin{aligned}
X_{u}&=(1-0.4)(0.5)+0.4(-1)=-0.1,\\
a-X_0&=-1-0.5=-1.5,\\
\text{loss}&=\bigl|v_\theta(0.4,-0.1;s)+1.5\bigr|^2,
\end{aligned}
\]

and computing it requires no ODE integration.

<a id="prop-e5-3"></a>

**Proposition E7.4 (Population optimum of the weighted loss).** The loss applies the conditional flow-matching construction ([Lipman et al., 2023](#ref-lipman-2023)) to the tilted action distribution of [Chapter 8](#sec-8). Because \(w\mu=\widetilde\pi\), reweighting the action endpoints makes the loss equal to an unweighted regression with endpoints drawn from the desired target. Its unrestricted optimum is the mean velocity conditional on the intermediate position, time, and state,

\[
v^*(u,x;s)
=\mathbb E_{A\sim\widetilde\pi(\cdot\mid s),\,X_0\sim p_{\mathrm{base}}}
[A-X_0\mid (1-u)X_0+uA=x],
\]

and under suitable transport conditions, integrating \(v^*\) from fresh base noise recovers the target distribution.

*Proof.* See [Appendix B.10](#appendix-b-10), which gives the regression identity and the endpoint conditions and cites [Lipman et al., 2023](#ref-lipman-2023) for the ODE marginals. \(\square\)

<a id="rem-e5-5"></a>

**Remark E7.5 (Finite-candidate estimators: sample by weight, or sample uniformly and reweight).** In sampled training, finite weighted candidates can supply the endpoints instead of population samples. Each state has \(C\) candidates with normalized weights \(\bar w_j\), \(j=1,\ldots,C\). Either draw index \(j\) with probability \(\bar w_j\) and use the plain squared velocity error, or draw it uniformly and multiply the error by \(C\bar w_j\). Both estimate the same loss, since \(\mathbb E_{j\sim\mathrm{Unif}}[C\bar w_j\ell_j]=\sum_j\bar w_j\ell_j=\mathbb E_{j\sim\bar w}[\ell_j]\) for the per-candidate loss \(\ell_j\). Applying both weightings would count the weights twice.

**Example B (continued): the MPO candidates as flow-matching endpoints.** The MPO candidates of [Section 8.3](#sec-8-3-2) are such a set, with \(C=3\), \(a_1=-1,a_2=0,a_3=1\), and \(\bar w=(0.4,0.2,0.4)\). Drawing the index uniformly then multiplies the error by \(3\bar w=(1.2,0.6,1.2)\).

<a id="extension-flow-2"></a>

<a id="extension-flow-3"></a>

#### E7.2 Algorithm and limitations

Algorithm E7.1 fits the field with the loss of [Definition E7.2](#def-e5-1) and samples actions by integrating the ODE of the setup above with \(\theta\) held fixed.

<a id="alg-e5-1"></a>

<div class="algorithm">

**Algorithm E7.1 (Weighted conditional flow matching: fit and sample)**

**Input:** dataset or replay of states \(s\) with behavior actions \(a\sim\mu(\cdot\mid s)\) and weights \(w(s,a)\) normalized within each state (or, per state, \(C\) finite candidates with normalized weights \(\bar w_j\)); unnormalized weights such as AWR's would also reweight states ([Appendix B.8](#appendix-b-8)); base distribution \(p_{\mathrm{base}}\); velocity network \(v_\theta(u,x;s)\); learning rate; number of integration steps \(K\).

**Output:** velocity field \(v_\theta\) and an action sampler.

1. **Fit.** Repeat until the loss stops decreasing:
   1. Sample \((s,a,w)\) from the data. With finite candidates, use either estimator of [Remark E7.5](#rem-e5-5) and set \(w\) to its multiplier: \(w=1\) when the index is drawn with probability \(\bar w_j\), \(w=C\bar w_j\) when it is drawn uniformly.
   2. Draw \(X_0\sim p_{\mathrm{base}}\) and \(u\sim\operatorname{Uniform}(0,1)\); set \(x=(1-u)X_0+ua\).
   3. Take a gradient step on \(w\,\|v_\theta(u,x;s)-(a-X_0)\|^2\).
2. **Act.** For a state \(s\): draw \(Y_0\sim p_{\mathrm{base}}\), integrate \(dY_u/du=v_\theta(u,Y_u;s)\) from \(u=0\) to \(u=1\) in \(K\) steps, and return \(a=Y_1\).

</div>

**Limits.** Four points bound what the regression delivers.

1. Field fitting and numerical integration introduce separate approximation errors.
2. The ODE follows the averaged field, so generated paths need not follow the straight training lines, and the loss stays positive at the optimum whenever paths with different velocities cross the same point.
3. Discrete weighted endpoints, such as the candidates of [Remark E7.5](#rem-e5-5), are reached only in the limit \(u\uparrow1\), where the field becomes singular ([Appendix B.10](#appendix-b-10)).
4. There is no built-in trust region. Replacing MPO's likelihood fit with this regression removes the direct target-to-actor KL objective, so any trust region must be enforced separately, and where a weight clip binds it changes the relative action weights and hence the target itself.

<a id="extension-flow-4"></a>

#### E7.3 Routes to RL with generative actors

A diffusion policy generates an action by a chain of stochastic denoising steps, each a Gaussian draw whose mean is computed by a network from the current noisy action. Weighted regression is one of four ways to move reward information into a flow or diffusion actor. They differ in what the actor must provide: weighted regression needs only endpoint samples and their weights, pathwise backpropagation a gradient path from a critic through the sampler, policy gradients a tractable log density or a surrogate ratio, and noise steering only black-box sampling. [Section 8.2](#sec-8-6) lists these interfaces for each policy family, and the table places the generative-actor methods on the same footing.

| Route | What is optimized | What it needs | Main cost or risk |
|---|---|---|---|
| (i) Weighted regression on improvement targets: energy-weighted flow matching ([Zhang et al., 2025a](#ref-zhang-2025-ewfm)); this extension | Flow-matching loss on behavior endpoints, weighted by a tilt of a critic or advantage | Behavior samples and weights from a critic; no log density and no gradient through the sampler | The target stays inside the behavior support; no built-in trust region; weights inherit critic error |
| (ii) Pathwise backpropagation through the sampler: Diffusion-QL ([Wang et al., 2023a](#ref-wang-2023-dql)); flow Q-learning ([Park et al., 2025](#ref-park-2025-fql)) | Critic value \(Q(s,a)\) of the generated action plus a behavior-cloning or distillation term | A critic differentiable in \(a\), and a differentiable sampler (flow Q-learning uses a one-step policy distilled from a flow-matching behavior policy) | Backpropagating through every denoising step is costly and can be unstable; actions can leave the behavior support, so the cloning term matters |
| (iii) Policy gradient through the denoising chain or with a likelihood-free ratio: DPPO ([Ren et al., 2025](#ref-ren-2025-dppo)); ReinFlow ([Zhang et al., 2025b](#ref-zhang-2025-reinflow)); flow policy optimization ([McAllister et al., 2026](#ref-mcallister-2026-fpo)) | A PPO-type surrogate ([Section 6.5](#sec-6-5)) with per-step Gaussian likelihoods of the denoising chain, or with a ratio built from flow-matching losses | On-policy rollouts and advantage estimates; a stochastic denoising chain (DPPO, ReinFlow) or repeated loss evaluations (flow policy optimization) | Lower sample efficiency than off-policy methods; a multi-step chain adds wall-clock cost; noise-magnitude hyperparameters; the loss-based ratio is a surrogate, not a likelihood ratio |
| (iv) Steering in noise space: DSRL ([Wagenmaker et al., 2025](#ref-wagenmaker-2025-dsrl)) | A policy over the input noise of a frozen generative actor, trained by ordinary RL on the resulting latent-action MDP | Black-box access to the frozen actor, rewards, and online rollouts | Exploration and improvement are limited by what the frozen actor can express |

The first two routes are developed mainly for offline RL, where they work from a fixed dataset. The last two are developed mainly for online training, either fine-tuning a pretrained generative policy or training one from scratch. The support risks that the table lists for the first two routes are the two sides of the offline trade-off of the optional [Sections E2.1](#sec-9-2)–[E2.2](#sec-9-3). Weighted regression's target puts no mass outside the behavior support, although a fitted sampler can stray through fitting and integration error. A pathwise actor is driven by the critic and can leave that support, so it needs a cloning term, as TD3+BC does.

**Maximum-entropy targets.** Online maximum-entropy RL gives a diffusion actor a target of the same kind as the weighted regression of [Section E7.1](#extension-flow-1), an exponential tilt. The target is SAC's Boltzmann distribution \(\propto\exp(Q/\alpha_{\mathrm{ent}})\) of [Section 7.3](#sec-7-3), or the current policy tilted as in the policy mirror descent step, [Eq. (8.2)](#eq-8-1), and the diffusion model plays the role of the projection \(\ell_{\mathrm{proj}}\) of [Eq. (8.1)](#eq-8-9). Such an actor is not confined to the squashed Gaussian's single peak or to modes that are pronounced only near the action bounds ([Theory 8.8](#theory-7-7)).

A diffusion policy's *score* is the action gradient \(\nabla_a\log\pi(a\mid s)\), not the parameter score \(\nabla_\theta\log\pi_\theta(a\mid s)\) of [Section 5.1](#sec-5-1).

[Ma et al., 2025](#ref-ma-2025-dpmd) propose reweighted score matching for online training of diffusion policies and build from it diffusion policy mirror descent (DPMD) and soft diffusion actor-critic, reporting gains over SAC on MuJoCo tasks. Their reweighted score matching reaches the tilt by weighting, an online counterpart of route (i). [Dong et al., 2025](#ref-dong-2025-maxentdp) (MaxEntDP) use a diffusion policy as the actor of the maximum-entropy objective. [Psenka et al., 2024](#ref-psenka-2024) (Q-score matching) relate a diffusion policy's score to the action gradient of a learned \(Q\)-function and update by differentiating only through the denoising model, a critic-gradient update like route (ii) that avoids backpropagating through the whole sampling chain.

**Likelihood-free ratios.** In route (iii), DPPO and ReinFlow make the likelihood tractable by treating each denoising step as a Gaussian action, with injected noise where the sampler is an ODE. Flow policy optimization avoids a likelihood altogether and replaces the PPO ratio by

\[
\widehat\rho(\theta)
=\exp\Bigl(\widehat{\mathcal L}_{\mathrm{CFM}}(\theta_{\mathrm{old}})-\widehat{\mathcal L}_{\mathrm{CFM}}(\theta)\Bigr),
\]

where each \(\widehat{\mathcal L}_{\mathrm{CFM}}\) is a Monte Carlo average of the flow-matching loss at the sampled action over draws of flow time and noise, and inserts this ratio into the PPO-clip objective ([McAllister et al., 2026](#ref-mcallister-2026-fpo)). A better fit at the sampled action raises the ratio, as a likelihood ratio would, but it is a surrogate. The paper's experiments train policies from scratch.

**Flow-based vision–language–action policies.** Vision–language–action (VLA) models such as π0 and π0.5 (model names, not policy iterates) generate actions with a flow-matching head, so their action log-likelihoods are intractable. [Chen et al., 2025](#ref-chen-2025-pirl) (\(\pi\)RL) apply PPO with two likelihood devices: Flow-Noise models the denoising process as a discrete-time MDP with a learnable noise network for exact log-likelihoods, and Flow-SDE converts the ODE to an SDE so that each denoising step becomes a Gaussian action, as in DPPO. They report large gains in success rate on the LIBERO benchmark for few-shot fine-tuned models.

[Lyu et al., 2026](#ref-lyu-2026-flow-vla) instead fine-tune π0 with a likelihood-free ratio computed from the per-sample change in the flow-matching loss, and report simulated results on LIBERO and ALOHA. Both results are the authors' own experiments on simulated benchmarks, not independent comparisons.

**GFlowNet objectives.** Beyond these four routes, a tilt of a diffusion policy can also be fitted by a GFlowNet objective ([Extension E8](#extension-gflownets)). [Venkatraman et al., 2024](#ref-venkatraman-2024) fine-tune a diffusion prior to a reward-weighted posterior with relative trajectory balance. Relative trajectory balance is the trajectory-balance residual of [Section E8.3](#extension-gflownets-3) with the prior's denoising-path probability and the weight in place of \(P_B\) and \(R\). It regresses \(\zeta_Z+\log P_{F,\theta}(\tau)-\log p_{\mathrm{prior}}(\tau)-\log r(a)\) to zero, where \(a\) is the sample at the end of the denoising path \(\tau\), so the fitted sampler is the prior tilted by \(r\). For offline RL, the prior is a diffusion behavior policy and the weight is an exponentiated critic learned by IQL, so the target is the behavior policy tilted as in [Section E7.1](#extension-flow-1). The authors report state-of-the-art results on offline RL benchmarks.

**Key takeaways**

- Flow matching trains a velocity field by regression onto \(A-X_0\) along straight lines from noise to action; no log density is needed.
- Because \(w\mu=\widetilde\pi\), the weighted loss equals unweighted regression on endpoints from the improved target, so weights realize the tilt directly. The unrestricted optimum is the mean velocity, not the mean action, so, under the transport conditions of [Appendix B.10](#appendix-b-10) and with exact integration, both modes of a bimodal target survive.
- Fitting and ODE integration are separate approximation errors, and generated paths need not follow the straight training lines. Regression has no built-in trust region, and clipping the weights changes the target itself.
- Four routes bring RL to generative actors: weighted regression needs neither a likelihood nor a sampler gradient, pathwise routes need critic gradients through the sampler or a distilled one-step policy, policy gradients need on-policy data and a tractable or surrogate ratio, and noise steering needs only black-box access. The weighted target stays inside the behavior support; pathwise routes can leave it.
- Online maximum-entropy RL gives a diffusion actor the same kind of tilted target (SAC's Boltzmann distribution or a policy-mirror-descent step) with the diffusion model as the projection.
- Reported RL fine-tuning of flow-based VLA policies ([Chen et al., 2025](#ref-chen-2025-pirl); [Lyu et al., 2026](#ref-lyu-2026-flow-vla)) rests on route (iii) and is evaluated on simulated benchmarks.
- Outside the four routes, a GFlowNet objective (relative trajectory balance) can fit a reward tilt of a diffusion prior.

**Further reading**

- [Lipman et al., 2023](#ref-lipman-2023): flow matching and the conditional construction that makes regression targets tractable.
- [Zhang et al., 2025a](#ref-zhang-2025-ewfm): energy-weighted flow matching: the weighted endpoint loss for offline RL.
- [Park et al., 2025](#ref-park-2025-fql): flow Q-learning: a one-step policy distilled from a flow-matching behavior policy and trained pathwise on \(Q\).
- [Ren et al., 2025](#ref-ren-2025-dppo): DPPO: policy gradients through the denoising chain of a diffusion policy.
- [Wagenmaker et al., 2025](#ref-wagenmaker-2025-dsrl): DSRL: reinforcement learning over the noise input of a frozen diffusion policy.

---

<a id="extension-gflownets"></a>

### Extension E8. GFlowNets: reward-proportional sampling and exponential tilting

A **generative flow network (GFlowNet)** learns a construction policy that samples a completed object \(x\) with probability proportional to a positive reward \(R(x)\). Sampling in this way covers many distinct high-reward modes instead of one maximizer, which is useful when \(R\) is only a proxy to be checked later, as in molecule or sequence design ([Bengio et al., 2021](#ref-bengio-2021)). When objects are built along a tree, this reward-proportional target is the exponential tilt of [Section 6.1](#sec-6-1) and the maximum-entropy RL solution of [Section 7.3](#sec-7-3) with terminal reward \(\log R\), the structure of the RLHF optimum [Eq. (E4.3)](#eq-e3-3). When one object has several construction paths (a DAG), a backward policy must correct the path count.

<div class="guide">

**In this extension**

- What is a reward-proportional sampling target, and why is it not a maximizing action?
- Why do naive construction-path weights overweight objects with several paths, and how does the backward policy correct it?
- What do detailed balance and trajectory balance require, and how is trajectory balance trained from sampled paths?
- In what sense is a GFlowNet maximum-entropy RL, and how do the two balance losses relate to REINFORCE and temporal-difference learning?
- Does potential-based shaping change its target, how does PPO train a GFlowNet, and which ingredients of the generic step, [Eq. (8.1)](#eq-8-9), does it use?
- How does a GFlowNet relate to the KL-regularized optimum of RLHF?

**Prerequisites:** [Remark 2.10](#rem-2-7a) (potential-based shaping), [Section 3.2](#sec-3-2) (TD residuals), [Section 5.2](#sec-5-2) (baselines), [Section 5.4](#sec-5-4) (GAE, for Ent-PPO), [Section 6.1](#sec-6-1) (tilting), [Section 6.5](#sec-6-5) (PPO, for Ent-PPO), [Section 7.3](#sec-7-3) (soft values), [Eq. (8.1)](#eq-8-9) (the generic step, for Ent-PPO and the local tilt), [Section E2.3](#sec-9-4) (exploration), [Extension E4](#ext-sequences) (the RLHF optimum, and the DPO reparameterization of [Proposition E4.6](#prop-e3-11)); [Proposition B.9.4](#prop-b-9-4) (the k2 estimator, for trajectory balance as a KL fit). **Loop stages:** improvement rule (a reward-proportional target); representation and fitting (balance losses); data-generating distribution (any full-support sampler); for Ent-PPO also evaluation information (a soft advantage from a learned value network) and stability mechanism (clipping).

</div>

> **GFlowNets** ([Bengio et al., 2021](#ref-bengio-2021); [Bengio et al., 2023](#ref-bengio-2023); trajectory balance: [Malkin et al., 2022](#ref-malkin-2022))
>
> - **Fixes:** reward-maximizing RL collapsing to one mode.
> - **Idea:** train a constructive policy whose terminal distribution is proportional to the reward, through flow or trajectory balance.
> - **Data:** on- or off-policy sampled trajectories
> - **Cost:** finding rare high-reward objects is still an exploration problem; long constructions make credit assignment hard.
> - **Knobs:** reward temperature (sampling in proportion to \(R\) raised to the inverse temperature), exploration policy, choice of balance loss.

<a id="extension-gflownets-1"></a>

#### E8.1 The reward-proportional sampling target

<a id="def-e6-1"></a>

**Definition E8.1 (Construction DAG, reward-proportional target, forward and backward policies).** Let \(\mathcal X\) be a finite set of completed objects, such as strings or graphs, with positive weights \(R(x)>0\). Here \(R(x)\) is a terminal-object weight, distinct from the random one-step reward \(R_{t+1}\) of the main text. A forward construction policy \(P_F\) should generate a completed object \(X\) whose terminal marginal \(p_\top(x):=\Pr(X=x)\) is

\[
p_\top(x)=\frac{R(x)}{Z},
\qquad Z:=\sum_{x\in\mathcal X}R(x).
\]

To generate these objects, consider a finite **directed acyclic graph (DAG)** of allowed construction steps with a unique root \(s_{\mathrm{root}}\), in which every node lies on a path from the root to a terminal object and terminal objects have no outgoing edges. An action chooses a child \(v\in\operatorname{Child}(s)\), after which the next state is deterministically \(v\). A complete construction path is \(\tau=(s_0,s_1,\ldots,s_T=x)\), with \(s_0=s_{\mathrm{root}}\). Several paths may construct the same object.

The **forward policy** \(P_F(v\mid s)\) chooses a child, and the **backward policy** \(P_B(s\mid v)\) chooses a parent when reversing a construction. Each is normalized over its own choices. Throughout, fix a backward policy with positive probability on every legal reverse edge, and use positive forward probabilities when taking logarithms. The backward policy is a design choice, since any such \(P_B\) leads to the same terminal law \(R/Z\) ([Proposition E8.4](#prop-e6-4)) and changes only which forward policy realizes it. The uniform choice over parents is common. Because the graph is a finite DAG, every reverse path reaches the root in finitely many steps. [Example E8.2](#ex-e6-2) shows why the backward policy is needed.

For two completed objects \(x_1\) and \(x_2\) with \(R(x_1)=1\) and \(R(x_2)=2\), the target probabilities are \(1/3\) and \(2/3\), whereas maximizing the expected reward selects \(x_2\) with probability one.

<a id="ex-e6-2"></a>

**Example E8.2 (Two construction paths to one object: path counting overweights it).** In the construction graph of [Figure E8.1](#fig-f18), the root has children \(u,v,w\). Both \(u\) and \(v\) lead to \(x_1\), and \(w\) leads to \(x_2\). Keep \(R(x_1)=1,R(x_2)=2\). Giving each of the three paths its terminal weight yields unnormalized path masses \((1,1,2)\) and terminal probabilities \((1/2,1/2)\), not the desired \((1/3,2/3)\), because \(x_1\) has two construction paths. Each object's weight must instead be divided among the paths that construct it.

<a id="fig-f18"></a>

<div class="figure">

<img src="figures/F18_gflownet_dag.svg" alt="GFlowNet construction graph of Example E8.2">

**Figure E8.1 (GFlowNet construction graph of Example E8.2).** Solid arrows are forward construction edges with forward probabilities on the root edges; dotted arrows are the backward policy \(P_B\), which splits the weight of \(x_1\) equally between its two construction paths \(u\) and \(v\). Blue: the flows \(F\) that satisfy the recursion \(F(s)=\sum_{s'\in\operatorname{Child}(s)}P_B(s\mid s')F(s')\) with \(F(x)=R(x)\): \(F(u)=F(v)=\tfrac12\), \(F(w)=2\), \(F(\mathrm{root})=3\). Terminal probabilities are then \(\tfrac13\) for \(x_1\) and \(\tfrac23\) for \(x_2\), proportional to \(R\). Flows are defined in [Definition E8.3](#def-e6-3); [Example E8.2 (continued)](#extension-gflownets-2) derives these numbers.

</div>

<a id="extension-gflownets-2"></a>

#### E8.2 Balance and the correction for multiple construction paths

<a id="def-e6-3"></a>

**Definition E8.3 (State flow and detailed balance).** A **state flow** \(F(s)>0\) represents unnormalized probability mass through a construction state, with terminal boundary \(F(x)=R(x)\). This is distinct from the continuous ODE velocity field used by flow matching in [Extension E7](#extension-flow). **Detailed balance (DB)** requires the forward and backward descriptions of each edge's mass to agree:

\[
F(s)P_F(v\mid s)=F(v)P_B(s\mid v).
\]

At a nonterminal state, summing detailed balance over the children and using \(\sum_vP_F(v\mid s)=1\) gives the flow recursion

\[
F(s)=\sum_{v\in\operatorname{Child}(s)}P_B(s\mid v)F(v).
\]

With fixed \(P_B\), this recursion and the terminal weights determine the flows backward through the finite DAG, and normalizing the outgoing edge masses then determines \(P_F\).

<a id="prop-e6-4"></a>

**Proposition E8.4 (Trajectory balance).** Suppose the flows satisfy detailed balance with \(F(x)=R(x)\). Define the path probabilities

\[
P_F(\tau):=\prod_{t=0}^{T-1}P_F(s_{t+1}\mid s_t),
\qquad
P_B(\tau\mid x):=\prod_{t=0}^{T-1}P_B(s_t\mid s_{t+1}).
\]

Then \(F(s_{\mathrm{root}})=Z\), and the **trajectory balance (TB)** identity holds for every complete path \(\tau\) ending at \(x\):

\[
ZP_F(\tau)=R(x)P_B(\tau\mid x),
\qquad
p_\top(x)=\sum_{\tau:\,\tau\text{ ends at }x}P_F(\tau)=\frac{R(x)}{Z}.
\]

*Proof.* Multiply detailed balance over the edges \(s_t\to s_{t+1}\) of \(\tau\): the intermediate flows cancel and, with \(F(s_T)=R(x)\), give

\[
F(s_{\mathrm{root}})P_F(\tau)=R(x)P_B(\tau\mid x).
\]

For each \(x\), the backward probabilities sum to one over the complete reverse paths from \(x\). Summing the path identity over the paths that end at \(x\) therefore gives \(F(s_{\mathrm{root}})\,p_\top(x)=R(x)\), and summing over \(x\) gives \(F(s_{\mathrm{root}})=Z\). Substituting \(Z\) gives \(ZP_F(\tau)=R(x)P_B(\tau\mid x)\) and \(p_\top(x)=R(x)/Z\). \(\square\)

**Example E8.2 (continued): the corrected example.** Applying the flow recursion to the graph of [Figure E8.1](#fig-f18) gives \(F(u)=F(v)=1/2\), \(F(w)=2\), and \(F(s_{\mathrm{root}})=3=Z\). Detailed balance then fixes the first step, for instance \(P_F(u\mid s_{\mathrm{root}})=P_B(s_{\mathrm{root}}\mid u)F(u)/F(s_{\mathrm{root}})=\tfrac{1/2}{3}=\tfrac16\), and the path probabilities are:

| Construction path | \(R(x)\) | \(P_B(\tau\mid x)\) | Unnormalized path mass \(R(x)P_B(\tau\mid x)\) | Forward path probability |
|---|---|---|---|---|
| \(s_{\mathrm{root}}\to u\to x_1\) | \(1\) | \(1/2\) | \(1/2\) | \(1/6\) |
| \(s_{\mathrm{root}}\to v\to x_1\) | \(1\) | \(1/2\) | \(1/2\) | \(1/6\) |
| \(s_{\mathrm{root}}\to w\to x_2\) | \(2\) | \(1\) | \(2\) | \(2/3\) |

The two paths to \(x_1\) together receive probability \(1/3\) and the path to \(x_2\) receives \(2/3\), the desired terminal weights. In logarithms the same flows are soft values, \(\log F(u)=\log\tfrac12\) and \(\log F(s_{\mathrm{root}})=\log3=\log Z\), as [Proposition E8.6](#prop-e6-5a) states in general.

<a id="extension-gflownets-3"></a>

#### E8.3 Learning from sampled trajectories

Trajectory balance (TB) regression ([Malkin et al., 2022](#ref-malkin-2022)) learns the target law without enumerating paths. With \(P_B\) fixed, it fits a positive forward policy \(P_{F,\theta}\) and a log-normalizer \(\zeta_Z\) by minimizing, on complete paths held fixed, the squared residual

\[
\ell_{\mathrm{TB}}(\theta,\zeta_Z;\tau)
:=
\left[
\zeta_Z
+\sum_{t=0}^{T-1}\log P_{F,\theta}(s_{t+1}\mid s_t)
-\log R(x)
-\sum_{t=0}^{T-1}\log P_B(s_t\mid s_{t+1})
\right]^2.
\]

The residual is the logarithm of the trajectory-balance identity of [Proposition E8.4](#prop-e6-4) with \(e^{\zeta_Z}\) in place of \(Z\), so it is zero on every complete path exactly when \(P_{F,\theta}\) is the forward policy that this proposition pairs with the fixed \(P_B\) (path law \(p^*\) of [Theory E8.5](#theory-e6-5)) and \(\zeta_Z=\log Z\). That forward policy samples the target law. Because the zero holds on each path separately, the paths may come from any sampler with full support, such as a tempered or \(\epsilon\)-mixed forward policy, or replay. Training reaches the target only on paths that exploration visits ([Section E2.3](#sec-9-4)).

<a id="alg-e6-1"></a>

<div class="algorithm">

**Algorithm E8.1 (GFlowNet training with trajectory balance)**

**Input:** construction DAG with root \(s_{\mathrm{root}}\) and weights \(R(x)>0\); fixed backward policy \(P_B\); forward policy \(P_{F,\theta}\); log-normalizer parameter \(\zeta_Z\); full-support exploration sampler; learning rate.

**Output:** forward policy \(P_{F,\theta}\) and \(\zeta_Z\approx\log Z\).

1. Repeat:
   1. Sample complete construction paths \(\tau\) from the exploration sampler and hold them fixed.
   2. For each path compute the loss \(\ell_{\mathrm{TB}}(\theta,\zeta_Z;\tau)\) of [Section E8.3](#extension-gflownets-3).
   3. Take a gradient step on \((\theta,\zeta_Z)\) with the batch mean of \(\ell_{\mathrm{TB}}\).

</div>

<a id="extension-gflownets-4"></a>

#### E8.4 Entropy-regularized control and exponential tilting

The same solution that TB training seeks is also the optimum of an entropy-regularized control objective ([Tiapkin et al., 2024](#ref-tiapkin-2024)). This view links GFlowNets to the soft values of [Section 7.3](#sec-7-3), gives TB's expected gradient a KL reading, and lets the baselines and temporal-difference errors of the main chapters apply to GFlowNet training.

<a id="theory-e6-5"></a>

<div class="theory">

**Theory E8.5 (The objective and its KL form).**

*Setting.* With \(P_B\) still fixed, define the target path law

\[
p^*(\tau):=\frac{R(x)}{Z}P_B(\tau\mid x),
\]

and, for a forward policy \(P_F\) on this graph, the objective

\[
\mathcal J_{\mathrm G}(P_F)
:=\mathbb E_{\tau\sim P_F}\left[
\log R(X)+\log P_B(\tau\mid X)-\log P_F(\tau)
\right].
\]

*Claim.* The objective equals \(\log Z-D_{\mathrm{KL}}(P_F\,\|\,p^*)\), so maximizing \(\mathcal J_{\mathrm G}\) recovers the target when the policy family can represent it and optimization attains the optimum. The control problem is undiscounted with unit temperature, and \(\gamma=1\) is valid because the finite DAG bounds every path length.

*Why it matters.* The term \(-\log P_F(\tau)\) is trajectory entropy and the rest is a terminal reward \(\log R(x)\) plus edge rewards \(\log P_B(s\mid v)\), so maximizing \(\mathcal J_{\mathrm G}\) is a maximum-entropy control problem.

*Proof.* Since \(R(X)P_B(\tau\mid X)=Z\,p^*(\tau)\), the integrand of \(\mathcal J_{\mathrm G}\) is \(\log Z+\log\bigl(p^*(\tau)/P_F(\tau)\bigr)\), and its expectation under \(P_F\) is \(\log Z-D_{\mathrm{KL}}(P_F\,\|\,p^*)\). \(\square\)

</div>

<a id="prop-e6-5a"></a>

**Proposition E8.6 (Soft values equal log flows).** For the control problem \(\mathcal J_{\mathrm G}\) of [Theory E8.5](#theory-e6-5), the optimal soft values satisfy, for terminal \(x\) and nonterminal \(s\),

\[
\begin{aligned}
V_{\mathrm G}(x)&=\log R(x),\\
Q_{\mathrm G}(s,v)&=\log P_B(s\mid v)+V_{\mathrm G}(v),\\
V_{\mathrm G}(s)&=\log\sum_{v\in\operatorname{Child}(s)}
\exp Q_{\mathrm G}(s,v).
\end{aligned}
\]

Here \(\log R(x)\) replaces the terminal soft value zero of [Section 7.3](#sec-7-3), and the log-sum-exp backup is the optimal value of [Proposition 7.4](#prop-7-4) at unit temperature. Backward induction gives \(V_{\mathrm G}(s)=\log F(s)\), and the optimal forward policy is

\[
P_F^*(v\mid s)=\exp\!\left(Q_{\mathrm G}(s,v)-V_{\mathrm G}(s)\right).
\]

*Proof.* At terminal states \(V_{\mathrm G}(x)=\log R(x)=\log F(x)\). If \(V_{\mathrm G}(v)=\log F(v)\) for all children of \(s\), then \(V_{\mathrm G}(s)=\log\sum_vP_B(s\mid v)F(v)=\log F(s)\) by the flow recursion, and \(\exp(Q_{\mathrm G}-V_{\mathrm G})=P_B(s\mid v)F(v)/F(s)=P_F(v\mid s)\) by detailed balance. \(\square\)

**Training gradient.** With on-policy samples and the sampled paths treated as constants, half the expected gradient of \(\ell_{\mathrm{TB}}\) with respect to \(\theta\) equals \(-\nabla_\theta\mathcal J_{\mathrm G}\), the gradient of \(D_{\mathrm{KL}}(P_F\,\|\,p^*)\) ([Malkin et al., 2023](#ref-malkin-2023)). To see this, write the residual as \(\delta=\log\bigl(P_F(\tau)/p^*(\tau)\bigr)+(\zeta_Z-\log Z)\), so that \(\tfrac12\nabla_\theta\ell_{\mathrm{TB}}=\delta\,\nabla_\theta\log P_{F,\theta}(\tau)\). The score has zero mean under \(P_F\), so the constant \(\zeta_Z-\log Z\) drops out and the expectation is the gradient of the KL.

**On-policy trajectory balance is REINFORCE.** Equivalently, let \(G(\tau):=\log R(x)+\log P_B(\tau\mid x)-\log P_F(\tau)\) be the entropy-regularized return of [Theory E8.5](#theory-e6-5), where \(x\) is the object at which \(\tau\) ends. Then \(\delta=\zeta_Z-G\) and \(-\tfrac12\nabla_\theta\ell_{\mathrm{TB}}=(G-\zeta_Z)\nabla_\theta\log P_{F,\theta}(\tau)\), so on-policy TB is REINFORCE ([Section 5.2](#sec-5-2)) with the constant baseline \(\zeta_Z\), and the fact that the constant drops out is the baseline invariance of [Proposition 5.3](#prop-5-4). The loss also fits this baseline. Setting its expected derivative with respect to \(\zeta_Z\) to zero gives \(\zeta_Z=\mathbb E[G]=\mathcal J_{\mathrm G}\), which is \(\log Z\) at the target. At \(\zeta_Z=\log Z\), half the loss is the k2 estimator of [Proposition B.9.4](#prop-b-9-4) for \(D_{\mathrm{KL}}(P_F\,\|\,p^*)\), whose expected gradient, though not its value, is that of the KL. Off-policy paths still have zero residual at the target, but their expected gradient is no longer this KL gradient.

On a tree each object has one construction path, so \(P_B\equiv1\) and the edge rewards vanish, whereas on a DAG the \(\log P_B\) edge reward is the multi-path correction of [Example E8.2](#ex-e6-2). TB regression seeks the policy that [Proposition E8.6](#prop-e6-5a) characterizes, but it is not itself a soft Bellman update.

**Detailed balance as a soft TD error.** By [Proposition E8.6](#prop-e6-5a), \(\log F\) is the soft value. Define the edge reward \(r(s,v):=\log P_B(s\mid v)-\log P_F(v\mid s)\), which adds the sampled entropy term to the edge reward of [Theory E8.5](#theory-e6-5). The logarithm of the detailed-balance residual is \(\log F(s)+\log P_F(v\mid s)-\log F(v)-\log P_B(s\mid v)\). It is the negative of the one-step residual \(r(s,v)+\log F(v)-\log F(s)\) of [Eq. (3.2)](#eq-3-2) with \(\gamma=1\). The terminal value \(\log F(x)=\log R(x)\) is kept as the bootstrap value instead of being zeroed by \(1-d\).

In the sum along a complete path the intermediate \(\log F\) cancel, and \(F(x)=R(x)\). The logarithmic detailed-balance residuals therefore sum to the TB residual with \(\zeta_Z=\log F(s_{\mathrm{root}})\). The TD residuals sum to its negative, which is the Monte Carlo error of [Eq. (3.4)](#eq-3-3) at \(\gamma\lambda=1\). Detailed balance is therefore the one-step, bootstrapped end of the trade-off of [Section 3.2](#sec-3-2), and trajectory balance its Monte Carlo end, which learns no state flow, only the scalar \(\zeta_Z\). Losses summed over sub-paths lie in between.

<a id="rem-e6-6"></a>

**Remark E8.7 (Detailed balance as a local tilt).** Detailed balance writes \(P_F(v\mid s)\propto P_B(s\mid v)F(v)\), the tilt of [Section 6.1](#exponential-tilt-identity) with unit temperature, utility \(\log F(v)\), and, as reference, the distribution \(\mu_B\) over the children of \(s\):

\[
P_F^*(v\mid s)=\frac{\mu_B(v\mid s)\,F(v)}{\sum_{v'\in\operatorname{Child}(s)}\mu_B(v'\mid s)\,F(v')},\qquad
\mu_B(v\mid s):=\frac{P_B(s\mid v)}{\sum_{v'\in\operatorname{Child}(s)}P_B(s\mid v')}.
\]

Here \(\mu_B\) renormalizes the parent-normalized \(P_B\) over the children of \(s\). The path law \(p^*\) of [Theory E8.5](#theory-e6-5) has the same exponential form over whole paths. In the notation of [Eq. (8.1)](#eq-8-9), the local tilt is the first line with \(U=\log F\), \(\pi_{\mathrm{ref}}=\mu_B\), \(\beta=1\) and no proximal term.

<a id="extension-gflownets-5"></a>

#### E8.5 Using the soft-RL view: shaping, PPO, and language models

Reading a GFlowNet as entropy-regularized control ([Section E8.4](#extension-gflownets-4)) lets tools of the main chapters apply to it directly: potential-based shaping, PPO, and the KL-regularized objective of RLHF.

**Potential-based shaping carries over.** Because the GFlowNet target is the optimum of this entropy-regularized control problem, the conclusion of [Remark 2.10](#rem-2-7a) holds with \(\gamma=1\) and the log-sum-exp backup in place of the maximum. Its proof uses the \(\gamma<1\) contraction only for uniqueness. On the finite DAG, backward induction from the completed objects gives uniqueness instead. Add \(\Phi(v)-\Phi(s)\) to the reward of every edge \(s\to v\), with \(\Phi=0\) at completed objects. The soft values become \(Q_{\mathrm G}(s,v)-\Phi(s)\) and \(V_{\mathrm G}(s)-\Phi(s)\), so the forward policy \(\exp(Q_{\mathrm G}-V_{\mathrm G})\) and the terminal law \(R/Z\) are unchanged. The objective \(\mathcal J_{\mathrm G}\) changes by the constant \(-\Phi(s_{\mathrm{root}})\), the telescoped sum of the added rewards along any path, so the root value \(\log Z\) becomes \(\log Z-\Phi(s_{\mathrm{root}})\). A potential that scores partial objects, such as the energy of a partly built molecule, gives credit at every step of a long construction, as the learned value does in GAE, which is shaping with \(\Phi=V\) ([Section 5.4](#sec-5-4)). Forward-looking GFlowNets use this idea and can then also learn from incomplete paths ([Pan et al., 2023](#ref-pan-2023)). Shaping does not, however, find modes that the training paths never reach.

**Training with PPO.** [Zykova-Myzina et al., 2026](#ref-zykova-2026) apply PPO to the control problem of [Theory E8.5](#theory-e6-5). With \(P_B\) fixed, the rewards \(\log P_B\) and \(\log R\) do not depend on the policy. Their Ent-PPO approximates soft policy iteration at unit temperature. Let \(\pi_k\) generate the paths, let \(A^{\pi_k}_{\mathrm{soft}}(s,a):=Q^{\pi_k}_{\mathrm{soft}}(s,a)-\log\pi_k(a\mid s)-V^{\pi_k}_{\mathrm{soft}}(s)\) be its soft advantage, which includes the entropy term \(-\log\pi_k\), and let \(\widehat A^{\mathrm{soft}}_k\) be its GAE estimate from a learned value network. At each visited state, maximizing the soft improvement objective \(\mathbb E_{a\sim\pi}[Q^{\pi_k}_{\mathrm{soft}}(s,a)-\log\pi(a\mid s)]\) over \(\pi\) is the same as maximizing \(\mathbb E_{\pi}[A^{\pi_k}_{\mathrm{soft}}]-D_{\mathrm{KL}}(\pi\,\|\,\pi_k)\), because the two differ only by a term that does not depend on \(\pi\).

The loss is the PPO surrogate of [Section 6.5](#sec-6-5) with the ratio term clipped and this KL term, at unit weight, kept unclipped. In the ingredients of [Eq. (8.1)](#eq-8-9), the utility is \(U_k=\widehat A^{\mathrm{soft}}_k\), the proximal weight is \(\eta_k=1\) with \(\beta=0\), and the first line is already the full soft policy-iteration step. The [table of Section 8.5](#kl-direction-table) places this choice beside PPO and SAC. The unit weight is fixed by the entropy term, not tuned, so the clip range, not the KL weight, is the free control on how far the policy moves from \(\pi_k\) in the epochs on one batch. The authors report that without the KL term training plateaus at a worse level as the number of epochs per batch grows (with little effect at four epochs), and that without clipping it becomes unstable.

**The usual entropy bonus does not reach this target.** PPO's entropy bonus ([Section 6.5](#sec-6-5)) appears only in the actor loss. It rewards the entropy of the current choice, while the advantages still estimate ordinary values. Ent-PPO also counts the entropy of later choices, in the return. Take a tree whose root leads either to an object \(x_1\) or to a node \(s'\) with two further objects \(x_2\) and \(x_3\), and let \(R=1\) for all three. The target is then \(1/3\) each. With the entropy in the return, \(s'\) has soft value \(\log2\) against \(0\) for \(x_1\), so the root chooses \(s'\) with probability \(2/3\), as required. Now put the bonus in the loss only, with unit coefficient and exact, unstandardized advantages. Both root choices have ordinary value \(0\), and the stationary policy gives the objects \(1/2\), \(1/4\) and \(1/4\). The same difference separates a KL penalty in the loss from one in the reward ([Section E4.1](#ext-sequences-1)).

[Niu et al., 2024](#ref-niu-2024) earlier trained GFlowNets with policy gradients, using a policy-dependent reward that links flow balance to the expected accumulated reward. [Zykova-Myzina et al., 2026](#ref-zykova-2026) report that policy-gradient training with such a reward omits an entropy correction when a batch is reused over several epochs, and that Ent-PPO converges faster and uses data more efficiently than standard GFlowNet objectives on synthetic and molecular benchmarks.

**The RLHF optimum as a GFlowNet target.** The KL-regularized RLHF optimum [Eq. (E4.3)](#eq-e3-3) is a reward-proportional target with \(R(z)=\pi_{\mathrm{ref}}(z\mid x)\,e^{r_\varphi(x,z)/\beta}\), where \(x\) is the prompt and the output sequence \(z\) plays the role of the completed object. Token generation is a tree, so each output has one construction path and GFlowNet training reduces to the control problem of [Theory E8.5](#theory-e6-5) with terminal reward \(\log R\) and no edge reward. On this tree \(P_B\equiv1\) and \(Z=\sum_zR(z)=Z_r(x)\), the normalizer of [Eq. (E4.3)](#eq-e3-3), so the trajectory-balance identity \(ZP_F(z)=R(z)\) of [Proposition E8.4](#prop-e6-4), taken in logarithms at \(P_F=\pi^*\), is the DPO reparameterization of [Proposition E4.6](#prop-e3-11).

DPO removes the unknown normalizer by differencing two outputs at the same prompt, whereas trajectory balance learns it, for the fixed prompt, as the scalar \(\zeta_Z\), so that a zero residual reads \(\beta\log(\pi_\theta/\pi_{\mathrm{ref}})=r_\varphi-\beta\zeta_Z\). The objectives coincide as well. At a fixed prompt and with this \(R\), \(\mathcal J_{\mathrm G}(\pi_\theta)\) is [Eq. (E4.2)](#eq-e3-2) divided by \(\beta\), and the KL form of [Theory E8.5](#theory-e6-5) is [Eq. (6.2)](#eq-6-2) with \(\eta=\beta\), divided by \(\beta\). On-policy trajectory balance on this target is therefore REINFORCE on the RLHF objective with the learned baseline \(\beta\zeta_Z\).

Kimi k1.5's squared residual (the optional [Section E5.1](#ext-sequences-3)) is the trajectory-balance loss of the same construction, scaled by the square of Kimi's KL weight, with \(\pi_{\theta_k}\) in place of \(\pi_{\mathrm{ref}}\), \(r\) in place of \(r_\varphi\) and that weight in place of \(\beta\). The remaining difference is that \(\log Z\) is estimated from the sampled rewards rather than learned as \(\zeta_Z\).

**GFlowNets for language models.** [Hu et al., 2024](#ref-hu-2024) fine-tune language models with GFlowNet objectives to sample from intractable posteriors, such as infilling and chain-of-thought reasoning treated as a latent variable, and present this distribution matching as an alternative to maximum-likelihood and reward-maximizing training. FlowRL ([Zhu et al., 2026](#ref-zhu-2026)) targets the reward-tilted reference of the paragraph above, to keep rarer valid reasoning paths that reward maximization neglects. It fits the target with the trajectory-balance residual of [Section E8.3](#extension-gflownets-3) and a learned log-normalizer for each prompt, in place of the policy-gradient update of [Extension E5](#ext-rlvr). Its length-normalized log probabilities, group-normalized rewards and clipped weight on the loss change the target from the exact tilt. The authors report average gains of 10.0% over GRPO and 5.1% over PPO on math benchmarks. Relative trajectory balance applies the same idea to diffusion priors ([Section E7.3](#extension-flow-4)).

**Key takeaways**

- A GFlowNet samples completed objects with probability proportional to a positive reward, so it covers modes where a return maximizer collapses to one.
- Summing path weights overweights objects with several construction paths; the backward policy \(P_B\) divides each object's weight among its paths.
- Detailed balance with terminal flows \(F(x)=R(x)\) implies the path identity \(ZP_F(\tau)=R(x)P_B(\tau\mid x)\), hence \(p_\top(x)=R(x)/Z\). Trajectory balance regresses its log-ratio residual on whole paths, so any full-support sampler can supply them.
- Maximizing \(\mathcal J_{\mathrm G}=\log Z-D_{\mathrm{KL}}(P_F\,\|\,p^*)\) recovers the target when the forward-policy family can represent it: a GFlowNet is maximum-entropy RL with terminal reward \(\log R\) and an edge reward \(\log P_B\) that corrects path counting (zero on trees).
- On-policy, trajectory balance is REINFORCE with the learned baseline \(\zeta_Z\); the detailed-balance residuals are its one-step temporal-difference pieces, which sum along a complete path to the trajectory-balance residual with \(\zeta_Z=\log F(s_{\mathrm{root}})\).
- Detailed balance is a local exponential tilt of \(\mu_B\) with utility \(\log F\). Token generation is a tree, so the KL-regularized RLHF optimum is a GFlowNet target with \(R=\pi_{\mathrm{ref}}e^{r/\beta}\).
- Because a GFlowNet is entropy-regularized control, potential-based shaping with \(\Phi=0\) at completed objects leaves its target unchanged, and PPO applies. Ent-PPO approximates the soft policy-iteration step with a unit-weight KL to the sampling policy and clips the ratio, as PPO does, to limit the step.

**Further reading**

- [Bengio et al., 2021](#ref-bengio-2021): introduces GFlowNets and the flow-conservation condition (not the conditional flow matching of [Extension E7](#extension-flow)).
- [Bengio et al., 2023](#ref-bengio-2023): the formal foundations, including detailed balance.
- [Malkin et al., 2022](#ref-malkin-2022): trajectory balance: a path-level loss that, unlike detailed balance, needs no per-state flow estimate.
- [Malkin et al., 2023](#ref-malkin-2023): relates GFlowNet and variational-inference objectives through equal expected gradients, the source of the KL reading of the TB gradient.
- [Tiapkin et al., 2024](#ref-tiapkin-2024): redefines GFlowNet training as entropy-regularized RL with a special reward structure, so soft RL algorithms apply.
- [Zykova-Myzina et al., 2026](#ref-zykova-2026): Ent-PPO, PPO for GFlowNets.

<div style="break-before: page"></div>

<a id="technical-appendices"></a>

## Technical appendices

<a id="appendix-a"></a>

### Appendix A. Overloaded notation

Symbols are defined beside their equations. Hats mark estimates, and overbars mark delayed target parameters (\(\bar\phi\)) and, elsewhere, averaged or normalized quantities (\(\bar r\), \(\bar g\), \(\bar w_j\), \(\bar u_i\), \(\bar D_{\mathrm{KL}}\)), with a few exceptions such as \(\bar\rho\), \(\bar c\) and \(\bar d_p\) listed below. Here \(t\) indexes environment time and \(i\) batch items, and the update index \(k\) has its own row below. Globally used symbols (policies, values, the return, the occupancy, and so on) are collected in [Notation at a glance](#notation-glance), so this table lists only symbols whose meaning depends on context, Greek letters first and then Latin.

| Symbols | Meanings, by context |
|---|---|
| \(\alpha_k\), \(\alpha_{\phi,k}\), \(\alpha_{\theta,k}\), \(\alpha_{\zeta,k}\), \(\alpha_u(s)\), \(\alpha\); \(\alpha_{\mathrm{ent}}\); \(\alpha_{\mathrm{RL}}\), \(\alpha_{\mathrm{bon}}\) | Step sizes, SAC's temperature, and fitted coefficients of reward-overoptimization curves. \(\alpha_k\): learning rate of the semi-gradient update ([Eq. (4.1)](#eq-4-1)), of DQN, and of REINFORCE; \(\alpha_{\phi,k}\), \(\alpha_{\theta,k}\), \(\alpha_{\zeta,k}\): critic, actor, and temperature learning rates. \(\alpha_u(s)\): tabular step size on the \(u\)-th update of an entry ([Chapter 3](#sec-3)). \(\alpha\): step size of the linear-TD example ([Theory 4.3](#theory-4-3)) and of NPG ([Section 6.3](#sec-6-3)). \(\alpha_{\mathrm{ent}}\): SAC's entropy temperature ([Section 7.3](#sec-7-3)). \(\alpha_{\mathrm{RL}}\), \(\alpha_{\mathrm{bon}}\): fitted coefficients of Gao et al.'s gold-reward curves for RL and best-of-\(n\), paired with \(\beta_{\mathrm{RL}}\), \(\beta_{\mathrm{bon}}\) ([Section E4.2](#ext-sequences-2)) |
| \(\beta\), \(\beta_{\mathrm{bt}}\); \(\beta_{\mathrm{RL}}\), \(\beta_{\mathrm{bon}}\) | \(\beta\): reference-penalty coefficient (PMD with a reference, [Proposition 8.4](#prop-8-6); DPO and RLHF, [Extension E4](#ext-sequences)); optimism-bonus weight ([Section E2.3](#sec-9-4)); coefficient of PPO's adaptive KL penalty toward the old policy ([Section 6.5](#sec-6-5)). \(\beta_{\mathrm{bt}}\): backtracking factor of TRPO's line search ([Algorithm 6.2](#alg-6-2)). \(\beta_{\mathrm{RL}}\), \(\beta_{\mathrm{bon}}\): fitted coefficients of Gao et al.'s gold-reward curves for RL and best-of-\(n\) ([Section E4.2](#ext-sequences-2)), unrelated to the KL weight \(\beta\) |
| \(\delta\) | TD residual \(\delta_t\) (\(\delta_{t,k}\) in later chapters; [Section 3.2](#sec-3-2)); in [Section 3.4](#sec-3-4), \(\delta^Q_j\) is Retrace's expected action-value residual and \(\delta^V_j\) the state-value residual used by V-trace; \(\delta_\phi\) of [Appendix B.1](#appendix-b-1); the value-error bound of the simulation lemma ([Theory E3.1](#theory-e2-1)); the trajectory-balance residual of [Section E8.4](#extension-gflownets-4). The budget \(\delta_{\mathrm{KL}}\) is in the budgets row below |
| \(\Delta\), \(\Delta_k\), \(\Delta\theta\), \(\Delta_\theta\), \(\Delta z\) | \(\Delta_k:=V^*-V^{\pi_k}\): suboptimality vector in the proof of [Theory 2.14](#theory-2-11). \(\Delta\): action gap in the converse of [Theory 8.2](#theory-8-4). \(\Delta\theta\): parameter step ([Section 6.3](#sec-6-3)); \(\Delta p_{\mathrm{go}}\), \(\Delta p_{\mathrm{try}}\): probability changes in [Example A](#example-a) ([Section 6.2](#sec-6-2)). \(\Delta_\pi\), \(\Delta_\theta:=\Delta_{\pi_\theta}\): DPO's log-ratio margin ([Section E4.3](#ext-sequences-4)). \(\Delta z\): atom spacing of C51 ([Extension E1](#extension-distributional)) |
| \(\varepsilon\), \(\epsilon\), \(\epsilon_{\mathrm{tol}}\), \(\varepsilon_A\), \(\varepsilon_r\), \(\epsilon^{\mathrm{IS}}_{\mathrm{low}}\), \(\epsilon^{\mathrm{IS}}_{\mathrm{high}}\) | \(\epsilon\): exploration probability of \(\epsilon\)-greedy action selection ([Section 3.3](#sec-3-3) onward). \(\epsilon_{\mathrm{tol}}\): stopping tolerance of value iteration ([Algorithm 2.1](#alg-2-2)). \(\varepsilon\): sup-norm evaluation error ([Theory 2.14](#theory-2-11)); SAC's reparameterization noise ([Section 7.3.3](#sec-7-3-3)); model error ([Theory E3.1](#theory-e2-1)). \(\varepsilon_A\): the constant that keeps GRPO's score normalization defined. \(\varepsilon_r\): sup-norm error of an estimated reward ([Section 3.2](#sec-3-2), batch TD). \(\epsilon^{\mathrm{IS}}_{\mathrm{low}},\epsilon^{\mathrm{IS}}_{\mathrm{high}}\): CISPO's bounds on the importance weight ([Section E5.2](#sec-erlvr-1)). [Appendix B.6](#appendix-b-6) writes \(\varepsilon_Q,\varepsilon_{\mathrm{fit}}\) for its error bounds |
| \(\epsilon_{\mathrm{clip}}\), \(\delta_{\mathrm{KL}}\), \(\epsilon_{\mathrm{KL}}\), \(\epsilon_{\mathrm{proj}}\) | Four different budgets. \(\epsilon_{\mathrm{clip}}\): PPO's clip half-width ([Section 6.5](#sec-6-5); written \(\epsilon\) in that section's dense formulas and in the RLVR extension). \(\delta_{\mathrm{KL}}\): average-KL radius of NPG and TRPO, which through the quadratic model ([Eq. (6.5)](#eq-6-5)) fixes only the *predicted* KL. \(\epsilon_{\mathrm{KL}}\): MPO's improvement budget ([Appendix B.7](#appendix-b-7)). \(\epsilon_{\mathrm{proj}}\): MPO's old-to-new KL budget for fitting the actor ([Section 8.3](#sec-8-3)) |
| \(\zeta\), \(\zeta_Z\) | \(\zeta\): SAC's log-temperature, \(\alpha_{\mathrm{ent}}=e^\zeta\) ([Section 7.3.3](#sec-7-3-3), [Appendix B.5](#appendix-b-5)); \(\zeta_Z\): learned log-normalizer of a GFlowNet ([Section E8.3](#extension-gflownets-3)) |
| \(\kappa\) | Damping coefficient of the Fisher solve in [Algorithm 6.1](#alg-6-1) and [Algorithm 6.2](#alg-6-2); Huber threshold of the QR-DQN loss ([Extension E1](#extension-distributional)) |
| \(\lambda\), \(\lambda_N\) | \(\lambda\): trace parameter of the \(\lambda\)-return, TD(\(\lambda\)) and GAE ([Section 3.2](#sec-3-2)); \(\lambda_N\): weight of the KL term whose solution AlphaZero's visit counts approximate ([Remark E3.2](#rem-e2-2)) |
| \(\mu\), \(\mu_\theta(s)\), \(\mu_B\), \(\mu_{\mathrm G}\) | \(\mu\): behavior policy, except in [Theory 8.8](#theory-7-7) (in [Section 8.2](#sec-8-1)), where it is the pre-squash mean, in the Gaussian KL formula of [Appendix B.4](#appendix-b-4), where \((\mu,\sigma)\) are Gaussian parameters, and in the proof of [Theory 8.2](#theory-8-4), where it is an arbitrary start distribution. \(\mu_\theta(s)\): mean of a Gaussian actor (first in the score example of [Section 5.1](#pg-log-derivative); pre-squash in SAC's actor network), distinct from the deterministic actor \(m_\theta\). \(\mu_B\): the backward policy renormalized over children, the reference of the local tilt in [Remark E8.7](#rem-e6-6). \(\mu_{\mathrm G}\): mean of the fitted Gaussian in [Theory 8.11](#theory-8-10) |
| \(\xi\), \(\xi_i\) | \(\xi(s)\): state-only null-space term in [Proposition 6.12](#prop-6-12); \(\xi_i\): TD3's target-smoothing noise ([Eq. (7.4)](#eq-7-4)); \(\xi\): parameters of IQL's state value \(V_\xi\) ([Section E2.2](#sec-9-3)) |
| \(\pi^*\) | Optimal policy of the MDP ([Notation at a glance](#notation-glance)). In [Extension E4](#ext-sequences), [Extension E5](#ext-rlvr) and [Extension E8](#extension-gflownets) it is instead the stochastic KL-regularized optimum \(\pi^*\propto\pi_{\mathrm{ref}}e^{r/\beta}\), normalized by \(Z_r\) ([Proposition E4.4](#prop-e3-4)); in the Kimi k1.5 paragraph of [Section E5.1](#ext-sequences-3) it is the tilt \(\pi_{\theta_k}e^{r/\tau}/Z\) of the current iterate |
| \(\Pi\), \(\Pi_\nu\), \(\Pi_C\) | \(\Pi\): class of admissible (history-dependent) policies ([Definition 2.3](#def-2-3)); \(\Pi_\nu\): \(\nu\)-weighted projection onto the feature span ([Theory 4.2](#theory-4-2)); \(\Pi_C\): Cramér projection of C51 ([Extension E1](#extension-distributional)) |
| \(\rho\), \(\bar\rho\), \(\varrho\), \(\rho^{\mathrm{ref}}\) | \(\rho\): likelihood ratio, target over behavior in off-policy corrections ([Section 3.4](#sec-3-4)) and candidate over old in policy surrogates ([Section 6.2](#sec-6-2)). \(\bar\rho\): V-trace truncation level; \(\bar\rho_{i,g}\): GSPO's length-normalized sequence ratio ([Eq. (E5.2)](#eq-new-gspo-ratio)). \(\varrho(a)\): the ratio's deviation from \(1\) in the proof of [Proposition 6.8](#prop-6-8); \(\varrho_u\): interpolation marginal at flow time \(u\) ([Remark B.10.1](#rem-b-10-1)). \(\rho^{\mathrm{ref}}:=\pi_{\mathrm{ref}}/\pi_\theta\): reference-to-current ratio of the sampled KL estimators ([KL-estimator table of Section E4.1](#kl-estimator-table)) and of GRPO's penalty ([Section E5.1](#ext-sequences-3), [Appendix B.9](#appendix-b-9)) |
| \(\sigma\), \(\sigma_e\), \(\sigma_\theta\), \(\widehat\sigma\) | \(\sigma\): logistic sigmoid in the Bradley–Terry and DPO preference models; also a Gaussian standard deviation ([Theory 8.8](#theory-7-7), [Appendix B.4](#appendix-b-4)). \(\sigma_e\): standard deviation of action-value estimate errors ([Theory 3.6](#theory-3-6)). \(\sigma_\theta\): per-coordinate standard deviation of Gaussian actors. \(\widehat\sigma\): critic-ensemble uncertainty in optimism bonuses ([Section E2.3](#sec-9-4)) |
| \(\varsigma\), \(\varsigma_m\) | \(\varsigma\): positive reward scale ([Remark 7.6](#rem-7-6)). \(\varsigma_m\): step length of the conjugate-gradient iteration ([Appendix B.4](#appendix-b-4)) |
| \(\tau\), \(\tau_i\), \(\tau_{\mathrm{target}}\), \(\tau_{\mathrm{visit}}\), \(\tau_{\mathrm{exp}}\) | \(\tau\): trajectory ([Section 1.2](#sec-1-2)) or GFlowNet path; the KL weight of Kimi k1.5 in [Section E5.1](#ext-sequences-3) and [Section 8.5](#sec-8-5); the quantile level of the loss \(\ell^\kappa_\tau\) in QR-DQN ([Extension E1](#extension-distributional)); the expectile level in [Theory E2.2](#theory-9-7), written \(\tau_{\mathrm{exp}}\) elsewhere. \(\tau_i\): QR-DQN quantile level; \(\tau_{\mathrm{target}}\): soft target-network averaging rate (DQN's optional Polyak update, DDPG, TD3, SAC); \(\tau_{\mathrm{visit}}\): visit-count temperature in tree search; \(\tau_{\mathrm{exp}}\): IQL's expectile level ([Section E2.2](#sec-9-3)) |
| \(\Phi\) | Potential function of reward shaping ([Remark 2.10](#rem-2-7a)); feature matrix whose rows are \(x(s)^\top\) ([Theory 4.2](#theory-4-2)) |
| \(A\), \(A^\pi\), \(A^*\), \(\widehat A\) | \(A^\pi(s,a)=Q^\pi(s,a)-V^\pi(s)\): advantage ([Definition 2.1](#def-2-1)); \(A^*:=Q^*-V^*\): optimal advantage ([Section 2.1](#sec-2-1)), used in the converse of [Theory 8.2](#theory-8-4); \(\widehat A\): estimate of \(A^\pi\). A bare \(A\) is the random action, as in \(A\sim\pi\), so \(A^{\pi}(S,A)\) uses both meanings; in [Extension E7](#extension-flow) and [Appendix B.10](#appendix-b-10) \(A\) is also the endpoint of the flow, an action drawn from \(\widetilde\pi\) |
| \(c_{t+1}\), \(c_1,c_2\), \(c_V\), \(c_H\), \(c_{\mathrm{puct}}\), \(c_{\mathrm{reg}}\), \(c\), \(\bar c\) | \(c_{t+1}\): recursion-continuation mask of GAE ([Eq. (5.4)](#eq-5-4); table in [Definition B.3.1](#def-b-3-1)). \(c_1,c_2\): fitted constants of the entropy–performance law in [Section E5.3](#sec-erlvr-2); also the coefficients of the exponent \(c_1a+c_2a^2\) in the truncated-Gaussian sketch after [Theory 8.11](#theory-8-10). \(c_V,c_H\): PPO's value-loss and entropy-bonus coefficients ([Section 6.5](#sec-6-5)). \(c_{\mathrm{puct}}\), \(c_{\mathrm{reg}}\): exploration constant of PUCT and weight of the \(L_2\) penalty in AlphaZero's loss ([Section E3.3](#ext-models-3)). \(c\): the GLIE constant in \(\epsilon=c/n_t(s)\) ([Theory 3.5](#theory-3-5)); constant shift of the value vector in [Lemma 2.6](#lem-2-5a); \(c:=2\gamma\varepsilon\) in the proof of [Theory 2.14](#theory-2-11); normalization multiplier in the KL reweighting of [Theory 8.3](#theory-8-5); the normalizing constant of AlphaZero's regularized target ([Remark E3.2](#rem-e2-2)). \(\bar c\): trace-cutoff level of V-trace ([Section 3.4](#sec-3-4)) |
| \(C\) | Target-refresh period in gradient updates ([Section 4.2](#sec-4-2)); number of candidate actions per state (MPO, [Section 8.3](#sec-8-3); weighted flow matching, [Extension E7](#extension-flow)); a clipping hyperparameter in [Section E5.3](#sec-erlvr-2) |
| \(d\), \(d_{t+1}\), \(d'\); \(d_a\); \(d_w\); \(\bar d_p\); \(d_{\mathrm{targ}}\), \(\bar d\) | \(d\), \(d_i\), \(d_{t+1}\), \(d'\): the true-termination flag of a stored transition ([Section 3.2](#sec-3-2); \(d'\) in [Appendix B.1](#appendix-b-1), where \(D_\nu\) is a diagonal matrix). \(d_a\): action dimension. \(d_w\): number of linear features ([Theory 4.2](#theory-4-2)). \(\bar d_p\): supremum \(p\)-Wasserstein metric ([Extension E1](#extension-distributional)). \(d_{\mathrm{targ}}\), \(\bar d\): target and measured KL of PPO's adaptive-KL variant ([Section 6.5](#sec-6-5)). The number of policy parameters is \(n_\theta\), never \(d\). In [Section E4.2](#ext-sequences-2) and its figure only, \(d:=\sqrt{D_{\mathrm{KL}}(\pi\,\Vert\,\pi_{\mathrm{ref}})}\) is the KL distance of the Gao et al. fits |
| \(e\), \(e_t\), \(e_a\), \(e_\phi\) | \(e_t(s)\): eligibility trace ([Section 3.2](#sec-3-2)); \(e_a\): estimation error of an action value ([Theory 3.6](#maximization-bias)); \(e_\phi\): Bellman residual ([Appendix B.1](#appendix-b-1)); \(e\): episode index in [Definition B.4.1](#appendix-b-4-sampling); Euler's number, as in a factor-\(e\) error reduction ([Section 2.4](#sec-2-4)) |
| \(F\), \(F_k\), \(\widehat F_k\) | Fisher information matrix of the policy ([Definition 6.7](#def-6-7)). In [Extension E8](#extension-gflownets), \(F(s)\) is instead the state flow of a GFlowNet ([Definition E8.3](#def-e6-3)); in [Extension E1](#extension-distributional), \(F\) is a distribution function |
| \(g\), \(g_t\), \(\widehat g_k\), \(g_k(s)\), \(\bar g\) | \(g_t\): realized return of a complete episode ([Section 3.1](#sec-3-1), [Section 5.2](#sec-5-2)), with \(g_t^{(n)}\) and \(g_t^\lambda\) the multistep targets ([Section 3.2](#sec-3-2)). \(g\in\mathbb R^{n_\theta}\): the generic gradient vector of [Proposition 6.9](#prop-6-9); \(\widehat g_k\): the batch surrogate gradient of [Algorithm 6.1](#alg-6-1) and [Appendix B.4](#appendix-b-4). \(\bar g(w)\): mean update of linear TD ([Theory 4.2](#theory-4-2)). \(g_k(s)\): improvement gap in the proof of [Theory 8.2](#theory-8-4). \(g\): index of an output within a GRPO group ([Section E5.1](#ext-sequences-3)). The score vector is \(\psi_\theta\), never \(g\) |
| \(G_t\), \(G_x\), \(\mathcal G_k\) | \(G_t\): discounted return ([Definition 1.4](#def-1-4)). \(G_x(r)\): distribution function of the reward under the reference in the best-of-n analysis ([Section E5.4](#ext-sequences-5)). \(\mathcal G_k(\eta)\): MPO's dual objective ([Proposition B.7.1](#prop-b-7-1)). \(G(\tau)\): entropy-regularized return of a GFlowNet path ([Section E8.4](#extension-gflownets-4)) |
| \(h\), \(h_t\), \(h_\tau\); \(H\) | \(h\): number of executed actions of an action chunk ([Extension E6](#extension-robotics)); reparameterization map \(\theta=h(\vartheta)\) ([Remark 6.10](#rem-6-10)); continuation value in [Proposition 3.8](#prop-9-2)(b); the fixed token history in [Appendix B.9](#appendix-b-9). \(h_\tau(v)\): the expectile first-order condition ([Theory E2.2](#theory-9-7)). \(h_t\): world-model recurrent state or token history. \(H\): imagination horizon or chunk length; the entropy is \(\mathcal H\) |
| \(k\) | Counts updates in one of two senses. *Per update* (one optimizer, table, or critic step): [Section 2.3](#sec-2-3), [Chapter 3](#sec-3), [Chapter 4](#sec-4) (also one regression round of fitted Q-iteration), [Section 5.3](#sec-5-3), [Chapter 7](#sec-7), [Extension E1](#extension-distributional), [Extension E6](#extension-robotics). *Per outer iteration* (one evaluation-and-improvement or collection-and-fitting round with the policy \(\pi_k\) held fixed; \(\pi_k=\pi_{\theta_k}\) from Chapter 5 on): [Section 2.5](#sec-2-5) (policy iteration, [Theory 2.14](#theory-2-11)), [Section 5.2](#sec-5-2), [Section 5.4](#sec-5-4), [Chapter 6](#sec-6), [Chapter 8](#sec-8), [Section E4.3](#ext-sequences-4) (iterative DPO), [Extension E5](#ext-rlvr), [Section E8.5](#extension-gflownets-5) |
| \(K\) | Number of iterations or sweeps when a loop is stopped ([Section 2.4](#sec-2-4) onward; PPO's epochs per batch are \(E\), [Algorithm 6.3](#alg-6-3)); grid points per action dimension ([Section 4.4](#sec-4-4)); number of PMD iterations ([Theory 8.2](#theory-8-4)); MuZero's unroll length ([Section E3.3](#ext-models-3)); number of samples in pass@\(K\) and best-of-\(K\) ([Extension E5](#ext-rlvr)); number of ODE integration steps ([Algorithm E7.1](#alg-e5-1)) |
| \(\ell\), \(\ell_t\), \(\ell_{\mathrm{proj}}\), \(\ell_{\mathrm{TB}}\), \(\ell_j\), \(\ell_2\) | \(\ell(\rho,\widehat A)\): PPO's clipped per-sample term ([Proposition 6.14](#prop-6-14)), and \(\ell_t\) its tokenwise use in GRPO ([Section E5.1](#ext-sequences-3)). \(\ell_{\mathrm{proj}}\): the projection loss of [Eq. (8.1)](#eq-8-9). \(\ell_{\mathrm{TB}}\): the trajectory-balance loss ([Section E8.3](#extension-gflownets-3)). \(\ell_j\): per-candidate loss in [Remark E7.5](#rem-e5-5). \(\ell_2\): the Cramér distance of [Extension E1](#extension-distributional) |
| \(L\), \(L_t\), \(L_k\), \(L_\pi\) | \(L\): rollout length, and \(L_t\): number of transitions, hence of residuals, remaining in a segment ([Algorithm 5.3](#alg-5-3), [Appendix B.3](#appendix-b-3)). \(L_\pi\): the population surrogate ([Definition 6.5](#def-6-5)), with \(\widehat L^{\mathrm{sur}}\) its batch form ([Section 6.2](#sec-6-2)) and \(\widehat L^{\mathrm{disc}}_k\) the discounted variant of [Appendix B.4](#appendix-b-4). Losses: \(L_k\) of semi-gradient TD and DQN ([Section 4.1](#sec-4-1), [Section 4.2](#sec-4-2)); \(L^Q_k\), \(L^{\mathrm{SAC}}_k\) ([Chapter 7](#sec-7)) and \(L^{\mathrm{temp}}_k\) ([Appendix B.5](#appendix-b-5)); \(L^V\), \(\widehat L^{\mathrm{clip}}\) ([Section 6.5](#sec-6-5)); IQL's \(L_V\), \(L_Q\), \(L_{\mathrm{AWR}}\) and expectile loss \(L_2^{\tau_{\mathrm{exp}}}\) ([Section E2.2](#sec-9-3)); \(\widehat L^{\mathrm{GRPO}}\) ([Section E5.1](#ext-sequences-3)); \(L(\phi)\): C51 cross-entropy or QR-DQN quantile loss ([Extension E1](#extension-distributional)). Calligraphic \(\mathcal L\) marks other losses (world model, AlphaZero, DPO) |
| \(m^*\), \(m_\theta\), \(m_l\), \(m_\tau\), \(m(s)\) | \(m^*(s)\): a greedy action of \(Q^*\) ([Theory 2.9](#theory-2-7)); \(m_\theta\): the deterministic actor ([Section 7.1](#sec-7-1)); \(m_l\): mass of C51's projected target on atom \(l\) ([Extension E1](#extension-distributional)); \(m_\tau\): the \(\tau\)-expectile ([Theory E2.2](#theory-9-7)); \(m(s)\): estimated improvement margin in [Appendix B.6](#appendix-b-6) |
| \(M\) | Jacobian \(\partial\theta/\partial\vartheta\) of a reparameterization ([Remark 6.10](#rem-6-10)); the damped Fisher matrix \(M=\widehat F_k+\kappa I\) of the conjugate-gradient solve ([Appendix B.4](#appendix-b-4)); group size of GRPO; essential supremum of \(Q(s,A)\) in [Theory E2.2](#theory-9-7); \(v^*\) at the sampled point in [Appendix B.10](#appendix-b-10) |
| \(n\), \(n_t\), \(n_\theta\), \(n_{\mathrm{cg}}\), \(n_{\mathrm{bt}}\) | \(n\): horizon of the \(n\)-step return \(g_t^{(n)}\) ([Section 3.2](#sec-3-2)) and length of the V-trace segment ([Section 3.4](#sec-3-4)); number of samples in best-of-\(n\) ([Section E5.4](#ext-sequences-5)); number of chain states in [Theory E2.3](#theory-9-8); option duration in [Remark E6.4](#rem-e4-3). \(n_t(s)\): visit count of \(s\) in the GLIE condition of [Theory 3.5](#theory-3-5). \(n_t\): behavior noise of DDPG and TD3 ([Section 7.1](#sec-7-1)), separate from the smoothing noise \(\xi_i\). \(n_\theta\), \(n_{\mathrm{cg}}\), \(n_{\mathrm{bt}}\): number of policy parameters, conjugate-gradient iterations and backtracking steps |
| \(N\), \(N(s,a)\), \(N_{\mathrm{sim}}\) | Number of episodes per batch in REINFORCE ([Algorithm 5.1](#alg-5-1)) and of prompts per batch in GRPO ([Section E5.1](#ext-sequences-3)); dataset size in fitted Q-iteration ([Section 4.1](#fitted-q-iteration)); number of atoms or quantiles ([Extension E1](#extension-distributional)); ensemble size ([Section E2.1](#sec-9-2)); visit count of an edge, and simulations per move, in tree search ([Section E3.3](#ext-models-3)) |
| \(p\), \(p_0\), \(p_{\phi,l}\), \(p_\varepsilon\), \(p_\theta\), \(p_\top\), \(\mathbf p^{(m)}\) | \(p(s',r\mid s,a)\), \(p_0\): transition–reward kernel and initial-state distribution ([Definition 1.1](#def-1-1)); \(p_{\mathrm{go}}\), \(p_{\mathrm{try}}\): action probabilities in [Example A](#example-a). \(p_{\phi,l}\): C51 atom probabilities; \(p\) in \(W_p\) and \(\bar d_p\): Wasserstein order ([Extension E1](#extension-distributional)). \(p\): success probability of a prompt under the base model ([Section E5.3](#sec-erlvr-2), [Section E5.4](#ext-sequences-5)). \(p_\varepsilon\): noise density of SAC's reparameterization ([Section 7.3.3](#sec-7-3-3)). \(p_\theta\): actor distribution at a fixed history ([Appendix B.9](#appendix-b-9)). \(p_\top\): terminal-object distribution of a GFlowNet ([Definition E8.1](#def-e6-1)). \(\mathbf p^{(m)}\): conjugate-gradient search direction ([Appendix B.4](#appendix-b-4)) |
| \(P_\theta\), \(\psi\) | \(P_\theta\): trajectory distribution under \(\pi_\theta\) ([Section 5.1](#sec-5-1)), not to be confused with the state-transition matrix \(P_\pi\) of [Section 2.3](#sec-2-3); prior policy of the search network in [Extension E3](#ext-models). \(\psi_t\), \(\psi_\theta(s,a)\), \(\psi_i\): score vector \(\nabla_\theta\log\pi_\theta\) at time \(t\), at a state–action pair, or at batch item \(i\) ([Section 5.1](#pg-log-derivative), [Section 5.3](#sec-5-3), [Section 6.3](#sec-6-3)); \(\psi_\theta(a)\) at a fixed history ([Appendix B.9](#appendix-b-9)); \(\psi\): world-model parameters in [Extension E3](#ext-models) |
| \(q\), \(q_{\mathrm{ref}}\), \(q_{\phi,i}\) | \(q\): candidate or ideal action distribution in policy improvement; in [Appendix B.9](#appendix-b-9), \(q\) is instead the fixed reference \(\pi_{\mathrm{ref}}(\cdot\mid h)\) (the PPO candidate in [Remark B.9.5](#rem-b-9-5)), the reverse of its role in [Section 6.1](#sec-6-1). \(q_{\mathrm{ref}}\): reference distribution of the exponential tilt (\(\pi_k\) in PMD and MPO, uniform in SAC, \(\mu\) in AWR and IQL, \(\pi_{\mathrm{ref}}\) in RLHF). \(q_{\phi,i}(s,a)\): the \(i\)-th quantile location of QR-DQN's return distribution ([Extension E1](#extension-distributional)) |
| \(R\), \(R_{t+1}\), \(R_{\max}\), \(R(x)\) | \(R_{t+1}\): random one-step reward ([Definition 1.1](#def-1-1)); \(R_{\max}\): reward bound; \(R(x)\): positive weight of a completed object in a GFlowNet ([Definition E8.1](#def-e6-1)); \(\widehat R\), \(\widehat R^\lambda\): regression targets (see "target") |
| \(s\), \(\hat s_t\), \(s_{u,i}\), \(s_{\mathrm{root}}\) | \(s\): a state, a realized value of \(S\); \(\hat s_t\): imagined latent state ([Section E3.4](#ext-models-4)). \(s_{u,i}\): standard deviation of the utilities in a GRPO group, not a state ([Section E5.1](#ext-sequences-3)). \(s_{\mathrm{root}}\): root of a GFlowNet construction DAG ([Definition E8.1](#def-e6-1)) |
| \(S\), \(S_{\mathrm{ret}}\) | \(S\), \(S_t\): random state ([Definition 1.1](#def-1-1)). \(S_{\mathrm{ret}}\): DreamerV3's running 5th-to-95th-percentile range of the \(\lambda\)-returns, the advantage scale of [Algorithm E3.2](#alg-e2-2) |
| \(\mathcal T^\pi\), \(\mathcal T^*\), \(\mathcal T^\pi_{\mathrm{soft}}\) | \(\mathcal T^\pi\), \(\mathcal T^*\): Bellman operators on value functions ([Definition 2.5](#def-2-5)); [Extension E1](#extension-distributional) applies them instead to return distributions, with \(\mathcal T^*Z:=\mathcal T^{\pi_Z}Z\) for \(\pi_Z\) greedy in the mean of \(Z\) ([Definition E1.1](#def-e1-1)). \(\mathcal T^\pi_{\mathrm{soft}}\): soft Bellman operator of \(\pi\) ([Section 7.3.1](#sec-7-3-1)) |
| \(u\), \(\mathbf u^{(m)}\), \(u_{i,g}\) | \(u\): update count of a table entry (\(\alpha_u\)); the substitution \(u=F^{1/2}\Delta\theta\) in the proof of [Proposition 6.9](#prop-6-9); a vector in [Appendix B.1](#appendix-b-1); argument of the quantile, Huber, and expectile losses; the flow time \(u\sim\operatorname{Uniform}(0,1)\) ([Extension E7](#extension-flow), [Appendix B.10](#appendix-b-10)); a child node in [Extension E8](#extension-gflownets). \(\mathbf u^{(m)}\): the conjugate-gradient product ([Appendix B.4](#appendix-b-4)). \(u(x,z)\): scorer of GRPO and best-of-n, with utilities \(u_{i,g}\) ([Extension E5](#ext-rlvr)) |
| \(U\), \(U_t\) | \(U(a)\), \(U_k(s,a)\): utility in the exponential tilt ([Proposition 6.2](#prop-6-2)) and in the generic step ([Eq. (8.1)](#eq-8-9)). \(U\), \(U_t\): action chunk of \(H\) actions in [Extension E6](#extension-robotics). \(U\): conditional velocity \(A-X_0\) of the flow-matching path in [Extension E7](#extension-flow) |
| \(v\), \(v_t\), \(v(x,z)\), \(v_\theta\), \(v^*\) | \(v\): vector argument of Fisher–vector products ([Algorithm 6.1](#alg-6-1)), and \(v:=F^{-1/2}g\) in the proof of [Proposition 6.9](#prop-6-9); scalar argument of the expectile fit ([Theory E2.2](#theory-9-7)) and of the sigmoid \(\sigma(v)\); a child node in [Extension E8](#extension-gflownets). \(v_t\): V-trace target ([Section 3.4](#sec-3-4)). \(v(x,z)\): KTO's value of an output ([Section E4.3](#ext-sequences-4)). \(v_\theta\), \(v^*\): velocity field ([Extension E7](#extension-flow)) |
| \(w\), \(w(s,a)\), \(w_i\), \(\bar w_j\), \(w_{\mathrm D}\), \(w_{\mathrm U}\), \(w_y\) | \(w\): weights of a linear critic ([Chapter 4](#sec-4)) or of the compatible critic ([Section 5.3](#sec-5-3)), and the NPG solution ([Proposition 6.12](#prop-6-12)); a child of the root in [Example E8.2](#ex-e6-2); \(w(s,a)\), \(w_i\), \(\bar w_j\): action weights of MPO, AWR and weighted flow matching ([Sections 8.3](#sec-8-3)–[8.4](#sec-8-4), [Extension E7](#extension-flow)); \(w_{\mathrm D}\), \(w_{\mathrm U}\), \(w_y\): KTO's weights for desirable and undesirable outputs ([Section E4.3](#ext-sequences-4)); \(z_w\): preferred output in DPO |
| \(x\), \(x(s)\), \(x_k\), \(\mathbf x^{(m)}\) | \(x(s)\): feature row of a state ([Theory 4.2](#theory-4-2)). \(x\): pre-squash Gaussian sample of SAC's actor ([Section 7.3.3](#sec-7-3-3); [Theory 8.8](#theory-7-7) in [Section 8.2](#sec-8-1)); prompt in [Extension E4](#ext-sequences); intermediate position along the flow in [Extension E7](#extension-flow); completed object in [Extension E8](#extension-gflownets), except for the prompt in [Section E8.5](#extension-gflownets-5). \(x_k\): result of the conjugate-gradient solve in [Algorithm 6.1](#alg-6-1) and [Algorithm 6.2](#alg-6-2); \(\mathbf x^{(m)}\): its iterates ([Appendix B.4](#appendix-b-4)) |
| \(z\), \(z_t\), \(z_l\) | Output sequence in [Extension E4](#ext-sequences) (preferred and rejected outputs \(z_w,z_l\) in DPO); world-model latent; C51 atom location; logit difference at \(s_1\) in [Example A](#example-a) and scalar logit in [Example B.9.3](#ex-b-9-3); an eigenvalue of \(\mathbf K\) in [Appendix B.1](#appendix-b-1) |
| \(Z\) | Normalizer of the exponential tilt, \(\mathbb E_{A\sim q_{\mathrm{ref}}}[e^{U/\eta}]\), with subscripted forms \(Z_{\phi_k}(s)\), \(Z_{\mu,\widehat A}(s)\), \(Z_r(x)\) (SAC's \(Z_{\phi_k}\) integrates against \(da\), so it equals the expectation under the uniform reference times the volume of the action set); total terminal weight in GFlowNets; random return, with learned distribution \(Z_\phi(s,a)\), in distributional RL |
| \(\mathbf 1\), \(\mathbf 1\{\cdot\}\) | All-ones table or vector ([Lemma 2.6](#lem-2-5a)); indicator of an event ([Theory 2.9](#theory-2-7) onward) |
| "target" (word) | Target policy: the policy being evaluated or improved, as opposed to the behavior policy; target network: a delayed parameter copy such as \(\bar\phi\); numerical target \(y\) or \(\widehat R\): a regression label; improvement target \(\widetilde\pi,q^*\): a distribution the actor is fitted to; target entropy \(\mathcal H_{\mathrm{target}}\) in SAC |

---

<a id="appendix-b"></a>

### Appendix B. Derivations, assumptions, and implementation details

This appendix carries the derivations that the chapters and extensions cite but do not prove in the main text: the proofs behind the Theory and Proposition blocks marked "See Appendix B.*x*", estimator details, differentiation conditions, and approximation bounds. Labels are scoped to the subsection. For example, Proposition B.6.1 is the first labeled result of B.6. As in the main text from Chapter 5 on, \(\pi_k:=\pi_{\theta_k}\) is the policy frozen at iteration \(k\).

| Subsection | Supports | Proves |
|---|---|---|
| [B.1](#appendix-b-1) | [Section 4.1](#sec-4-1) | Full-residual loss and double sampling; the linear-TD fixed point, error bound, and off-policy instability |
| [B.2](#appendix-b-2) | [Section 5.1](#sec-5-1), [5.2](#sec-5-2) | Regularity of the policy-gradient identities; baseline dependence |
| [B.3](#appendix-b-3) | [Section 5.4](#sec-5-4) | Masks, the worked rollout, the finite \(\lambda\)-return form |
| [B.4](#appendix-b-4) | [Section 5.4](#sec-5-4) ([Remark 5.7](#state-weighting-convention)), [6.2](#sec-6-2)–[6.5](#sec-6-5) | State weighting, PPO ratios, solving \(F^{-1}g\) |
| [B.5](#appendix-b-5) | [Section 7.3](#sec-7-3) | Well-defined soft objective; temperature update |
| [B.6](#appendix-b-6) | [Section 8.2](#sec-8-1) | The improvement decomposition with an estimated critic |
| [B.7](#appendix-b-7) | [Section 8.3](#sec-8-3) | MPO temperature dual |
| [B.8](#appendix-b-8) | [Section 8.4](#sec-8-4) | Normalized AWR target and practical weights |
| [B.9](#appendix-b-9) | [Section E5.1](#ext-sequences-3); the [KL-estimator table of Section E4.1](#kl-estimator-table); [Section E8.4](#extension-gflownets-4); [Appendix C.3](#appendix-c-3) | k3 penalty gradient; estimator family |
| [B.10](#appendix-b-10) | [Extension E7](#extension-flow) | Weighted flow-matching population loss; transport conditions |

<a id="appendix-b-1"></a>

#### B.1 Residual gradients, double sampling, and linear TD

[Section 4.1](#frozen-target-convention) distinguishes the semi-gradient, which holds the bootstrap target fixed, from the gradient that also differentiates through the target. This subsection quantifies that distinction for fixed-policy evaluation, without a maximization. Hold the policy \(\pi\) and state-weighting distribution \(\nu\) fixed. At \(S=s\), sample \(A\sim\pi(\cdot\mid s)\) and then reward \(R\), next state \(S'\), and true-termination flag \(d'\) from the environment. For differentiable \(V_\phi\), define

\[
Y_\phi:=R+\gamma(1-d')V_\phi(S'),
\qquad
\delta_\phi:=Y_\phi-V_\phi(s),
\qquad
e_\phi(s):=\mathbb E[\delta_\phi\mid S=s].
\]

Here, with the terminal value taken as zero, \(e_\phi(s)=(\mathcal T^\pi V_\phi)(s)-V_\phi(s)\) is the Bellman residual, and its mean square is the mean squared Bellman error (MSBE).

<a id="prop-b-1-1"></a>

**Proposition B.1.1 (A full-residual loss equals the MSBE plus a conditional variance).** For every \(\phi\),

\[
\tfrac12\mathbb E_{S\sim\nu}\mathbb E\bigl[\delta_\phi^2\mid S\bigr]
=\underbrace{\tfrac12\mathbb E_{S\sim\nu}\,e_\phi(S)^2}_{\text{MSBE}}
+\tfrac12\mathbb E_{S\sim\nu}\operatorname{Var}(Y_\phi\mid S).
\]

*Proof.* Given \(S=s\), the term \(V_\phi(s)\) is a constant, so the variance identity gives

\[
\mathbb E[\delta_\phi^2\mid S=s]
=e_\phi(s)^2+\operatorname{Var}(Y_\phi\mid S=s).
\]

Averaging over \(S\sim\nu\) gives the claim. \(\square\)

Consequently, minimizing the full sampled-residual loss also minimizes a conditional-variance term that generally depends on \(\phi\), so it differs from minimizing the MSBE, the first term on the right.

<a id="rem-b-1-2"></a>

**Remark B.1.2 (Double sampling).** Assuming differentiation and expectation can be interchanged, the MSBE's statewise gradient is

\[
\nabla_\phi\tfrac12 e_\phi(s)^2 =
\mathbb E[\delta_\phi\mid s]\,
\mathbb E[\nabla_\phi\delta_\phi\mid s],
\qquad
\nabla_\phi\delta_\phi
=\gamma(1-d')\nabla_\phi V_\phi(S')-\nabla_\phi V_\phi(s).
\]

Using the same transition for both factors instead estimates \(\mathbb E[\delta_\phi\nabla_\phi\delta_\phi\mid s]\). The difference is their conditional covariance. Two conditionally independent transition draws from the same state give the unbiased product \(\delta_\phi^{(1)}\nabla_\phi\delta_\phi^{(2)}\). Obtaining such paired draws is the **double-sampling problem** ([Sutton and Barto, 2018, Chapter 11](#ref-sutton-barto-2018)). An ordinary trajectory supplies only one next outcome at each visit. A model or access to repeated independent transitions from the same state can supply these draws, and special deterministic or zero-covariance cases can avoid the issue.

TD uses \(-\delta_\phi\nabla_\phi V_\phi(s)\) as the semi-gradient of the frozen-target fitting loss and steps in its negative direction. This is not an unbiased gradient of either full-residual objective above. For action-value evaluation, conditioning on \((s,a)\) gives the analogous distinction. A Q-learning maximum adds its own differentiation conditions, but is not the source of double sampling.

<a id="appendix-b-1-projected"></a>

**Remark B.1.3 (Linear TD: projected fixed point, error bound, and off-policy instability).** This proves [Theory 4.2](#theory-4-2) and the mechanism of [Theory 4.3](#theory-4-3), and supports [Section 4.1](#sec-4-1-3). Assume a finite state space and an ergodic continuing chain under \(\pi\), with the transition matrix \(P_\pi\) and expected reward vector \(r_\pi\) of [Eq. (2.3)](#eq-2-3). Assume also features \(\Phi\) with linearly independent columns and a state-weighting distribution \(\nu\) with \(\nu(s)>0\) for every state.

1. *Projection is a non-expansion.* \(\Pi_\nu\) is the orthogonal projection onto the span of \(\Phi\) in the inner product \(\langle V,V'\rangle_\nu:=V^\top D_\nu V'\), so \(\|\Pi_\nu V\|_\nu\le\|V\|_\nu\).
2. *On-policy contraction.* If \(\nu^\top P_\pi=\nu^\top\), Jensen's inequality and stationarity give

   \[
   \begin{aligned}
   \|P_\pi V\|_\nu^2&=\sum_s\nu(s)\Bigl(\sum_{s'}P_\pi(s,s')V(s')\Bigr)^2\\
   &\le\sum_s\nu(s)\sum_{s'}P_\pi(s,s')V(s')^2=\|V\|_\nu^2,
   \end{aligned}
   \]

   so that

   \[
   \|\mathcal T^\pi V-\mathcal T^\pi V'\|_\nu=\gamma\|P_\pi(V-V')\|_\nu\le\gamma\|V-V'\|_\nu.
   \]

   With step 1, \(\Pi_\nu\mathcal T^\pi\) is a \(\gamma\)-contraction in \(\|\cdot\|_\nu\) and has a unique fixed point \(\Phi w^\star\).
3. *Stable mean dynamics.* The expected TD update, whose zero is the fixed point of [Eq. (4.2)](#eq-4-2), is

   \[
   \bar g(w)=\mathbf Kw+b,\qquad
   \mathbf K:=\Phi^\top D_\nu(\gamma P_\pi-I)\Phi,\qquad
   b:=\Phi^\top D_\nu r_\pi.
   \]

   For \(u\ne0\), put \(y=\Phi u\ne0\); Cauchy–Schwarz and step 2 give

   \[
   u^\top\mathbf Ku=\gamma\langle y,P_\pi y\rangle_\nu-\|y\|_\nu^2\le(\gamma-1)\|y\|_\nu^2<0.
   \]

   Thus \(\mathbf K\) is negative definite, though not symmetric, and the ODE \(\dot w=\mathbf Kw+b\) is globally asymptotically stable at \(w^\star=-\mathbf K^{-1}b\). Stochastic-approximation arguments for Markov-chain samples, with positive, nonincreasing step sizes fixed in advance that satisfy the Robbins–Monro conditions, then give almost-sure convergence ([Tsitsiklis and Van Roy, 1997](#ref-tsitsiklis-1997)).
4. *Error bound.* The vector \(\Phi w^\star-\Pi_\nu V^\pi\) lies in the feature span, and \(\Pi_\nu V^\pi-V^\pi\) is \(\nu\)-orthogonal to it. The Pythagorean identity and the contraction of step 2 therefore give

   \[
   \begin{aligned}
   \|\Phi w^\star-V^\pi\|_\nu^2&=\|\Phi w^\star-\Pi_\nu V^\pi\|_\nu^2+\|\Pi_\nu V^\pi-V^\pi\|_\nu^2\\
   &\le\gamma^2\|\Phi w^\star-V^\pi\|_\nu^2+\|\Pi_\nu V^\pi-V^\pi\|_\nu^2.
   \end{aligned}
   \]

   The inequality holds because \(\Phi w^\star=\Pi_\nu\mathcal T^\pi\Phi w^\star\) and \(\Pi_\nu V^\pi=\Pi_\nu\mathcal T^\pi V^\pi\), so the first term is the squared distance between two images of the \(\gamma\)-contraction \(\Pi_\nu\mathcal T^\pi\). Rearranging gives [Eq. (4.3)](#eq-4-3).
5. *Off-policy instability.* If \(\nu\) comes from a behavior policy, step 2 can fail and \(\mathbf K\) can have an eigenvalue \(z\) with \(\operatorname{Re}z>0\); for example, the two-state example of [Section 4.1](#sec-4-1-3), whose \(\nu\) is concentrated on the first state and so relaxes the assumption \(\nu(s)>0\), has \(\mathbf K=2\gamma-1>0\) when \(\gamma>\tfrac12\). Then \(|1+\alpha z|>1\) for every \(\alpha>0\), so the mean iteration diverges.

<a id="appendix-b-2"></a>

#### B.2 Policy-gradient regularity and baseline dependence

<a id="rem-b-2-1"></a>

**Remark B.2.1 (Regularity conditions for the policy-gradient identities).** The score derivation of [Section 5.1](#sec-5-1), which gives the finite-horizon form [Eq. (5.1)](#eq-5-1) and its infinite-horizon limit [Eq. (5.2)](#eq-5-2), assumes differentiable policy probabilities or densities on parameter-independent support. This permits a common sampling domain as parameters change. Interchanging derivatives with action integrals, trajectory expectations, and the infinite-horizon limit also requires suitable domination or integrability. In particular, return-weighted policy scores must be integrable. Bounded rewards alone do not bound the score of an arbitrary policy parameterization. The bounded-episode derivation avoids the infinite-horizon limit but still needs the differentiation-under-expectation conditions.

<a id="rem-b-2-2"></a>

**Remark B.2.2 (Baseline fitted on the batch it serves).** This proves [Theory 5.4](#theory-5-5) of [Section 5.2](#sec-5-2). A baseline \(b(S_t)\) fitted to the same sampled actions and returns that form the current update can depend on the sampled action \(A_t\) through the sampled return, so the zero-mean argument of [Proposition 5.3](#prop-5-4) no longer applies to it. The baseline identity requires conditional independence from the sampled action, which concerns how the baseline is obtained as well as its inputs. A value estimator frozen before collecting the current batch provides a state-only baseline conditional on the previous training history. Fitting the baseline instead to the same sampled actions and returns can introduce dependence even if its input is only \(s\).

For example, in a one-step task, fitting an unrestricted baseline to a single observed return gives \(b(s)=r\) on that sample. The resulting advantage is zero, so the actor update vanishes even when the expected-return gradient is nonzero. The input is state-only, but the fitted value depends on the sampled action through its reward. This example isolates the statistical issue, but it does not imply that every baseline fitted on a current batch produces a large bias.

If actor and baseline share parameters, the actor loss treats the baseline value as fixed during differentiation. Stopping that derivative prevents an extra optimization term but does not remove statistical dependence. An independently constructed baseline addresses the expectation argument, whereas stopping its gradient addresses which parameters the actor term differentiates.

<a id="appendix-b-3"></a>

#### B.3 Rollout boundaries in the backward GAE pass

<a id="def-b-3-1"></a>

**Definition B.3.1 (Bootstrap mask and recursion-continuation mask).** The TD bootstrap and the backward advantage recursion make separate decisions at each segment boundary. Let \(\chi_{t+1}:=1-d_{t+1}\) be the **bootstrap mask**, with \(d_{t+1}\) the true-termination flag of [Section 3.2](#sec-3-2), and let \(c_{t+1}\in\{0,1\}\) be the **recursion-continuation mask**. Let \(s_{t+1}^{\mathrm{boot}}\) be the observed next state, using the final observation before reset when an environment API returns a reset observation instead. In [Eq. (5.4)](#eq-5-4) the residual's factor \(1-d_{t+1}\) is \(\chi_{t+1}\), with the value taken at \(s_{t+1}^{\mathrm{boot}}\), and the recursion uses \(c_{t+1}\):

| Situation after transition \(t\) | Bootstrap \(\chi_{t+1}\) | Continue recursion \(c_{t+1}\) |
|---|---:|---:|
| Ordinary transition within the rollout segment | 1 | 1 |
| True task termination, including a [deadline belonging to the task](#time-limit-convention) | 0 | 0 |
| External timeout followed by a reset, or end of the rollout segment without termination | 1 | 0 |

With these masks, advantage never crosses a segment boundary, and the recursion of [Eq. (5.4)](#eq-5-4) reproduces the finite sum of [Eq. (5.3)](#eq-5-3).

<a id="ex-b-3-2"></a>

**Example B.3.2 (Cutting a rollout).** Suppose the collector stores four consecutive transitions, \(t=0,\ldots,3\), with \(\gamma=0.9\) and \(\lambda=0.5\), so \(\gamma\lambda=0.45\). An external timeout interrupts the first episode after transition 1, and the environment resets. The second episode starts at \(s_2\), and collection stops after transition 3 without termination. Thus transition 1 is an external timeout followed by a reset, and transition 3 ends the rollout segment. The final observation before the reset, \(s_2^{\mathrm{boot}},\) differs from the stored reset state \(s_2\). The critic \(V_{\phi_k}\) is fixed at collection time:

| \(t\) | Situation after transition \(t\) | \(r_{t+1}\) | \(V_{\phi_k}(s_t)\) | \(V_{\phi_k}(s_{t+1}^{\mathrm{boot}})\) | \(\chi_{t+1}\) | \(c_{t+1}\) |
|---:|---|---:|---:|---:|---:|---:|
| 0 | Ordinary transition | 1 | 1.0 | 2.0 | 1 | 1 |
| 1 | External timeout followed by reset | 0 | 2.0 | 3.0 (final observation \(s_2^{\mathrm{boot}}\)) | 1 | 0 |
| 2 | Ordinary transition | 2 | 0.5 | 1.5 | 1 | 1 |
| 3 | End of rollout segment | 1 | 1.5 | 2.0 (final observation \(s_4^{\mathrm{boot}}\)) | 1 | 0 |

With \(V:=V_{\phi_k}\), the masked residual of [Eq. (5.4)](#eq-5-4) is

\[
\delta_t=r_{t+1}+\gamma\chi_{t+1}V\bigl(s^{\mathrm{boot}}_{t+1}\bigr)-V(s_t),
\]

which gives

\[
\begin{aligned}
\delta_0&=1+0.9(2.0)-1.0=1.8, &
\delta_1&=0+0.9(3.0)-2.0=0.7,\\
\delta_2&=2+0.9(1.5)-0.5=2.85, &
\delta_3&=1+0.9(2.0)-1.5=1.3.
\end{aligned}
\]

Scanning backward from \(\widehat A_4:=0\) with \(\widehat A_t=\delta_t+\gamma\lambda c_{t+1}\widehat A_{t+1}\), where \(\widehat A_t:=\widehat A_{t,k}\), gives

\[
\begin{aligned}
\widehat A_3&=1.3, & \widehat A_2&=2.85+0.45(1.3)=3.435,\\
\widehat A_1&=0.7, & \widehat A_0&=1.8+0.45(0.7)=2.115.
\end{aligned}
\]

Here \(\widehat A_1=\delta_1\), since \(c_2=0\) cuts the recursion.

The critic return targets \(\widehat R_{t,k}^{\lambda}=V_{\phi_k}(s_t)+\widehat A_t\) are \(3.115\), \(2.7\), \(3.935\), and \(2.8\) for \(t=0,\ldots,3\). Both cut points keep \(\chi_{t+1}=1\), so the bootstrap value survives, but \(c_{t+1}=0\) stops the recursion at each cut. Advantage from the second episode therefore cannot enter transition 1, and nothing beyond the collected segment enters transition 3. Two errors would change the result. Treating the timeout as true termination sets \(\chi_2=0\), giving \(\delta_1=0-2.0=-2.0\) and a critic target of \(0\) instead of \(2.7\). Leaving \(c_2=1\) gives \(\widehat A_1=0.7+0.45(3.435)=2.24575\), which mixes in the new episode. If transition 3 instead ended the task, then \(\chi_4=c_4=0\) and \(\delta_3=1+0-1.5=-0.5\).

<a id="prop-b-3-3"></a>

**Proposition B.3.3 (Multistep-return form of GAE).** For the critic return target \(\widehat R_{t,k}^{\lambda}\) over a segment with \(L_t\) transitions remaining and \(0\le\lambda\le1\),

\[
\widehat R_{t,k}^{\lambda}
=(1-\lambda)\sum_{n=1}^{L_t-1}\lambda^{n-1}g_{t,k}^{(n)}
+\lambda^{L_t-1}g_{t,k}^{(L_t)},
\]

where all multistep returns use \(V_{\phi_k}\), the sum is empty for \(L_t=1\), and the endpoints \(\lambda=0\) and \(\lambda=1\) (the latter matching \(g_{t,k}^{\lambda=1}\) of [Section 3.2](#sec-3-2) when the segment ends at termination) are understood by continuity.

*Proof.* Write \(D_n:=g_{t,k}^{(n)}-V_{\phi_k}(s_t)\) with \(D_0:=0\), the sum of the first \(n\) discounted residuals, so \(\gamma^\ell\delta_{t+\ell,k}=D_{\ell+1}-D_\ell\). Summation by parts gives

\[
\begin{aligned}
\widehat A_{t,k}&=\sum_{\ell=0}^{L_t-1}\lambda^\ell(D_{\ell+1}-D_\ell)\\
&=(1-\lambda)\sum_{n=1}^{L_t-1}\lambda^{n-1}D_n+\lambda^{L_t-1}D_{L_t}.
\end{aligned}
\]

The weights \((1-\lambda)\lambda^{n-1}\) and \(\lambda^{L_t-1}\) sum to one, so adding \(V_{\phi_k}(s_t)\) gives the claim. \(\square\)

<a id="appendix-b-4"></a>

#### B.4 Policy surrogates: sampling weights, PPO ratios, and natural-gradient solves

<a id="rem-b-4-1"></a>

Practical losses can use different state weights even when their action-probability ratios are correct, so their expected update generally differs from \(\nabla J\) ([Remark 5.7](#state-weighting-convention)). This subsection gives the discounted estimator and three implementation details.

<a id="appendix-b-4-sampling"></a>

**Definition B.4.1 (Sampling weights and the complete-episode surrogate).** The candidate-to-old likelihood ratio in [Section 6.2](#sec-6-2) changes action weighting at each sampled state while retaining that state's batch weight. To estimate the discounted population surrogate explicitly, collect \(N_{\mathrm{ep}}\) complete episodes from \(p_0\) with the frozen old policy and use

\[
\widehat L_k^{\mathrm{disc}}(\theta)
:=\frac1{N_{\mathrm{ep}}}
\sum_{e=1}^{N_{\mathrm{ep}}}\sum_{t=0}^{T_e-1}
\gamma^t\rho_{e,t,k}(\theta)\widehat A_{e,t,k},
\]

where \(e\) indexes episodes, \(T_e\) is their terminal time, and the ratio uses the state and action at \((e,t)\).

<a id="prop-b-4-2"></a>

**Proposition B.4.2 (The complete-episode discounted surrogate has an unbiased gradient at the collection parameters).** With conditionally unbiased old-policy advantages and the required integrability, the expectation of \(\widehat L_k^{\mathrm{disc}}(\theta)\) is \(L_{\pi_k}(\pi_\theta)-J(\pi_k)\), and its gradient at \(\theta_k\) is unbiased for \(\nabla J(\theta_k)\). The episode sum already contains the occupancy scale, so no extra \(1/(1-\gamma)\) is needed.

*Proof.* By the definition of the discounted occupancy and the [importance-sampling identity](#importance-sampling-identity), applied with the old advantages, the expectation is

\[
\mathbb E\Bigl[\sum_{t}\gamma^t\rho_{t,k}(\theta)\widehat A_{t,k}\Bigr]
=\frac1{1-\gamma}\,\mathbb E_{S\sim\omega_\gamma^{\pi_k},A\sim\pi_\theta}\bigl[A^{\pi_k}(S,A)\bigr]
=L_{\pi_k}(\pi_\theta)-J(\pi_k),
\]

where the last equality is the definition of \(L\) in [Section 6.2](#sec-6-2). The surrogate \(L\) and the objective \(J\) have the same value and gradient at \(\theta_k\) ([Section 6.2](#sec-6-2)). \(\square\)

Truncating episodes at a cutoff omits the later policy-score contributions even when the advantage estimates bootstrap the unobserved rewards, so [Proposition B.4.2](#prop-b-4-2) applies to complete episodes only.

If transitions are instead sampled directly from the normalized discounted occupancy, omit the factor \(\gamma^t\) of \(\widehat L_k^{\mathrm{disc}}\) and absorb the constant \(1/(1-\gamma)\) into the learning rate. Uniformly sampling stored rollout steps with neither the factor nor occupancy sampling defines a different state weighting.

Samples from another behavior policy require more than a current-action ratio when \(\omega_\gamma^\mu\ne\omega_\gamma^{\pi_\theta}\). An exact estimator of the start-state objective must also correct the preceding trajectory or state occupancy, unless it deliberately uses a behavior-state-weighted surrogate ([Section 3.4](#sec-9-1)).

To apply the complete-episode discounted weighting to PPO in [Section 6.5](#sec-6-5), replace the actor's average by

\[
\frac1B\sum_{i=1}^{B}\ \longrightarrow\ \frac1{N_{\mathrm{ep}}}\sum_{e=1}^{N_{\mathrm{ep}}}\sum_{t=0}^{T_e-1}\gamma^t,
\]

keeping the same clipped contribution. Here \(B\) counts all decision steps in those episodes. Uniform minibatch sampling can implement this by multiplying each actor contribution by \(B\gamma^t/N_{\mathrm{ep}}\), and the critic can retain its stated equal-step regression loss. Only the weighting changes. The clipping rule is the same, and finite policy updates are still not exact.

<a id="appendix-b-4-ppo-ratios"></a>

<a id="rem-b-4-3"></a>

**Remark B.4.3 (Factorized and transformed actions in PPO).** If the actor factorizes by action coordinate, first sum coordinate log densities and then form one joint ratio at the stored action vector:

\[
\log\pi_\theta(a_i\mid s_i)
=\sum_{j=1}^{d_a}\log\pi_{\theta,j}(a_{i,j}\mid s_i),
\qquad
\rho_{i,k}(\theta)
=\exp\!\left[
\log\pi_\theta(a_i\mid s_i)
-\log\pi_k(a_i\mid s_i)
\right].
\]

PPO clips this single joint ratio, not separate coordinatewise ratios. Both policies are evaluated at the rollout's stored action, and no new action is sampled for this calculation.

For the same parameter-independent invertible action transformation in both policies, the Jacobian terms cancel in their log ratio at a fixed stored action. They do not generally disappear from transformed-policy entropy. [Section 7.3.3](#sec-7-3-3) gives the density correction.

Hard clipping is different. It maps many latent actions to the same bound, so the change-of-variables argument does not cover it. Keep the latent sampled action separate from the executed action, because evaluating the clipped action under the original Gaussian does not give the executed-action density.

<a id="appendix-b-4-solve"></a>

**Remark B.4.4 (Conjugate gradients for the damped Fisher system).** The closed-form steps of [Section 6.3](#sec-6-3) and [Section 6.4](#sec-6-4) need \(F_k^{-1}\nabla J(\theta_k)\). Practical implementations approximate it with **conjugate gradients**, which need only Fisher–vector products and never the full matrix. They solve the damped system \(M\mathbf x=\widehat g_k\) with \(M:=\widehat F_k+\kappa I\), where \(\widehat g_k\) is the batch surrogate gradient, \(\widehat F_k\) is either batch estimate below, and \(\kappa\) is a small damping coefficient that stabilizes the solve. Within this block only, bold letters are vectors in \(\mathbb R^{n_\theta}\) and \(M\) is an \(n_\theta\times n_\theta\) matrix, and none of the symbols below is a reward or a probability:

- \(\mathbf x^{(m)}\): the iterate, with \(\mathbf x^{(0)}=\mathbf 0\); after \(n_{\mathrm{cg}}\) iterations it is the vector called \(x_k\) in [Algorithm 6.1](#alg-6-1) and [Algorithm 6.2](#alg-6-2).
- \(\mathbf r^{(m)}:=\widehat g_k-M\mathbf x^{(m)}\): the residual, so \(\mathbf r^{(0)}=\widehat g_k\).
- \(\mathbf p^{(m)}\): the search direction, with \(\mathbf p^{(0)}=\mathbf r^{(0)}\).
- \(\mathbf u^{(m)}:=M\mathbf p^{(m)}\): the one matrix–vector product per iteration.
- \(\varsigma_m\): the step length.

Iteration \(m\) updates

\[
\begin{aligned}
\varsigma_m&:=\frac{\mathbf r^{(m)\top}\mathbf r^{(m)}}{\mathbf p^{(m)\top}\mathbf u^{(m)}},\qquad
\mathbf x^{(m+1)}=\mathbf x^{(m)}+\varsigma_m\mathbf p^{(m)},\qquad
\mathbf r^{(m+1)}=\mathbf r^{(m)}-\varsigma_m\mathbf u^{(m)},\\
\mathbf p^{(m+1)}&=\mathbf r^{(m+1)}+\frac{\mathbf r^{(m+1)\top}\mathbf r^{(m+1)}}{\mathbf r^{(m)\top}\mathbf r^{(m)}}\,\mathbf p^{(m)}.
\end{aligned}
\]

For a positive definite \(M\) the iterates reach the exact solution in at most \(n_\theta\) steps in exact arithmetic, and implementations commonly stop after about ten.

The two batch estimates of \(F_k\) give the product in two ways. Stack the sampled scores \(\psi_i=\nabla_\theta\log\pi_\theta(a_i\mid s_i)\big|_{\theta_k}\) as the rows of the \(B\times n_\theta\) score matrix \(\Psi_k\). The empirical Fisher is \(\widehat F^{\mathrm{emp}}_k=\tfrac1B\Psi_k^\top\Psi_k\), so \(\widehat F^{\mathrm{emp}}_kv=\tfrac1B\Psi_k^\top(\Psi_kv)\): one Jacobian–vector pass and one vector–Jacobian pass.

The batch-state Fisher \(\widehat F^{\mathrm{KL}}_k\) is the Hessian at \(\theta_k\) of the batch-average KL between the frozen and the candidate policy,

\[
\bar D_{\mathrm{KL}}(\theta)
:=\frac1B\sum_{i=1}^BD_{\mathrm{KL}}\bigl(\pi_k(\cdot\mid s_i)\,\|\,\pi_\theta(\cdot\mid s_i)\bigr).
\]

Its product is \(\widehat F^{\mathrm{KL}}_kv=\nabla_\theta\bigl[(\nabla_\theta\bar D_{\mathrm{KL}})^\top v\bigr]_{\theta_k}\), a Hessian–vector product ([Section 6.3](#sec-6-3)). These numerical devices do not remove the sampling and occupancy approximations discussed above.

The line search of [Algorithm 6.2](#alg-6-2) ([Section 6.4](#sec-6-4)) also needs the per-state KL itself. For categorical policies it is the sum of [Definition 6.1](#def-6-1),

\[
D_{\mathrm{KL}}\bigl(\pi_k(\cdot\mid s)\,\|\,\pi_\theta(\cdot\mid s)\bigr)
=\sum_{a}\pi_k(a\mid s)\log\frac{\pi_k(a\mid s)}{\pi_\theta(a\mid s)},
\]

and for diagonal Gaussians with old parameters \((\mu,\sigma)\) and new parameters \((\mu',\sigma')\) it is a sum over coordinates \(j\),

\[
\sum_j\Bigl[\log\frac{\sigma'_j}{\sigma_j}+\frac{\sigma_j^2+(\mu_j-\mu'_j)^2}{2\sigma_j'^2}-\frac12\Bigr].
\]

<a id="appendix-b-4-normalization"></a>

**Remark B.4.5 (Normalization convention).** With batch states drawn from the normalized occupancy, the batch mean of \(\widehat A_{i,k}\psi_i\) in [Algorithm 6.1](#alg-6-1) ([Section 6.3](#sec-6-3)) estimates \((1-\gamma)\nabla J(\theta_k)\), the identity behind [Proposition 6.11](#prop-6-11). The same step size \(\alpha\) there therefore gives \((1-\gamma)\) times the step of the NPG iteration \(\theta_{k+1}=\theta_k+\alpha F_k^{-1}\nabla J(\theta_k)\) of [Section 6.3](#sec-6-3). In [Example A](#example-a), where \(\gamma=0.9\), this step moves the logit difference by \(2\alpha\), whereas the NPG iteration moves it by \(20\alpha\). For the tabular softmax policy of [Proposition 6.12](#prop-6-12) the logits under [Algorithm 6.1](#alg-6-1) gain \(\alpha A^{\pi_k}\), so \(\pi_{k+1}\propto\pi_k\exp(\alpha A^{\pi_k})\), which is a policy-mirror-descent step with \(\eta_k=1/\alpha\) rather than \((1-\gamma)/\alpha\).

<a id="appendix-b-5"></a>

#### B.5 Continuous entropy, soft targets, and temperature adjustment

For continuous actions, the entropy of [Section 7.3](#sec-7-3) is differential entropy ([Section 6.1](#sec-6-1)). Unlike the entropy of a finite distribution, it can be negative and depends on the action coordinates. For example, the uniform density on \([0,\tfrac12]\) has entropy \(-\log2\), and doubling every action coordinate adds \(d_a\log2\). It is also unbounded. Concentrating a density drives it to \(-\infty\), and spreading one over an unbounded action set drives it to \(+\infty\). Bounded rewards therefore do not, by themselves, ensure a finite entropy-regularized return. [Proposition B.5.1](#prop-b-5-1) gives one sufficient setting.

<a id="prop-b-5-1"></a>

**Proposition B.5.1 (Finite soft returns and a normalizable soft target).** Take a bounded action domain \(\mathcal A\) of positive finite volume, densities relative to Lebesgue measure, and admissible policies satisfying

\[
\sup_s\mathbb E_{A\sim\pi(\cdot\mid s)}
|\log\pi(A\mid s)|<\infty.
\]

Then for each such policy and \(\gamma<1\), the discounted entropy contribution is absolutely integrable, and terminal states contribute no further entropy, by the convention of [Section 7.3](#sec-7-3). If in addition the critic \(Q_{\phi_k}\) is bounded, the exponential actor target is normalizable:

\[
0<Z_{\phi_k}(s)
=\int_{\mathcal A}\exp(Q_{\phi_k}(s,a)/\alpha_{\mathrm{ent}})\,da
<\infty.
\]

*Proof.* The per-state entropy is bounded by the finite supremum, so the discounted sum is dominated by a geometric series. For the target, a bounded critic keeps the integrand between two positive constants, and the domain has positive finite volume. \(\square\)

On all of \(\mathbb R^{d_a}\), a bounded critic instead makes the integral diverge, because its exponential is bounded away from zero over a domain of infinite volume. An unbounded domain requires a different argument, such as sufficiently decaying exponential tails. These conditions make the ideal soft target a probability density before any parametric projection is attempted.

<a id="rem-b-5-2"></a>

**Remark B.5.2 (Automatic temperature as a dual update).** [Section 7.3](#sec-7-3) states the temperature loss, and this remark gives its origin. Treat the average-entropy requirement \(\overline{\mathcal H}(\pi)\ge\mathcal H_{\mathrm{target}}\), over replay states rather than at every state, as a constraint with multiplier \(\alpha_{\mathrm{ent}}\ge0\) ([Haarnoja et al., 2018b](#ref-haarnoja-2018b)). The Lagrangian adds \(\alpha_{\mathrm{ent}}(\overline{\mathcal H}(\pi)-\mathcal H_{\mathrm{target}})\) to the return objective. With the actor frozen at \(\pi_k\), the dual step minimizes this term over \(\alpha_{\mathrm{ent}}\ge0\), which gives that loss:

\[
\overline{\mathcal H}_k
:=\mathbb E_{S\sim\mathcal D,\,A\sim\pi_k(\cdot\mid S)}
[-\log\pi_k(A\mid S)],
\qquad
L_k^{\mathrm{temp}}(\alpha_{\mathrm{ent}})
:=\alpha_{\mathrm{ent}}
(\overline{\mathcal H}_k-\mathcal H_{\mathrm{target}}).
\]

To keep the multiplier strictly positive during optimization, parameterize it by \(\alpha_{\mathrm{ent}}=e^\zeta\), where \(\zeta\in\mathbb R\). With \(\widehat{\mathcal H}_k\) the sample mean of negative action log densities and temperature learning rate \(\alpha_{\zeta,k}>0\), gradient descent on the displayed loss gives

\[
\zeta_{k+1}
:=\zeta_k-\alpha_{\zeta,k}e^{\zeta_k}
(\widehat{\mathcal H}_k-\mathcal H_{\mathrm{target}}),
\qquad
\alpha_{\mathrm{ent},k+1}:=e^{\zeta_{k+1}}.
\]

During this update, sampled log densities are numerical observations. Their actor gradient is stopped. The actor update in turn holds the current temperature fixed. The target and measured differential entropy must use the same action coordinates, including the tanh log-determinant of [Section 7.3.3](#sec-7-3-3) and the log-determinant of any affine rescaling to physical action bounds.

An infeasible entropy target cannot be met, and coupled finite-sample updates do not guarantee exact constraint satisfaction, so the learned temperature is a changing multiplier rather than a fixed coefficient of one reward-plus-entropy objective. MPO's temperature is the same construction for an average KL budget toward \(\pi_k\) ([Appendix B.7](#appendix-b-7)), whereas PPO's adaptive-KL coefficient ([Section 6.5](#sec-6-5)) tracks a target divergence by a multiplicative rule instead of a dual gradient step.

<a id="appendix-b-6"></a>

#### B.6 Policy improvement with evaluation and fitting errors

The decomposition of [Section 8.2](#sec-8-1) uses the true ordinary action value \(Q^\pi\), and compares an old policy \(\pi\), an ideal target \(q\), and a fitted actor \(\pi'\). The following bound extends it to an estimated critic. Write

\[
m(s):=\mathbb E_{A\sim q}\widehat Q(s,A)-\mathbb E_{A\sim\pi}\widehat Q(s,A)
\]

for the estimated margin of \(q\) over \(\pi\).

<a id="prop-b-6-1"></a>

**Proposition B.6.1 (Improvement with evaluation error and fitting error).** Suppose

\[
\begin{aligned}
&\sup_{s,a}\bigl|\widehat Q(s,a)-Q^\pi(s,a)\bigr|\le\varepsilon_Q,\\
&\mathbb E_{\pi'}\widehat Q(s,A)\ge\mathbb E_q\widehat Q(s,A)-\varepsilon_{\mathrm{fit}}(s),
\end{aligned}
\]

with \(\varepsilon_{\mathrm{fit}}(s)\ge0\). Then at every state \(\mathbb E_{\pi'}Q^\pi(s,A)-V^\pi(s)\ge m(s)-\varepsilon_{\mathrm{fit}}(s)-2\varepsilon_Q\), so \(m(s)\ge\varepsilon_{\mathrm{fit}}(s)+2\varepsilon_Q\) at every state is sufficient to retain the ordinary improvement guarantee.

*Proof.* Using \(V^\pi=\mathbb E_\pi Q^\pi\) and the first hypothesis twice, then the second,

\[
\begin{aligned}
\mathbb E_{\pi'}Q^\pi(s,A)-V^\pi(s)&\ge\mathbb E_{\pi'}\widehat Q(s,A)-\mathbb E_\pi\widehat Q(s,A)-2\varepsilon_Q\\
&\ge m(s)-\varepsilon_{\mathrm{fit}}(s)-2\varepsilon_Q.\qquad\square
\end{aligned}
\]

The \(2\varepsilon_Q\) term is the one-step cost of improving on an \(\varepsilon_Q\)-accurate critic. It is the action-value form of the \(2\gamma\varepsilon\) step in the proof of [Theory 2.14](#theory-2-11), where repeated greedy steps compound it into a bound of \(2\gamma\varepsilon/(1-\gamma)^2\) on the limit superior of the loss.

These uniform error bounds are assumptions, not quantities certified by a small training loss. The argument isolates evaluation and fitting errors. Entropy-regularized improvement must instead compare the corresponding soft objective, including the policy's entropy term.

<a id="appendix-b-7"></a>

#### B.7 MPO's temperature dual

<a id="prop-b-7-1"></a>

**Proposition B.7.1 (The dual of MPO's KL-constrained improvement).** Penalize the average KL constraint of [Section 8.3](#sec-8-3) with a positive multiplier \(\eta\). The maximal value of the resulting Lagrangian is the scalar **dual objective** ([Abdolmaleki et al., 2018a](#ref-abdolmaleki-2018a))

\[
\mathcal G_k(\eta)
:=\eta\epsilon_{\mathrm{KL}}
+\eta\,\mathbb E_{S\sim\nu}
\log\mathbb E_{A\sim\pi_k(\cdot\mid S)}
\exp\!\left(\widehat Q^{\pi_k}(S,A)/\eta\right).
\]

Under finite exponential moments and differentiation under the expectations, its derivative is

\[
\mathcal G_k'(\eta)
=\epsilon_{\mathrm{KL}}
-\mathbb E_{S\sim\nu}
D_{\mathrm{KL}}\!\left(
\widetilde\pi_{k+1,\eta}(\cdot\mid S)
\middle\|\pi_k(\cdot\mid S)
\right),
\]

where \(\widetilde\pi_{k+1,\eta}(a\mid s)\propto\pi_k(a\mid s)\exp(\widehat Q^{\pi_k}(s,a)/\eta)\) is the exponential target of [Section 8.3](#sec-8-3) at temperature \(\eta\), so an interior minimizer of \(\mathcal G_k\) meets the KL budget.

Differentiating once more,

\[
\mathcal G_k''(\eta)=\eta^{-3}\,\mathbb E_{S\sim\nu}\operatorname{Var}_{A\sim\widetilde\pi_{k+1,\eta}(\cdot\mid S)}\bigl[\widehat Q^{\pi_k}(S,A)\bigr]\ge0.
\]

So \(\mathcal G_k\) is convex, and the average KL of the target decreases as \(\eta\) grows. A smaller budget therefore gives a larger temperature. Under strong duality, the tilt at the minimizing \(\eta\) solves [Eq. (8.5)](#eq-new-mpo-estep). MPO chooses its temperature by minimizing \(\mathcal G_k\), and in practice candidate actions from the old actor approximate the inner expectation.

*Proof.* At states with positive weight under \(\nu\), maximizing the Lagrangian (the objective minus weighted constraint violations) separates into statewise problems of the tilt form, with utility \(U=\widehat Q^{\pi_k}\), reference \(q_{\mathrm{ref}}=\pi_k\), and penalty \(\eta\); states outside that support do not affect this objective. By the tilt identity of [Section 6.1](#exponential-tilt-identity), each statewise maximizer is the exponential target displayed in [Section 8.3](#sec-8-3). The maximal Lagrangian value, including the \(+\eta\epsilon_{\mathrm{KL}}\) term from \(-\eta(D_{\mathrm{KL}}-\epsilon_{\mathrm{KL}})\), is exactly the scalar dual \(\mathcal G_k(\eta)\) stated above.

Since

\[
\begin{aligned}
\frac{d}{d\eta}\Bigl[\eta\log\mathbb E_{\pi_k}e^{\widehat Q/\eta}\Bigr]
&=\log\mathbb E_{\pi_k}e^{\widehat Q/\eta}-\frac{\mathbb E_{\widetilde\pi_{k+1,\eta}}[\widehat Q]}{\eta}\\
&=-D_{\mathrm{KL}}(\widetilde\pi_{k+1,\eta}\,\|\,\pi_k),
\end{aligned}
\]

differentiating under \(\mathbb E_{S\sim\nu}\) gives the displayed derivative, which vanishes at an interior minimum, where the expected KL equals \(\epsilon_{\mathrm{KL}}\). For the second derivative, differentiate the tilted mean: \(\tfrac{d}{d\eta}\mathbb E_{\widetilde\pi_{k+1,\eta}}[\widehat Q]=-\eta^{-2}\operatorname{Var}_{\widetilde\pi_{k+1,\eta}}[\widehat Q]\). With

\[
D_{\mathrm{KL}}(\widetilde\pi_{k+1,\eta}\|\pi_k)=\mathbb E_{\widetilde\pi_{k+1,\eta}}[\widehat Q]/\eta-\log\mathbb E_{\pi_k}e^{\widehat Q/\eta},
\]

this gives \(\tfrac{d}{d\eta}D_{\mathrm{KL}}(\widetilde\pi_{k+1,\eta}\|\pi_k)=-\eta^{-3}\operatorname{Var}_{\widetilde\pi_{k+1,\eta}}[\widehat Q]\), and hence \(\mathcal G_k''\). \(\square\)

This positive-multiplier calculation does not cover every boundary case. For example, an inactive constraint can lead to a zero multiplier, handled through the \(\eta\downarrow0\) limit when appropriate. Using a finite set of sampled candidate actions also replaces the population expectations by empirical ones, so solving the sampled dual controls that sampled problem.

<a id="appendix-b-8"></a>

#### B.8 Normalized behavior targets and practical AWR weights

<a id="def-b-8-1"></a>

**Definition B.8.1 (Normalized behavior target).** Let \(\widetilde\pi\) be the ideal AWR target of [Eq. (8.8)](#eq-new-awr-target), with normalizer \(Z_{\mu,\widehat A}\) and weight \(w:=e^{\widehat A/\eta}/Z_{\mu,\widehat A}\). In measure form, \(\widetilde\pi(da\mid s)=w(s,a)\mu(da\mid s)\), which covers discrete and continuous actions alike. Replay and offline datasets supply samples from \(\nu(ds)\mu(da\mid s)\), where \(\nu\) is the state marginal of the data. Using these samples needs no estimate of the conditional density \(\mu\).

<a id="prop-b-8-2"></a>

**Proposition B.8.2 (Projecting the normalized target is weighted maximum likelihood).** By [Proposition 8.10](#prop-8-9) with \(\pi_{\mathrm b}=\mu\), projecting \(\widetilde\pi\) is weighted maximum likelihood with weights \(w\), provided target and actor densities are taken relative to the same base measure and the KL and log-likelihood expectations are finite.

<a id="rem-b-8-3"></a>

**Remark B.8.3 (Estimating the normalizer).** Implementing this projection requires the statewise normalizer \(Z_{\mu,\widehat A}(s)\) of the target defined above, the conditional mean of the exponential weights under \(\mu(\cdot\mid s)\). MPO could query the old actor for candidate actions at each state. A fixed behavior dataset generally provides no such interface ([Section 8.4](#sec-8-4)), so this conditional mean must be estimated.

One option is to fit a behavior model and average the exponential weights under it. Another is to regress the observed quantities \(\exp(\widehat A(s_j,a_j)/\eta)\) directly on \(s_j\). Both require sufficient data and assumptions that support generalization across related states. Estimating the full behavior density is not essential.

<a id="prop-b-8-4"></a>

**Proposition B.8.4 (Dropping the normalizer reweights states by the normalizer).** Dropping the normalizer avoids the estimation step of [Remark B.8.3](#rem-b-8-3) but changes the fitting objective. If the required expectations are finite, then

\[
\mathbb E_{S\sim\nu,A\sim\mu}
\left[e^{\widehat A(S,A)/\eta}\log\pi_\theta(A\mid S)\right]
=\mathbb E_{S\sim\nu}
\left[Z_{\mu,\widehat A}(S)
\mathbb E_{A\sim\widetilde\pi(\cdot\mid S)}
\log\pi_\theta(A\mid S)\right].
\]

*Proof.* Condition on \(S\) and use \(e^{\widehat A/\eta}\mu=Z_{\mu,\widehat A}\widetilde\pi\). \(\square\)

Thus states receive an additional factor \(Z_{\mu,\widehat A}(s)\). A state-only baseline shift cancels within the normalized action distribution but changes these relative state weights. This matters when shared actor parameters couple the fit across states. Weight clipping, when used, modifies the objective further.

<a id="rem-b-8-5"></a>

**Remark B.8.5 (The baseline of return-based advantages).** A separate issue concerns which policy's value AWR's return-based advantages ([Section 8.4](#sec-8-4)) measure. A complete return evaluates the continuation that actually followed the stored action, that is, the behavior policy that generated that trajectory, whereas a bootstrapped return depends on the chosen evaluator. With one behavior policy and exact evaluation, the baseline of the return-based advantage is \(V^\mu\). Replay mixes trajectories from several past policies, so the fitted baseline averages their returns with data weights, and those returns are not automatically estimates of \(Q^{\pi_k}\). The behavior law of [Definition B.8.1](#def-b-8-1) cannot separate them, because it records the stored action, not which past policy continued afterward.

<a id="ex-b-8-6"></a>

**Example B.8.6 (Exponentiating noisy returns).** Exponentiating a noisy return-based advantage generally differs in expectation from exponentiating its conditional mean. Take \(\eta=1\), an exact zero baseline, and two actions of expected return zero, one deterministic and one returning \(\pm1\) with equal probability. The expected unclipped weights are \(1\) and \(\tfrac12(e^{-1}+e)=\cosh1\approx1.543\), so the fit favors the noisier action although it has no expected-return advantage. Clipping changes these numbers and can change the preference.

<a id="appendix-b-9"></a>

#### B.9 KL estimators: value identities are not gradient identities

A single-sample KL estimator can have the right mean and still give the wrong gradient when it is differentiated with the sampled tokens held fixed. The penalty \(\rho^{\mathrm{ref}}-\log \rho^{\mathrm{ref}}-1\) with \(\rho^{\mathrm{ref}}=\pi_{\mathrm{ref}}/\pi_\theta\), used by GRPO and called k3 in [Proposition B.9.4](#prop-b-9-4), is such a case. At a fixed history and at the collection parameters, its mean is \(D_{\mathrm{KL}}(\pi_\theta\,\|\,\pi_{\mathrm{ref}})\), but its expected gradient there is that of \(D_{\mathrm{KL}}(\pi_{\mathrm{ref}}\,\|\,\pi_\theta)\).

<a id="prop-b-9-1"></a>

**Proposition B.9.1 (The k3 penalty has the actor-to-reference KL as its on-policy mean).** At a fixed token history \(h\), if a token is sampled from the current candidate \(\pi_\theta(\cdot\mid h)\), then, under common support and finite expectations,

\[
\mathbb E_{A\sim\pi_\theta(\cdot\mid h)}
\left[
\frac{\pi_{\mathrm{ref}}(A\mid h)}{\pi_\theta(A\mid h)}
-\log\frac{\pi_{\mathrm{ref}}(A\mid h)}{\pi_\theta(A\mid h)}-1
\right]
=D_{\mathrm{KL}}\!\left(
\pi_\theta(\cdot\mid h)\|\pi_{\mathrm{ref}}(\cdot\mid h)
\right).
\]

*Proof.* The ratio term has mean one, \(\mathbb E_{\pi_\theta}[\pi_{\mathrm{ref}}/\pi_\theta]=\sum_a\pi_{\mathrm{ref}}(a\mid h)=1\), which cancels the constant \(-1\); the remaining term is \(-\mathbb E_{\pi_\theta}\log(\pi_{\mathrm{ref}}/\pi_\theta)=D_{\mathrm{KL}}(\pi_\theta\|\pi_{\mathrm{ref}})\). \(\square\)

The batch in [Section E5.1](#ext-sequences-3) instead comes from the frozen old policy. Its expected penalty equals this KL at \(\theta_k\), but that equality generally fails as the candidate moves away from the old policy. Even at \(\theta_k\), differentiating the penalty while holding sampled tokens fixed does not generally give the gradient of this actor-to-reference KL.

To see why, fix a history \(h\), write \(p_\theta(a)=\pi_\theta(a\mid h)\), \(q(a)=\pi_{\mathrm{ref}}(a\mid h)\), \(\rho^{\mathrm{ref}}_\theta(a):=q(a)/p_\theta(a)\) (the single-history form of \(\rho^{\mathrm{ref}}=\pi_{\mathrm{ref}}/\pi_\theta\)), and \(\psi_\theta(a)=\nabla_\theta\log p_\theta(a)\). The sampled penalty is

\[
\widehat D^{\mathrm{ref}}(a;\theta)=\rho^{\mathrm{ref}}_\theta(a)-\log\rho^{\mathrm{ref}}_\theta(a)-1.
\]

<a id="prop-b-9-2"></a>

**Proposition B.9.2 (With sampled tokens held fixed, the penalty differentiates the reference-to-actor KL).** At the collection parameters and a fixed history,

\[
\left.
\mathbb E_{A\sim p_{\theta_k}}
\left[\nabla_\theta\widehat D^{\mathrm{ref}}(A;\theta)\right]
\right|_{\theta=\theta_k}
=-\mathbb E_{A\sim q}[\psi_{\theta_k}(A)]
=\left.\nabla_\theta D_{\mathrm{KL}}(q\|p_\theta)\right|_{\theta=\theta_k},
\]

whereas differentiating the actor-to-reference KL gives

\[
\left.\nabla_\theta D_{\mathrm{KL}}(p_\theta\|q)
\right|_{\theta=\theta_k}
=\mathbb E_{A\sim p_{\theta_k}}
\left[
\log\frac{p_{\theta_k}(A)}{q(A)}\,\psi_{\theta_k}(A)
\right].
\]

*Proof.* Since \(\nabla_\theta\rho^{\mathrm{ref}}_\theta=-\rho^{\mathrm{ref}}_\theta \psi_\theta\) and \(\nabla_\theta\log\rho^{\mathrm{ref}}_\theta=-\psi_\theta\), direct differentiation gives \(\nabla_\theta\widehat D^{\mathrm{ref}}=(1-\rho^{\mathrm{ref}}_\theta)\psi_\theta\). Under \(p_{\theta_k}\), \(\mathbb E[\psi_{\theta_k}]=0\) and \(\mathbb E[\rho^{\mathrm{ref}}_{\theta_k}\psi_{\theta_k}]=\mathbb E_q[\psi_{\theta_k}]\), which gives the first display; \(-\mathbb E_q[\psi_\theta]\) is the gradient of \(D_{\mathrm{KL}}(q\|p_\theta)\). The second display is the score-function gradient of \(D_{\mathrm{KL}}(p_\theta\|q)\). \(\square\)

The gradient of \(D_{\mathrm{KL}}(p_\theta\|q)\) also differentiates the sampling distribution that weights the penalty. Holding the sampled tokens fixed drops that contribution.

<a id="ex-b-9-3"></a>

**Example B.9.3 (Two tokens).** Take two possible tokens at this fixed history, with \(p_1=p_{\theta_k}(a_1)=0.8\) and \(q_1=q(a_1)=0.5\), and parameterize the actor's probability of \(a_1\) by a scalar logit \(z\), so \(p_z(a_1)=1/(1+e^{-z})\), evaluated at \(z_k=\log4\). The sampled penalty, with tokens held fixed and averaged under \(p_{\theta_k}\), has derivative \(p_1-q_1=0.3000\), whereas the actor-to-reference KL has derivative

\[
p_1(1-p_1)\log\frac{p_1(1-q_1)}{q_1(1-p_1)}\approx0.2218,
\]

so the two agree in value at collection but not in gradient. Directly summing the categorical KL gives its exact conditional value and gradient at each sampled history, but, like any per-token loss, it misses the effect of \(\theta\) on which histories occur ([estimator table](#kl-estimator-table)).

<a id="kl-estimator-family"></a>

<a id="prop-b-9-4"></a>

**Proposition B.9.4 (The k1, k2, k3 estimator family).** The penalty above is one member of a family of single-sample KL estimators ([Schulman, 2020](#ref-schulman-2020-kl)). For a token \(A\sim p_\theta\) at a fixed history, with \(\rho^{\mathrm{ref}}_\theta=q/p_\theta\) as above,

\[
D_{\mathrm{KL}}(p_\theta\|q)=\mathbb E_{A\sim p_\theta}[-\log\rho^{\mathrm{ref}}_\theta(A)].
\]

Then the three rows of the [estimator table](#kl-estimator-table) of Extension E4 hold, read with \(p_\theta=\pi_\theta\) and \(q=\pi_{\mathrm{ref}}\):

- **k1** \(=-\log\rho^{\mathrm{ref}}_\theta\) is unbiased for \(D_{\mathrm{KL}}(p_\theta\Vert q)\), can be negative, and as a loss has expected gradient \(\mathbb E_{p_\theta}[\psi_\theta]=0\).
- **k2** \(=\tfrac12(\log\rho^{\mathrm{ref}}_\theta)^2\) is biased but equal to the KL to second order, nonnegative, and of low variance; as a loss its expected gradient is \(\nabla_\theta D_{\mathrm{KL}}(p_\theta\Vert q)\).
- **k3** \(=\rho^{\mathrm{ref}}_\theta-1-\log\rho^{\mathrm{ref}}_\theta\) is unbiased, because \(\mathbb E_{p_\theta}[\rho^{\mathrm{ref}}_\theta]=1\), nonnegative, and typically of lower variance than k1 when \(p_\theta\approx q\); as a loss its expected gradient is \(\nabla_\theta D_{\mathrm{KL}}(q\Vert p_\theta)\).

*Proof.* Since \(\nabla_\theta\log \rho^{\mathrm{ref}}_\theta=-\psi_\theta\) and \(\nabla_\theta \rho^{\mathrm{ref}}_\theta=-\rho^{\mathrm{ref}}_\theta \psi_\theta\), the per-sample gradients are

\[
\nabla_\theta\,\mathrm{k1}=\psi_\theta,
\qquad
\nabla_\theta\,\mathrm{k2}=-\log \rho^{\mathrm{ref}}_\theta\;\psi_\theta,
\qquad
\nabla_\theta\,\mathrm{k3}=\bigl(1-\rho^{\mathrm{ref}}_\theta\bigr)\psi_\theta.
\]

Average over \(A\sim p_{\theta_k}\) at \(\theta=\theta_k\). For k1, the score has mean zero, \(\mathbb E_{p_\theta}[\psi_\theta]=0\). For k2, \(\mathbb E_{p_\theta}[-\log \rho^{\mathrm{ref}}_\theta\,\psi_\theta]=\mathbb E_{p_\theta}[\log(p_\theta/q)\,\psi_\theta]=\nabla_\theta D_{\mathrm{KL}}(p_\theta\Vert q)\), the second display of [Proposition B.9.2](#prop-b-9-2). For k3, the first display of [Proposition B.9.2](#prop-b-9-2) gives \(\nabla_\theta D_{\mathrm{KL}}(q\Vert p_\theta)\). The unbiasedness of k1 is the identity stated before the list, and that of k3 is [Proposition B.9.1](#prop-b-9-1). \(\square\)

k3 is k1 plus the zero-mean control variate \(\rho^{\mathrm{ref}}_\theta-1\), the same device as the baseline of [Section 5.2](#sec-5-2). A term with zero mean changes the variance but not the expectation. Since \(\log x\le x-1\), each sample is nonnegative, and when \(p_\theta\) is close to \(q\) the control variate cancels most of k1's first-order noise.

For the two-token example above, the actor-to-reference KL is about \(0.1927\) and the reference-to-actor KL is \(0.2231\). The three estimators k1, k2, k3 have means \(0.1927\), \(0.1723\), and \(0.1927\) and variances \(0.3075\), \(0.0153\), and \(0.0382\). Their expected logit derivatives as losses are \(0\), \(0.2218\), and \(0.3000\), matching the two derivatives computed above.

<a id="rem-b-9-5"></a>

**Remark B.9.5 (Monitoring PPO's KL with k3).** To monitor KL, for example for early stopping in PPO ([Appendix C.3](#appendix-c-3)), use k3, which is unbiased, nonnegative, and, near the old policy, lower in variance than k1. The old policy then plays the role of the sampling distribution \(p\), the candidate that of \(q\), and the ratio \(\rho^{\mathrm{ref}}=q/p\) is PPO's \(\rho\).

<a id="appendix-b-10"></a>

#### B.10 Weighted flow matching and transport conditions

*Claim restated.* [Proposition E7.4](#prop-e5-3) of [Extension E7](#extension-flow) says three things. With \(w\mu=\widetilde\pi\), the weighted loss equals an unweighted regression with endpoints drawn from \(\widetilde\pi\) (part 1). Its unrestricted optimum is the conditional mean velocity \(v^*(u,x;s)=\mathbb E[A-X_0\mid(1-u)X_0+uA=x]\) with \(A\sim\widetilde\pi(\cdot\mid s)\) (part 2). Under suitable transport conditions, integrating \(v^*\) from fresh base noise recovers \(\widetilde\pi\) ([Remark B.10.1](#rem-b-10-1)).

*Proof, part 1: reweighting by \(w\) is sampling from \(\widetilde\pi\).* [Extension E7](#extension-flow) changes the endpoint law from \(\mu\) to \(\widetilde\pi\) while leaving the independent base noise and flow time unchanged.

The reweighting is the importance-sampling identity of [Section 3.1](#importance-sampling-identity) applied to the action endpoints: since \(w(s,a)\mu(da\mid s)=\widetilde\pi(da\mid s)\), the weighted loss equals the unweighted squared-error expectation with \(A\sim\widetilde\pi(\cdot\mid S)\).

*Part 2: least-squares decomposition.* Assume the endpoints have finite second moments under the target joint law and the fitted field is square-integrable. Let \(u\sim\operatorname{Uniform}(0,1)\) be the flow time and \(X_u:=(1-u)X_0+uA\). Write \(U:=A-X_0\), \(W_\theta:=v_\theta(u,X_u;S)\), and \(M:=v^*(u,X_u;S)\). Conditional-expectation orthogonality gives

\[
\mathcal L_{\mathrm{WCFM}}(\theta)
=\underbrace{\mathbb E\|W_\theta-M\|^2}_{\text{field approximation}}
+\underbrace{\mathbb E\|U-M\|^2}_{\text{irreducible conditional variance}}.
\]

All expectations here use \(S\sim\nu\), \(A\sim\widetilde\pi(\cdot\mid S)\), and the unchanged independent noise and flow-time laws. The cross term vanishes after conditioning on \((S,u,X_u)\); the second term is independent of \(\theta\). Thus unrestricted regression learns \(v^*\), while a restricted neural family can only approximate it ([Lipman et al., 2023](#ref-lipman-2023)). \(\square\)

<a id="rem-b-10-1"></a>

**Remark B.10.1 (Transport conditions).** Suppose the field \(v^*(u,x;s)\) is continuous in \(u\), Lipschitz in \(x\) and of at most linear growth on every interval \([0,b]\) with \(b<1\). The ODE marginals then equal the interpolation marginals \(\varrho_u\) of \(X_u=(1-u)X_0+uA\) ([Lipman et al., 2023](#ref-lipman-2023)). Endpoint recovery holds in the limit \(u\uparrow1\), because \(X_u\to A\) in mean square under finite second moments. Exact point-mass targets, such as the three candidates of [Section 8.3](#sec-8-3-2) at \(-1,0,1\), are reached only in that limit. A flow map with a Lipschitz inverse keeps an absolutely continuous base law absolutely continuous, so it cannot produce point masses. For such targets the field must therefore become singular at \(u=1\).

---

<a id="appendix-c"></a>

<a id="audit-update"></a>

### Appendix C. Auditing and debugging an update

This appendix turns the chapters' failure modes into a working checklist, the one that [Section 9.3](#sec-10-3) asks every candidate design to pass. C.1 lists six questions that pin down what a single update does, and C.2 maps training symptoms to the mechanisms of the main text. C.3 explains what PPO's within-batch measurements show and do not show, and C.4 gives a protocol for measuring performance and comparing training budgets.

<a id="appendix-c-1"></a>

#### C.1 The six-question audit

Auditing or implementing one update precisely requires six checks, answered in order:

1. **Data source:** which policy or dataset generated the batch?
2. **Frozen quantities:** which targets, weights, or probabilities stay fixed while parameters change?
3. **Gradients:** which parameters receive gradients, and through which terms?
4. **Schedule:** how do data collection and fitting steps alternate?
5. **Fitting versus evidence:** which quantities (losses, KL, clip fractions) only measure how well the fit went, and which (return, success rate) can come only from fresh interaction?
6. **Remaining approximation:** which estimates and assumptions does the update still rely on?

For PPO ([Section 6.5](#sec-6-5), [Algorithm 6.3](#alg-6-3)) the answers are:

1. The batch and the ratio denominators come from \(\pi_{\theta_k}\).
2. Old log probabilities, advantages, and return targets are frozen.
3. Gradients enter only through the ratio numerator, the entropy bonus when it is used, and \(V_\phi\).
4. The batch is used for several epochs, then data are recollected.
5. Diagnostics measure fit, while fresh rollouts measure return.
6. Sampled advantages, the learned continuation value, and frozen state visitation remain approximate.

<a id="appendix-c-2"></a>

#### C.2 Common failure modes

<a id="failure-modes"></a>

| Symptom | Likely causes | Check | Typical response |
|---|---|---|---|
| Predicted Q-values climb far above any achievable return | Maximization bias ([Theory 3.6](#maximization-bias)) and bootstrapping feedback ([Section 4.1](#sec-4-1-3), [Section 4.3](#sec-4-3)) | Compare critic predictions with discounted Monte Carlo returns of evaluation episodes from the same states, and with \(R_{\max}/(1-\gamma)\) | Double estimates or clipped double critics; slower target refresh; fewer gradient updates per environment step |
| Values collapse near the end of episodes | Collection cutoffs or timeouts treated as true termination ([Section 3.2](#time-limit-convention)) | Inspect the termination flags at truncated transitions | Retain the bootstrap at cutoffs; stop only the recursion ([Section 5.4](#gae-boundary-convention)) |
| Critic loss falls but return stays flat | Targets are self-consistent but wrong; the policy acts outside the data | Evaluate with fresh rollouts ([C.4](#sec-9-5)); compare \(Q(s,\pi(s))\) with \(Q\) at recorded actions | More directed exploration ([Section E2.3](#sec-9-4)); offline, constrain to the data support ([Section E2.1](#sec-9-2)) |
| Policy entropy collapses early and learning stalls | Advantage scale overwhelms the entropy incentive; premature commitment | Track entropy per update | Normalize advantages; entropy bonus; SAC's automatic temperature ([Section 7.3.3](#sec-7-3-3)) |
| PPO's approximate KL and clip fraction rise sharply within an iteration | Too many epochs or too large a learning rate for the batch ([Section 6.5](#sec-6-5)) | Per-epoch old-to-new KL and fraction of ratios outside \(1\pm\epsilon_{\mathrm{clip}}\) ([C.3](#appendix-c-3)) | Fewer epochs, smaller learning rate, early stopping at a KL target |
| The value function explains little of the return variance | Critic underfits; reward scale; wrong boundary masks ([Section 5.4](#gae-boundary-convention)) | Explained variance ([C.3](#appendix-c-3)) of the \(\lambda\)-return targets; inspect reset and termination masks | Normalize rewards or returns; fix masks; more critic steps |
| SAC's temperature drifts to zero or grows without bound | Log density missing the squashing correction; target entropy mismatched to the action dimension | Recompute \(\log\pi\) of sampled actions with the formula of [Section 7.3.3](#sec-7-3-3) | Correct the log density; adjust the target entropy |
| No learning on a sparse-reward task | Rewarding trajectories are never observed ([Section E2.3](#sec-9-4)) | Count episodes with nonzero reward | Directed exploration, demonstrations, or a curriculum |
| Return rises, then collapses late in off-policy training | The actor exploits critic error ([Section 7.2](#sec-7-2)); the replay distribution shifts | Critic error on held-out fresh transitions; compare with earlier checkpoints | TD3-style controls; lower update-to-data ratio; checkpoint selection under [C.4](#sec-9-5) |
| Offline policy prefers actions absent from the dataset | Extrapolation error ([Section 3.4](#coverage-counterexample), [Section E2.1](#sec-9-2)) | Compare predicted values at policy and dataset actions; behavior likelihood of policy actions | Support constraints, pessimism, or in-sample learning |
| Reward-model score rises while held-out preference or verifier accuracy stalls | Reward-model overoptimization ([Section E4.2](#ext-sequences-2)) | Track a held-out gold evaluation against KL from the reference | Stronger KL penalty; early stopping; refresh the reward model on current samples |
| Most GRPO groups have identical rewards | Prompts too easy or too hard for the current policy ([Section E5.1](#extension-sequences-1-5)) | Fraction of zero-variance groups | Filter or resample prompts by difficulty |
| Incorrect GRPO outputs grow steadily longer | Length bias from per-output normalization ([Section E5.1](#extension-sequences-1-5)) | Mean length of correct and incorrect outputs over training | Token-level or constant normalization |
| Token entropy falls and sampled groups become identical under RLVR with \(\beta=0\) | Reinforcing outputs that are already likely sharpens the policy, and with \(\beta=0\) nothing anchors it to the reference; the upper clip bound also slows the growth of rare tokens ([Section E5.3](#sec-erlvr-2)) | Per-token entropy and the fraction of zero-variance groups over training | Clip-higher or covariance-based control; entropy bonuses and a reference penalty were reported unreliable ([Section E5.3](#sec-erlvr-2)) |
| Imagined returns rise while real returns do not (model-based) | The policy exploits model error ([Section E3.1](#ext-models-1)) | Compare imagined and real returns of the same policy | Shorter imagination horizons; model ensembles; more real data |
| A chunked policy's critic is accurate in training but its values do not match the returns of receding-horizon execution | The critic target does not follow the execution rule: one-step returns, or \(H\)-step returns while only a prefix of \(h\) actions runs ([Extension E6](#extension-robotics)) | Compare the number of rewards summed in the target with the executed prefix length | Use the \(h\)-step chunk target of [Eq. (E6.1)](#eq-new-chunk-target) |
| A fine-tuned flow or diffusion policy proposes actions far from the data, and real performance drops | Pathwise fine-tuning (route ii), or online fine-tuning without a cloning term, leaves the behavior support ([Section E7.3](#extension-flow-4)) | Distance or behavior likelihood of sampled actions relative to dataset actions | A behavior-cloning term; weighted regression instead; smaller steps |
| A GFlowNet's trajectory-balance loss is low, yet samples miss known high-reward objects | Training paths never reach those regions, and the loss is measured only on visited paths ([Section E8.3](#extension-gflownets-3)) | Compare sampling frequencies with \(R/Z\) on known objects | A more exploratory sampler for training paths; replay of high-reward objects |

<a id="appendix-c-3"></a>

#### C.3 PPO fitting diagnostics

KL and clip fraction grow as fitting proceeds through the epochs of an iteration ([C.2](#appendix-c-2)), so record the epoch, and the point within it, at which each measurement below is taken. Every ratio uses the frozen collection-policy probability as its denominator.

| Measurement | What it reveals, and what it does not |
|---|---|
| Old-to-new KL: batch mean of \((\rho_i-1)-\log\rho_i\) (k3, [Remark B.9.5](#rem-b-9-5)) | Estimates policy drift on collection states. Optional target-KL stopping is a heuristic, not a hard trust-region guarantee. |
| Fraction of joint-action ratios outside \(1\pm\epsilon_{\mathrm{clip}}\) | Shows ratio excursions; it is not the fraction of samples whose clipped actor term has zero gradient, because the flat region also depends on the advantage sign ([Section 6.5](#sec-6-5)). |
| Value loss and explained variance against frozen return targets | Describe target fit, not independently verified value accuracy. Explained variance, \(\mathrm{EV}:=1-\operatorname{Var}(\widehat R^\lambda-V_\phi)/\operatorname{Var}(\widehat R^\lambda)\), is unstable for nearly constant targets and can miss constant prediction offsets. |
| Policy entropy and, for a Gaussian, log standard deviations | Track policy spread. Continuous entropy depends on action coordinates, may be negative, and has no universal collapse threshold at zero. |
| Fresh-rollout environment return or task success rate | Tests whether the fitted policy actually acts better; report evaluation-policy choices and uncertainty separately from within-batch surrogate gains ([C.4](#sec-9-5)). |

<a id="sec-9-5"></a>

#### C.4 Measuring performance and comparing training budgets

The audit of [C.1](#appendix-c-1) and the diagnostics of [C.3](#appendix-c-3) concern what one update does. Evaluation asks how well the resulting policy acts, a question separate from the estimation of \(V^\pi\) inside an update. A useful protocol keeps the two apart and states its comparison conditions:

1. **Specify the acting policy.** Evaluate an exploratory behavior policy, a greedy or deterministic actor, or a stochastic actor sampled as trained, and state which one. Removing behavior noise or replacing a stochastic action by a mean changes the evaluated policy (as in [Example B](#example-b), where the mean of the two peaks, \(a=0\), is the low-reward point between them).
2. **Fix the task.** Hold the environment, initial-state distribution, horizon, termination rules, and reward definition fixed across methods. Distinguish a task deadline from a data-collection cutoff.
3. **Define the metric.** Report environment return separately from training losses and, for SAC, from reward-plus-entropy return. Critic loss measures agreement with fitting targets; an actor surrogate measures its update objective. Neither is an observed return from the deployed policy, as [Example 3.9](#coverage-counterexample) illustrates. For verifier-rewarded language models, report pass@1 and pass@\(K\) separately ([Section E5.3](#sec-erlvr-2)), since they can rank a trained and a base model differently.
4. **Declare the budget.** Report environment interactions, gradient updates, and elapsed time as relevant, and state which budget is held fixed. Replay permits different update counts per interaction; a flow actor may require several field evaluations per action. These costs are not interchangeable.
5. **Report uncertainty and separate selection from final reporting.** Use independent training runs (extra evaluation episodes do not replace them), and state the aggregation and uncertainty measure. Choose checkpoints and hyperparameters on validation evaluations rather than on the outcomes reserved for final reporting, and disclose the selection rule and tuning budget. Selecting the best of several checkpoints or configurations on the same evaluation episodes is a maximization over noisy estimates, so the winning score is biased upward ([Theory 3.6](#maximization-bias)); a fresh evaluation of the selected policy is free of this bias.
6. **State offline-evaluation access.** With no environment evaluation, an off-policy return estimate, such as the importance-weighted return of [Section 3.4](#sec-3-4), needs its own assumptions and coverage justification. If environment rollouts are available for final evaluation, distinguish them from training data and disclose whether any rollout feedback was used for selection.

<div style="break-before: page"></div>

<a id="bibliography"></a>

## References

Author lists longer than eight authors are abbreviated with “et al.” Entries marked “Preprint” had not appeared in a peer-reviewed venue when these notes were written; results cited from them are the authors’ claims.

<div class="refs">

<a id="ref-abdolmaleki-2018a"></a>

Abdolmaleki, A., Springenberg, J. T., Tassa, Y., Munos, R., Heess, N., and Riedmiller, M. (2018a). Maximum a posteriori policy optimisation. In *Proceedings of ICLR*. [arXiv:1806.06920](https://arxiv.org/abs/1806.06920).

<a id="ref-abdolmaleki-2018b"></a>

Abdolmaleki, A., Springenberg, J. T., Degrave, J., Bohez, S., Tassa, Y., Belov, D., Heess, N., and Riedmiller, M. (2018b). Relative entropy regularized policy iteration. [arXiv:1812.02256](https://arxiv.org/abs/1812.02256). Preprint.

<a id="ref-agarwal-2021"></a>

Agarwal, A., Kakade, S. M., Lee, J. D., and Mahajan, G. (2021). On the theory of policy gradient methods: Optimality, approximation, and distribution shift. *Journal of Machine Learning Research*, 22(98), 1–76. [JMLR](https://jmlr.org/papers/v22/19-736.html); [arXiv:1908.00261](https://arxiv.org/abs/1908.00261).

<a id="ref-ahmadian-2024"></a>

Ahmadian, A., Cremer, C., Gallé, M., Fadaee, M., Kreutzer, J., Pietquin, O., Üstün, A., and Hooker, S. (2024). Back to basics: Revisiting REINFORCE-style optimization for learning from human feedback in LLMs. In *Proceedings of ACL*. [arXiv:2402.14740](https://arxiv.org/abs/2402.14740).

<a id="ref-amari-1998"></a>

Amari, S. (1998). Natural gradient works efficiently in learning. *Neural Computation*, 10(2), 251–276. [doi:10.1162/089976698300017746](https://doi.org/10.1162/089976698300017746).

<a id="ref-an-2021"></a>

An, G., Moon, S., Kim, J.-H., and Song, H. O. (2021). Uncertainty-based offline reinforcement learning with diversified Q-ensemble. In *Advances in Neural Information Processing Systems 34*. [arXiv:2110.01548](https://arxiv.org/abs/2110.01548).

<a id="ref-andrychowicz-2021"></a>

Andrychowicz, M., et al. (2021). What matters for on-policy deep actor-critic methods? A large-scale study. In *Proceedings of ICLR*. [arXiv:2006.05990](https://arxiv.org/abs/2006.05990).

<a id="ref-anthony-2017"></a>

Anthony, T., Tian, Z., and Barber, D. (2017). Thinking fast and slow with deep learning and tree search. In *Advances in Neural Information Processing Systems 30*. [arXiv:1705.08439](https://arxiv.org/abs/1705.08439).

<a id="ref-asadi-2017"></a>

Asadi, K., and Littman, M. L. (2017). An alternative softmax operator for reinforcement learning. In *Proceedings of ICML*. [arXiv:1612.05628](https://arxiv.org/abs/1612.05628).

<a id="ref-azar-2024"></a>

Azar, M. G., Guo, Z. D., Piot, B., Munos, R., Rowland, M., Valko, M., and Calandriello, D. (2024). A general theoretical paradigm to understand learning from human preferences. In *Proceedings of AISTATS*. [arXiv:2310.12036](https://arxiv.org/abs/2310.12036).

<a id="ref-bai-2022"></a>

Bai, Y., et al. (2022). Constitutional AI: Harmlessness from AI feedback. [arXiv:2212.08073](https://arxiv.org/abs/2212.08073). Preprint.

<a id="ref-baird-1995"></a>

Baird, L. (1995). Residual algorithms: Reinforcement learning with function approximation. In *Proceedings of ICML*. [doi:10.1016/B978-1-55860-377-6.50013-X](https://doi.org/10.1016/B978-1-55860-377-6.50013-X).

<a id="ref-baker-2025"></a>

Baker, B., et al. (2025). Monitoring reasoning models for misbehavior and the risks of promoting obfuscation. [arXiv:2503.11926](https://arxiv.org/abs/2503.11926). Preprint.

<a id="ref-barto-1983"></a>

Barto, A. G., Sutton, R. S., and Anderson, C. W. (1983). Neuronlike adaptive elements that can solve difficult learning control problems. *IEEE Transactions on Systems, Man, and Cybernetics*, SMC-13(5), 834–846. [doi:10.1109/TSMC.1983.6313077](https://doi.org/10.1109/TSMC.1983.6313077).

<a id="ref-bartoldson-2025"></a>

Bartoldson, B., et al. (2025). Trajectory balance with asynchrony: Decoupling exploration and learning for fast, scalable LLM post-training. In *Advances in Neural Information Processing Systems 38*. [arXiv:2503.18929](https://arxiv.org/abs/2503.18929).

<a id="ref-bay-2026"></a>

Bay, Y. Y., and Yearick, K. A. (2026). GRPO, Dr. GRPO, and DAPO are three operations on one number: The group-standard-deviation identity. [arXiv:2607.00152](https://arxiv.org/abs/2607.00152). Preprint.

<a id="ref-beirami-2024"></a>

Beirami, A., Agarwal, A., Berant, J., D’Amour, A., Eisenstein, J., Nagpal, C., and Suresh, A. T. (2025). Theoretical guarantees on the best-of-n alignment policy. In *Proceedings of ICML*. [arXiv:2401.01879](https://arxiv.org/abs/2401.01879).

<a id="ref-bellemare-2016"></a>

Bellemare, M. G., Srinivasan, S., Ostrovski, G., Schaul, T., Saxton, D., and Munos, R. (2016). Unifying count-based exploration and intrinsic motivation. In *Advances in Neural Information Processing Systems 29*. [arXiv:1606.01868](https://arxiv.org/abs/1606.01868).

<a id="ref-bellemare-2017"></a>

Bellemare, M. G., Dabney, W., and Munos, R. (2017). A distributional perspective on reinforcement learning. In *Proceedings of ICML*. [arXiv:1707.06887](https://arxiv.org/abs/1707.06887).

<a id="ref-bellman-1957"></a>

Bellman, R. (1957). *Dynamic Programming*. Princeton University Press. [Publisher reissue](https://doi.org/10.1515/9781400835386).

<a id="ref-bengio-2021"></a>

Bengio, E., Jain, M., Korablyov, M., Precup, D., and Bengio, Y. (2021). Flow network based generative models for non-iterative diverse candidate generation. In *Advances in Neural Information Processing Systems 34*. [arXiv:2106.04399](https://arxiv.org/abs/2106.04399).

<a id="ref-bengio-2023"></a>

Bengio, Y., Lahlou, S., Deleu, T., Hu, E. J., Tiwari, M., and Bengio, E. (2023). GFlowNet foundations. *Journal of Machine Learning Research*, 24(210), 1–55. [JMLR](https://jmlr.org/papers/v24/22-0364.html); [arXiv:2111.09266](https://arxiv.org/abs/2111.09266).

<a id="ref-bertsekas-1996"></a>

Bertsekas, D. P., and Tsitsiklis, J. N. (1996). *Neuro-Dynamic Programming*. Athena Scientific.

<a id="ref-bradley-terry-1952"></a>

Bradley, R. A., and Terry, M. E. (1952). Rank analysis of incomplete block designs: I. The method of paired comparisons. *Biometrika*, 39(3–4), 324–345. [doi:10.2307/2334029](https://doi.org/10.2307/2334029).

<a id="ref-brown-2025"></a>

Brown, J. R., Wells, L., Young, E. J., and Bacallado, S. (2025). KL-regularised Q-learning: A token-level action-value perspective on online RLHF. [arXiv:2508.17000](https://arxiv.org/abs/2508.17000). Preprint.

<a id="ref-bruce-2024"></a>

Bruce, J., et al. (2024). Genie: Generative interactive environments. In *Proceedings of ICML*. [arXiv:2402.15391](https://arxiv.org/abs/2402.15391).

<a id="ref-burda-2019"></a>

Burda, Y., Edwards, H., Storkey, A., and Klimov, O. (2019). Exploration by random network distillation. In *Proceedings of ICLR*. [arXiv:1810.12894](https://arxiv.org/abs/1810.12894).

<a id="ref-chen-2021-dt"></a>

Chen, L., et al. (2021). Decision Transformer: Reinforcement learning via sequence modeling. In *Advances in Neural Information Processing Systems 34*. [arXiv:2106.01345](https://arxiv.org/abs/2106.01345).

<a id="ref-chen-2025-pirl"></a>

Chen, K., et al. (2025). \(\pi_{\mathrm{RL}}\): Online RL fine-tuning for flow-based vision-language-action models. [arXiv:2510.25889](https://arxiv.org/abs/2510.25889). Preprint.

<a id="ref-chi-2023"></a>

Chi, C., Feng, S., Du, Y., Xu, Z., Cousineau, E., Burchfiel, B., and Song, S. (2023). Diffusion Policy: Visuomotor policy learning via action diffusion. In *Proceedings of Robotics: Science and Systems*. [doi:10.15607/RSS.2023.XIX.026](https://doi.org/10.15607/RSS.2023.XIX.026).

<a id="ref-christiano-2017"></a>

Christiano, P. F., Leike, J., Brown, T., Martic, M., Legg, S., and Amodei, D. (2017). Deep reinforcement learning from human preferences. In *Advances in Neural Information Processing Systems 30*. [arXiv:1706.03741](https://arxiv.org/abs/1706.03741).

<a id="ref-chua-2018"></a>

Chua, K., Calandra, R., McAllister, R., and Levine, S. (2018). Deep reinforcement learning in a handful of trials using probabilistic dynamics models. In *Advances in Neural Information Processing Systems 31*. [arXiv:1805.12114](https://arxiv.org/abs/1805.12114).

<a id="ref-cui-2025"></a>

Cui, G., et al. (2025a). Process reinforcement through implicit rewards. *Transactions on Machine Learning Research*. [arXiv:2502.01456](https://arxiv.org/abs/2502.01456).

<a id="ref-cui-2025-entropy"></a>

Cui, G., et al. (2025b). The entropy mechanism of reinforcement learning for reasoning language models. [arXiv:2505.22617](https://arxiv.org/abs/2505.22617). Preprint.

<a id="ref-dabney-2018"></a>

Dabney, W., Rowland, M., Bellemare, M. G., and Munos, R. (2018a). Distributional reinforcement learning with quantile regression. In *Proceedings of AAAI*. [arXiv:1710.10044](https://arxiv.org/abs/1710.10044).

<a id="ref-dabney-2018b"></a>

Dabney, W., Ostrovski, G., Silver, D., and Munos, R. (2018b). Implicit quantile networks for distributional reinforcement learning. In *Proceedings of ICML*. [arXiv:1806.06923](https://arxiv.org/abs/1806.06923).

<a id="ref-danihelka-2022"></a>

Danihelka, I., Guez, A., Schrittwieser, J., and Silver, D. (2022). Policy improvement by planning with Gumbel. In *Proceedings of ICLR*. [OpenReview](https://openreview.net/forum?id=bERaNdoegnO).

<a id="ref-deepseek-2025"></a>

DeepSeek-AI (2025). DeepSeek-R1: Incentivizing reasoning capability in LLMs via reinforcement learning. [arXiv:2501.12948](https://arxiv.org/abs/2501.12948). Published as “DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning”, *Nature* 645(8081), 633–638 (2025).

<a id="ref-deisenroth-2011"></a>

Deisenroth, M. P., and Rasmussen, C. E. (2011). PILCO: A model-based and data-efficient approach to policy search. In *Proceedings of ICML*. [ICML](https://icml.cc/2011/papers/323_icmlpaper.pdf).

<a id="ref-dong-2023"></a>

Dong, H., et al. (2023). RAFT: Reward ranked finetuning for generative foundation model alignment. *Transactions on Machine Learning Research*. [arXiv:2304.06767](https://arxiv.org/abs/2304.06767).

<a id="ref-dong-2025-maxentdp"></a>

Dong, X., Cheng, J., and Zhang, X. S. (2025). Maximum entropy reinforcement learning with diffusion policy. In *Proceedings of ICML*. [arXiv:2502.11612](https://arxiv.org/abs/2502.11612).

<a id="ref-engstrom-2020"></a>

Engstrom, L., Ilyas, A., Santurkar, S., Tsipras, D., Janoos, F., Rudolph, L., and Madry, A. (2020). Implementation matters in deep policy gradients: A case study on PPO and TRPO. In *Proceedings of ICLR*. [arXiv:2005.12729](https://arxiv.org/abs/2005.12729).

<a id="ref-ernst-2005"></a>

Ernst, D., Geurts, P., and Wehenkel, L. (2005). Tree-based batch mode reinforcement learning. *Journal of Machine Learning Research*, 6(18), 503–556. [JMLR](https://jmlr.org/papers/v6/ernst05a.html).

<a id="ref-espeholt-2018"></a>

Espeholt, L., et al. (2018). IMPALA: Scalable distributed deep-RL with importance weighted actor-learner architectures. In *Proceedings of ICML*. [arXiv:1802.01561](https://arxiv.org/abs/1802.01561).

<a id="ref-ethayarajh-2024"></a>

Ethayarajh, K., Xu, W., Muennighoff, N., Jurafsky, D., and Kiela, D. (2024). KTO: Model alignment as prospect theoretic optimization. In *Proceedings of ICML*. [arXiv:2402.01306](https://arxiv.org/abs/2402.01306).

<a id="ref-farebrother-2024"></a>

Farebrother, J., et al. (2024). Stop regressing: Training value functions via classification for scalable deep RL. In *Proceedings of ICML*. [arXiv:2403.03950](https://arxiv.org/abs/2403.03950).

<a id="ref-fortunato-2018"></a>

Fortunato, M., et al. (2018). Noisy networks for exploration. In *Proceedings of ICLR*. [arXiv:1706.10295](https://arxiv.org/abs/1706.10295).

<a id="ref-fujimoto-2018"></a>

Fujimoto, S., van Hoof, H., and Meger, D. (2018). Addressing function approximation error in actor-critic methods. In *Proceedings of ICML*. [PMLR 80](https://proceedings.mlr.press/v80/fujimoto18a.html).

<a id="ref-fujimoto-2019-bcq"></a>

Fujimoto, S., Meger, D., and Precup, D. (2019). Off-policy deep reinforcement learning without exploration. In *Proceedings of ICML*. [arXiv:1812.02900](https://arxiv.org/abs/1812.02900).

<a id="ref-fujimoto-2021-td3bc"></a>

Fujimoto, S., and Gu, S. S. (2021). A minimalist approach to offline reinforcement learning. In *Advances in Neural Information Processing Systems 34*. [arXiv:2106.06860](https://arxiv.org/abs/2106.06860).

<a id="ref-gao-2023"></a>

Gao, L., Schulman, J., and Hilton, J. (2023). Scaling laws for reward model overoptimization. In *Proceedings of ICML*. [arXiv:2210.10760](https://arxiv.org/abs/2210.10760).

<a id="ref-geist-2019"></a>

Geist, M., Scherrer, B., and Pietquin, O. (2019). A theory of regularized Markov decision processes. In *Proceedings of ICML*. [arXiv:1901.11275](https://arxiv.org/abs/1901.11275).

<a id="ref-grill-2020"></a>

Grill, J.-B., Altché, F., Tang, Y., Hubert, T., Valko, M., Antonoglou, I., and Munos, R. (2020). Monte-Carlo tree search as regularized policy optimization. In *Proceedings of ICML*. [arXiv:2007.12509](https://arxiv.org/abs/2007.12509).

<a id="ref-grimm-2020"></a>

Grimm, C., Barreto, A., Singh, S., and Silver, D. (2020). The value equivalence principle for model-based reinforcement learning. In *Advances in Neural Information Processing Systems 33*. [arXiv:2011.03506](https://arxiv.org/abs/2011.03506).

<a id="ref-gu-2016"></a>

Gu, S., Lillicrap, T. P., Sutskever, I., and Levine, S. (2016). Continuous deep Q-learning with model-based acceleration. In *Proceedings of ICML*. [arXiv:1603.00748](https://arxiv.org/abs/1603.00748).

<a id="ref-gulcehre-2023"></a>

Gulcehre, C., et al. (2023). Reinforced self-training (ReST) for language modeling. [arXiv:2308.08998](https://arxiv.org/abs/2308.08998). Preprint.

<a id="ref-guo-2024"></a>

Guo, S., et al. (2024). Direct language model alignment from online AI feedback. [arXiv:2402.04792](https://arxiv.org/abs/2402.04792). Preprint.

<a id="ref-ha-2018"></a>

Ha, D., and Schmidhuber, J. (2018). World models. [arXiv:1803.10122](https://arxiv.org/abs/1803.10122). Published, revised, as “Recurrent world models facilitate policy evolution”, *Advances in Neural Information Processing Systems 31* (2018).

<a id="ref-haarnoja-2017"></a>

Haarnoja, T., Tang, H., Abbeel, P., and Levine, S. (2017). Reinforcement learning with deep energy-based policies. In *Proceedings of ICML*. [arXiv:1702.08165](https://arxiv.org/abs/1702.08165).

<a id="ref-haarnoja-2018a"></a>

Haarnoja, T., Zhou, A., Abbeel, P., and Levine, S. (2018a). Soft actor-critic: Off-policy maximum entropy deep reinforcement learning with a stochastic actor. In *Proceedings of ICML*. [arXiv:1801.01290](https://arxiv.org/abs/1801.01290).

<a id="ref-haarnoja-2018b"></a>

Haarnoja, T., et al. (2018b). Soft actor-critic algorithms and applications. [arXiv:1812.05905](https://arxiv.org/abs/1812.05905). Preprint.

<a id="ref-hafner-2019"></a>

Hafner, D., Lillicrap, T. P., Fischer, I., Villegas, R., Ha, D., Lee, H., and Davidson, J. (2019). Learning latent dynamics for planning from pixels. In *Proceedings of ICML*. [arXiv:1811.04551](https://arxiv.org/abs/1811.04551).

<a id="ref-hafner-2020"></a>

Hafner, D., Lillicrap, T. P., Ba, J., and Norouzi, M. (2020). Dream to control: Learning behaviors by latent imagination. In *Proceedings of ICLR*. [arXiv:1912.01603](https://arxiv.org/abs/1912.01603).

<a id="ref-hafner-2021"></a>

Hafner, D., Lillicrap, T. P., Norouzi, M., and Ba, J. (2021). Mastering Atari with discrete world models. In *Proceedings of ICLR*. [arXiv:2010.02193](https://arxiv.org/abs/2010.02193).

<a id="ref-hafner-2023"></a>

Hafner, D., Pasukonis, J., Ba, J., and Lillicrap, T. P. (2023). Mastering diverse domains through world models. [arXiv:2301.04104](https://arxiv.org/abs/2301.04104). Published as “Mastering diverse control tasks through world models”, *Nature* 640(8059), 647–653 (2025).

<a id="ref-hansen-2024"></a>

Hansen, N., Su, H., and Wang, X. (2024). TD-MPC2: Scalable, robust world models for continuous control. In *Proceedings of ICLR*. [arXiv:2310.16828](https://arxiv.org/abs/2310.16828).

<a id="ref-henderson-2018"></a>

Henderson, P., Islam, R., Bachman, P., Pineau, J., Precup, D., and Meger, D. (2018). Deep reinforcement learning that matters. In *Proceedings of AAAI*. [arXiv:1709.06560](https://arxiv.org/abs/1709.06560).

<a id="ref-hessel-2018"></a>

Hessel, M., et al. (2018). Rainbow: Combining improvements in deep reinforcement learning. In *Proceedings of AAAI*. [arXiv:1710.02298](https://arxiv.org/abs/1710.02298).

<a id="ref-hu-2024"></a>

Hu, E. J., Jain, M., Elmoznino, E., Kaddar, Y., Lajoie, G., Bengio, Y., and Malkin, N. (2024). Amortizing intractable inference in large language models. In *Proceedings of ICLR*. [arXiv:2310.04363](https://arxiv.org/abs/2310.04363).

<a id="ref-hubert-2021"></a>

Hubert, T., Schrittwieser, J., Antonoglou, I., Barekatain, M., Schmitt, S., and Silver, D. (2021). Learning and planning in complex action spaces. In *Proceedings of ICML*. [arXiv:2104.06303](https://arxiv.org/abs/2104.06303).

<a id="ref-janner-2019"></a>

Janner, M., Fu, J., Zhang, M., and Levine, S. (2019). When to trust your model: Model-based policy optimization. In *Advances in Neural Information Processing Systems 32*. [arXiv:1906.08253](https://arxiv.org/abs/1906.08253).

<a id="ref-janner-2021"></a>

Janner, M., Li, Q., and Levine, S. (2021). Offline reinforcement learning as one big sequence modeling problem. In *Advances in Neural Information Processing Systems 34*. [arXiv:2106.02039](https://arxiv.org/abs/2106.02039).

<a id="ref-kakade-2001"></a>

Kakade, S. M. (2001). A natural policy gradient. In *Advances in Neural Information Processing Systems 14*. [NeurIPS](https://papers.nips.cc/paper/2001/hash/4b86abe48d358ecf194c56c69108433e-Abstract.html).

<a id="ref-kakade-2002"></a>

Kakade, S. M., and Langford, J. (2002). Approximately optimal approximate reinforcement learning. In *Proceedings of ICML*.

<a id="ref-kalashnikov-2018"></a>

Kalashnikov, D., et al. (2018). QT-Opt: Scalable deep reinforcement learning for vision-based robotic manipulation. In *Proceedings of the Conference on Robot Learning (CoRL)*. [arXiv:1806.10293](https://arxiv.org/abs/1806.10293).

<a id="ref-kazemnejad-2024"></a>

Kazemnejad, A., Aghajohari, M., Portelance, E., Sordoni, A., Reddy, S., Courville, A., and Le Roux, N. (2025). VinePPO: Refining credit assignment in RL training of LLMs. In *Proceedings of ICML*. [arXiv:2410.01679](https://arxiv.org/abs/2410.01679).

<a id="ref-kearns-2002"></a>

Kearns, M., and Singh, S. (2002). Near-optimal reinforcement learning in polynomial time. *Machine Learning*, 49(2–3), 209–232. [doi:10.1023/A:1017984413808](https://doi.org/10.1023/A:1017984413808).

<a id="ref-kidambi-2020"></a>

Kidambi, R., Rajeswaran, A., Netrapalli, P., and Joachims, T. (2020). MOReL: Model-based offline reinforcement learning. In *Advances in Neural Information Processing Systems 33*. [arXiv:2005.05951](https://arxiv.org/abs/2005.05951).

<a id="ref-kimi-2025"></a>

Kimi Team (2025). Kimi k1.5: Scaling reinforcement learning with LLMs. [arXiv:2501.12599](https://arxiv.org/abs/2501.12599). Preprint.

<a id="ref-kocsis-2006"></a>

Kocsis, L., and Szepesvári, C. (2006). Bandit based Monte-Carlo planning. In *Machine Learning: ECML 2006*. [doi:10.1007/11871842_29](https://doi.org/10.1007/11871842_29).

<a id="ref-konda-2000"></a>

Konda, V. R., and Tsitsiklis, J. N. (2000). Actor-critic algorithms. In *Advances in Neural Information Processing Systems 12*. [NeurIPS](https://papers.nips.cc/paper/1999/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html).

<a id="ref-kool-2019"></a>

Kool, W., van Hoof, H., and Welling, M. (2019). Buy 4 REINFORCE samples, get a baseline for free! In *ICLR 2019 Workshop on Deep Reinforcement Learning Meets Structured Prediction*. [OpenReview](https://openreview.net/forum?id=r1lgTGL5DE).

<a id="ref-kostrikov-2021-iql"></a>

Kostrikov, I., Nair, A., and Levine, S. (2022). Offline reinforcement learning with implicit Q-learning. In *Proceedings of ICLR*. [arXiv:2110.06169](https://arxiv.org/abs/2110.06169).

<a id="ref-kumar-2019-bear"></a>

Kumar, A., Fu, J., Tucker, G., and Levine, S. (2019). Stabilizing off-policy Q-learning via bootstrapping error reduction. In *Advances in Neural Information Processing Systems 32*. [arXiv:1906.00949](https://arxiv.org/abs/1906.00949).

<a id="ref-kumar-2020-cql"></a>

Kumar, A., Zhou, A., Tucker, G., and Levine, S. (2020). Conservative Q-learning for offline reinforcement learning. In *Advances in Neural Information Processing Systems 33*. [arXiv:2006.04779](https://arxiv.org/abs/2006.04779).

<a id="ref-lambert-2024"></a>

Lambert, N., et al. (2025). Tülu 3: Pushing frontiers in open language model post-training. In *Proceedings of COLM*. [arXiv:2411.15124](https://arxiv.org/abs/2411.15124).

<a id="ref-lan-2023"></a>

Lan, G. (2023). Policy mirror descent for reinforcement learning: Linear convergence, new sampling complexity, and generalized problem classes. *Mathematical Programming*, 198(1), 1059–1106. [arXiv:2102.00135](https://arxiv.org/abs/2102.00135).

<a id="ref-lee-2024-rlaif"></a>

Lee, H., et al. (2024). RLAIF vs. RLHF: Scaling reinforcement learning from human feedback with AI feedback. In *Proceedings of ICML*. [arXiv:2309.00267](https://arxiv.org/abs/2309.00267).

<a id="ref-levine-2020"></a>

Levine, S., Kumar, A., Tucker, G., and Fu, J. (2020). Offline reinforcement learning: Tutorial, review, and perspectives on open problems. [arXiv:2005.01643](https://arxiv.org/abs/2005.01643). Preprint.

<a id="ref-li-2025-qc"></a>

Li, Q., Zhou, Z., and Levine, S. (2025). Reinforcement learning with action chunking. In *Advances in Neural Information Processing Systems 38*. [arXiv:2507.07969](https://arxiv.org/abs/2507.07969).

<a id="ref-li-2026-dqc"></a>

Li, Q., Park, S., and Levine, S. (2026). Decoupled Q-chunking. In *Proceedings of ICLR*. [arXiv:2512.10926](https://arxiv.org/abs/2512.10926).

<a id="ref-lightman-2023"></a>

Lightman, H., et al. (2024). Let's verify step by step. In *Proceedings of ICLR*. [arXiv:2305.20050](https://arxiv.org/abs/2305.20050).

<a id="ref-lillicrap-2016"></a>

Lillicrap, T. P., Hunt, J. J., Pritzel, A., Heess, N., Erez, T., Tassa, Y., Silver, D., and Wierstra, D. (2016). Continuous control with deep reinforcement learning. In *Proceedings of ICLR*. [arXiv:1509.02971](https://arxiv.org/abs/1509.02971).

<a id="ref-lin-1992"></a>

Lin, L.-J. (1992). Self-improving reactive agents based on reinforcement learning, planning and teaching. *Machine Learning*, 8(3–4), 293–321. [doi:10.1007/BF00992699](https://doi.org/10.1007/BF00992699).

<a id="ref-lipman-2023"></a>

Lipman, Y., Chen, R. T. Q., Ben-Hamu, H., Nickel, M., and Le, M. (2023). Flow matching for generative modeling. In *Proceedings of ICLR*. [arXiv:2210.02747](https://arxiv.org/abs/2210.02747).

<a id="ref-liu-2025-prorl"></a>

Liu, M., Diao, S., Lu, X., Hu, J., Dong, X., Choi, Y., Kautz, J., and Dong, Y. (2025a). ProRL: Prolonged reinforcement learning expands reasoning boundaries in large language models. In *Advances in Neural Information Processing Systems 38*. [arXiv:2505.24864](https://arxiv.org/abs/2505.24864).

<a id="ref-liu-2025-drgrpo"></a>

Liu, Z., Chen, C., Li, W., Qi, P., Pang, T., Du, C., Lee, W. S., and Lin, M. (2025b). Understanding R1-Zero-like training: A critical perspective. In *Proceedings of COLM*. [arXiv:2503.20783](https://arxiv.org/abs/2503.20783).

<a id="ref-lyu-2026-flow-vla"></a>

Lyu, M., Sun, Y., Lin, E., Li, H., Chen, R., Zhao, F., and Zeng, Y. (2026). Reinforcement fine-tuning of flow-matching policies for vision-language-action models. In *Proceedings of ICRA*. [arXiv:2510.09976](https://arxiv.org/abs/2510.09976).

<a id="ref-ma-2025-dpmd"></a>

Ma, H., Chen, T., Wang, K., Li, N., and Dai, B. (2025). Efficient online reinforcement learning for diffusion policy. In *Proceedings of ICML*. [arXiv:2502.00361](https://arxiv.org/abs/2502.00361).

<a id="ref-malkin-2022"></a>

Malkin, N., Jain, M., Bengio, E., Sun, C., and Bengio, Y. (2022). Trajectory balance: Improved credit assignment in GFlowNets. In *Advances in Neural Information Processing Systems 35*. [arXiv:2201.13259](https://arxiv.org/abs/2201.13259).

<a id="ref-malkin-2023"></a>

Malkin, N., Lahlou, S., Deleu, T., Ji, X., Hu, E., Everett, K., Zhang, D., and Bengio, Y. (2023). GFlowNets and variational inference. In *Proceedings of ICLR*. [arXiv:2210.00580](https://arxiv.org/abs/2210.00580).

<a id="ref-mcallister-2026-fpo"></a>

McAllister, D., Ge, S., Yi, B., Kim, C. M., Weber, E., Choi, H., Feng, H., and Kanazawa, A. (2026). Flow matching policy gradients. In *Proceedings of ICLR*. [arXiv:2507.21053](https://arxiv.org/abs/2507.21053).

<a id="ref-meng-2024"></a>

Meng, Y., Xia, M., and Chen, D. (2024). SimPO: Simple preference optimization with a reference-free reward. In *Advances in Neural Information Processing Systems 37*. [arXiv:2405.14734](https://arxiv.org/abs/2405.14734).

<a id="ref-minimax-2025"></a>

MiniMax (2025). MiniMax-M1: Scaling test-time compute efficiently with lightning attention. [arXiv:2506.13585](https://arxiv.org/abs/2506.13585). Preprint.

<a id="ref-mnih-2013"></a>

Mnih, V., Kavukcuoglu, K., Silver, D., Graves, A., Antonoglou, I., Wierstra, D., and Riedmiller, M. (2013). Playing Atari with deep reinforcement learning. In *NIPS 2013 Deep Learning Workshop*. [arXiv:1312.5602](https://arxiv.org/abs/1312.5602).

<a id="ref-mnih-2015"></a>

Mnih, V., et al. (2015). Human-level control through deep reinforcement learning. *Nature*, 518(7540), 529–533. [doi:10.1038/nature14236](https://doi.org/10.1038/nature14236).

<a id="ref-mnih-2016"></a>

Mnih, V., Badia, A. P., Mirza, M., Graves, A., Lillicrap, T. P., Harley, T., Silver, D., and Kavukcuoglu, K. (2016). Asynchronous methods for deep reinforcement learning. In *Proceedings of ICML*. [arXiv:1602.01783](https://arxiv.org/abs/1602.01783).

<a id="ref-munos-2016"></a>

Munos, R., Stepleton, T., Harutyunyan, A., and Bellemare, M. G. (2016). Safe and efficient off-policy reinforcement learning. In *Advances in Neural Information Processing Systems 29*. [arXiv:1606.02647](https://arxiv.org/abs/1606.02647).

<a id="ref-ng-1999"></a>

Ng, A. Y., Harada, D., and Russell, S. (1999). Policy invariance under reward transformations: Theory and application to reward shaping. In *Proceedings of ICML*.

<a id="ref-niu-2024"></a>

Niu, P., Wu, S., Fan, M., and Qian, X. (2024). GFlowNet training by policy gradients. In *Proceedings of ICML*. [arXiv:2408.05885](https://arxiv.org/abs/2408.05885).

<a id="ref-osband-2016"></a>

Osband, I., Blundell, C., Pritzel, A., and Van Roy, B. (2016). Deep exploration via bootstrapped DQN. In *Advances in Neural Information Processing Systems 29*. [arXiv:1602.04621](https://arxiv.org/abs/1602.04621).

<a id="ref-ouyang-2022"></a>

Ouyang, L., et al. (2022). Training language models to follow instructions with human feedback. In *Advances in Neural Information Processing Systems 35*. [arXiv:2203.02155](https://arxiv.org/abs/2203.02155).

<a id="ref-pal-2024"></a>

Pal, A., Karkhanis, D., Dooley, S., Roberts, M., Naidu, S., and White, C. (2024). Smaug: Fixing failure modes of preference optimisation with DPO-Positive. [arXiv:2402.13228](https://arxiv.org/abs/2402.13228). Preprint.

<a id="ref-pan-2023"></a>

Pan, L., Malkin, N., Zhang, D., and Bengio, Y. (2023). Better training of GFlowNets with local credit and incomplete trajectories. In *Proceedings of ICML*. [arXiv:2302.01687](https://arxiv.org/abs/2302.01687).

<a id="ref-park-2024"></a>

Park, S., Frans, K., Levine, S., and Kumar, A. (2024). Is value learning really the main bottleneck in offline RL? In *Advances in Neural Information Processing Systems 37*. [arXiv:2406.09329](https://arxiv.org/abs/2406.09329).

<a id="ref-park-2025-fql"></a>

Park, S., Li, Q., and Levine, S. (2025). Flow Q-learning. In *Proceedings of ICML*. [arXiv:2502.02538](https://arxiv.org/abs/2502.02538).

<a id="ref-pathak-2017"></a>

Pathak, D., Agrawal, P., Efros, A. A., and Darrell, T. (2017). Curiosity-driven exploration by self-supervised prediction. In *Proceedings of ICML*. [arXiv:1705.05363](https://arxiv.org/abs/1705.05363).

<a id="ref-peng-2019"></a>

Peng, X. B., Kumar, A., Zhang, G., and Levine, S. (2019). Advantage-weighted regression: Simple and scalable off-policy reinforcement learning. [arXiv:1910.00177](https://arxiv.org/abs/1910.00177). Preprint.

<a id="ref-peters-2007"></a>

Peters, J., and Schaal, S. (2007). Reinforcement learning by reward-weighted regression for operational space control. In *Proceedings of ICML*. [doi:10.1145/1273496.1273590](https://doi.org/10.1145/1273496.1273590).

<a id="ref-peters-2010"></a>

Peters, J., Mülling, K., and Altun, Y. (2010). Relative entropy policy search. In *Proceedings of AAAI*. [doi:10.1609/aaai.v24i1.7727](https://doi.org/10.1609/aaai.v24i1.7727).

<a id="ref-psenka-2024"></a>

Psenka, M., Escontrela, A., Abbeel, P., and Ma, Y. (2024). Learning a diffusion model policy from rewards via Q-score matching. In *Proceedings of ICML*. [arXiv:2312.11752](https://arxiv.org/abs/2312.11752).

<a id="ref-rafailov-2023"></a>

Rafailov, R., Sharma, A., Mitchell, E., Ermon, S., Manning, C. D., and Finn, C. (2023). Direct preference optimization: Your language model is secretly a reward model. In *Advances in Neural Information Processing Systems 36*. [arXiv:2305.18290](https://arxiv.org/abs/2305.18290).

<a id="ref-rafailov-2024"></a>

Rafailov, R., Chittepu, Y., Park, R., Sikchi, H., Hejna, J., Knox, W. B., Finn, C., and Niekum, S. (2024). Scaling laws for reward model overoptimization in direct alignment algorithms. In *Advances in Neural Information Processing Systems 37*. [arXiv:2406.02900](https://arxiv.org/abs/2406.02900).

<a id="ref-razin-2025"></a>

Razin, N., Malladi, S., Bhaskar, A., Chen, D., Arora, S., and Hanin, B. (2025). Unintentional unalignment: Likelihood displacement in direct preference optimization. In *Proceedings of ICLR*. [arXiv:2410.08847](https://arxiv.org/abs/2410.08847).

<a id="ref-ren-2025-dppo"></a>

Ren, A. Z., et al. (2025). Diffusion policy policy optimization. In *Proceedings of ICLR*. [arXiv:2409.00588](https://arxiv.org/abs/2409.00588).

<a id="ref-rezende-2015"></a>

Rezende, D. J., and Mohamed, S. (2015). Variational inference with normalizing flows. In *Proceedings of ICML*. [PMLR 37](https://proceedings.mlr.press/v37/rezende15.html).

<a id="ref-riedmiller-2005"></a>

Riedmiller, M. (2005). Neural fitted Q iteration – First experiences with a data efficient neural reinforcement learning method. In *Machine Learning: ECML 2005*. [doi:10.1007/11564096_32](https://doi.org/10.1007/11564096_32).

<a id="ref-rowland-2018"></a>

Rowland, M., Bellemare, M. G., Dabney, W., Munos, R., and Teh, Y. W. (2018). An analysis of categorical distributional reinforcement learning. In *Proceedings of AISTATS*. [arXiv:1802.08163](https://arxiv.org/abs/1802.08163).

<a id="ref-rummery-1994"></a>

Rummery, G. A., and Niranjan, M. (1994). *On-line Q-learning using connectionist systems*. Technical Report CUED/F-INFENG/TR 166. [Report PDF](https://mi.eng.cam.ac.uk/reports/svr-ftp/auto-pdf/rummery_tr166.pdf).

<a id="ref-schrittwieser-2020"></a>

Schrittwieser, J., et al. (2020). Mastering Atari, Go, chess and shogi by planning with a learned model. *Nature*, 588(7839), 604–609. [doi:10.1038/s41586-020-03051-4](https://doi.org/10.1038/s41586-020-03051-4).

<a id="ref-schulman-2015"></a>

Schulman, J., Levine, S., Abbeel, P., Jordan, M. I., and Moritz, P. (2015). Trust region policy optimization. In *Proceedings of ICML*. [PMLR 37](https://proceedings.mlr.press/v37/schulman15.html).

<a id="ref-schulman-2016"></a>

Schulman, J., Moritz, P., Levine, S., Jordan, M. I., and Abbeel, P. (2016). High-dimensional continuous control using generalized advantage estimation. In *Proceedings of ICLR*. [arXiv:1506.02438](https://arxiv.org/abs/1506.02438).

<a id="ref-schulman-2017"></a>

Schulman, J., Wolski, F., Dhariwal, P., Radford, A., and Klimov, O. (2017). Proximal policy optimization algorithms. [arXiv:1707.06347](https://arxiv.org/abs/1707.06347). Preprint.

<a id="ref-schulman-2020-kl"></a>

Schulman, J. (2020). Approximating KL divergence. Blog post. [joschu.net](http://joschu.net/blog/kl-approx.html).

<a id="ref-shao-2024"></a>

Shao, Z., et al. (2024). DeepSeekMath: Pushing the limits of mathematical reasoning in open language models. [arXiv:2402.03300](https://arxiv.org/abs/2402.03300). Preprint.

<a id="ref-sharma-2024"></a>

Sharma, M., et al. (2024). Towards understanding sycophancy in language models. In *Proceedings of ICLR*. [arXiv:2310.13548](https://arxiv.org/abs/2310.13548).

<a id="ref-silver-2014"></a>

Silver, D., Lever, G., Heess, N., Degris, T., Wierstra, D., and Riedmiller, M. (2014). Deterministic policy gradient algorithms. In *Proceedings of ICML*. [PMLR 32](https://proceedings.mlr.press/v32/silver14.html).

<a id="ref-silver-2016"></a>

Silver, D., et al. (2016). Mastering the game of Go with deep neural networks and tree search. *Nature*, 529(7587), 484–489. [doi:10.1038/nature16961](https://doi.org/10.1038/nature16961).

<a id="ref-silver-2017"></a>

Silver, D., et al. (2017). Mastering the game of Go without human knowledge. *Nature*, 550(7676), 354–359. [doi:10.1038/nature24270](https://doi.org/10.1038/nature24270).

<a id="ref-silver-2018"></a>

Silver, D., et al. (2018). A general reinforcement learning algorithm that masters chess, shogi, and Go through self-play. *Science*, 362(6419), 1140–1144. [doi:10.1126/science.aar6404](https://doi.org/10.1126/science.aar6404).

<a id="ref-singh-2000"></a>

Singh, S., Jaakkola, T., Littman, M. L., and Szepesvári, C. (2000). Convergence results for single-step on-policy reinforcement-learning algorithms. *Machine Learning*, 38(3), 287–308. [doi:10.1023/A:1007678930559](https://doi.org/10.1023/A:1007678930559).

<a id="ref-singhal-2024"></a>

Singhal, P., Goyal, T., Xu, J., and Durrett, G. (2024). A long way to go: Investigating length correlations in RLHF. In *Proceedings of COLM*. [arXiv:2310.03716](https://arxiv.org/abs/2310.03716).

<a id="ref-snell-2024"></a>

Snell, C., Lee, J., Xu, K., and Kumar, A. (2025). Scaling LLM test-time compute optimally can be more effective than scaling model parameters. In *Proceedings of ICLR*. [arXiv:2408.03314](https://arxiv.org/abs/2408.03314).

<a id="ref-sutton-1988"></a>

Sutton, R. S. (1988). Learning to predict by the methods of temporal differences. *Machine Learning*, 3(1), 9–44. [doi:10.1007/BF00115009](https://doi.org/10.1007/BF00115009).

<a id="ref-sutton-1991"></a>

Sutton, R. S. (1991). Dyna, an integrated architecture for learning, planning, and reacting. *ACM SIGART Bulletin*, 2(4), 160–163. [doi:10.1145/122344.122377](https://doi.org/10.1145/122344.122377).

<a id="ref-sutton-1999"></a>

Sutton, R. S., Precup, D., and Singh, S. (1999). Between MDPs and semi-MDPs: A framework for temporal abstraction in reinforcement learning. *Artificial Intelligence*, 112(1–2), 181–211. [doi:10.1016/S0004-3702(99)00052-1](https://doi.org/10.1016/S0004-3702(99)00052-1).

<a id="ref-sutton-2000"></a>

Sutton, R. S., McAllester, D., Singh, S., and Mansour, Y. (2000). Policy gradient methods for reinforcement learning with function approximation. In *Advances in Neural Information Processing Systems 12*. [NeurIPS](https://papers.nips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html).

<a id="ref-sutton-2009"></a>

Sutton, R. S., Maei, H. R., Precup, D., Bhatnagar, S., Silver, D., Szepesvári, C., and Wiewiora, E. (2009). Fast gradient-descent methods for temporal-difference learning with linear function approximation. In *Proceedings of ICML*. [doi:10.1145/1553374.1553501](https://doi.org/10.1145/1553374.1553501).

<a id="ref-sutton-2016"></a>

Sutton, R. S., Mahmood, A. R., and White, M. (2016). An emphatic approach to the problem of off-policy temporal-difference learning. *Journal of Machine Learning Research*, 17(73), 1–29. [JMLR](https://jmlr.org/papers/v17/14-488.html).

<a id="ref-sutton-barto-2018"></a>

Sutton, R. S., and Barto, A. G. (2018). *Reinforcement Learning: An Introduction* (2nd ed.). MIT Press. [Publisher](https://mitpress.mit.edu/9780262039246/reinforcement-learning/).

<a id="ref-thrampoulidis-2026"></a>

Thrampoulidis, C., Mahdavi, S., and Deng, W. (2026). Advantage shaping as surrogate reward maximization: Unifying pass@K policy gradients. *Transactions on Machine Learning Research*. [arXiv:2510.23049](https://arxiv.org/abs/2510.23049).

<a id="ref-tiapkin-2024"></a>

Tiapkin, D., Morozov, N., Naumov, A., and Vetrov, D. (2024). Generative flow networks as entropy-regularized RL. In *Proceedings of AISTATS*. [PMLR 238](https://proceedings.mlr.press/v238/tiapkin24a.html); [arXiv:2310.12934](https://arxiv.org/abs/2310.12934).

<a id="ref-tomar-2022"></a>

Tomar, M., Shani, L., Efroni, Y., and Ghavamzadeh, M. (2022). Mirror descent policy optimization. In *Proceedings of ICLR*. [arXiv:2005.09814](https://arxiv.org/abs/2005.09814).

<a id="ref-tsitsiklis-1997"></a>

Tsitsiklis, J. N., and Van Roy, B. (1997). An analysis of temporal-difference learning with function approximation. *IEEE Transactions on Automatic Control*, 42(5), 674–690. [doi:10.1109/9.580874](https://doi.org/10.1109/9.580874).

<a id="ref-van-hasselt-2010"></a>

van Hasselt, H. (2010). Double Q-learning. In *Advances in Neural Information Processing Systems 23*. [NeurIPS](https://papers.nips.cc/paper/2010/hash/091d584fced301b442654dd8c23b3fc9-Abstract.html).

<a id="ref-van-hasselt-2016"></a>

van Hasselt, H., Guez, A., and Silver, D. (2016). Deep reinforcement learning with Double Q-learning. In *Proceedings of AAAI*. [arXiv:1509.06461](https://arxiv.org/abs/1509.06461).

<a id="ref-van-seijen-2016"></a>

van Seijen, H., Mahmood, A. R., Pilarski, P. M., Machado, M. C., and Sutton, R. S. (2016). True online temporal-difference learning. *Journal of Machine Learning Research*, 17(145), 1–40. [JMLR](https://jmlr.org/papers/v17/15-599.html); [arXiv:1512.04087](https://arxiv.org/abs/1512.04087).

<a id="ref-venkatraman-2024"></a>

Venkatraman, S., et al. (2024). Amortizing intractable inference in diffusion models for vision, language, and control. In *Advances in Neural Information Processing Systems 37*. [arXiv:2405.20971](https://arxiv.org/abs/2405.20971).

<a id="ref-wagenmaker-2025-dsrl"></a>

Wagenmaker, A., Zhang, Y., Nakamoto, M., Park, S., Yagoub, W., Nagabandi, A., Gupta, A., and Levine, S. (2025). Steering your diffusion policy with latent space reinforcement learning. In *Proceedings of the Conference on Robot Learning (CoRL)*. [arXiv:2506.15799](https://arxiv.org/abs/2506.15799).

<a id="ref-wang-2023-dql"></a>

Wang, Z., Hunt, J. J., and Zhou, M. (2023a). Diffusion policies as an expressive policy class for offline reinforcement learning. In *Proceedings of ICLR*. [arXiv:2208.06193](https://arxiv.org/abs/2208.06193).

<a id="ref-wang-2023-sc"></a>

Wang, X., Wei, J., Schuurmans, D., Le, Q., Chi, E., Narang, S., Chowdhery, A., and Zhou, D. (2023b). Self-consistency improves chain of thought reasoning in language models. In *Proceedings of ICLR*. [arXiv:2203.11171](https://arxiv.org/abs/2203.11171).

<a id="ref-wang-2024-ms"></a>

Wang, P., et al. (2024). Math-Shepherd: Verify and reinforce LLMs step-by-step without human annotations. In *Proceedings of ACL*. [arXiv:2312.08935](https://arxiv.org/abs/2312.08935).

<a id="ref-wang-2025-oreo"></a>

Wang, H., Hao, S., Dong, H., Zhang, S., Bao, Y., Yang, Z., and Wu, Y. (2025). Offline reinforcement learning for LLM multi-step reasoning. In *Findings of ACL*. [arXiv:2412.16145](https://arxiv.org/abs/2412.16145).

<a id="ref-ward-2019"></a>

Ward, P. N., Smofsky, A., and Bose, A. J. (2019). Improving exploration in soft actor-critic with normalizing flows policies. In *ICML 2019 Workshop on Invertible Neural Networks and Normalizing Flows*. [arXiv:1906.02771](https://arxiv.org/abs/1906.02771).

<a id="ref-watkins-1989"></a>

Watkins, C. J. C. H. (1989). *Learning from delayed rewards*. PhD thesis, University of Cambridge.

<a id="ref-watkins-1992"></a>

Watkins, C. J. C. H., and Dayan, P. (1992). Q-learning. *Machine Learning*, 8(3–4), 279–292. [doi:10.1007/BF00992698](https://doi.org/10.1007/BF00992698).

<a id="ref-williams-1992"></a>

Williams, R. J. (1992). Simple statistical gradient-following algorithms for connectionist reinforcement learning. *Machine Learning*, 8(3–4), 229–256. [doi:10.1007/BF00992696](https://doi.org/10.1007/BF00992696).

<a id="ref-xiao-2022"></a>

Xiao, L. (2022). On the convergence rates of policy gradient methods. *Journal of Machine Learning Research*, 23(282), 1–36. [JMLR](https://jmlr.org/papers/v23/22-0056.html); [arXiv:2201.07443](https://arxiv.org/abs/2201.07443).

<a id="ref-xiong-2024"></a>

Xiong, W., Dong, H., Ye, C., Wang, Z., Zhong, H., Ji, H., Jiang, N., and Zhang, T. (2024). Iterative preference learning from human feedback: Bridging theory and practice for RLHF under KL-constraint. In *Proceedings of ICML*. [arXiv:2312.11456](https://arxiv.org/abs/2312.11456).

<a id="ref-yao-2025"></a>

Yao, F., Liu, L., Zhang, D., Dong, C., Shang, J., and Gao, J. (2025). On the rollout-training mismatch in modern RL systems. In *OPT 2025: 17th Annual Workshop on Optimization for Machine Learning*. [NeurIPS 2025 listing](https://neurips.cc/virtual/2025/124259).

<a id="ref-yao-2026-grpo"></a>

Yao, C., Chen, Y., Sun, Y., Chen, Y., Zhang, W., Pan, X., Li, Y., and Ding, B. (2026). Group-relative REINFORCE is secretly an off-policy algorithm: Demystifying some myths about GRPO and its friends. In *Proceedings of ICLR*. [arXiv:2509.24203](https://arxiv.org/abs/2509.24203).

<a id="ref-yu-2020-mopo"></a>

Yu, T., Thomas, G., Yu, L., Ermon, S., Zou, J., Levine, S., Finn, C., and Ma, T. (2020). MOPO: Model-based offline policy optimization. In *Advances in Neural Information Processing Systems 33*. [arXiv:2005.13239](https://arxiv.org/abs/2005.13239).

<a id="ref-yu-2025-dapo"></a>

Yu, Q., et al. (2025). DAPO: An open-source LLM reinforcement learning system at scale. In *Advances in Neural Information Processing Systems 38*. [arXiv:2503.14476](https://arxiv.org/abs/2503.14476).

<a id="ref-yuan-2025"></a>

Yuan, Y., Chen, F., Jia, Z., Rakhlin, A., and Xie, T. (2025). Trajectory Bellman residual minimization: A simple value-based method for LLM reasoning. In *Advances in Neural Information Processing Systems 38*. [arXiv:2505.15311](https://arxiv.org/abs/2505.15311).

<a id="ref-yue-2025"></a>

Yue, Y., Chen, Z., Lu, R., Zhao, A., Wang, Z., Yue, Y., Song, S., and Huang, G. (2025). Does reinforcement learning really incentivize reasoning capacity in LLMs beyond the base model? In *Advances in Neural Information Processing Systems 38*. [arXiv:2504.13837](https://arxiv.org/abs/2504.13837).

<a id="ref-zelikman-2022"></a>

Zelikman, E., Wu, Y., Mu, J., and Goodman, N. D. (2022). STaR: Bootstrapping reasoning with reasoning. In *Advances in Neural Information Processing Systems 35*. [arXiv:2203.14465](https://arxiv.org/abs/2203.14465).

<a id="ref-zhang-2025-ewfm"></a>

Zhang, S., Zhang, W., and Gu, Q. (2025a). Energy-weighted flow matching for offline reinforcement learning. In *Proceedings of ICLR*. [arXiv:2503.04975](https://arxiv.org/abs/2503.04975).

<a id="ref-zhang-2025-reinflow"></a>

Zhang, T., Yu, C., Su, S., and Wang, Y. (2025b). ReinFlow: Fine-tuning flow matching policy with online reinforcement learning. In *Advances in Neural Information Processing Systems 38*. [arXiv:2505.22094](https://arxiv.org/abs/2505.22094).

<a id="ref-zhao-2023"></a>

Zhao, T. Z., Kumar, V., Levine, S., and Finn, C. (2023). Learning fine-grained bimanual manipulation with low-cost hardware. In *Proceedings of Robotics: Science and Systems*. [doi:10.15607/RSS.2023.XIX.016](https://doi.org/10.15607/RSS.2023.XIX.016).

<a id="ref-zheng-2023-judge"></a>

Zheng, L., et al. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. In *Advances in Neural Information Processing Systems 36 (Datasets and Benchmarks Track)*. [arXiv:2306.05685](https://arxiv.org/abs/2306.05685).

<a id="ref-zheng-2025-gspo"></a>

Zheng, C., et al. (2025). Group sequence policy optimization. [arXiv:2507.18071](https://arxiv.org/abs/2507.18071). Preprint.

<a id="ref-zhou-2025"></a>

Zhou, J. P., Wang, K., Chang, J., Gao, Z., Kallus, N., Weinberger, K. Q., Brantley, K., and Sun, W. (2025). Q♯: Provably optimal distributional RL for LLM post-training. In *Advances in Neural Information Processing Systems 38*. [arXiv:2502.20548](https://arxiv.org/abs/2502.20548).

<a id="ref-zhu-2026"></a>

Zhu, X., et al. (2026). FlowRL: Matching reward distributions for LLM reasoning. In *Proceedings of ICLR*. [arXiv:2509.15207](https://arxiv.org/abs/2509.15207).

<a id="ref-ziebart-2008"></a>

Ziebart, B. D., Maas, A., Bagnell, J. A., and Dey, A. K. (2008). Maximum entropy inverse reinforcement learning. In *Proceedings of AAAI*. [AAAI](https://www.aaai.org/Papers/AAAI/2008/AAAI08-227.pdf).

<a id="ref-zykova-2026"></a>

Zykova-Myzina, A., Gritsaev, T., Tiapkin, D., and Morozov, N. (2026). Proximal policy optimization for amortized discrete sampling. [arXiv:2606.15793](https://arxiv.org/abs/2606.15793). Preprint.

</div>
