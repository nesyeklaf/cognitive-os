---
name: prove
description: >-
  Verify runtime behavior on the It side with
  behavioral laws, reference-model oracles, live wire-protocol test rigs, and
  mutation probes. USE WHEN: authoring test plans, designing fuzzing or
  property tests, verifying compiled binaries against real wire protocols, or
  coupling OpenAPI contracts to live CI. NOT FOR: isolating a single active
  bug (debug), primary-source version or specification lookups (ground), governance
  audits (earn-your-tokens), or incident containment (resilience).
---

# Prove (Pramana)

Mocks, coverage reports and static checks alone cannot prove how a system behaves at runtime. Prove behavior with randomized inputs, real wire protocols, and fault injection. Do not accept a passing CI run as proof by itself.

See [references/heuristics.md](references/heuristics.md) for named failure modes and heuristics.

## Compression rule

Stay concrete and use at most 350 words. Name real protocols, invariants, fuzz targets, and live rigs. Write no generic filler such as "write more unit tests".

## Workflow

1. **Expose false proofs.** Flag mock tautologies, coverage mirages, static sequential examples, and disconnected specification lints that never check the runtime.
2. **Write behavioral laws.** State the invariants that must always hold across all inputs and interleavings.
3. **Build a live boundary rig and an oracle.** Run the compiled binary against a local receiver over the actual wire protocol. Add property-based or model-based fuzzing against a tiny reference state machine.
4. **Run a mutation probe.** Inject one deliberate fault and confirm that the tests fail.

## Required output (Pramana Proof Plan)

Emit only these four compact sections:

1. **Proof Gap Verdict (1 line):** why the passing tests and CI checks do not prove runtime safety.
2. **Blind-Spot Table:** `| Existing Check | What It Proves | What It Hides |`
3. **Executable Oracles & Live Rig (max 4 bullets):** invariants, a property-based or model-based oracle or fuzzer, and a live end-to-end test of the binary over the wire.
4. **Mutation / Negative Proof:** one deliberate fault injection, and how to end drift between schema and runtime permanently.

## Exceptions

When you write or run tests directly, build the live rig and the mutation probe first, then report the results briefly. When this skill runs with another skill, combine the checks without repeating sections.
