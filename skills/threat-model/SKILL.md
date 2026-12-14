---
name: threat-model
description: >-
  Run an adversarial security review on a design, API, auth flow, service, or
  agent tool boundary before shipping. Map trust boundaries and concrete
  exploit paths instead of generic checklists, and recommend minimal
  mechanical controls. USE WHEN: reviewing authn/authz, multi-tenant
  isolation, untrusted inputs, webhooks, secret handling, or agent tool
  permissions. NOT FOR: general diff correctness (review), reliability or
  rollback planning (resilience), or logical argument audits (stress-test).
---

# Threat model

Switch into attacker mindset and trace concrete ways an adversary could abuse a change, service, or tool boundary. Read-only unless explicitly asked to apply fixes.

## Core rules

1. **Map boundaries before hunting bugs.** Name the assets worth protecting, the actors (unauthenticated, authenticated tenant, privileged operator, compromised dependency, untrusted prompt/tool output), and every place untrusted data crosses a trust boundary.
2. **Require concrete exploit paths.** Reject generic checklist warnings ("validate inputs", "use HTTPS"). Every finding must state the attacker's starting position, the exact request or sequence, the missing or bypassed control, and the real impact.
3. **Probe high-impact classes systematically.** Check authorization and tenant isolation (IDOR, privilege escalation, missing scope checks), injection (SQL, shell, template, header, prompt injection), SSRF and outbound egress abuse, secret leakage (logs, errors, git, env), path traversal or unsafe parsing, and missing rate or resource limits.
4. **Recommend mechanical, fail-closed controls.** Prefer boundary enforcement, least-privilege credentials, strict allowlists, and isolated execution over prose warnings or soft conventions.

## Output

Provide three compact blocks:

- **Scope and trust boundaries:** assets, actors, entrypoints, and untrusted input paths inspected.
- **Findings (ordered by severity):** for each issue, state attacker position, exact exploit path (`file:line` or component), concrete impact, and smallest mechanical fix.
- **Accepted risks and gaps:** threat classes or components not inspected (such as runtime infra or third-party dependencies).
