---
name: lifecycle
description: >-
  Use when explicitly invoked ($lifecycle) to locate a project artifact,
  assess where a product, change or task stands, challenge timing and name
  the next decision. Read-only except for separately authorized local index
  edits in $lifecycle setup. Not for selecting skills, delivering the work
  or certifying readiness.
---

# Lifecycle

Answer the decision behind "Where are we?" A running product can have an
unproven feature and a nearly finished experiment. Do not assign one phase
to all three.

## Choose the mode

- **Setup:** only on an explicit `$lifecycle setup` invocation (including
  equivalent `/lifecycle setup` or `/skill:lifecycle setup` commands).
  Follow the [artifact guide](references/artifacts.md) to agree on this
  repository's index and preview its entry points. Only a separate, explicit
  instruction to apply that preview permits local index and entry edits.
  Never write externally. Stop after setup.
- **Lookup or orientation:** read-only. When locating an artifact or
  evidence, use the guide's lookup rules and the project's own index.
  For “Where does this go?” give the route or unresolved choice and stop.
  Otherwise use the relevant sources below. Do not require setup.

## Orient

1. Name the subject and proposed action. Distinguish the **product** in use,
   the **change** under consideration and the **current work** being done.
   Separate concurrent changes. Do not invent context to fill a level.
2. Start with the user's account. Inspect only relevant, permitted sources
   when available. Attribute claims to the account or cite a short source
   locator. Check what each source covers: revision, environment, audience
   and time. A decision states intent, a test covers particular behavior,
   a deployment places a version, and observation tells you about outcomes.
   None substitutes for the others. Preserve the details already supplied:
   a named audience is not proof of need, and a known constraint is not
   a complete requirement.
3. Use the [decision map](references/map.md) to match the question to a
   decision, not a document name or the highest numbered activity. Distinguish
   supported facts, assumptions, open questions and conflicting accounts.
   Keep both sides of a conflict visible. Missing access is not evidence
   of missing work. If the only signal is a status label, say the stage is
   unknown rather than guessing.

## Challenge the direction

Ask: **Would settling this uncertainty change what we should do next?**

- **Too early:** name the assumption, the consequence if wrong, and the
  cheapest observation that would distinguish the alternatives. Revisit
  only the affected decision. An experiment can proceed while a larger
  commitment waits.
- **Too long:** if further planning cannot distinguish the options and
  a bounded, reversible trial can, recommend the trial. Say what result
  would change the decision.
- **On course:** say why the proposed action fits. Do not manufacture a
  warning, a missing document or an approval. Respect actual project rules.

Prioritize ongoing harm, then uncertainties that could invalidate an
expensive or irreversible step. Show independent work that can continue
when relevant. If the answer hinges on information you cannot inspect,
ask one question that separates the next actions. Do not infer intent from
identifiers or the internal cause from a symptom. When the evidence shows a
broken rule, name the violation. Treat possible causes as hypotheses and
suggest a check that distinguishes them before proposing a fix.

## Navigate, then stop

Lead with a concrete recommendation or the deciding question. Give the
relevant stage numbers and names, the strongest evidence and its limit,
and one next check with an observable result. Use the user's language.
For a **full map**, show all 14 decisions under the four groups for the
requested subject. Mark unassessed decisions unknown; distinguish these
from decisions shown to be irrelevant. No completion percentages.

The map's skill names are suggestions, not dependencies. Recommend at most
one available skill if it helps with the next decision; otherwise describe
the action in plain language. In orientation and lookup, never execute the
next step, change records or create a tracker. In every mode, never invoke
another skill or grant permission.

**Example.** "The new captions are installed. Can we close the accessibility
work?" Installation supports **11 · Release & Deployment** for that build.
It does not show that viewers can follow the video. For **10 · Verification
& Validation**, check a representative clip with viewers who rely on
captions. If speaker changes are unclear, revisit **05 · Product & Feature
Design** rather than repeating the deployment.
