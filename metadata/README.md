# Metadata

The public catalog is published as [catalog.jsonld](catalog.jsonld), using the W3C DCAT vocabulary in JSON-LD.

The catalog describes the two public CSV datasets and their downloadable distributions. It provides stable dataset identifiers, titles, descriptions, landing pages, formats, media types, and download URLs. Dataset field definitions and transformation semantics remain maintained in `dbt/models/schema.yml`; the catalog complements rather than duplicates that source of truth.

Keep catalog records synchronized with the files under `data/` and the public data contract. Do not add release dates, licenses, publishers, temporal coverage, or other facts unless they have been verified and can be maintained reliably. Validate that every distribution URL resolves and that each record describes the actual published file.

Schema.org Dataset JSON-LD may be added to HTML pages later if there is a concrete search-discovery need. DCAT is the canonical public catalog in this repository.
