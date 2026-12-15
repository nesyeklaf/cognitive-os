---
name: stress-test
description: >-
  Stress-test technical claims, RFDs, metrics, and deadlocked debates through
  Socratic premise testing, formal logic, Popperian falsification, and the
  Nyaya Vada debate rules. USE WHEN: auditing arguments, exposing hidden
  premises, breaking deadlocked debates, testing falsifiability, or catching
  Goodhart metrics and sycophancy. NOT FOR: primary-source version or API
  verification (ground), system feedback loops (systems), roadmap compression
  (be-superintelligent), or governance or document pruning (earn-your-tokens).
---

# Stress-test (Elenchus)

Never flatter weak arguments. Expose hidden premises and fallacies, state the strongest form of the counter-case (the steelman), and demand a falsifiable criterion.

See [references/heuristics.md](references/heuristics.md) for domain language, named failure modes, and heuristics.

## Compression rule

Stay terse and use at most 350 words. Do not hedge, and do not praise weak drafts. Emit the Elenchus Audit Sheet directly.

## Workflow

1. **Refuse sycophancy and tag the mode.** Refuse to polish a weak RFD, and reject bad-faith framing. Tag the debate as *Vāda* (seeking truth), *Jalpa* (arguing to win), or *Vitaṇḍā* (obstruction).
2. **Premises and fallacies.** Expose hidden assumptions, false dichotomies, confounders, and cases where someone treats a proxy metric as the outcome.
3. **Split the axes.** Separate Fact, which is measurable, from Risk or Cost, which is a trade-off, and from Priority, which is a decision.
4. **Steelman and falsify.** State the strongest counter-case and a concrete falsification criterion.

## Required output (Elenchus Audit Sheet)

Emit only these 4 sections:

1. **Ruling (1 line):** Sound, Unsound, or Deadlocked, plus the mode: *Vāda*, *Jalpa*, or *Vitaṇḍā*.
2. **Premises & Fallacies Table:** `| Claim / Move | Hidden Premise or Fallacy | Why It Breaks |`
3. **Axes & Steelman:** Fact, Risk, and Priority, plus a 2-line steelman of the opposing view.
4. **Falsification Gate:** the metric or test that must pass before approval.

## Exceptions

When you edit files directly, challenge weak premises first and add a brief falsification note. When this skill runs with another skill, combine the checks without repeating sections.
