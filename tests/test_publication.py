"""Synthetic checks of publication tripwires and intermediate Git history."""

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "tools" / "check_publication.py"
SPEC = importlib.util.spec_from_file_location("publication", TOOL)
publication = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(publication)
BOT_SIGNOFF = "Signed-off-by: dependabot[bot] <" + "support" + "@" + "github.com>"


class PublicationRules(unittest.TestCase):
    def test_contact_and_key_markers(self):
        address = "synthetic" + "@" + "research.invalid"
        phone = "+1 " + "202 555 0100"
        key = "-----BEGIN " + "PRIVATE KEY-----"
        self.assertIn("email address", publication.findings(address))
        self.assertIn("international phone number", publication.findings(phone))
        self.assertIn("private key", publication.findings(key))

    def test_public_examples_and_bibliography(self):
        self.assertEqual(publication.findings("contact@example.org; Bainbridge (1983)"), [])
        self.assertEqual(publication.findings("123+synthetic@users.noreply.github.com"), [])

    def test_correspondence_requires_multiple_headers(self):
        self.assertEqual(publication.findings("Subject: a modelling example"), [])
        self.assertIn("correspondence headers", publication.findings("From: Author\nTo: Reader"))

    def test_public_bot_signoff_is_commit_message_only(self):
        for ending in ("", "\n"):
            message = "Update a dependency\n\n" + BOT_SIGNOFF + ending
            self.assertEqual(publication.commit_message_findings(message), [])
            self.assertEqual(publication.findings(message), ["email address"])

    def test_bot_signoff_requires_exact_complete_line(self):
        for line in (
            BOT_SIGNOFF.replace("dependabot[bot]", "synthetic[bot]"),
            BOT_SIGNOFF.replace("support", "synthetic"),
            BOT_SIGNOFF.replace("github.com", "research.invalid"),
            BOT_SIGNOFF.replace("github.com", "github.com.research.invalid"),
            BOT_SIGNOFF.replace("Signed-off-by", "signed-off-by"),
            "> " + BOT_SIGNOFF,
            " " + BOT_SIGNOFF,
            BOT_SIGNOFF + " extra text",
        ):
            with self.subTest(line=line):
                self.assertIn("email address", publication.commit_message_findings(line))

    def test_bot_signoff_does_not_hide_other_message_findings(self):
        cases = (
            ("synthetic" + "@" + "research.invalid", "email address"),
            ("synthetic" + "@" + "github.com", "email address"),
            ("+1 " + "202 555 0100", "international phone number"),
            ("-----BEGIN " + "PRIVATE KEY-----", "private key"),
            ("From: Synthetic\nTo: Reader", "correspondence headers"),
        )
        for payload, rule in cases:
            for message in (payload + "\n" + BOT_SIGNOFF, BOT_SIGNOFF + "\n" + payload):
                with self.subTest(rule=rule):
                    self.assertIn(rule, publication.commit_message_findings(message))

    def test_removed_content_not_scanned_as_addition(self):
        address = "synthetic" + "@" + "research.invalid"
        patch = f"--- a/a\n+++ b/a\n-{address}\n+General research question\n".encode()
        self.assertEqual(publication.findings(publication.additions(patch)), [])


