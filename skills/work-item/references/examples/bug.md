# Bug examples

Set Priority/Severity, Environment/Affected Version (when available), Assignee, and linked issues in the issue tracker.

## Example 1: Authorization defect with specification

### Customers can send mail using another account's sender address

During staging testing on build 49d8bfb, an authenticated customer submitted a message using a sender address assigned to a different account.

**Expected:** The service rejects the request with HTTP 403 and does not queue the message.

**Actual:** The service returns HTTP 200 and the relay queues the message.

**Reproduction**
1. Authenticate with valid credentials for Account A.
2. Submit a message using a sender address permitted only for Account B.
3. Observe HTTP 200 and a new queue entry on the staging relay.

**Evidence**
- Trace ID "tr-8841c09" on staging shows authorization succeeded for Account A while the queued envelope sender belonged to Account B.
- Sanitized response returned status 200 with one accepted recipient and zero errors.

**Spec:** [Sender authorization rules](https://example.com/specs/send-api-1.0.0#sender-auth)

## Example 2: Data export defect without specification

### CSV export drops rows with umlauts after row 1,000

Support reported missing customer records in production exports since release 2.14.0 whenever a report exceeds 1,000 rows.

**Expected:** All matching rows appear in the downloaded CSV with UTF-8 characters preserved.

**Actual:** Rows after row 1,000 that contain German umlauts ("ä", "ö", "ü") are omitted silently, while ASCII-only rows still export.

**Reproduction**
1. Open the customer report view in production with a filter returning at least 1,050 rows, including names with umlauts past row 1,000.
2. Export the report as CSV.
3. Compare the exported row count and affected names against the table on screen.

**Evidence**
- Request ID "exp-2026-12-19-4410" queried 1,142 rows but wrote 1,098 lines to the CSV file.
- Export worker log recorded "skipped unencodable chunk" at offset 1001 without returning an error to the user.

## Example 3: Browser-specific authentication bug

### Password reset link expires immediately in Safari

Multiple users on Safari 18 in production report that newly requested password reset links fail on first click.

**Expected:** A fresh password reset link opens the password form for up to 30 minutes after issue.

**Actual:** Opening the link in Safari immediately shows "This reset link has expired", while the same flow succeeds in Chrome and Firefox.

**Reproduction**
1. Request a password reset email for a test account.
2. Click the reset link in Safari 18 within one minute of receiving it.
3. Observe the expired-link screen instead of the password form.

**Evidence**
- Access logs for trace "pw-9012f" show two requests to the reset URL 40 ms apart before the user saw the error page.
- The reset token was marked consumed on the first request with user agent "Safari/605.1.15".
