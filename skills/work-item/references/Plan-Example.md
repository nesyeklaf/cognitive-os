# Reject duplicate scene IDs

**Epic:** TBD · **Spec:** TBD

## Context
Reviewers need each ID to identify a single scene so that a lookup cannot return the wrong situation.

## Acceptance criteria
- [ ] Two scenes with distinct IDs may contain the same conditions.
- [ ] Two scenes with ID `ROOM-01` are rejected even if their titles and row labels differ.
- [ ] Looking up a valid scene preserves its original capitalization and spacing.

## Verification
- Compare two otherwise identical submissions with distinct and duplicate IDs. Check the returned text for a valid lookup.
