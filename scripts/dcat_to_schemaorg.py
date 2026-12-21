#!/usr/bin/env python3
"""Generate Schema.org JSON-LD in pages/data.html from the DCAT catalog."""

import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "metadata/catalog.jsonld"
HTML_PATH = ROOT / "pages/data.html"
START_MARKER = "<!-- SCHEMA_ORG_JSONLD:START -->"
END_MARKER = "<!-- SCHEMA_ORG_JSONLD:END -->"


def iri(value):
    return value.get("@id") if isinstance(value, dict) else value


def mime_type(value):
    value = iri(value)
    if not isinstance(value, str) or not value:
        return None
    path = urlparse(value).path.rstrip("/")
    marker = "/media-types/"
    return path.split(marker, 1)[1] if marker in path else value


def convert_distribution(distribution):
    result = {"@type": "DataDownload"}
    if distribution.get("@id"):
        result["@id"] = distribution["@id"]
    for source, target in (
        ("dcterms:title", "name"),
        ("dcterms:description", "description"),
    ):
        if distribution.get(source):
            result[target] = distribution[source]
    download_url = iri(distribution.get("dcat:downloadURL"))
    if download_url:
        result["contentUrl"] = download_url
    encoding_format = mime_type(distribution.get("dcat:mediaType"))
    if encoding_format:
        result["encodingFormat"] = encoding_format
    return result


def convert_dataset(dataset):
    result = {"@type": "Dataset"}
    if dataset.get("@id"):
        result["@id"] = dataset["@id"]
    for source, target in (
        ("dcterms:title", "name"),
        ("dcterms:description", "description"),
    ):
        if dataset.get(source):
            result[target] = dataset[source]
    landing_page = iri(dataset.get("dcat:landingPage"))
    if landing_page:
        result["url"] = landing_page
    if dataset.get("dcat:keyword"):
        result["keywords"] = dataset["dcat:keyword"]
    distributions = dataset.get("dcat:distribution", [])
    if distributions:
        result["distribution"] = [
            convert_distribution(item) for item in distributions
        ]
    if dataset.get("dcterms:modified"):
        result["dateModified"] = dataset["dcterms:modified"]
    period = dataset.get("dcterms:temporal")
    if isinstance(period, dict):
        start = period.get("dcat:startDate")
        end = period.get("dcat:endDate")
        if start and end:
            result["temporalCoverage"] = f"{start}/{end}"
    return result


def convert_catalog(catalog):
    result = {
        "@context": "https://schema.org",
        "@type": "DataCatalog",
        "dataset": [
            convert_dataset(dataset)
            for dataset in catalog.get("dcat:dataset", [])
        ],
    }
    if catalog.get("@id"):
        result["@id"] = catalog["@id"]
    if catalog.get("dcterms:title"):
        result["name"] = catalog["dcterms:title"]
    if catalog.get("dcterms:description"):
        result["description"] = catalog["dcterms:description"]
    return result


def main():
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    html = HTML_PATH.read_text(encoding="utf-8")
    if html.count(START_MARKER) != 1 or html.count(END_MARKER) != 1:
        raise ValueError("Expected exactly one Schema.org JSON-LD marker pair in pages/data.html")
    if html.index(START_MARKER) >= html.index(END_MARKER):
        raise ValueError("Schema.org JSON-LD markers are out of order")

    payload = json.dumps(
        convert_catalog(catalog), ensure_ascii=False, indent=2
    ).replace("<", r"\u003c")
    block = (
        f"{START_MARKER}\n"
        '<script id="schema-org-dataset" type="application/ld+json">\n'
        f"{payload}\n"
        "</script>\n"
        f"{END_MARKER}"
    )
    start = html.index(START_MARKER)
    end = html.index(END_MARKER) + len(END_MARKER)
    updated = html[:start] + block + html[end:]
    if updated != html:
        HTML_PATH.write_text(updated, encoding="utf-8")
    print("Generated Schema.org Dataset JSON-LD in pages/data.html.")


if __name__ == "__main__":
    main()
