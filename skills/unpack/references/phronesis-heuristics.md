# Phronesis failure modes and operational heuristics

## Named failure modes

- **Conflicting names.** Using 4 or 5 interchangeable names, such as "workers", "agents", "runners", "slots", and "children", across two distinct domain concepts. The mix silently corrupts designs and RFDs.
- **Buried-lead RFD and configuration dump.** Hiding the One-Way Door decision under long lists of CLI flags, environment variables, and schemas that go stale at once. Mislabeling RFDs as architecture decision records (ADRs) also counts. Never use ADRs.
- **Wrong level of detail.** Sending one blended message to engineers, executives, and customers. Customers then see internal problems, or leadership does not see the decision it has to make.
- **AI-prose cognitive debt.** Generating large agent-written codebases and then trying to "fix" human comprehension by generating even more AI-written Markdown documentation.

## Operational heuristics

1. **One concept, one name (*Zhèngmíng*).** Collapse overloaded synonyms into a tiny canonical glossary with one noun per concept. Ban aliases in code, documentation, and logs.
2. **Decision on screen one (BLUF RFD).** Open every RFD with Why, Decision (Door type), Non-Goals, Open Questions, and Owner. Link to code or `--help` for volatile flags and configuration settings instead of copying them. Write RFDs only, never ADRs.
3. **Write for each audience.** Split multi-audience updates by what each reader decides. Never mix internal detail about where the failure occurred with messages to external customers.
4. **Whiteboard Test over AI prose.** Reduce cognitive debt by having humans draw and explain the core request lifecycle or state machine on a one-screen causal map without help. Shrink or delete code that nobody can explain.
5. **Comprehension checkpoint.** Before rotating on-call or merging critical One-Way Door changes, require a human to explain the core seams and invariants without help.
6. **Unslop pass (English and German).** Before finalizing RFDs, documentation, or updates, remove AI prose patterns with [unslop](../../unslop/SKILL.md).
