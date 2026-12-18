# Task

Use the [plan template](Plan-Template.md) for one bounded contribution. Start the title with a verb. Link the parent outcome, name the starting path and limit the permitted change. Reuse parent criteria unless this task introduces a new boundary.

For example, check expiry at a deadline of 1,000 milliseconds using a controlled clock. Limit edits to the test file and leave product behavior unchanged.

- [ ] At 999 milliseconds the code remains valid.
- [ ] At 1,000 and 1,001 milliseconds the code has expired.
- [ ] The check catches an exclusive comparison at exactly 1,000 milliseconds.

In Verification name the actual runner, fixture and expected result. In a disposable copy replace the inclusive comparison with a strict one. The equality case alone should fail. If product behavior disagrees with the approved rule, record the discrepancy and the decision owner before widening scope.
