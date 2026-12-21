# Story

Horizon: 1–3 days · Focus: Vertical slice of user or system behavior

Tracker fields: Set parent Epic, Assignee, Due Date (if any), and Blocks/Unblocks links natively in the issue tracker instead of repeating them in the description.

```markdown
# [Action-oriented Title, e.g., "Authenticate HTTPS mail submission with SMTP credentials"]

[1–2 sentences: Who needs this and why. Skip formal "As a..." boilerplate if plain language is clearer.]

**Acceptance criteria**
- [Happy path: Concrete input -> exact observable output]
- [Edge case / Error path: Exact failure condition -> expected status or behavior]
- [Security / Constraint: e.g., "No credentials or message bodies appear in logs"]

**Verification:** [1–2 sentences: How to prove it works, e.g., "Test with two accounts, a swapped sender address, and an invalid password."]

**Spec:** [Link to relevant RFD or spec section — omit if none]
```
