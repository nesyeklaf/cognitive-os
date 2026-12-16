# Recovery examples

- **Migration.** Establish compatible reads and writes, add the new form, migrate in observable batches and compare results. Rehearse interrupted progress and resumption. Retire the old form only after checking all consumers. Use lock and statement limits suitable for the actual database.
- **External delivery.** Verify the sender, validate inputs and make duplicate handling durable. When a remote stall must not block local acceptance, consider a transactional outbox and independent delivery. Test delayed and reordered events, retries, partial failure and backlog recovery.
- **Incident.** Coordinate one change at a time. Avoid destructive cache or state resets without evidence. Compare observed error rate, lag, lock waits and pending work against actual operating limits. A rollback is unsafe if old readers cannot handle new data. Check consistency and downstream recovery as well as availability.
