# Task

Title: start with a verb. See [shared rules](principles.md).

## Headings

Use these headings in order. An asterisk marks a conditional section.

| Heading | What to include |
|---|---|
| Objective | Contribution to the parent. |
| Context | Reason for a separate check. |
| Starting Point | Paths, interfaces, fixtures and existing tests. |
| Scope | Permitted changes. |
| Non-Goals | What this task does not change. |
| Expected Behaviour | Reference a parent example or add a new technical boundary. |
| Constraints | Invariants and environment. |
| Dependencies \* | Required input. |
| Verification | Command and discriminating pass and fail conditions. |
| Risks & Rollback | Failure modes and safe undo. |
| Escalation | When to stop and who decides. |
| Definition of Done | Specific independent proof. |

## Worked example: Check expiry at the pickup deadline

### Objective

Prove when the app should offer replacement to the recipient.

### Context

The simulator clock can test the deadline exactly; manual taps cannot.

### Starting Point

Use `tests/pickup/expiry.test.mjs`, its fixed UTC clock and the existing `isExpired(now, deadline)` helper. The current case covers only yesterday.

### Scope

Add cases to that test file only.

### Non-Goals

Do not change the helper or app.

### Expected Behaviour

```gherkin
Feature: Expiry boundary
  Scenario Outline: Compare timestamps in milliseconds
    Given the pickup deadline is 1000
    When the clock reads <now>
    Then expired is <expired>

    Examples:
      | now  | expired |
      | 999  | false   |
      | 1000 | true    |
      | 1001 | true    |
```

### Constraints

Use Node 22. Do not wait on the wall clock.

### Dependencies

Use the simulator v2 fixed-clock fixture already in the test suite.

### Verification

Run `node --test tests/pickup/expiry.test.mjs`. All rows and the existing case pass. In a disposable copy, replace the inclusive comparison with a strict one; the equality row alone should fail.

### Risks & Rollback

Clock state can leak into neighbouring tests. Restore it after each case and revert the added cases if needed.

### Escalation

If the existing helper disagrees, show the app lead the failing row. Do not silently change the expected result.

### Definition of Done

A second run in a clean checkout reproduces the boundary and negative control. The product diff is empty.

---

**Counterexample.** "Improve test coverage." It names neither the boundary nor a failure the test would catch.
