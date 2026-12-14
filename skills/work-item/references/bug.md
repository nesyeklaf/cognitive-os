# Bug

Title: name the observed defect, not its presumed cause. See [shared rules](principles.md).

## Headings

Use these headings in order. A * marks a conditional section.

- **Summary** — Visible mismatch.
- **Impact** — Severity, frequency and affected scope.
- **Environment** — Revision, configuration and instrumentation.
- **Preconditions** — Smallest known starting state.
- **Steps to Reproduce** — Numbered replay; separate intermittent observations.
- **Actual Behaviour** — Measured observation.
- **Expected Behaviour** — Expected result and authority.
- **Regression Scenarios** — Case that distinguishes the defect from valid repetition.
- **Evidence** — Where the reader can inspect the observation.
- **Investigation** \* — Facts, hypotheses and ruled-out causes.
- **Scope & Non-Goals** — Permitted fix and exclusions.
- **Dependencies** \* — External blockers or required fixtures.
- **Definition of Done** — Before/after proof and neighbours.

## Worked example: One replacement request shows two notifications

### Summary

A single successful replacement triggers the same confirmation twice.

### Impact

Confusing but non-blocking on the pilot Android build. Repeated in five of five clean runs.

### Environment

App v2.1, Android 15 emulator, simulator v2 with the notification viewer enabled.

### Preconditions

Reset the simulator to Pilot 7, sign in as Mia with an expired code and clear the viewer.

### Steps to Reproduce

1. Open parcel P.
2. Tap Replace once.
3. Wait for the success screen and drain the notification queue.

### Actual Behaviour

Two “Code ready” notifications for the same request; one successful response.

### Expected Behaviour

One confirmation per successful request, per pilot notification design v2, “Replacement success”.

### Regression Scenarios

```gherkin
Feature: Replacement confirmations
  Scenario: Drain after a single success
    Given the notification queue is empty
    When a single replacement succeeds and the queue drains
    Then the viewer contains exactly 1 "Code ready" notification for that request
```

### Evidence

In the emulator viewer filter by the last request ID and compare the simulator response history.

### Investigation

The response history rules out two successful requests. Duplicate subscriptions are unconfirmed.

### Scope & Non-Goals

Limit changes to `app/notifications/` and its tests. Revert locally if needed. No server deduplication; ask the app lead if the service contract differs.

### Dependencies

Use the emulator queue-drain hook from simulator v2.

### Definition of Done

Add the replay to the notification runner. Show two before and one after. Two distinct successes still produce two notifications; a denial produces none.

---

**Counterexample:** “Fix a broken listener.” That is a hypothesis, not a way to observe a failure.
