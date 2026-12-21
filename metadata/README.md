# Metadata

The public catalog is published as [catalog.jsonld](catalog.jsonld), using the W3C DCAT vocabulary in JSON-LD.

The catalog describes the two public CSV datasets and their downloadable distributions. It provides stable dataset identifiers, titles, descriptions, temporal coverage, landing pages, media types, and download URLs. Dataset field definitions and transformation semantics remain maintained in `dbt/models/schema.yml`; the catalog complements rather than duplicates that source of truth.

The monthly dataset's `dcterms:temporal` period is derived from the minimum and maximum `month_date` values in the published CSV. The catalog and relevant dataset `dcterms:modified` timestamps are refreshed only when a published CSV changes. The monthly data workflow runs `scripts/validate-catalog.py` after rebuilding the files; the script also checks that every same-site URL referenced by the catalog maps to an existing repository file.

Schema.org Dataset JSON-LD is not duplicated into HTML pages. DCAT is the canonical public catalog unless a concrete search-discovery need justifies maintaining another representation.
