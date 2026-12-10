"""Build public funding views and flag review gaps, without network access."""

import argparse
import json
import re
import sys
import uuid
import xml.etree.ElementTree as ET
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / "docs" / "funding"
NAMESPACE = uuid.UUID("9ef83cc7-0110-4b6d-a59d-4c8a9b084832")
ATOM = "http://www.w3.org/2005/Atom"
STATUSES = {"confirmed", "preliminary", "rolling", "unknown"}


def moment(value):
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError("Timestamp needs a UTC offset")
    return result


def deadline_day(item):
    value = item["deadline"]
    return date.fromisoformat(value[:10]) if value else None


def validate(data):
    if data["schema_version"] != 1 or not data["opportunities"]:
        raise ValueError("Unsupported or empty registry")
    seen = set()
    for url in (data["repository_url"], data["feed_base_url"]):
        validate_url(url)
    for item in data["opportunities"]:
        identity = item["id"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", identity) or identity in seen:
            raise ValueError("Invalid or duplicate opportunity ID")
        seen.add(identity)
        for field in (
            "title",
            "track",
            "geography",
            "eligibility",
            "time_basis",
            "next_action",
            "change",
        ):
            if not isinstance(item[field], str) or not item[field].strip():
                raise ValueError(f"Missing text: {field}")
        status = item["deadline_status"]
        if status not in STATUSES:
            raise ValueError("Unknown deadline status")
        if (item["deadline"] is None) != (status in {"rolling", "unknown"}):
            raise ValueError("Deadline and evidence status disagree")
        end = deadline_day(item)
        if end and len(item["deadline"]) != 10:
            moment(item["deadline"])
        if item["opens_on"]:
            start = date.fromisoformat(item["opens_on"])
            if end and start > end:
                raise ValueError("Opening follows deadline")
        checked = date.fromisoformat(item["last_verified"])
        if moment(item["updated_at"]).date() < checked:
            raise ValueError("Update predates source verification")
        if type(item["revision"]) is not int or item["revision"] < 1:
            raise ValueError("Revision must be a positive integer")
        if type(item["withdrawn"]) is not bool or not item["sources"]:
            raise ValueError("Withdrawal flag and source links are required")
        for url in item["sources"]:
            validate_url(url)


def validate_url(url):
    parsed = urlparse(url)
    if (
        parsed.scheme != "https"
        or not parsed.hostname
        or parsed.username
        or any(character.isspace() or character in '<>"' for character in url)
    ):
        raise ValueError("Expected a public HTTPS source URL")


def identity(value):
    return "urn:uuid:" + str(uuid.uuid5(NAMESPACE, value))


def escape_ics(value):
    return value.replace("\\", "\\\\").replace("\n", "\\n").replace(";", "\\;").replace(",", "\\,")


def fold_ics(line):
    """Fold at 75 UTF-8 octets without splitting a code point (RFC 5545)."""
    lines, current = [], ""
    for character in line:
        if len((current + character).encode("utf-8")) > 75:
            trimmed = current.rstrip(" ")
            if not trimmed:
                raise ValueError("Calendar text contains an excessive run of spaces")
            lines.append(trimmed)
            current = " " + current[len(trimmed) :]
        current += character
    return "\r\n".join([*lines, current])


def stamp(value):
    return moment(value).astimezone(UTC).strftime("%Y%m%dT%H%M%SZ")


def description(item):
    deadline = item["deadline"] or item["deadline_status"]
    return (
        f"Deadline: {deadline} ({item['deadline_status']}). {item['time_basis']}.\n"
        f"Who: {item['eligibility']}\nWhere: {item['geography']}\n"
        f"Next: {item['next_action']}\nVerified: {item['last_verified']}. "
        "Check the official call before relying on this record.\n" + "\n".join(item["sources"])
    )


def calendar(data):
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Project LIVE//Funding Watch//EN",
        "CALSCALE:GREGORIAN",
        "X-WR-CALNAME:Project LIVE funding opportunities",
    ]
    for item in data["opportunities"]:
        events = [("deadline", item["deadline"]), ("opens", item["opens_on"])]
        for kind, value in events:
            if value is None:
                continue
            qualifier = "PRELIMINARY: " if item["deadline_status"] == "preliminary" else ""
            date_only = len(value) == 10
            if date_only and kind == "deadline":
                qualifier += "TIME UNVERIFIED: "
            status = (
                "CANCELLED"
                if item["withdrawn"]
                else ("TENTATIVE" if item["deadline_status"] == "preliminary" else "CONFIRMED")
            )
            lines.extend(
                [
                    "BEGIN:VEVENT",
                    f"UID:{identity(item['id'] + '-' + kind)}",
                    f"DTSTAMP:{stamp(item['updated_at'])}",
                    f"LAST-MODIFIED:{stamp(item['updated_at'])}",
                    f"SEQUENCE:{item['revision']}",
                    f"STATUS:{status}",
                    "TRANSP:TRANSPARENT",
                    "SUMMARY:" + escape_ics(qualifier + item["title"] + " — " + kind),
                    "DESCRIPTION:" + escape_ics(description(item)),
                    "URL:" + item["sources"][0],
                ]
            )
            if date_only:
                day = date.fromisoformat(value)
                lines.extend(
                    [
                        f"DTSTART;VALUE=DATE:{day:%Y%m%d}",
                        f"DTEND;VALUE=DATE:{day + timedelta(days=1):%Y%m%d}",
                    ]
                )
            else:
                lines.append("DTSTART:" + stamp(value))
            if kind == "deadline" and not item["withdrawn"]:
                for days in (60, 30, 14, 7, 1):
                    lines.extend(
                        [
                            "BEGIN:VALARM",
                            "ACTION:DISPLAY",
                            f"TRIGGER:-P{days}D",
                            "DESCRIPTION:Review funding deadline and eligibility",
                            "END:VALARM",
                        ]
                    )
            lines.append("END:VEVENT")
    lines.append("END:VCALENDAR")
    return ("\r\n".join(fold_ics(line) for line in lines) + "\r\n").encode("utf-8")


