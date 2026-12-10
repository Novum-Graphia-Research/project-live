# Company organization and repository transition

**Proposed destination: a GitHub organization for Novum Graphia Research AB.**
Prepared 10 December 2026. No organization has been created and no repository,
permission or setting has been changed by this document. The organization handle
and contact details have not been selected for publication.

## Identity and structure

Novum Graphia Research AB develops Project LIVE. The proposed organization represents
the company; Project LIVE remains a named research and engineering programme within
it. The repository keeps the name `project-live`.

| Layer | Public presentation |
| --- | --- |
| Company | Novum Graphia Research AB: organizational identity and programme overview |
| Programme | Project LIVE: research question, current work, direction and evidence |
| Research | Programme, methods, sources, formal examples and study development |
| Engineering | Surfer OS, work packages, implementation and reproducible verification |

A company organization gives the work a durable administrative home and a coherent
public identity. It does not by itself establish independent governance, research
validation or a transfer of contributors' copyright. Existing licence grants and
attribution remain in force.

## Order of work

1. Finish the repository presentation and publication safeguards. Resolve failing
   CI checks and record current implementation and research status accurately.
2. Create the company organization from the maintainer's personal GitHub account.
   Select an available handle and a company-controlled contact address. Review which
   profile fields are public; do not copy contact details from private correspondence.
3. Prepare the organization profile using the [profile draft](ORGANIZATION_PROFILE.md).
   Keep the company identity and the Project LIVE programme distinct.
4. Review the exact transfer: destination handle, repositories, plan/features,
   permissions and integrations. Obtain the owner's explicit transfer authorization.
5. Transfer the existing repository, preserve history, and verify it at the new
   address. Update links and administrative records to match the observed result.

Organization creation can happen before the cleanup is complete. Repository
transfer and announcing the new public home should follow the review.

## Creating the organization

Use **GitHub account Settings → Organizations → New organization**. Follow the
current setup prompts and choose the account plan according to the required
features. A personal account remains the login used to administer the organization;
there is no need to share a company login among contributors.

Set the display name to **Novum Graphia Research AB**. Select the company as the
organization's owner where the setup asks about ownership. Supply company and
billing information only in the fields intended for that purpose. A public profile
should contain only deliberately published company details.

The initial administrator can be the current maintainer. Record the single-owner
recovery limitation and plan a trusted second owner when an appropriate person is
available. Do not invent a committee or require unrelated people to receive company
control just to establish the organization. Repository access and research review
roles can be granted separately with the permissions each person needs.

## Transfer review

Transfer the existing `project-live` repository through **Repository Settings →
General → Danger Zone → Transfer**. The receiving organization must allow the
transferring account to create repositories and must not already contain a
repository named `project-live` or an incompatible fork in the same network.

Before the final action, record the current commit, branches, open PRs, repository
rules, collaborators, Actions configuration and integrations. Confirm the
organization's default permissions and the plan's support for required features.
Review confidential settings privately; do not export secrets into a public record.

GitHub preserves repository history, issues and PRs and provides redirects for the
repository's old URLs. Update remotes and links anyway. Do not recreate a repository
at the old path, since that can destroy redirects. Pages URLs, packages and external
integrations require their own checks if present.

After transfer, verify the default branch and commit, PRs, collaborator/team access,
required checks, workflows, security reporting and connected applications. Record
what was actually verified in the security baseline. Do not label proposed controls
as enabled. Confirm the public README, profile and contribution links work without
being signed in before announcing the organization.

## Scope and review

This proposal changes documentation and affiliation descriptions only. It grants no
access and moves no repositories. The current maintainer remains the administrator
of the personal-account repository until a transfer is executed and verified.
No independent human review of this migration has yet been recorded. Creation,
transfer, paid plans and security-setting changes are separate actions requiring
the owner's identified choices and authorization.

## Official setup references

- [Create an organization](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/creating-a-new-organization-from-scratch)
- [About organization accounts](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/about-organizations)
- [Transfer a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository)
