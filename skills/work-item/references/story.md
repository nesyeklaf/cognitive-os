# Story

Title: describe the user-visible result. See [shared rules](principles.md).

## Headings

Use these headings in order. An asterisk marks a conditional section.

| Heading | What to include |
|---|---|
| User Story | Person, goal and benefit. |
| Context | What happens today. |
| Preconditions | State, permissions, environment and fixtures. |
| Acceptance Scenarios | Examples of user-observable behaviour. |
| Scope | Permitted change and boundary. |
| Non-Goals | Behaviours left to other work. |
| Constraints | Relevant invariants and stop conditions. |
| Dependencies | Prerequisites for this slice. |
| Tasks \* | Only if separately useful work remains. |
| Definition of Done | End-to-end proof and protected behaviours. |
| References \* | Design, fixtures and entry points. |

## Worked example: Request a replacement pickup code in the app

### User Story

As a recipient, I want a new code at the locker so I can finish pickup without calling support.

### Context

The app shows an expiry notice with only a support number.

### Preconditions

Run the app against the pilot simulator. Parcel P belongs to Mia and is still stored. Sign in as the account in each example.

### Acceptance Scenarios

```gherkin
Feature: Replace an expired pickup code
  Scenario Outline: Only the recipient can request a code
    Given <account> is signed in and the pickup code for P has expired
    When they request a replacement for P
    Then the app shows <result>
    And the service issues <count> new codes

    Examples:
      | account | result              | count |
      | Mia     | a fresh pickup code | 1     |
      | Sam     | access denied       | 0     |
```

### Scope

Change only the pickup screen under `app/pickup/` and its tests. Reverting the screen restores the support-only flow.

### Non-Goals

Do not change locker firmware or entitlement checks.

### Constraints

Use the current service. Stop and ask the security lead if a different authorisation policy is needed.

### Dependencies

Simulator v2 supplies both accounts and the existing replacement endpoint.

### Tasks

Verify expiry at the exact deadline with the simulator clock before connecting the screen to the service.

### Definition of Done

Add both journeys to the app runner. Replay each against the simulator and compare issuance events. Check that a current code still displays without requesting another.

### References

Pilot design v2, "Expired pickup" screen; simulator fixture "Pilot 7"; `app/pickup/Expired`.

---

**Counterexample.** "Add a button." The reader cannot tell who can use it or what it accomplishes.
