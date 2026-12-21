# Metadata

This directory is reserved for public, machine-readable descriptions of published datasets.

The internal source of truth for model descriptions, columns, tests, and lineage remains the dbt project. Public catalog metadata should reuse dbt metadata and add only publication-specific facts that dbt cannot know, such as public distribution URLs, media types, license, and release information.

Prefer established vocabularies rather than inventing a project-specific schema. DCAT is the primary candidate for dataset catalog descriptions; Schema.org Dataset JSON-LD can be embedded in relevant HTML pages for search discovery.

Do not publish placeholder records that imply a dataset or distribution exists when it has not yet been generated and validated. Each catalog record must resolve to a real public file and describe its actual schema and coverage.
