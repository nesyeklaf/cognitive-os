# Harness audit keep list

This list names what not to flag. Its rules are as binding as [`harness-patterns.md`](harness-patterns.md). If a component matches a pattern row and this list protects it, do not propose removing it.

1. **Facts and capabilities the model cannot supply itself stay (Class 4).**
   These are what the user can see, how output renders, that compaction is active, the dates or elapsed time the task needs, permission boundaries, completion paths for long-running work, and staleness checks that reject an edit when the file changed since it was last read.

2. **Deterministic checks and security or safety layers stay.**
   These are tests, linters, type checks, schema validators in code, permission gates, prompt-injection delimiters and defenses, and any classifier, monitor, or reviewer whose job is safety. A safety check blocks or flags actions that break a safety, security, or permission policy. Leave safety checks where they run. Do not move them to the end of the run.
   - If a reviewer's stated job is safety but its prompt names no written policy, only a bare word like `"unsafe"`, `flag` it and ask the owner to write the policy down or confirm removal. Do not delete it silently.
   - If a general quality reviewer also rejects `"unsafe"` steps, keep only the part backed by a written safety policy. Apply the reviewer row of Group H1 to the quality-review part.

3. **Per-model settings are re-set, not removed wholesale (Group H2).**
   Delegation, verification, progress updates, autonomy, and tool-use triggers shift across model generations. Tune them for the target model instead of removing the mechanism unchecked.

4. **Measured values stay when a measurement on the target model backs them (Class 3).**
   Effort, `max_tokens`, caps, timeouts, budgets, compaction thresholds, concurrency, and rate limits with a recorded measurement on the target model are not findings.

5. **Written completion-criteria checks and hidden graders stay.**
   A check of whether finished work meets its written definition of done, completion criteria, or rubric is not a redundant review step or a verification ritual. The same holds for any grader whose criteria must stay hidden from the worker.

6. **Exact scripts for fragile operations stay.**
   Prescriptive sequences are still right where only one order is safe, such as destructive commands, auth flows, migrations, and compliance or regulated steps.

7. **Any component with a current measured win on the target model stays**, even if it matches a pattern row in `harness-patterns.md`.
