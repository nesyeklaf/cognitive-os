# Story examples

Set parent Epic, Assignee, Due Date (if any), and blocking links in the issue tracker.

## Example 1: With specification

### Authenticate HTTPS mail submission with SMTP credentials

Customers want to send login codes over HTTPS without creating and rotating separate API keys.

**Acceptance criteria**
- With valid SMTP credentials and a permitted sender address, the service queues the message once and returns HTTP 200.
- Invalid credentials return HTTP 401, and a sender address outside the account's permitted list returns HTTP 403 without queuing mail.
- Passwords, authorization headers, and message bodies never appear in application logs or error responses.

**Verification:** Send requests from two test accounts using their own sender address, the other account's sender address, and a wrong password, then inspect responses, queue entries, and logs.

**Spec:** [Authentication and sender checks](https://example.com/specs/send-api-1.0.0#auth)

## Example 2: Without specification

### Reject duplicate scene IDs on import

Reviewers look up scenes by ID. If two imported scenes share an ID, a reviewer can open the wrong one.

**Acceptance criteria**
- Two scenes with distinct IDs import cleanly even when they contain identical conditions.
- If two scenes share the ID "ROOM-01", the importer rejects both and reports the conflicting ID, even when their titles and row labels differ.
- Looking up a valid scene preserves its original capitalization and spacing, and a failed import leaves previously stored scenes unchanged.

**Verification:** Import two scenes with different IDs and check the lookup output, then repeat the import with both scenes using "ROOM-01" and confirm rejection and unchanged state.

## Example 3: Workflow and audit constraint

### Pause scheduled invoice reminders for disputed accounts

Billing currently emails overdue reminders even while finance investigates an open dispute, which frustrates customers and creates avoidable support escalations.

**Acceptance criteria**
- While an invoice has an open dispute, scheduled payment reminders for that invoice do not send.
- Closing the dispute resumes the reminder schedule at the next due interval without sending backlogged emails for missed dates.
- Pausing and resuming reminders records an audit entry with the acting user and timestamp.

**Verification:** Open a dispute on an overdue test invoice, run the reminder job twice, close the dispute, and check outbound mail logs and the audit trail.

**Spec:** [Billing dispute lifecycle](https://example.com/specs/billing-disputes#reminders)
