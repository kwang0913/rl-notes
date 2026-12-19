# Prompt for a fresh planning session (paste everything below the line)

How to run it: open a new session in the repository root, switch on plan mode, and paste the text below. Do not give the new session any earlier review report; its only background is `planner_check/DESIGN_DECISIONS.md`.

---

Plan and carry out a review of `reinforcement_learning_foundations_and_evolution.md` (the rendered PDF is next to it). The goal is to decide whether these lecture notes are ready to distribute, or whether they need another revision round, and if so which one.

**What the notes are for.** A professor hands these notes to PhD students after class, and the students must be able to learn reinforcement learning from them alone. The notes are meant to be comprehensive; the professor splits them into lectures, so length by itself is not a defect.

**Read the design file first.** `planner_check/DESIGN_DECISIONS.md` describes how the notes are built and lists the trade-offs the author has already decided. Judge the notes against it.
- Do not propose again something it lists as out of scope, removed, kept on purpose, or accepted.
- If you believe a decision is wrong, put it in a separate group, "challenges to decisions", with your reason.

**Review dimensions.** Read the whole document, not samples; split the work into chunks or delegate it if needed. Check:

1. **Main line and organization.**
   - Does the chain of bottlenecks carry a reader from Chapter 1 to Chapter 9 without a gap or a detour?
   - Is each topic in the part where it belongs?
   - Is Chapter 8 a clear development of the generic step, Eq. (8.1)?
   - Are the extensions truly optional, and are their dependencies stated?
2. **Consistency within chapters.** Every chapter and extension should follow the same frame as the others: opener, guide box, algorithm cards and boxes, Theory blocks, the running Examples A and B, Key takeaways, and Further reading. In particular:
   - Is every guide-box question answered in the text?
   - Is every prerequisite actually used, and is every section the text uses listed?
   - Is any Key takeaway stronger than the text supports?
3. **Connections across sections.**
   - Is each idea stated in full once, with brief linked pointers elsewhere?
   - Report connections that the notes still miss, where two passages rest on the same idea, identity, or failure mode but never point to each other. Verify by search that the link is really absent before reporting it.
   - Report restatements that repeat an idea in full instead of pointing to it.
4. **Main-line focus.** Flag content that serves no part of the argument. This includes comparisons with other fields that are there only for color, publication history, benchmark anecdotes, name-dropping of variants that are not used later, and over-detailed asides.
   - Comparisons that describe the mechanism of a method are content, not asides, and should stay.
5. **First-time reader.** Read as a capable PhD student who is new to reinforcement learning. Report:
   - a term or symbol used before it is defined;
   - a step that cannot be followed;
   - missing motivation or intuition;
   - an abrupt transition;
   - an overloaded paragraph;
   - an ambiguous reference ("this", "above").
6. **Mathematics.**
   - Re-derive any claim that looks doubtful, and report any error.
   - Check that every claim is exactly as strong as its proof or citation, with the conditions it needs stated.
   - Check that notation is consistent with "Notation at a glance" and Appendix A, and that overloaded symbols are listed there.
   - Check that the typesetting is clean: inline versus display math, aligned derivations, and equations that fit the page.
7. **Figures, tables, and lineage.**
   - Every number, label, and arrow agrees with the text.
   - Captions say what to look at.
   - The lineage figures follow their stated rules.
8. **External claims and references.** Results from papers are stated as the authors' claims and are no stronger than the source. Reference entries are consistent in format.
9. **Layout.** Look at rendered PDF pages for:
   - blank gaps;
   - split tables;
   - unreadable diagrams;
   - math that overflows or fails to render.

**Rules for findings.**
- Locate each one: the section and a short quotation.
- Propose a concrete change: the exact new text for small fixes, and a clear plan for larger ones.
- Say why it matters to the reader.
- Do not edit the notes.

**Deliverable.** Write `planner_check/REVIEW_REPORT.md` with these parts:

1. **Verdict.** One paragraph: is a major revision needed, yes or no.
   - *Major* means any of: a change to the Part or chapter structure; moving or rewriting whole sections; adding or removing a substantial topic; a mathematical error; or a main line that a reader would get lost in.
   - *Minor* means a local fix: wording, a missing or wrong link, a short clarification, a notation or layout glitch.
2. **Checks per dimension.** For each of dimensions 1–9: met, partly met, or not met, with evidence.
3. **Findings**, in three groups: Major, Minor, and Challenges to decisions. Rank each group by importance.
4. **What works well**, to be preserved.

If you have questions about scope or depth, ask me before you start.
