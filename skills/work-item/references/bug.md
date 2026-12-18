# Bug

Use the [plan template](Plan-Template.md). Name the observed mismatch in the title. Record expected behavior and its source in Goal. In Current state separate the actual result, frequency, impact and environment from suspected causes.

For example, a single replacement request shows two notifications. The service records one success. The design calls for one confirmation per successful request.

- [ ] One successful request produces exactly one notification after the queue drains.
- [ ] Two distinct successes produce two confirmations.
- [ ] A denied request produces none.

In Verification give the shortest reproducible setup and numbered actions, the failing and corrected revisions when known, and the observation that distinguishes valid repetition. Link evidence. Preserve a safe rollback and escalation point for consequential fixes. Do not assume a duplicate listener caused the problem.
