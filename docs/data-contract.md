# Public data contract

This document defines the requirements for files published by CPI Price Benchmark. It is a contract for future exports; it does not claim that the corresponding public datasets have already been generated.

## Dataset requirements

Every published dataset must document its name, description, source, statistical population, geography, seasonal adjustment status where applicable, frequency, unit, date coverage, update cadence, category/classification system, missing-value behavior, and known limitations.

Every tabular file must have a stable column order and documented column names and types. Dates must use an unambiguous ISO 8601 representation. Numeric values must remain numeric rather than being formatted for display. Missing values must use a consistent null/empty representation documented for the format.

## Candidate public resources

The following are intended resource concepts, not finalized filenames or schemas:

- Monthly CPI observations by category.
- Relative importance observations by category and period.
- CPI category hierarchy and category lookup.
- Dataset catalog and field-level data dictionary.

The final grain and fields must be derived from the validated dbt models, not invented independently in the publication layer.

## Statistical interpretation

CPI is an index measuring price change for a defined consumer basket and population. It is not an individual product's observed market price, a competitor price, or a direct measure of a reasonable selling price.

A Price-to-CPI comparison is an analytical reference. Its interpretation depends on category alignment, geography, period, product composition, and the chosen comparison method. Documentation must state these assumptions and avoid causal or normative claims.

## Release integrity

Each release should record its source reference or retrieval date, generation timestamp, data-through date, schema version, and validation status. Public metadata must point to the exact downloadable files for that release.

Do not publish a dataset when its required validation fails. Do not silently change the meaning or grain of an existing file while retaining the same contract.
