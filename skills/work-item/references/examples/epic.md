# Epic examples

Set Assignee/Owner, Due Date, parent Initiative, child issues, and blocking links in the issue tracker.

## Example 1: With open decision and specification

### Send transactional mail over HTTPS

Customers can send transactional mail over HTTPS using their existing SMTP credentials. A successful request means the mail relay queued the message, not that it reached the recipient's inbox.

**Definition of Done**
- Structured and raw messages follow the same sender, recipient, signing, and priority rules as direct SMTP.
- Both formats accept finished messages up to 10 MB; larger messages never reach the mail relay.
- Operators can trace failed requests, and logs exclude credentials, authorization headers, and message bodies.
- Pilot customers have rehearsed switching new mail back to SMTP without resending earlier submissions.

**Out of scope**
- Address validation before queuing.
- Customer-defined priority rules.

**Open decisions**
- Confirm retry behavior for partially rejected recipient lists with the pilot customer (API product owner).

**Spec:** [Send API 1.0.0](https://example.com/specs/send-api-1.0.0)

## Example 2: Without open decisions

### Export audit logs to customer S3 buckets

Enterprise security teams can receive organization audit events in their own S3 buckets on a 15-minute cadence.

**Definition of Done**
- Audit events land in the customer's bucket within 15 minutes of occurring, partitioned by UTC date.
- Delivery handles at least 5,000 events per second per tenant without slowing the main application.
- Failed deliveries trigger alerts after three consecutive errors, and operators can pause or replay a tenant's export without losing events.

**Out of scope**
- Exports to Google Cloud Storage or Azure Blob Storage.
- Real-time webhook streaming.

**Spec:** [RFD-0061: Customer audit log export](https://example.com/rfds/0061)

## Example 3: Without specification

### Rotate SSO signing certificates without downtime

Account admins can upload an upcoming SSO certificate, verify logins against both the old and new certificates, and retire the old one without locking users out.

**Definition of Done**
- Accounts can hold two active signing certificates at once and accept valid assertions signed by either.
- Login latency stays unchanged while dual-certificate verification is active.
- Expiring certificates trigger admin reminders 30 and 7 days ahead, and admins can roll back to the previous certificate with one action while it remains valid.

**Out of scope**
- Automatic certificate fetching from identity provider metadata URLs.

**Open decisions**
- Decide whether deleting the last active certificate is blocked or falls back to password login (Security lead).
