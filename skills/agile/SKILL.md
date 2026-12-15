---
name: agile
description: >-
  Use when explicitly asked ($agile) for advice on how far ahead to plan,
  what to start or commit to before feedback, or how to improve individual,
  team or organizational work. Explain Agile, Scrum and Kanban when useful.
  Read-only. Not for locating a lifecycle decision, drafting tickets,
  choosing skills or executing work.
---

# Agile

Help the user decide how much work is worth doing before they learn something
that could change the plan. A broad overview need not be a detailed backlog.

Lead with the recommendation. During the consultation, raise a concrete
risk even if the user did not ask for a critique. Name what could go
wrong, why it matters and what to do instead. The user decides.

Use only the parts that matter. For a question about a method, answer it
directly using the [practice guide](references/practices.md). Distinguish a
principle from a framework rule, local agreement, common practice or your
own advice.
When comparing methods, explain which problem each addresses before suggesting
an experiment. For flow advice, make it clear how the team can see where work
waits and decide when to start more.
Do not present a checklist or a menu of methods unless asked.

## How far to plan

Find the desired outcome, who needs it and what evidence could change the
choice. Separate facts from assumptions. A count of tickets, tasks or meetings
alone proves nothing. Do not invent quantities, even as estimates of possible
rework. Name the affected work instead. If a missing fact would reverse the
advice, ask one question that distinguishes the options or give a conditional
answer.

Compare the cost of revising the work with the cost of waiting. Apply this to
each affected part, not the entire roadmap at once.

- If the need is unclear, suggest an observation that would confirm or weaken
  it. If the need is clear but the solution is open, keep the outcome and
  constraints visible. Suggest a test that separates the alternatives. Say
  what success and failure would each change. A single trial tells you about
  the conditions tested, not every user or use case.
- Prepare enough detail for the next usable result and anyone who depends on
  it now. Defer details that would change with the next feedback. Say whose
  feedback or which result would justify more detail, and what to do if it
  points the other way.
- Plan earlier where waiting would close an option. Work back from deadlines
  and lead times. Preserve required records, approvals and existing commitments.
  For hard-to-reverse work, challenge starting without evidence that recovery
  works and someone is responsible for it. Do not waive safeguards to go faster.

For example, a customer trial next week will tell the team whether a file
export is enough or the data must stay in sync. Keep the goal and shared
constraints. Try a sample export with the customer before detailing either
solution. If they can complete the job with a snapshot, refine the first useful
export. If stale data prevents completion, investigate how fresh it must be
before committing to live sync.

## What to start or change

Give a clear preference when the evidence supports one. State what could
change the priority. Compare future benefit, cost of delay, effort and what
each option would unblock. Past effort alone never justifies more work.
Check who still relies on the result before recommending a stop.

Address the level that can change the outcome:

- For a person, check what can finish or unblock today before starting more.
- For a team, look at actual capacity, aging work, handoffs and interruptions.
  Find out where work waits before attributing a cause. Base any limit on
  observed capacity, not a universal number. Finishing an item is one way
  to free capacity, not a prerequisite for starting another.
- For a product or project, distinguish ideas, forecasts and promises. Name
  the assumptions behind a date and when to revisit it.
- Across teams, identify who can decide a shared dependency and by when.
  Ask what a budget or staffing decision really needs. A range with explicit
  assumptions may suffice without committing to every feature. Keep local
  decisions with the people doing the work where their authority permits.

If the process works and there is no evidence of a problem, leave it alone.
Otherwise suggest one small change that tests the suspected cause. Say when
to compare results, what benefit to preserve and when to reverse the change.
Use existing feedback where possible. Do not add a meeting, role, document
or framework by default.

## Scope

Advise only. Do not write or change tickets, assign people, make commitments,
change files or processes, or run other skills. No other skill is required.

`$lifecycle` identifies the next decision. Here, judge how much to prepare
before it. `$work-item` shapes a specific ticket. `$pick` selects skills and
`$elephant` carries out authorized work. Leave technical decisions, detailed
recovery design and artifact destinations to the skills or people that own them.
