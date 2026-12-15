---
name: divergence
description: >-
  Widen the solution space before committing to one framing or plan. Produce 3
  or 4 orthogonal directions across code, documentation, operations, strategy, or
  product. Each states its mechanism, broken assumption, sharpest risk, and
  cheapest test, and the chosen one goes on to convergence. USE WHEN: the first
  framing feels too narrow, a problem has several different paths, or you want
  real options before shrinking scope. NOT FOR: shrinking scope or executing
  (convergence), hunting one high-risk breakthrough (move-37), or auditing an
  existing claim (stress-test).
---

# Divergence

Compare alternatives before committing to a plan for software architecture, product decisions, documentation, operations or strategy.

## Core rules

1. **Make directions orthogonal.** Each direction attacks a different bottleneck, ownership boundary, or underlying assumption. Three sizes of the same idea do not count, and neither does swapping library A for library B.
2. **Include at least one non-obvious framing.** At least one direction deletes, inverts, or bypasses the assumed artifact. For example, it changes the workflow, moves the boundary, or solves the problem outside code.
3. **Stay concrete.** Name the real mechanism in plain words, not slogans. Keep each option short enough to compare side by side.
4. **Do not build during divergence.** Opening options and executing are separate steps. Pass the chosen direction to [convergence](../convergence/SKILL.md) to cut scope before anyone edits anything.

## Output

Start with one line that names the assumed framing in the prompt that you are questioning.

Present 3 or 4 orthogonal directions, each with the same four fields:

- **Mechanism:** how this direction solves the problem.
- **Assumption broken:** which default constraint or belief from the prompt it drops.
- **Sharpest risk:** the main way this direction fails in practice.
- **Cheapest test:** the smallest empirical probe that confirms or rules it out, taking under an hour or a single experiment.

End with a **Recommendation and handoff** block. Name the strongest one or two candidates and explain the choice in one sentence. Then ask which direction to pass to [convergence](../convergence/SKILL.md) to settle on Floor 0 or Floor 1.
