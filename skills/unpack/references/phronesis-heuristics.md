# Phronesis: Failure Modes & Operational Heuristics

## Named Failure Modes (Anti-Patterns)
- **Synonym Fog:** Using 4 to 5 interchangeable names (`workers`, `agents`, `runners`, `slots`, `children`) across two distinct domain concepts, silently corrupting designs and RFDs.
- **Buried-Lead RFD + Config Dump:** Hiding the One-Way Door decision under walls of volatile CLI flags, env vars, and schemas that rot immediately (or mislabeling RFDs as ADRs; never use ADRs).
- **Altitude Mismatch:** Sending one blended message to engineers, executives, and customers, leaking internal dirty laundry to customers or hiding decision asks from leadership.
- **AI-Prose Cognitive Debt:** Generating massive agent-written codebases and attempting to "fix" human comprehension by generating even more AI-written Markdown documentation.

## Operational Heuristics
1. **One Concept, One Name (*Zhèngmíng*):** Collapse overloaded synonyms into a tiny canonical glossary (1 noun per concept) and ban aliases in code, docs, and logs.
2. **Decision on Screen One (BLUF RFD):** Open every RFD with Why, Decision (Door type), Non-Goals, Open Questions, and Owner; link out volatile flags/configs to code or `--help` (RFDs only, never ADRs).
3. **Altitude Calibration Rule:** Split multi-audience updates by what each reader actually decides; never mix internal failure-seam detail with external customer messaging.
4. **Whiteboard Test Over AI Prose:** Cure cognitive debt by having humans draw and explain the core request lifecycle / state machine unaided onto a 1-screen causal map; shrink or delete code nobody can explain.
5. **Comprehension Checkpoint:** Require an unaided human explanation of core seams and invariants before rotating on-call or merging critical One-Way changes.
6. **Unslop Pass (EN/DE):** Strip AI prose tells using [unslop](../../unslop/SKILL.md) before finalizing RFDs, docs, or updates.
