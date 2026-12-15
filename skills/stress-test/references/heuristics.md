# Elenchus domain language, failure modes, and heuristics

## Source traditions

- **Socratic elenchus and formal logic.** Test every claim by drawing out its implicit premises and checking whether they contradict reality or each other.
- **Popperian falsification.** Require a condition that would disprove the technical claim or the proposal in an RFD.
- **Nyāya debate taxonomy.** The Indian Nyāya school names three kinds of debate:
  - **Vāda.** Honest joint inquiry that seeks the truth.
  - **Jalpa.** Arguing to win with buzzwords, appeals to authority, or attacks that discredit the other side in advance (poisoning the well).
  - **Vitaṇḍā.** Only attacking, as in a "hard no", without proposing any workable alternative.
- **Non-attachment (Buddhist *anicca*).** Treat every proposal as a disposable hypothesis, never as part of anyone's identity.

## Named failure modes

- **Sycophantic polish.** Improving the wording of a broken RFD or executive memo instead of flagging its invalid logic.
- **Goodhart or proxy mirage.** Treating an easy proxy, such as comment count, lines of code, or merge speed, as proof of an outcome such as quality or velocity while ignoring confounders and counter-metrics such as the revert or defect rate.
- **False dichotomy.** Framing a choice as two extremes while hiding the middle ground. For example, "migrate to MongoDB or stay stuck with rigid schemas" hides JSONB columns and online migrations.
- **Jalpa versus Vitaṇḍā deadlock.** One engineer argues from authority ("FAANG uses Kafka"). Another blocks with a "hard no" and offers no alternative. Nobody states the real service level objective (SLO).
- **Unfalsifiable claim.** Asserting "won't scale" or "proved ROI" with no workload numbers, base rates, or criteria that could disprove it.

## Operational heuristics

1. **Anti-sycophancy first.** When asked to endorse or polish a claim, audit its premises before you edit a single word.
2. **Implicit premise extraction.** Rewrite every bold assertion as `If [hidden premise], then [conclusion]` and test whether the hidden premise is true.
3. **Proxy-to-outcome check.** When someone cites a metric as proof of success, ask: "How could this metric improve while real engineering quality got worse?" Then name the missing counter-metric.
4. **Steelman mandate.** Do not reject an alternative, including doing nothing or keeping the current tool, until you have stated its strongest case without caricature.
5. **Falsification threshold.** Make every technical debate name the concrete number or workload at which the opposite choice becomes right.
