# Epic

Use the [plan template](Plan-Template.md) for a complete user journey. In Goal describe the journey from starting condition to useful result. Link the smallest independently useful stories and identify any true blockers. Keep shared rules at the parent.

For example, a recipient whose code expired can collect a parcel without calling support.

- [ ] Mia obtains a replacement for parcel P and opens its assigned compartment 7 exactly once.
- [ ] Every other compartment stays closed. Neither code can reopen compartment 7.
- [ ] Recovery preserves the storage deadline and the existing identity checks.

In Verification replay the full journey against the pilot controller and its event log. Include offline replay and an ordinary unexpired pickup. Record any release approval and rollback limits in Standing rules. A successful API response alone cannot establish collection.
