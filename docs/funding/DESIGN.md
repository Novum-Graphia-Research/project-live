# Public funding watch: implementation decision

Status: implementation merged in PR #34; operational status is recorded in
[the funding guide](README.md). Supports community reuse
under [R20](../requirements/LEDGER.md), following the project owner's request for
shared funding awareness without a budget.

## Problem and choice

Deadlines and eligibility scattered across conversation or private reminders do
not help the wider community. A static list alone silently becomes stale. The
smallest maintainable public service is a versioned source register with generated
Markdown, an iCalendar subscription and an Atom feed, plus visible freshness checks.

Alternatives considered: a private spreadsheet excludes followers; a manually
maintained calendar duplicates deadline data; a hosted database and mailing list
introduce accounts, deployment, personal data and delivery operations. The chosen
stdlib tool adds no package dependency, website, credential or write permission.

## Record contract, version 1

Each opportunity has a stable ID, title, track, geography, eligibility text,
official source URLs, `last_verified`, `updated_at`, positive integer `revision`,
change summary and next action. `deadline_status` is confirmed, preliminary,
rolling or unknown. Dated deadlines are ISO dates or timestamps with UTC offsets;
rolling and unknown deadlines are null. `time_basis` documents explicit or
interpreted time zones. `opens_on` is an optional calendar date. `withdrawn` retains
cancelled events rather than removing them from subscribers' calendars.

Calendar identities are deterministic UUIDs derived from call ID and event type;
they survive date corrections and repository moves. Revision controls iCalendar
sequence and Atom entry identity. Update timestamps are editorial record dates,
not evidence of an automated visit to a website. Generated files are reproducible
from the register and do not acquire a fresh timestamp on each build.

## Authority and failure handling

This tool does not infer funding decisions, eligibility, clinical benefit or
partnerships. It has no network access and cannot verify current source content.
The read-only workflow executes on GitHub-hosted runners with pinned actions,
non-persistent checkout credentials and no secrets. It writes only a run summary;
it cannot merge updates, publish releases or contact applicants. Source review and
publication approval remain separate. Existing reviewer-independence limits apply.

Invalid records and stale generated files fail checks. Source-review intervals
fail visibly in a separate scheduled job. Past deadlines are archived rather than
advertised as upcoming. Unknown cutoff times remain date reminders. Calendar
client alarm and refresh behavior are outside the generator's control. Unknown
sources and missed review cannot be converted into a claim of complete coverage.

## Acceptance and operational checks

- Confirm UTC conversion, date-only semantics, opening events, tentative and
  cancelled status, stable event identity, Atom escaping and Unicode line folding.
- Reject duplicate IDs, naive timestamps, unsupported states and missing sources.
- Verify stale-source reporting at boundaries and deterministic generated views.
- Run normal repository checks and publication review before the first upload.
- After merge, verify raw feed URLs, a scheduled run and at least one calendar
  and feed client. These operational checks are not established by unit tests.

Revisit the design if community update volume exceeds the review process, sources
need structured APIs, or independent maintenance becomes available. Do not solve
that by silently granting a workflow write authority.
