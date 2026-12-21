# Initiative examples

Set Assignee/Owner, Due Date (or Target Quarter), child Epics, and blocking links in the issue tracker.

## Example 1: With specification

### Move transactional mail customers from SMTP to HTTPS

Corporate firewalls often block outbound SMTP ports, which delays customer onboarding and creates recurring support tickets. Offering HTTPS submission lets customers send transactional mail over standard web traffic without changing their accounts.

**Success metrics**
- All Tier-1 customers send transactional mail over HTTPS.
- Median customer onboarding time drops from two weeks to one day.

**Scope**
- **In:** HTTPS mail submission, authentication with existing SMTP credentials, and customer migration tooling.
- **Out:** Bulk marketing mail, address verification, and retiring SMTP for existing customers.

**Key risks & dependencies**
- Customer security teams must approve the new HTTPS endpoints before traffic can move.
- Rate limits must match the legacy SMTP relay during peak login bursts.

**Spec:** [RFD-0042: HTTPS mail submission](https://example.com/rfds/0042)

## Example 2: Without specification

### Let enterprise accounts self-serve SSO setup

Every SAML setup currently takes three to five days of back-and-forth with support. Letting account admins configure and test SSO themselves removes that delay and cuts onboarding work.

**Success metrics**
- 80% of new enterprise accounts enable SSO without opening a support ticket.
- Support tickets for SSO setup and certificate renewal fall by at least 70%.

**Scope**
- **In:** Self-serve SAML 2.0 and OIDC configuration, connection testing, and certificate rotation in the admin console.
- **Out:** Automated user provisioning (SCIM) and identity providers outside SAML 2.0 and OIDC.

**Key risks & dependencies**
- Legal and security teams must sign off on domain ownership checks before general release.
- Account managers need updated rollout guides before migrating existing enterprise accounts.

## Example 3: Platform consolidation

### Consolidate regional billing onto one invoicing platform

Maintaining separate billing pipelines for Europe and North America doubles maintenance work and causes tax-rounding discrepancies at month end. Moving all regions onto one platform cuts reconciliation time and speeds up pricing changes.

**Success metrics**
- All active customer subscriptions generate invoices from the unified platform.
- Month-end reconciliation drops from four days to under half a day.

**Scope**
- **In:** Subscription invoicing, VAT and sales tax calculation, credit notes, and accounting exports for EU and US entities.
- **Out:** Legacy custom enterprise contracts expiring before Q4 and reseller payouts.

**Key risks & dependencies**
- Finance must verify parallel invoice runs across two consecutive billing cycles before cutover.
- External tax provider rate limits during month-end batch runs need load testing.

**Spec:** [RFD-0058: Unified billing platform](https://example.com/rfds/0058)
