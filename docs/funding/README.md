# Funding watch

**Open funding information for Project LIVE and the wider community.**

Find opportunities, check who can apply, and prepare before a deadline becomes
urgent. This resource covers human–technology research, open engineering and
relevant company innovation. An entry can be useful to a community researcher or
another open project even when Project LIVE itself cannot apply.

Start with the [opportunity register](OPPORTUNITIES.md). Each entry records its
official sources, eligibility limits, deadline evidence, last verification and
next action. [Sources and coverage](SOURCES.md) identifies where to look for new
calls. This is a shared discovery resource, not a budget or application pipeline.

## Follow updates

| Need | Follow |
| --- | --- |
| Deadline and opening reminders | Subscribe by URL to the [funding calendar](https://raw.githubusercontent.com/Novum-Graphia-Research/project-live/main/docs/funding/calendar.ics) in a calendar application. A downloaded import is only a snapshot. |
| New calls and changed records | Add the [Atom feed](https://raw.githubusercontent.com/Novum-Graphia-Research/project-live/main/docs/funding/updates.atom) to a feed reader. New revisions have new entry identifiers. |
| Propose a missing call or correction | Use the [funding opportunity issue form](https://github.com/Novum-Graphia-Research/project-live/issues/new?template=funding_opportunity.yml). Cite the official announcement. |
| Inspect maintenance health | Check [Funding watch workflow runs](https://github.com/Novum-Graphia-Research/project-live/actions/workflows/funding-watch.yml) and the verification dates in the register. A stale-source failure means review is needed. |

**Operational status — 10 December 2026:** the registry, generated subscriptions
and scheduled workflow are present on `main`. A [manual post-transfer run](https://github.com/Novum-Graphia-Research/project-live/actions/runs/48653095492)
passed generated-file and source-age checks at `e11ca5ee`. Both raw subscription
URLs were retrieved at the new location. This verifies publication and an actual
workflow execution, not future schedule delivery or current funder availability.
Calendar/feed client refresh and notifications remain untested. No hosted website,
mailing list or subscriber database is required.

Calendar events include reminders 60, 30, 14, 7 and 1 day before a deadline.
Calendar clients may ignore imported alarms or refresh slowly: configure local
notifications and check the funder's page. A date-only event means **cutoff time
unverified**, not permission to submit until midnight. Preliminary calls are
marked tentative. Rolling and unknown deadlines appear in the register and feed,
without invented calendar deadlines. Opening dates are separate all-day reminders.

The calendar and feed change when reviewed registry updates reach `main`.
GitHub workflow summaries do not push notifications to calendar subscribers.
External source checking and approving updates are therefore necessary parts of
the service; the scheduled workflow only checks the recorded information.

## Review cycle

1. Discover calls using the [source directory](SOURCES.md), official newsletters
   and community submissions. Search for new calls as well as revisiting old ones.
2. Read the official call and relevant rules. Identify **all required stages**:
   expression of interest, nomination, partner deadline, full application and
   host approval. Create separate records for independently closing stages.
3. Check eligibility before assigning relevance: country, entity type, career
   stage, institutional status, partners, licensing and fund-specific policies.
4. Update the JSON record, increment `revision`, set `updated_at`, explain the
   change and regenerate the views. Only advance `last_verified` after actually
   reading the authoritative source. Failed retrieval is not verification.
5. Submit a focused PR. Publication and source review precede merge. The current
   maintainer owns triage and approval; contributors can perform source checks.
   No separate editorial team or guaranteed response time is established.
6. Recheck dated calls at least every 14 days, and every 7 days within 60 days of
   closing. Review rolling leads and watchlist directories every 14 days. The
   workflow fails when this interval expires, making a maintenance gap visible.

The workflow runs daily and can be dispatched manually after merge. The public
source-review process remains human-reviewed; it does not fetch funder websites,
submit applications, contact organizations or silently change deadlines. A private
reminder is not a substitute for publishing verified updates for everyone.

## Contribute or run your own watch

The source is [opportunities.json](opportunities.json); no extra Python dependency
is needed. From the repository root, using Python 3.11 or later:

```sh
python3 tools/funding_watch.py generate
python3 tools/funding_watch.py check
python3 tools/funding_watch.py report
python3 -m unittest discover -s tests -p 'test_funding_watch.py' -v
```

`report --as-of 2026-12-10` reproduces the initial dated check. It reports deadlines
inside 60/30/14/7/1-day bands, upcoming openings and overdue source reviews. It
does not validate current availability online. Regular CI checks generated-file
consistency through the tests; freshness is a separate scheduled job so an
unrelated code PR is not blocked by an aging funding record.

Keep the stable `id` for corrections to a call and its calendar events. Give a
new annual call a new ID. Retain the original deadline and set `withdrawn: true`
for a cancellation; regeneration emits cancelled events with the same UIDs.
Do not delete a previously published event to communicate cancellation. A changed
deadline must increment the revision so subscribed clients can reconcile it.
Git history preserves prior revisions; the Atom feed shows the current revision
of each record, so readers should not treat it as a complete historical archive.

## Continuity and limits

The repository moved to **Novum-Graphia-Research** on 10 December 2026. Use the
calendar and Atom URLs above for new subscriptions and update existing
subscriptions to these addresses. Calendar event UIDs, sequence values and Atom
entry IDs are preserved by this move; no funding deadline or source-verification
date changes as part of the migration.

The initial register has eight dated calls plus rolling leads and international
watchlist sources. It is not a complete worldwide grants database. Directory
entries are discovery tasks, not assertions that a suitable call is open.
Country and applicant restrictions remain visible even when they exclude the
project maintaining this list. Awards, collaborations and eligibility are never
implied by inclusion.

After a repository transfer, update `repository_url`, `feed_base_url` and the links
on this page; regenerate and test the new raw URLs. Keep stable event IDs and
announce the subscription migration. Do not rely on GitHub redirects indefinitely.
If the watch stops being maintained, mark it inactive visibly and retain the last
verification dates rather than giving stale information a fresh date.

Private correspondence, applicant details, health data and unpublished financial
information do not belong in this directory or its issues. Follow the
[publication policy](../PUBLICATION.md). Listing funders does not imply support
or endorsement. Project LIVE continues its research independently of any
particular funding decision.

The [implementation decision](DESIGN.md) records scope, alternatives and checks.
