# Task examples

Set parent Epic, Assignee, Due Date (if any), and native Blocks/Unblocks links in the issue tracker. Never write "Unblocks:" in the description.

## Example 1: Infrastructure setup

### Set up an isolated staging relay with a capture inbox

Customers and engineers need to test HTTPS mail submission end to end without risking delivery to real email addresses.

**Done when**
- One CI command deploys the staging relay and its web capture inbox.
- Network tests confirm that no message submitted to staging can reach external mail servers.
- Setup, credential rotation, and inbox reset steps are documented in the operations runbook.

## Example 2: Research spike with specification

### Benchmark PDF invoice generation under month-end load

Finance expects invoice volume to triple next quarter, and the team needs measured latency and memory limits before choosing between scaling the current renderer and moving generation to a background queue.

**Done when**
- A reproducible load test generates 10,000 realistic multi-page invoices against a staging replica.
- Findings report p95 generation time, peak memory use, and failure rate at 1x, 2x, and 3x current month-end concurrency.
- A short decision note recommends keeping synchronous rendering or moving to queued generation, backed by the measured thresholds.

**Spec:** [RFD-0058: Load targets](https://example.com/rfds/0058#load-targets)

## Example 3: Automation and compliance

### Automate nightly database anonymization for staging

Staging currently runs on stale manual snapshots because refreshing from production requires stripping personal customer data by hand.

**Done when**
- A nightly job copies the latest production backup to staging and replaces names, email addresses, and phone numbers with synthetic values.
- An automated check fails the refresh if any production email domain or real phone number remains in staging.
- The runbook documents how to trigger an ad-hoc refresh and where to inspect anonymization failures.
