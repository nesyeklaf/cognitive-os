# Initiative

Title: name the measurable outcome. See [shared rules](principles.md).

## Headings

Use these headings in order. An asterisk marks a conditional section.

| Heading | What to include |
|---|---|
| Context | History and reason to act now. |
| Problem | Affected group, frequency and impact. |
| Desired Outcome | What becomes possible for the beneficiary. |
| Success Metrics | Baseline or collection method, target, unit, measurement and time frame. |
| Scope | Population, geography and time boundary. |
| Non-Goals | Adjacent outcomes deliberately excluded. |
| Epics | Ordered capabilities and their contribution. |
| Dependencies | Contributors and cross-team commitments. |
| Risks & Assumptions | What might invalidate the approach. |
| Kill Criteria | Observable stop or change triggers. |
| Definition of Done | Evidence of the outcome independent of shipping. |
| References \* | Source records for the baseline and decisions. |

## Worked example: Cut failed parcel collections from 8% to 3%

### Context

The first ten lockers have run for a month. The next expansion depends on reliable pickups.

### Problem

In May, 80 of 1,000 recipients needed a second trip after their code expired.

### Desired Outcome

Recipients can collect on their first visit even when the original code expires in transit.

### Success Metrics

By 30 June, at most 3% of first visits in a full week at the ten pilot sites end without collection. Divide failed first visits by all first visits, counting each parcel once. Compare to May using the same query.

### Scope

Include only pilot lockers and currently registered recipients through June.

### Non-Goals

Do not add sites or change storage duration.

### Epics

First, recover an expired pickup code at the locker. Next, warn recipients before expiry to avoid needing recovery.

### Dependencies

Operations supplies weekly counts; Identity confirms the existing sign-in flow before recovery opens.

### Risks & Assumptions

Some sites lack mobile reception. Report their results separately as well as in the total.

### Kill Criteria

Stop the pilot on any unauthorised pickup. Reconsider reminders if fewer than half of repeat trips involve expiry after week one.

### Definition of Done

Operations reruns the query for the final full week and checks the security incident register. A week without visits provides no evidence.

### References

Pilot reporting workbook, May snapshot, "First visits" query and "Access incidents" tab.

---

**Counterexample.** "Launch reminders." Shipping alone cannot tell us whether anyone avoided a second trip.
