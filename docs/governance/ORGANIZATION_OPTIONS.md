# Company organization and repository transition

**Current home: [Novum-Graphia-Research/project-live](https://github.com/Novum-Graphia-Research/project-live).**
The maintainer transferred the existing repository on 10 December 2026.
Novum Graphia Research AB is the organizational home; `thebookoftheway3` remains
the developer, maintainer and CODEOWNER. This record implements the previously
prepared transition and supports R20 / LIVE-016. It grants no new privileges.

## Identity and structure

| Layer | Public presentation |
| --- | --- |
| Company | Novum Graphia Research AB: organizational identity and programme overview |
| Programme | Project LIVE: research question, current work, direction and evidence |
| Research | Programme, methods, sources, formal examples and study development |
| Engineering | Surfer OS, work packages, implementation and reproducible verification |

Organization ownership is distinct from development identity and contributor
copyright. The transfer does not relicense work, assign copyright, establish
independent governance or change release authority. The organization profile's
source is [ORGANIZATION_PROFILE.md](ORGANIZATION_PROFILE.md); its publication
location is `.github/profile/README.md` in the company's separate profile repository.

## Verified after transfer — 10 December 2026

| Check | Observation |
| --- | --- |
| Repository identity | GitHub repository ID `1432220299` is unchanged. The owner is now `Novum-Graphia-Research`, visibility public, default branch `main`. |
| Main continuity | Main remains `e11ca5ee46394072d1ad25142a39496d218e243a`, tree `7415f31073d48ce61f58ce26a110227c6e202ff3`, matching the pre-transfer snapshot. |
| Research branches and PRs | Research heads and PRs #24–28 remain available with their recorded heads. Dependabot closed #18–20 and opened replacements #35–37; those are update activity, not missing research history. |
| Developer access | The repository access page identifies `thebookoftheway3` as admin through organization ownership and shows direct write access. One organization member, no team access, base role Read. CODEOWNERS continues to name that account. |
| Main protection | Read-only inspection of rule `85303193`: PR required, strict/up-to-date checks `Python 3.11` and `Python 3.12` from GitHub Actions, conversation resolution required, stale approvals dismissed. |
| Bypass and destructive operations | Administrator enforcement is enabled. Specified PR bypass actors and restricted-pusher/review-dismissal lists are not enabled. Force pushes and branch deletion are disabled. The repository rulesets endpoint returns an empty list. No protection was changed during this follow-up. |
| Review limitation | Independent approvals, CODEOWNER approval and latest-push approval are not required. The existing single-maintainer limitation remains; an agent is not an independent reviewer. |
| App connection | The development connection lists the organization installation and reports admin/push permission for the migrated repo. |
| Workflows | Shadow simulation tests and Funding watch are active under their original workflow IDs. Post-transfer Dependabot simulation runs passed. Publication review executed but blocked a commit-message email pattern in #37; this is a separate publication-review finding, not an Actions outage. |

The protection API was inaccessible to the integration (HTTP 403); the protection
observations above were obtained from the authenticated GitHub settings UI without
saving changes. The dated [October baseline](../security/BASELINE.md) remains
historical evidence, not a claim that every security setting was re-audited here.

## Link and subscription continuity

Update working clones to the canonical destination:

```sh
git remote set-url origin https://github.com/Novum-Graphia-Research/project-live.git
```

Active documentation, research links and funding subscription addresses use the
organization owner. Historical observations retain their original owner where
that is part of the evidence. Commit-pinned research links keep their exact SHAs
and evidence status. Do not recreate the old repository path: that can destroy
GitHub's redirects.

The [funding watch](../funding/README.md) keeps stable calendar event UIDs and Atom
entry IDs. This migration changes repository/feed URLs, not funding deadlines,
source-verification dates or record revisions. Readers should update subscription
addresses to the canonical organization URLs. Regeneration and tests must preserve
existing event identity so the move does not create duplicate deadline reminders.

## Operational evidence

The public [company profile](https://github.com/Novum-Graphia-Research) was
published through the maintainer's signed-in session. Its source is
[profile commit dbe858b](https://github.com/Novum-Graphia-Research/.github/commit/dbe858b0378b8c5e2f4282e0049a803aef6730bb),
authored by `thebookoftheway3`. Project LIVE is pinned on the organization page.
The app installation covers the project repository; its write request to the
separate profile repo was denied, so no additional app access was granted.

[Funding watch run 48653095492](https://github.com/Novum-Graphia-Research/project-live/actions/runs/48653095492)
passed on unchanged main `e11ca5ee` after manual dispatch by `thebookoftheway3`.
Both raw subscription URLs were retrievable at the new owner. Local migration
checks passed: 13 funding tests, generated-file consistency, Markdown lint and
unchanged registry records/calendar bytes/Atom entry IDs. The check is an offline
registry assessment; it does not refresh official source-verification dates.
Template/YAML checks and changed relative links passed. Synthetic replay retained
six records with pump authorization denied. The full local suite ran 102 tests:
99 passed and three file-output tests failed because this workspace places
temporary directories inside a Git checkout, which the existing privacy guard
rejects. No runtime or test code was changed; the clean GitHub runner is the
required validation environment for the migration PR.

## Remaining verification and operational limits

- Record the migration PR's required CI results and verify the regenerated Atom
  self-link on `main` after merge. The new URLs currently serve the existing files.
- Calendar/feed-client refresh and notification delivery require client-specific
  testing; generator tests do not establish delivery.
- Organization recovery, additional administrators, all installed apps/tokens and
  the complete security configuration are outside this migration check. No new
  account, secret or private correspondence is published by this record.

## Official setup references

- [Transfer a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository)
- [About organization accounts](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/about-organizations)
- [Customize an organization profile](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile)
