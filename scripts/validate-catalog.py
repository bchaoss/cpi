#!/usr/bin/env python3
"""Validate the DCAT catalog and refresh release metadata when CSVs change."""

import argparse
import csv
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "metadata/catalog.jsonld"
BASE_URL = "https://cpi-price-benchmark.vercel.app"
DATA_FILES = {
    "cpi-monthly.csv": "data/cpi-monthly.csv",
    "cpi-categories.csv": "data/cpi-categories.csv",
}


def changed_since_head(path: str) -> bool:
    result = subprocess.run(
        ["git", "diff", "--quiet", "HEAD", "--", path],
        cwd=ROOT,
        check=False,
    )
    if result.returncode not in (0, 1):
        raise RuntimeError(f"git diff failed for {path}")
    return result.returncode == 1


def monthly_coverage() -> tuple[str, str]:
    csv_path = ROOT / DATA_FILES["cpi-monthly.csv"]
    months = set()
    with csv_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or "month_date" not in reader.fieldnames:
            raise ValueError(f"{csv_path.relative_to(ROOT)} has no month_date column")
        for row in reader:
            value = (row.get("month_date") or "").strip()
            if value:
                months.add(value)
    if not months:
        raise ValueError("No month_date values found in cpi-monthly.csv")
    return min(months), max(months)


def local_paths(catalog: dict) -> list[str]:
    paths = set()

    def visit(value):
        if isinstance(value, dict):
            for key, child in value.items():
                if key in {"@id", "@value"} and isinstance(child, str):
                    parsed = urlparse(child)
                    if parsed.scheme in {"http", "https"} and parsed.netloc == urlparse(BASE_URL).netloc:
                        paths.add(parsed.path)
                else:
                    visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)

    visit(catalog)
    return sorted(path for path in paths if path)


def validate_local_paths(catalog: dict) -> None:
    missing = []
    for path in local_paths(catalog):
        target = ROOT / path.lstrip("/")
        if not target.is_file():
            missing.append(path)
    if missing:
        raise FileNotFoundError("Catalog references missing repository paths: " + ", ".join(missing))


def update_catalog(catalog: dict) -> bool:
    start, end = monthly_coverage()
    changed = {
        filename: changed_since_head(path)
        for filename, path in DATA_FILES.items()
    }
    any_data_changed = any(changed.values())
    now = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")

    for dataset in catalog.get("dcat:dataset", []):
        title = dataset.get("dcterms:title")
        if title == "Monthly CPI-U observations":
            dataset["dcterms:temporal"] = {
                "@type": "dcterms:PeriodOfTime",
                "dcat:startDate": start,
                "dcat:endDate": end,
            }
            if changed["cpi-monthly.csv"]:
                dataset["dcterms:modified"] = now
        elif title == "CPI category hierarchy" and changed["cpi-categories.csv"]:
            dataset["dcterms:modified"] = now

    if any_data_changed:
        catalog["dcterms:modified"] = now

    return any_data_changed


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--update", action="store_true", help="Refresh coverage and modified dates")
    args = parser.parse_args()

    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    if args.update:
        update_catalog(catalog)
        CATALOG_PATH.write_text(
            json.dumps(catalog, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))

    validate_local_paths(catalog)
    print("DCAT catalog JSON and all local references are valid.")


if __name__ == "__main__":
    main()
