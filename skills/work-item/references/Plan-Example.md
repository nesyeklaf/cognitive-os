# Reject duplicate scene IDs

**Epic:** TBD · **Spec:** TBD

## Context
Reviewers look up scenes by ID. If two scenes share an ID, a reviewer may open the wrong one.

## Acceptance criteria
- [ ] Two scenes with distinct IDs may contain the same conditions.
- [ ] If two scenes share the ID "ROOM-01", the system rejects both, even if their titles and row labels differ.
- [ ] Looking up a valid scene preserves its original capitalization and spacing.

## Verification
- Submit two scenes with different IDs. Look one up and compare the text. Then give both scenes the same ID and submit them again.
