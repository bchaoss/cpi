# Published data

This directory contains generated public data distributions. Files are produced from dbt models; do not edit them manually.

## Files

| File | Grain | Description |
| --- | --- | --- |
| `cpi-monthly.csv` | One row per month and CPI category | Monthly CPI-U index values joined to category codes and BLS Relative Importance values. |
| `cpi-categories.csv` | One row per CPI category | BLS CPI category hierarchy, including category codes and ancestor category names. |

The publication macro is `dbt/macros/publish_data.sql`. Run `dbt build` successfully before running `dbt run-operation publish_data` from the `dbt/` directory. The explicit publishing step prevents files from being exported before dbt model tests complete.

## Contract

The dbt model and column descriptions in `dbt/models/schema.yml` are the source of truth for field semantics. See [the public data contract](../docs/data-contract.md) and [agent access guide](../docs/agent-access.md).

Dates use the first day of the CPI reference month in ISO date form. CPI values retain the BLS index scale; they are not rebased to 100 by the published model. Category codes are BLS CPI item codes.

A generated file should only be committed or deployed after the dbt build and required data tests succeed. The repository does not yet automate source downloads or scheduled publication.
