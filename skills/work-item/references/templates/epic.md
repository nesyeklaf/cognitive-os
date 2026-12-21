# Epic

Horizon: 2–8 weeks · Focus: One shippable, end-to-end capability

Tracker fields: Set Assignee/Owner, Due Date, and parent Initiative in the issue tracker instead of repeating them in the description. Link child Stories/Tasks and blocking issues natively.

```markdown
# [Epic Title]

[1–2 sentences: What works in production when this Epic is closed.]

**Definition of Done**
- [Core functional milestone, e.g., "Feature live behind flag or deployed to production"]
- [Non-functional requirement, e.g., "Behavior and limits verified against legacy system"]
- [Observability / Rollback readiness, e.g., "Alerts active and rollback tested"]

**Out of scope**
- [Explicitly excluded items that belong to future Epics]

**Open decisions**
- [Unresolved decision blocking delivery and who owns it, e.g., "Confirm retry behavior with customer (owner)" — omit if none]

**Spec:** [Link to RFD, OpenAPI, or repo spec — omit if none]
```
