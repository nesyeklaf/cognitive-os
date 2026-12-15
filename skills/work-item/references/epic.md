# Epic

Title: name a usable capability. See [shared rules](principles.md).

## Headings

Use these headings in order. An asterisk marks a conditional section.

| Heading | What to include |
|---|---|
| Context | Contribution to the parent outcome. |
| Problem | What prevents the journey today. |
| User Journey | From starting state to useful result. |
| Scope | Actors and system boundary. |
| Non-Goals | Where this capability stops. |
| Acceptance Scenarios | Integrated examples across stories. |
| Constraints | Invariants and quality limits. |
| Stories | Ordered, independently observable slices. |
| Dependencies | Required systems or commitments. |
| Risks & Assumptions | Where integration may fail. |
| Definition of Done | Combined journey and earlier capabilities. |
| References \* | Relevant integration fixtures and decisions. |

## Worked example: Collect a parcel after the pickup code expires

### Context

Recovery at the locker removes a reason for a second trip.

### Problem

A recipient with an expired code must leave and call support.

### User Journey

The recipient signs in, requests a replacement, enters it and opens the assigned compartment.

### Scope

The change covers the registered recipient, pickup app, identity service and pilot locker controller.

### Non-Goals

Do not add delegation to another collector or extend storage time.

### Acceptance Scenarios

```gherkin
Feature: Recover a pickup
  Scenario: Open only the assigned compartment
    Given Mia is signed in at a pilot locker with an expired code for parcel P in compartment 7
    When Mia requests a replacement and enters it at that locker
    Then compartment 7 opens once
    And every other compartment stays closed
    And neither code can reopen compartment 7
```

### Constraints

Use existing identity checks. Allow one usable code per parcel. Get security lead approval before rollout. Disable recovery with the pilot flag without reviving old codes.

### Stories

1. The recipient obtains a replacement in the app.
2. The locker accepts the replacement for one collection.

### Dependencies

The identity team supplies signed-in and wrong-account fixtures before integration.

### Risks & Assumptions

A disconnected controller might retain the old code. Block release if offline replay opens a door.

### Definition of Done

Replay the journey on the pilot controller with its door event log. Repeat offline replay and ordinary unexpired pickup. Verify that every opening was authorised.

### References

Controller simulator v2, "Pilot 7" fixture and door-event viewer.

---

**Counterexample.** "Build the recovery API." A successful response does not establish that the correct door opens.
