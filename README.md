# CPI Price Benchmark

An agent-accessible public data product for CPI data and Price benchmarking.

The project publishes curated CPI datasets together with machine-readable metadata and documentation. Agents and people should be able to discover the datasets, understand their statistical meaning, retrieve the underlying files, and use CPI as a reference when analyzing Price movements.

## Project structure

- `dbt/` — existing data ingestion, transformation, and validation project. Keep this as the source of truth for CPI transformations and model-level metadata.
- `data/` — published, versioned data files. Generated outputs only; do not edit generated datasets manually.
- `metadata/` — public dataset descriptions and machine-readable catalog metadata.
- `docs/` — product, methodology, data dictionary, and agent access documentation.
- `pages/` — plain HTML pages for human-readable discovery and search indexing.
- `index.html` — minimal static entry page.
- `frontend/` — legacy Vue application retained temporarily during the migration. It is not part of the target product architecture.

## Design principles

1. Publish data before building interfaces. Stable downloadable files are the primary product surface.
2. Make meaning explicit. Define dimensions, units, periods, coverage, classifications, caveats, and provenance.
3. Prefer established standards and existing dbt metadata over bespoke schemas.
4. Keep the website static and minimal. HTML pages explain and expose resources; they are not dashboards.
5. Make every published dataset reproducible from the data pipeline.
6. Separate source data, transformed models, published distributions, and descriptive metadata.
7. Do not imply that CPI determines an appropriate Price. CPI is an economic reference series whose suitability depends on the product and analytical question.

## Current status

The repository is being migrated from a chart-oriented application to a static, agent-accessible data product. The existing dbt project is retained while the publication contract and static site are established.

See [Architecture](docs/architecture.md) and [Data contract](docs/data-contract.md).
