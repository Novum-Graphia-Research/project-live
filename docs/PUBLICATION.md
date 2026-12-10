# Publishing research without publishing private source material

Project LIVE publishes research questions, methods, code and inspectable evidence.
Private correspondence and personal records are not project documentation. Access
to material for analysis does not give permission to publish it. This applies to
people and agents, including material supplied in a conversation.

## What belongs in public

| Material | Publication rule |
| --- | --- |
| Published papers, official product documentation and public institutional pages | Cite the published source and use only the information needed for the research claim. |
| Research questions, models and synthetic examples | Publish after checking provenance, evidence status and possible identification through context. |
| Private emails, replies, signatures, contact details, meeting notes and drafts | Keep outside the repository. Develop a separate public research account without identifying the correspondent. |
| Personal medical history, complaints, device exports and identifiable narratives | Keep outside the repository, including branches and attachments. Use synthetic examples instead. |
| Potential collaborators, funders and institutions | Describe opportunities generically. Do not imply agreement, endorsement or participation from private contact. |

A person's publicly listed professional details do not make their private response
public. A citation to a published paper is different from attributing a private
statement. Naming someone as a collaborator or quoting correspondence requires
explicit permission for the specific public use, recorded privately. It must not
be inferred from permission to discuss, analyse or draft a reply.

## Before the first upload

1. Keep private source documents and working drafts outside every Git checkout.
   Create public text as a separate document from approved facts and public sources.
2. Review the complete outgoing commits, filenames and messages, not just the final
   diff. Removing a line in a later commit leaves it in the earlier commit.
3. Run the local tripwires below. Read the actual content as well: names, indirect
   identifiers, medical stories and confidential meaning are not reliably detected.
4. Review the publication surface separately: PR titles and bodies, issues, images,
   PDF metadata, notebooks, logs and attachments can also disclose information.
5. Publish only after that review. A draft PR and a feature branch in a public
   repository are public. API uploads and browser edits need the same review.

## Local checks

The project uses the established [pre-commit](https://pre-commit.com/) hook framework
with a small, dependency-free local checker. With pre-commit installed in your
normal development environment, install the repository's hooks:

```sh
pre-commit install
```

This installs checks for staged additions and commit messages. It does not change
GitHub settings. Review existing local hooks before installing; hooks are local to
a checkout and are not activated by cloning the repository.

Before pushing or uploading through an API, also check every outgoing commit.
Replace `origin/main` with the verified destination base when appropriate:

```sh
python3 tools/check_publication.py --staged
python3 tools/check_publication.py --range origin/main HEAD
```

The range check examines each commit, including intermediate additions later
removed, merge changes and commit messages. It does not fetch or upload anything.
The checker reports rule names without printing matched content or filenames.
Inspect the reported change locally, outside public logs. Review author and
committer identity separately; GitHub's noreply identity can avoid publishing a
personal email address in commit metadata.

Tripwires cover email addresses, international phone numbers, common email
headers, private-key markers and private-source filenames. Binary changes block
this check because they require a separate publication review. Existing public
bibliographic names are not treated as private by default. Reserved example email
domains and GitHub noreply addresses are permitted.

Commit-message checks also recognize the exact, complete Dependabot sign-off
line containing its public GitHub support identity. This exception applies only
to that line in commit messages, including the commit-msg hook. It does not
exempt a bot's PR, commit diff, file content, other GitHub addresses or surrounding
message text. Every intermediate commit and all other tripwires are still checked.
The line is not proof of bot authorship or authorization. This narrowly scoped
exception fixes false positives observed in dependency PRs #35–37; it introduces
no allowlist of private details and grants no workflow permission.

These are deliberately limited heuristics, not an anonymizer, a complete secret
scanner or proof of consent. They can miss private material and flag legitimate
public material. Resolve a finding by preparing a safe public version; do not
paste the matched text into an issue to explain it. Any necessary exception needs
a narrowly scoped, reviewed change to this policy and checker using synthetic
examples. Do not introduce a blanket skip or an allowlist of private details.

The PR workflow repeats the range check as a secondary signal. It runs **after
upload** and cannot prevent the first disclosure. Local hooks can be bypassed,
API writes bypass them, and a PR can alter its own checker. Human review remains
necessary; this does not assert server-side enforcement or independent review.

## Agent and reviewer responsibilities

A conversation is private working context, not a publication source. Use only the
minimum project facts explicitly intended for publication. Do not convert private
history into a README, case study, attribution, funding narrative or provenance
record. Never add real private details to scanner tests or deny lists.

Before any remote write, inspect the exact files and metadata that will be sent.
If publication permission is unclear, omit the personal material and continue
with the general research content. Ask only if that specific disclosure is
necessary. A request to improve the repository is not permission to publish its
creator's or correspondents' private lives.

## If information is exposed

Stop further publication and coordinate privately through [SECURITY.md](../SECURITY.md).
Do not repeat the information in a public incident report. A deletion commit is
not a history purge. An authorized administrator must assess branches, PRs, logs,
artifacts, caches and copies, and coordinate removal and any necessary credential
revocation. History rewriting and repository settings need separate authorization.
Use [GitHub's sensitive-data removal guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository);
removal from third-party clones cannot be guaranteed.
