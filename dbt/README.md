# dbt data project

This project uses dbt with the DuckDB adapter. Run dbt commands from this directory because source file paths, the DuckDB profile path, and publication output paths are relative to the dbt working directory.

## Local setup

Install a compatible dbt-duckdb environment, copy `profiles.yml.example` to `profiles.yml`, and place the required BLS source files in `data/`.

Required source files are `cu.data.0.Current`, `cu.aspect`, and `cpi-basic-item-aggregation.csv`. These are local inputs and are not committed to the repository.

Install dbt packages with `dbt deps`, then run `dbt build`. This executes model tests and the item hierarchy unit test. Only after the build succeeds, run `dbt run-operation publish_data` to export the approved models to the repository-level `data/` directory.

## Published outputs

`models/marts/cpi.sql` defines the monthly CPI observations. `models/marts/item_structure.sql` defines the category hierarchy. The `macros/publish_data.sql` macro exports them as `../data/cpi-monthly.csv` and `../data/cpi-categories.csv`.

Model and column descriptions in `models/schema.yml` are the maintained semantic definitions for these outputs. Do not edit generated files by hand.