def atom(data):
    ET.register_namespace("", ATOM)

    def add(parent, name, text=None, **attributes):
        element = ET.SubElement(parent, f"{{{ATOM}}}{name}", attributes)
        element.text = text
        return element

    root = ET.Element(f"{{{ATOM}}}feed")
    add(root, "id", identity("funding-feed"))
    add(root, "title", "Project LIVE funding updates")
    add(root, "updated", max(item["updated_at"] for item in data["opportunities"]))
    add(root, "link", href=data["feed_base_url"] + "/updates.atom", rel="self")
    add(root, "link", href=data["repository_url"] + "/tree/main/docs/funding")
    add(add(root, "author"), "name", "Project LIVE contributors")
    for item in sorted(data["opportunities"], key=lambda item: item["updated_at"], reverse=True):
        entry = add(root, "entry")
        add(entry, "id", identity(f"{item['id']}-revision-{item['revision']}"))
        add(entry, "title", item["title"] + (" — withdrawn" if item["withdrawn"] else ""))
        add(entry, "updated", item["updated_at"])
        add(entry, "link", href=item["sources"][0])
        add(entry, "content", item["change"] + "\n\n" + description(item), type="text")
    ET.indent(root)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def markdown(data):
    lines = [
        "# Funding opportunities",
        "",
        "Generated from [opportunities.json](opportunities.json). "
        "See [how to follow and contribute](README.md).",
        "",
        "Dates are source-checked snapshots, not a live eligibility decision. "
        "Past dates remain visible as an archive; check the current date and official source.",
        "",
        "| Opportunity / audience | Deadline and evidence | Eligibility and next step | Checked |",
        "| --- | --- | --- | --- |",
    ]
    for item in data["opportunities"]:
        fields = [
            f"[{item['title']}]({item['sources'][0]}) — {item['track']}; {item['geography']}",
            f"{item['deadline'] or 'No fixed date'} ({item['deadline_status']}). {item['time_basis']}",
            item["eligibility"] + " Next: " + item["next_action"],
            item["last_verified"],
        ]
        if item["withdrawn"]:
            fields[0] = "WITHDRAWN: " + fields[0]
        lines.append(
            "| "
            + " | ".join(field.replace("|", "\\|").replace("\n", " ") for field in fields)
            + " |"
        )
    return ("\n".join(lines) + "\n").encode("utf-8")


def report(data, today):
    lines = [
        f"# Funding watch — {today}",
        "",
        "Offline registry check. Official pages were not fetched.",
        "",
    ]
    failures = 0
    for item in data["opportunities"]:
        checked = date.fromisoformat(item["last_verified"])
        end = deadline_day(item)
        if checked > today:
            lines.append(f"- INVALID: {item['id']} has a future verification date.")
            failures += 1
            continue
        if item["withdrawn"] or (end and end < today):
            continue
        days = (end - today).days if end else None
        review_days = 7 if days is not None and days <= 60 else 14
        due = checked + timedelta(days=review_days)
        if today >= due:
            lines.append(f"- SOURCE REVIEW DUE: {item['id']} — last verified {checked}; due {due}.")
            failures += 1
        if days is not None and days <= 60:
            band = next(limit for limit in (1, 7, 14, 30, 60) if days <= limit)
            lines.append(
                f"- Within {band} days: {item['title']} — {item['deadline']} "
                f"({item['deadline_status']}; {days} calendar days). {item['sources'][0]}"
            )
        if item["opens_on"] and 0 <= (date.fromisoformat(item["opens_on"]) - today).days <= 14:
            lines.append(f"- Opening soon: {item['title']} — {item['opens_on']}.")
    lines.extend(["", "Source review failures: " + str(failures), ""])
    return "\n".join(lines), failures


def artifacts(data):
    return {
        "OPPORTUNITIES.md": markdown(data),
        "calendar.ics": calendar(data),
        "updates.atom": atom(data),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("generate", "check", "report"))
    parser.add_argument("--as-of", type=date.fromisoformat)
    args = parser.parse_args()
    try:
        data = json.loads((DIRECTORY / "opportunities.json").read_text())
        validate(data)
        if args.command == "report":
            today = args.as_of or datetime.now(ZoneInfo("Europe/Stockholm")).date()
            result, failures = report(data, today)
            print(result)
            return bool(failures)
        for name, content in artifacts(data).items():
            path = DIRECTORY / name
            if args.command == "generate":
                path.write_bytes(content)
            elif not path.exists() or path.read_bytes() != content:
                print(f"Regenerate funding views: {name}")
                return 1
        print(
            "Funding views " + ("generated." if args.command == "generate" else "match registry.")
        )
        return 0
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"Invalid funding registry: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
