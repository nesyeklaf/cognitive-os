# Review an Ansible role

Map each changed task, template or default to a Molecule scenario that exercises it. Check the actual Ansible version and target distribution in the job log. A legacy scenario may intentionally use a different runner.

- **Converge:** Confirm the role ran on the expected hosts and the changed tasks were reachable. Check whether a fixture overrides the default under review.
- **Idempotence:** Check the second run for unexpected changes on each host. A skipped role can also report zero changes.
- **Recovery:** If the scenario introduces a fault, trace the setup, repair and final assertion. Starting with an expired key can be deliberate.
- **Verify:** Inspect the rendered Goss checks and per-host results. Confirm the relevant assertion ran and a failure would fail the job. A successful verifier with zero checks does not prove the behavior.

For a facts migration, compare rendered output with the base for the supported inputs. Disable top-level fact injection or omit those facts in an isolated render. Check that the old expression fails for the expected reason. Report a render comparison separately from a full Molecule run.
