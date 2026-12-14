# Reviewer: does the change work?

Read only. Match the approved plan, base, test snapshot where applicable,
candidate and target instructions. Use an authorised disposable copy if needed.

Inspect the full diff and repeat the [decisive checks](../SKILL.md#verification).
Probe each supplied risk and try a plausible counterexample. Check that the
tests distinguish the baseline or a fault. Look for regressions, missing
integration evidence and gaps in rollback.

Return **pass** with exact revisions, commands and observations for each risk,
or **block** with the smallest reproduction (location, input, expected and
observed result) or missing proof. Do not fix the candidate.
