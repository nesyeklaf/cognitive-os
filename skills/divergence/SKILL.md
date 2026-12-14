---
name: divergence
description: >-
  Deliberately widen the solution space before committing to one framing or
  plan. Produce 3 to 4 genuinely orthogonal directions across code, docs, ops,
  strategy, or product, each stating its mechanism, broken assumption, sharpest
  risk, and cheapest test, then hand off into convergence. USE WHEN: the first
  framing feels boxed in, a problem has multiple fundamentally different paths,
  or you want real options before shrinking scope. NOT FOR: shrinking scope or
  executing (convergence), hunting one high-risk breakthrough leap (move-37),
  or auditing an existing claim (stress-test).
---

# Divergence

Deliberately open the solution space before anyone commits to one framing or build plan. Works across software architecture, product decisions, documentation, operations, and strategy when the initial framing feels narrow or premature.

## Core rules

1. **Generate orthogonal axes, not variations.** Three sizes of the same idea or swapping library A for library B fails the bar. Each direction must attack a different bottleneck, ownership boundary, or underlying assumption.
2. **Include at least one non-obvious framing.** Always include at least one direction that deletes, inverts, or bypasses the assumed artifact (change the workflow, shift the boundary, or solve it outside code).
3. **Stay concrete.** Name the real mechanism in plain words rather than abstract slogans. Keep each option short enough to compare side by side.
4. **Do not build during divergence.** Opening options and executing are separate modes. Hand the chosen direction into [convergence](../convergence/SKILL.md) to cut scope before editing anything.

## Output

Start with one line naming the **assumed framing** in the prompt that you are breaking open.

Present **3 to 4 orthogonal directions**. Give every direction the same four fields:

- **Mechanism:** How this direction actually solves the problem.
- **Assumption broken:** Which default constraint or belief from the prompt it drops.
- **Sharpest risk:** The main way this direction fails in practice.
- **Cheapest test:** The smallest empirical probe (under an hour or a single experiment) that confirms or kills it.

End with a **Recommendation and handoff**: name the strongest 1 to 2 candidates, explain why in one sentence, and ask which direction to pass into [convergence](../convergence/SKILL.md) to lock Floor 0 or Floor 1.
