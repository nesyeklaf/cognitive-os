# Shared issue rules

## One owner per outcome

Use native parents: Initiative → Epic → Story → Task. Put a Bug under the
affected Story or, for a shared defect, Epic. A Bug may have Tasks. Stop at
an executable Story or Bug if splitting adds no independently checkable
result. Split vertically by what works, not by technical layer.

Parenthood explains contribution, not execution order. Link blockers separately
with direction, what can proceed and what releases the block. The repo that
owns a fix gets the issue; consumers link it and verify integration. Use
the target repository's tracker rules for type and status.

## Write for a stranger

Write in English. Use the named headings in order; omit conditional sections
when irrelevant. Give concrete evidence, not empty headings, boilerplate or
guesses. Shared meanings where used:

- **Context** explains why now. **Problem** names who is affected, how often
  and at what cost. **Scope** sets boundaries; **Non-Goals** excludes likely
  misunderstandings. **Constraints** are limits the solution cannot violate.
- **Dependencies** name contributors, conditions and blockers. **References**
  point to reachable decisions, designs, fixtures and entry points with versions.
- **Risks & Assumptions** separate observations from bets. For executable work
  identify permitted paths, reversibility, stop conditions and decision owner.
  For data, trust or public contracts include migration, compatibility, rollback
  limits and the required human decision. Link shared conditions instead of
  repeating them in descendants.
- **Definition of Done** names independent evidence and regression checks.
  Acceptance describes what happens, not who ran a test or ticked a box.

## Behaviour-driven development

Put examples that define behaviour on the issue or its authorised private
brief. Cover extra known-result inputs (or link existing tests) and probe
plausible failures against the actual change. Use Gherkin:
**Given** a concrete state, **When** one action, **Then** an observable result
with units and boundaries. Use a Scenario Outline for repeated inputs.
Consider alternatives, invalid input, failure and recovery, permissions, races,
accessibility and performance where relevant. Include correct results that
could conceal wrong behaviour, such as a duplicate write.

Reference existing examples by feature, scenario and revision. Once executable,
verify the named example is reachable in the product repo before replacing the
issue copy with that reference. Keep the intent and starting point. Tasks reuse
parent examples unless they introduce new behaviour. No separate claims document.

Parse and expand examples; account for each row in the target runner. Distinguish
existing checks, checks to write and unverified cases. Name commands or a
repeatable walkthrough, fixtures, environment, expected observation and a failure
that would disprove it. Parsing, a green unrelated suite and prose searches
prove no behaviour.

**Ready for its next step** means a fresh reader can use the permitted sources
without chat to decompose a parent or reproduce and judge executable work.
A missing prerequisite, contradictory example or inaccessible source blocks
that step. State the unresolved question, its owner and what remains possible.