class PublicationGit(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Synthetic test")
        self.git("config", "user.email", "test@example.org")
        self.write("README.md", "Public research\n")
        self.commit("Synthetic baseline")
        self.base = self.git("rev-parse", "HEAD").stdout.strip()

    def git(self, *args):
        return subprocess.run(
            ["git", *args], cwd=self.repo, check=True, capture_output=True, text=True
        )

    def write(self, name, content):
        (self.repo / name).write_text(content)

    def commit(self, message):
        self.git("add", ".")
        self.git("-c", "core.hooksPath=/dev/null", "commit", "-qm", message)

    def check(self, *args):
        return subprocess.run(
            [sys.executable, str(TOOL), *args], cwd=self.repo, capture_output=True, text=True
        )

    def test_safe_staged_content(self):
        self.write("research.md", "A general research question.\n")
        self.git("add", ".")
        self.assertEqual(self.check("--staged").returncode, 0)

    def test_staged_private_source_filename(self):
        self.write("synthetic.eml", "Ordinary synthetic text")
        self.git("add", ".")
        result = self.check("--staged")
        self.assertEqual(result.returncode, 1)
        self.assertNotIn("synthetic.eml", result.stdout)

    def test_intermediate_commit_and_no_content_in_output(self):
        address = "synthetic" + "@" + "research.invalid"
        self.write("research.md", address + "\n")
        self.commit("Synthetic intermediate")
        self.write("research.md", "Generalized example\n")
        self.commit("Synthetic replacement")
        result = self.check("--range", self.base, "HEAD")
        self.assertEqual(result.returncode, 1)
        self.assertIn("email address", result.stdout)
        self.assertNotIn(address, result.stdout + result.stderr)

    def test_merged_branch_history(self):
        self.git("checkout", "-qb", "synthetic-side")
        address = "synthetic" + "@" + "research.invalid"
        self.write("side.md", address + "\n")
        self.commit("Synthetic side addition")
        self.write("side.md", "Generalized example\n")
        self.commit("Synthetic side replacement")
        self.git("checkout", "-qb", "synthetic-target", self.base)
        self.write("main.md", "General question\n")
        self.commit("Synthetic target addition")
        self.git("merge", "--no-ff", "synthetic-side", "-m", "Synthetic merge")
        result = self.check("--range", self.base, "HEAD")
        self.assertEqual(result.returncode, 1)
        self.assertIn("email address", result.stdout)
        self.assertNotIn(address, result.stdout + result.stderr)

    def test_commit_message(self):
        address = "synthetic" + "@" + "research.invalid"
        self.write("research.md", "General question\n")
        self.commit("Synthetic message " + address)
        result = self.check("--range", self.base, "HEAD")
        self.assertEqual(result.returncode, 1)
        self.assertIn("message: email address", result.stdout)
        self.assertNotIn(address, result.stdout + result.stderr)

    def test_message_hook(self):
        path = self.repo / "message"
        path.write_text("Synthetic " + "person" + "@" + "research.invalid")
        self.assertEqual(self.check("--message-file", str(path)).returncode, 1)

    def test_bot_signoff_in_range_and_message_hook(self):
        message = "Update a synthetic dependency\n\n" + BOT_SIGNOFF
        self.write("research.md", "General question\n")
        self.commit(message)
        self.assertEqual(self.check("--range", self.base, "HEAD").returncode, 0)
        path = self.repo / "message"
        path.write_text(message)
        self.assertEqual(self.check("--message-file", str(path)).returncode, 0)
        address = "synthetic" + "@" + "research.invalid"
        path.write_text(message + "\n" + address)
        result = self.check("--message-file", str(path))
        self.assertEqual(result.returncode, 1)
        self.assertNotIn(address, result.stdout + result.stderr)

    def test_bot_message_does_not_exempt_file_content(self):
        self.write("research.md", BOT_SIGNOFF + "\n")
        self.git("add", ".")
        self.assertEqual(self.check("--staged").returncode, 1)
        self.commit("Update synthetic data\n\n" + BOT_SIGNOFF)
        result = self.check("--range", self.base, "HEAD")
        self.assertEqual(result.returncode, 1)
        self.assertIn("email address", result.stdout)
        self.assertNotIn(BOT_SIGNOFF, result.stdout + result.stderr)

    def test_bot_signoff_does_not_hide_removed_message_content(self):
        address = "synthetic" + "@" + "research.invalid"
        self.write("research.md", "First synthetic observation\n")
        self.commit("Synthetic message " + address + "\n\n" + BOT_SIGNOFF)
        self.write("research.md", "Second synthetic observation\n")
        self.commit("Synthetic replacement\n\n" + BOT_SIGNOFF)
        result = self.check("--range", self.base, "HEAD")
        self.assertEqual(result.returncode, 1)
        self.assertIn("message: email address", result.stdout)
        self.assertNotIn(address, result.stdout + result.stderr)

    def test_binary_requires_review(self):
        (self.repo / "sample.bin").write_bytes(b"\0synthetic")
        self.git("add", ".")
        result = self.check("--staged")
        self.assertEqual(result.returncode, 1)
        self.assertIn("binary change", result.stdout)

    def test_invalid_ref_fails_closed_without_echo(self):
        result = self.check("--range", "--bad-ref", "HEAD")
        self.assertNotEqual(result.returncode, 0)

    def test_clean_range(self):
        self.write("research.md", "A general research question.\n")
        self.commit("Add synthetic question")
        self.assertEqual(self.check("--range", self.base, "HEAD").returncode, 0)


if __name__ == "__main__":
    unittest.main()
