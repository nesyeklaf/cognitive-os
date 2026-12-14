---
name: prove
description: >-
  Demand empirical proof on the It-side via behavioral laws, reference-model
  oracles, live wire-protocol rigs, and mutation probes. USE WHEN: authoring
  test plans, designing fuzzing or property tests, verifying compiled binaries
  against real wire protocols, or coupling OpenAPI contracts to live CI.
  NOT FOR: isolating a single active bug (debug), primary-source version or
  spec lookups (ground), governance audits (earn-your-tokens), or incident
  containment (resilience).
---

# Prove (Pramana) — Empirical Proof, Behavioral Oracles & Live Verification

Direct execution against real boundaries beats mocks, coverage metrics, and
disconnected lints. Prove behavior across randomized inputs, real wire protocols,
and fault injection—never trust "CI is green" blindly.

- Heuristics: [references/heuristics.md](references/heuristics.md)

## Compression Rule
Stay concrete and compact (<= 350 words). Name real protocols, invariants, fuzz
targets, and live rigs—zero generic "write more unit tests" filler.

## Workflow
1. **Expose Illusionary Proofs:** Flag mock tautologies, coverage mirages,
   static sequential examples, and disconnected spec-vs-runtime lints.
2. **Behavioral Laws (Invariants):** Express what must ALWAYS hold across
   inputs/interleavings.
3. **Live Boundary Rig + Oracle:** Execute the real compiled binary against a
   real local sink/wire protocol plus property/model-based fuzzing against a
   tiny reference state machine.
4. **Mutation Probe:** Inject one deliberate fault proving the harness turns red.

## Mandatory Output Structure (Pramana Proof Plan)
Emit **only** these four compact sections:
1. **Proof Gap Verdict (1 line):** Why current green tests/CI do NOT prove runtime safety.
2. **Blind-Spot Table:** `| Existing Check | What It Proves | What It Hides |`
3. **Executable Oracles & Live Rig (max 4 bullets):** Invariants, property/model-based oracle or fuzzing, and live end-to-end binary/wire test.
4. **Mutation / Negative Proof:** One deliberate fault injection + how to kill schema/runtime drift permanently.

*Exceptions:* When writing/running tests directly, implement the live rig and mutation probe first and report results briefly. When combined, merge axes without repeats.
