"""Synthetic subscription, deadline and maintenance failure cases."""

import copy
import importlib.util
import json
import unittest
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("funding_watch", ROOT / "tools/funding_watch.py")
funding = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(funding)


def fixture():
    return {
        "schema_version": 1,
        "repository_url": "https://example.org/research",
        "feed_base_url": "https://example.org/funding",
        "opportunities": [
            {
                "id": "synthetic-call",
                "title": "Synthetic research & technology",
                "track": "Open research",
                "geography": "Synthetic jurisdiction",
                "eligibility": "Synthetic eligible organizations",
                "deadline": "2027-01-03T12:00:00+01:00",
                "deadline_status": "confirmed",
                "time_basis": "Explicit synthetic CET deadline",
                "opens_on": "2026-12-17",
                "withdrawn": False,
                "sources": ["https://example.org/call"],
                "next_action": "Read the synthetic call",
                "last_verified": "2026-12-10",
                "updated_at": "2026-12-10T12:00:00Z",
                "revision": 1,
                "change": "Synthetic initial entry",
            }
        ],
    }


def unfolded(data):
    return funding.calendar(data).decode().replace("\r\n ", "")


class FundingWatchTests(unittest.TestCase):
    def test_confirmed_deadline_converts_to_utc_and_opening_is_separate(self):
        text = unfolded(fixture())
        self.assertIn("DTSTART:20270103T110000Z", text)
        self.assertIn("DTSTART;VALUE=DATE:20261217", text)
        self.assertEqual(text.count("BEGIN:VEVENT"), 2)
        self.assertEqual(text.count("BEGIN:VALARM"), 5)

    def test_summer_offset_and_non_european_offset(self):
        data = fixture()
        for value, expected in [
            ("2027-07-03T12:00:00+02:00", "20270703T100000Z"),
            ("2027-01-03T12:00:00-05:00", "20270103T170000Z"),
        ]:
            data["opportunities"][0]["deadline"] = value
            self.assertIn("DTSTART:" + expected, unfolded(data))

    def test_date_only_is_not_fabricated_midnight_cutoff(self):
        data = fixture()
        data["opportunities"][0].update(deadline="2027-03-09", deadline_status="preliminary")
        text = unfolded(data)
        self.assertIn("DTSTART;VALUE=DATE:20270309", text)
        self.assertIn("DTEND;VALUE=DATE:20270310", text)
        self.assertIn("PRELIMINARY: TIME UNVERIFIED:", text)
        self.assertIn("STATUS:TENTATIVE", text)
        self.assertNotIn("20270309T", text)

    def test_rolling_and_unknown_have_no_invented_deadline(self):
        for status in ("rolling", "unknown"):
            data = fixture()
            data["opportunities"][0].update(deadline=None, deadline_status=status, opens_on=None)
            funding.validate(data)
            self.assertNotIn("BEGIN:VEVENT", unfolded(data))
            self.assertIn(status, funding.markdown(data).decode())
            self.assertIn(status, funding.atom(data).decode())

    def test_identity_survives_correction_cancellation_and_repo_move(self):
        data = fixture()
        old = unfolded(data)
        data["opportunities"][0].update(
            deadline="2027-01-04T12:00:00+01:00", revision=2, withdrawn=True
        )
        data["repository_url"] = "https://example.org/new-owner"
        changed = unfolded(data)

        def uids(value):
            return [line for line in value.splitlines() if line.startswith("UID:")]

        self.assertEqual(uids(old), uids(changed))
        self.assertIn("SEQUENCE:2", changed)
        self.assertIn("STATUS:CANCELLED", changed)
        self.assertNotIn("BEGIN:VALARM", changed)

    def test_atom_revision_is_new_entry_and_xml_text_is_escaped(self):
        data = fixture()
        root = ET.fromstring(funding.atom(data))
        ns = {"a": funding.ATOM}
        old_id = root.find("a:entry/a:id", ns).text
        self.assertEqual(root.find("a:entry/a:title", ns).text, "Synthetic research & technology")
        data["opportunities"][0]["revision"] = 2
        new_root = ET.fromstring(funding.atom(data))
        self.assertNotEqual(old_id, new_root.find("a:entry/a:id", ns).text)
        self.assertEqual(root.find("a:id", ns).text, new_root.find("a:id", ns).text)

    def test_calendar_unicode_folding_and_escaping(self):
        data = fixture()
        title = "Åäö研究 " * 40 + "newline\nsemicolon;comma,backslash\\"
        data["opportunities"][0]["title"] = title
        raw = funding.calendar(data)
        self.assertTrue(all(len(line) <= 75 for line in raw.split(b"\r\n")))
        self.assertIn(funding.escape_ics(title), unfolded(data))
        self.assertNotIn(b"\n", raw.replace(b"\r\n", b""))

    def test_source_age_boundary_and_future_verification(self):
        data = fixture()
        self.assertEqual(funding.report(data, date(2026, 12, 16))[1], 0)
        text, failures = funding.report(data, date(2026, 12, 17))
        self.assertEqual(failures, 1)
        self.assertIn("SOURCE REVIEW DUE", text)
        self.assertEqual(funding.report(data, date(2026, 12, 9))[1], 1)

    def test_rolling_sources_also_become_stale(self):
        data = fixture()
        data["opportunities"][0].update(deadline=None, deadline_status="rolling", opens_on=None)
        self.assertEqual(funding.report(data, date(2026, 12, 23))[1], 0)
        self.assertEqual(funding.report(data, date(2026, 12, 24))[1], 1)

    def test_past_and_withdrawn_calls_do_not_trigger_upcoming_alerts(self):
        data = fixture()
        text, failures = funding.report(data, date(2027, 1, 4))
        self.assertEqual(failures, 0)
        self.assertNotIn("Within", text)
        data["opportunities"][0]["withdrawn"] = True
        self.assertNotIn("Within", funding.report(data, date(2026, 12, 10))[0])

    def test_initial_alert_band_and_opening(self):
        text, failures = funding.report(fixture(), date(2026, 12, 10))
        self.assertEqual(failures, 0)
        self.assertIn("Within 30 days", text)
        self.assertIn("Opening soon", text)

    def test_invalid_records_fail(self):
        for fields in [
            {"deadline": "2027-01-03T12:00:00"},
            {"deadline": None, "deadline_status": "confirmed"},
            {"deadline_status": "rolling"},
            {"sources": []},
            {"sources": ["javascript:alert(1)"]},
            {"opens_on": "2028-01-01"},
            {"revision": 0},
            {"withdrawn": "false"},
            {"last_verified": "2026-12-11"},
        ]:
            with self.subTest(fields=fields):
                data = fixture()
                data["opportunities"][0].update(fields)
                with self.assertRaises(ValueError):
                    funding.validate(data)
        data = fixture()
        data["opportunities"].append(copy.deepcopy(data["opportunities"][0]))
        with self.assertRaises(ValueError):
            funding.validate(data)

    def test_repository_registry_and_generated_files_match(self):
        directory = ROOT / "docs/funding"
        data = json.loads((directory / "opportunities.json").read_text())
        funding.validate(data)
        for name, content in funding.artifacts(data).items():
            with self.subTest(name=name):
                self.assertEqual((directory / name).read_bytes(), content)


if __name__ == "__main__":
    unittest.main()
