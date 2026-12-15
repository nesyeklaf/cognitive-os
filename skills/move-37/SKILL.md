---
name: move-37
description: >
  Identify the problem behind a proposed solution. Exclude the obvious
  answers and search in five directions for a Move 37 that beats the best
  conventional solution. Wait for the user to choose before acting.
  USE WHEN: /move-37, "give me a Move 37",
  "reframe this problem", "what am I missing", "unconventional approaches". NOT
  FOR: routine edits, formatting, or settled architectures.
---

# Move 37

Named after AlphaGo's 37th move against Lee Sedol. By AlphaGo's own model of
human play, a human would pick that move with a probability below 1 in 10,000.
It changed the course of the game, and AlphaGo won. AlphaGo did not "think
creatively" in one pass. It had a policy prior, a model of which moves humans
would likely play. It searched orthogonal branches outside that prior and used
a value function to keep only moves that won. This skill copies that process
before you write a line of code.

## Input

The problem or proposed task is whatever follows `/move-37`. If nothing follows,
use the user's most recent request in this conversation. If there is none, ask
for the problem in one line and stop.

In a codebase or project, first take a short look at the relevant files, so
every move you propose rests on what exists.

## Calibration check for a Direct-Move trap

Before searching for novelty, check whether the request is a **Direct-Move
trap**. A Direct-Move trap is a concrete bug fix, a standard security or
compliance flag, or a mandatory external protocol contract where the
conventional fix is already tiny, deterministic, and close to optimal.
Examples include escaping rules in a protocol specification (RFC), cookie
flags and webhook signature verification.

If it **is** a Direct-Move trap:
- State the real problem and why the conventional fix beats the alternatives.
- Name one short upstream check, for example a lint rule, a library swap, or a
  regression test, so the class of bug does not come back.
- Say plainly that you will not invent a contrived Move 37, recommend the
  Direct Move, and stop for confirmation.

## Steps for problems that are not a trap

### 1. Separate the real problem from the proposed implementation

In two or three sentences, state the **underlying outcome** and its measurable
pain without mentioning the user's proposed mechanism.

### 2. Name assumptions and ban the high-prior set

- **Hidden assumptions, two or three.** Name the unspoken constraints built
  into the framing, such as timing, ownership, data model, trust boundary, or
  who does the work.
- **Banned from Move 37, the high-prior set.** List the three or four obvious
  answers to this problem that a senior engineer or the top Hacker News
  comment would give. Include standard best-practice alternatives as well as
  the user's idea. Move 37 may not be any of these or a thin reskin of one.

### 3. Orthogonal search and adversarial kill log

Before picking Move 37, write **one concrete candidate for each** of the five
structural axes. Then kill the weak ones strictly. Keep each entry to one or
two lines in the form `Axis -> Candidate -> Verdict`:

1. **Binding time & phase shift.** Move work to a different stage of the
   lifecycle: compile time, write time, ingest time, deploy time, or a later
   audit instead of runtime, or the reverse.
2. **Representation & substrate swap.** Change the data structure, file format,
   or execution platform so the hard problem disappears as a side effect. For
   example, turn a live service into a static artifact, a UI into a file or URL
   you can diff, or a query into a pre-shaped log or a local engine.
3. **Agency & control-flow inversion.** Flip *who* starts the action, *who*
   holds state, or *which direction* authority or data flows. For example:
   pull versus push, client versus server, optimistic with a receipt versus a
   pessimistic gate, or a capability the consumer pulls versus central config.
4. **Contract & boundary dissolution.** Change the product rule, the
   service-level agreement (SLA), or the interface boundary so the expensive
   requirement stops existing, instead of engineering around it.
5. **Asymmetric mechanism / cross-domain transplant.** Borrow a proven
   mechanism from another field, such as compilers, double-entry accounting
   ledgers, game engines, epidemiology, aviation checklists, differential
   shadow replay, capability tokens, or formal and property-based proofs.

Apply these kill rules strictly:
- **Cliché kill.** Kill anything in the banned set, any generic "put an LLM /
  AI agent in the loop," and any buzzword rewrite such as event sourcing,
  microservices, or conflict-free replicated data types (CRDTs), unless it
  removes complexity in a way nothing else does.
- **Leverage kill.** Kill anything that does not beat the Direct Move by a step
  change, for example deleting a whole subsystem, removing an entire class of
  failure, or changing cost, latency, or effort by about 10x.
- **Grounding kill.** Kill anything vague, science fiction, impossible to test
  in a day or less, or dressed in borrowed jargon or pseudo-math that does not
  fit the mechanism.

Promote the strongest survivor to **Move 37**.

### 4. Present the three moves

1. **The Direct Move (Baseline).** The cleanest, strongest version of the
   conventional approach. It sets the reference point, so any novelty has to
   beat it.
2. **The Upstream / Elimination Move.** Dissolve the problem by fixing a cause
   upstream or deleting a layer.
3. **Move 37 (The Low-Prior, High-Leverage Move).** The best remaining alternative from
   Step 3. An experienced practitioner should find it surprising, and it
   should hold up as soon as you explain it.

For each move, include:
- **Core move.** The concrete mechanism. Name real files, protocols, data
  shapes, or workflows; vague descriptions do not count.
- **Assumption it breaks.** For moves 2 and 3 only, the specific default it
  rejects.
- **Why it beats the baseline.** The exact structural advantage it gives.
- **Sharpest failure mode.** The most realistic way it breaks or backfires.
- **First cheap test, one day or less.** One falsifiable check or spike that
  validates the move before you commit to it.

### 5. Recommend and stop

In two or three sentences, recommend which move, or which hybrid, you would
pick and why. If the Direct Move or the Upstream Move wins, say so.

Stop there. Ask which move the user wants to pursue; do not write code or start
executing until they choose.
