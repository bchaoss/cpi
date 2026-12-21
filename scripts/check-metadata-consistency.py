#!/usr/bin/env python3
"""Check that CSV coverage, DCAT, and embedded Schema.org metadata agree."""

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from dcat_to_schemaorg import (  # noqa: E402
    END_MARKER,
    HTML_PATH,
    START_MARKER,
    convert_catalog,
)

CATALOG_PATH = ROOT / "metadata/catalog.jsonld"
MONTHLY_CSV_PATH = ROOT / "data/cpi-monthly.csv"
SCRIPT_PATTERN = re.compile(
    r'<script id="schema-org-dataset" type="application/ld\+json">\s*(.*?)\s*</script>',
    re.DOTALL,
)


def fail(message):
    raise SystemExit(f"Metadata consistency check failed: {message}")


def monthly_coverage():
    months = set()
    with MONTHLY_CSV_PATH.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or "month_date" not in reader.fieldnames:
            fail("cpi-monthly.csv must contain a month_date column")
        for row in reader:
            value = (row.get("month_date") or "").strip()
            if value:
                months.add(value)
    if not months:
        fail("cpi-monthly.csv contains no month_date values")
    return min(months), max(months)


def main():
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    monthly_datasets = [
        dataset
        for dataset in catalog.get("dcat:dataset", [])
        if dataset.get("dcterms:title") == "Monthly CPI-U observations"
    ]
    if len(monthly_datasets) != 1:
        fail("DCAT catalog must contain exactly one Monthly CPI-U observations dataset")

    expected_start, expected_end = monthly_coverage()
    period = monthly_datasets[0].get("dcterms:temporal", {})
    actual_coverage = (
        period.get("dcat:startDate"),
        period.get("dcat:endDate"),
    )
    if actual_coverage != (expected_start, expected_end):
        fail(
            "DCAT temporal coverage "
            f"{actual_coverage!r} does not match CSV coverage "
            f"{(expected_start, expected_end)!r}"
        )

    html = HTML_PATH.read_text(encoding="utf-8")
    if html.count(START_MARKER) != 1 or html.count(END_MARKER) != 1:
        fail("pages/data.html must contain exactly one ordered Schema.org marker pair")
    start = html.index(START_MARKER)
    end = html.index(END_MARKER)
    if start >= end:
        fail("Schema.org marker pair is out of order")

    matches = SCRIPT_PATTERN.findall(html)
    if len(matches) != 1:
        fail('pages/data.html must contain exactly one schema-org-dataset JSON-LD script')
    try:
        embedded = json.loads(matches[0])
    except json.JSONDecodeError as error:
        fail(f"embedded Schema.org JSON-LD is invalid: {error}")

    expected_schemaorg = convert_catalog(catalog)
    if embedded != expected_schemaorg:
        fail("embedded Schema.org JSON-LD does not match metadata/catalog.jsonld")

    payload = json.dumps(
        expected_schemaorg, ensure_ascii=False, indent=2
    ).replace("<", r"\\u003c")
    expected_block = (
        f"{START_MARKER}\n"
        '<script id="schema-org-dataset" type="application/ld+json">\n'
        f"{payload}\n"
        "</script>\n"
        f"{END_MARKER}"
    )
    expected_html = html[:start] + expected_block + html[end + len(END_MARKER):]
    if html != expected_html:
        fail("pages/data.html is not in canonical generated form; rerun dcat_to_schemaorg.py")

    print("Metadata consistency check passed: CSV, DCAT, and Schema.org agree; generation is idempotent.")


if __name__ == "__main__":
    main()
