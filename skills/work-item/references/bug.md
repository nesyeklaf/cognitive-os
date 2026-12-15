# Bug

Title: name the observed defect, not its presumed cause. See [shared rules](principles.md).

## Headings

Use these headings in order. An asterisk marks a conditional section.

| Heading | What to include |
|---|---|
| Summary | Visible mismatch. |
| Impact | Severity, frequency and affected scope. |
| Environment | Revision, configuration and instrumentation. |
| Preconditions | Smallest known starting state. |
| Steps to Reproduce | Numbered replay; separate intermittent observations. |
| Actual Behaviour | Measured observation. |
| Expected Behaviour | Expected result and authority. |
| Regression Scenarios | Case that distinguishes the defect from valid repetition. |
| Evidence | Where the reader can inspect the observation. |
| Investigation \* | Facts, hypotheses and ruled-out causes. |
| Scope & Non-Goals | Permitted fix and exclusions. |
| Dependencies \* | External blockers or required fixtures. |
| Definition of Done | Proof before and after the fix, and neighbouring cases. |

## Worked example: One replacement request shows two notifications

### Summary

A single successful replacement triggers the same confirmation twice.

### Impact

The duplicate confuses users but does not block them. It appeared in all five clean runs on the pilot Android build.

### Environment

App v2.1, Android 15 emulator, simulator v2 with the notification viewer enabled.

### Preconditions

Reset the simulator to Pilot 7, sign in as Mia with an expired code and clear the viewer.

### Steps to Reproduce

1. Open parcel P.
2. Tap Replace once.
3. Wait for the success screen and drain the notification queue.

### Actual Behaviour

The app displays two "Code ready" notifications for the same request. The simulator records one successful response.

### Expected Behaviour

Pilot notification design v2 specifies one confirmation per successful request under "Replacement success".

### Regression Scenarios

```gherkin
Feature: Replacement confirmations
  Scenario: Drain after a single success
    Given the notification queue is empty
    When a single replacement succeeds and the queue drains
    Then the viewer contains exactly 1 "Code ready" notification for that request
```

### Evidence

In the emulator viewer, filter by the last request ID and compare the simulator response history.

### Investigation

The response history rules out two successful requests. Duplicate subscriptions are unconfirmed.

### Scope & Non-Goals

Limit changes to `app/notifications/` and its tests. Revert locally if needed. Do not add server deduplication; ask the app lead if the service contract differs.

### Dependencies

Use the emulator queue-drain hook from simulator v2.

### Definition of Done

Add the replay to the notification runner. Show two notifications before the fix and one after. Two distinct successes still produce two notifications; a denial produces none.

---

**Counterexample.** "Fix a broken listener." That is a hypothesis, not a way to observe a failure.
