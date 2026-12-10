#!/usr/bin/env python3
"""Local publication tripwires; no network, raw matches or confidentiality guarantee."""

import argparse
import re
import subprocess
import sys

EMAIL = re.compile(r"[\w.+%-]+@(?:[\w-]+\.)+[A-Za-z]{2,}")
PHONE = re.compile(r"(?<!\w)\+\d[\d ()-]{7,}\d")
MAIL_HEADER = re.compile(r"^(?:From|To|Cc|Bcc|Subject|Sent|Från|Till|Ämne|Skickat):\s", re.I)
PRIVATE_KEY = re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----")
PRIVATE_PATH = re.compile(
    r"(?:^|/)(?:correspondence|patient-records|private-drafts)(?:/|$)|\.(?:eml|msg|mbox|vcf)$", re.I
)
EXAMPLE_DOMAINS = {"example.com", "example.org", "example.net"}
# Public service identity, matched only as a complete commit-message line.
DEPENDABOT_SIGNOFF = re.compile(r"(?m)^Signed-off-by: dependabot\[bot\] <support@github\.com>$")


def findings(text):
    """Return rule names only; never include sensitive matches in output."""
    found = set()
    for match in EMAIL.finditer(text):
        domain = match.group().rsplit("@", 1)[1].lower()
        if domain not in EXAMPLE_DOMAINS and domain != "users.noreply.github.com":
            found.add("email address")
    if PHONE.search(text):
        found.add("international phone number")
    if sum(bool(MAIL_HEADER.match(line)) for line in text.splitlines()) >= 2:
        found.add("correspondence headers")
    if PRIVATE_KEY.search(text):
        found.add("private key")
    return sorted(found)


def commit_message_findings(text):
    """Permit the exact public bot sign-off; scan all remaining message text."""
    return findings(DEPENDABOT_SIGNOFF.sub("", text))


def git(*args):
    return subprocess.run(
        ["git", "-c", "core.quotePath=true", *args],
        input=b"",
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    ).stdout


def additions(patch):
    """Inspect added lines only, keeping contiguous mail headers together."""
    return "\n".join(
        line[1:]
        for line in patch.decode("utf-8", errors="replace").splitlines()
        if line.startswith("+") and not line.startswith("+++ ")
    )


def check_diff(args, label):
    problems = []
    paths = git("diff", *args, "--name-only", "--diff-filter=ACMR", "-z", "--")
    for index, path in enumerate(paths.split(b"\0"), 1):
        if path and PRIVATE_PATH.search(path.decode("utf-8", errors="replace")):
            problems.append(f"{label}, path {index}: private-source filename")
    patch = git("diff", *args, "--no-ext-diff", "--no-textconv", "--no-renames", "-U0", "--")
    for rule in findings(additions(patch)):
        problems.append(f"{label}: {rule}")
    if any(line.startswith((b"GIT binary patch", b"Binary files ")) for line in patch.splitlines()):
        problems.append(f"{label}: binary change requires separate publication review")
    return problems


def resolve(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").strip().decode()


def check_range(base, head):
    base, head = resolve(base), resolve(head)
    commits = git("rev-list", "--reverse", f"{base}..{head}").splitlines()
    problems = []
    for index, commit in enumerate(commits, 1):
        sha = commit.decode()
        label = f"commit {index}"
        message = git("show", "-s", "--format=%B", sha).decode("utf-8", errors="replace")
        problems.extend(f"{label} message: {rule}" for rule in commit_message_findings(message))
        parents = git("show", "-s", "--format=%P", sha).split()
        # Every parent matters: a merge can introduce material on either side.
        for parent in parents:
            problems.extend(check_diff([parent.decode(), sha], label))
        if not parents:
            empty = git("hash-object", "-t", "tree", "--stdin").strip().decode()
            problems.extend(check_diff([empty, sha], label))
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--staged", action="store_true")
    mode.add_argument("--range", nargs=2, metavar=("BASE", "HEAD"))
    mode.add_argument("--message-file")
    args = parser.parse_args()
    try:
        if args.staged:
            problems = check_diff(["--cached"], "staged changes")
        elif args.range:
            problems = check_range(*args.range)
        else:
            with open(args.message_file, encoding="utf-8") as source:
                problems = [
                    f"commit message: {rule}" for rule in commit_message_findings(source.read())
                ]
    except (OSError, UnicodeError, subprocess.CalledProcessError):
        print("Publication check could not complete; stop and inspect locally.", file=sys.stderr)
        return 2
    for problem in sorted(set(problems)):
        print(f"BLOCKED: {problem}")
    if problems:
        print("No matched content is printed. Review locally; see docs/PUBLICATION.md.")
        return 1
    print("Publication tripwires passed. Human review of context and identity is still required.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
