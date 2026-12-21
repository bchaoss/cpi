# Architecture

## Product boundary

CPI Price Benchmark is a public data product, not a dashboard or a hosted analysis application. Its published deliverables are curated CPI data files, a standards-based dataset catalog, and documentation.

The website is a lightweight discovery and explanation layer. It uses plain HTML and stable URLs. It does not require a frontend framework, client-side application runtime, user accounts, uploads, or interactive charts.

## Layers

### Data production

The existing `dbt/` project is responsible for source declarations, transformations, model descriptions, tests, and lineage. DuckDB is the local execution engine. The pipeline is reproducible without a managed database service.

### Data publication

Validated dbt outputs are exported as static files under `data/`. The current distributions are `cpi-monthly.csv` and `cpi-categories.csv`. CSV is the published interchange format; additional formats should be introduced only when there is a concrete consumer need.

Published files must have documented schemas, units, time coverage, update cadence, source attribution, and version/update information. Generated files must not be hand-edited.

### Metadata

Use dbt YAML and dbt artifacts as the internal metadata foundation. The public catalog at `metadata/catalog.jsonld` uses the W3C DCAT vocabulary in JSON-LD to describe the two published datasets and their CSV distributions. It provides public dataset identifiers, descriptions, temporal coverage, landing pages, media types, and download URLs. Field-level semantics remain in `dbt/models/schema.yml`; publication-specific metadata belongs in the catalog.

The script `scripts/validate-catalog.py` derives the monthly temporal coverage from `cpi-monthly.csv`, updates `dcterms:modified` only when a distribution file changes, and validates that all catalog URLs pointing to this site resolve to files in the repository. The data update workflow runs this validation after publishing the CSVs and commits the catalog together with changed data files.

Schema.org Dataset JSON-LD is not currently duplicated into HTML pages. Add it only if a concrete search-discovery need justifies maintaining a second public representation.

### Documentation and discovery

Documentation explains the datasets, statistical meaning, category hierarchy, methodology, limitations, and how an agent can retrieve the resources. Plain HTML pages provide stable human- and search-engine-readable entry points. Machine-readable metadata and direct data URLs should remain accessible without JavaScript.

### Access

The current access mechanism is static HTTPS files, metadata, and documentation. A parameterized API or MCP server is a possible later interface, not a prerequisite for the data product.

## Repository boundaries

`dbt/` owns data transformation and validation. `data/` contains committed generated public outputs. `metadata/catalog.jsonld` describes the published datasets and their public CSV distributions. `scripts/validate-catalog.py` validates catalog references and refreshes release metadata. `docs/` contains maintained technical and methodological documentation. `pages/` contains plain HTML discovery pages. The root `index.html` is the static site entry point. `llms.txt` is a supplementary agent-oriented navigation file.

The legacy `frontend/` directory is transitional. Do not extend it as part of the target architecture. Remove it only after confirming that required data logic, definitions, and content have been preserved elsewhere.

## Publication flow

1. Acquire the authoritative BLS source files.
2. Run dbt models and tests using DuckDB.
3. Export approved models to public data files.
4. Derive temporal coverage and refresh modification timestamps when the published files change.
5. Validate all local paths referenced by the DCAT catalog.
6. Publish changed files, catalog metadata, and HTML documentation together.

The data pipeline and static-site publication should be independently testable. A successful HTML deployment must not be treated as evidence that a data release is valid.

## Non-goals

The target architecture does not include user accounts, user-uploaded Price storage, an interactive charting application, a continuously running database service, MetricFlow, or an MCP server in the initial foundation.
