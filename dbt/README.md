# dbt data project

This project uses dbt with the DuckDB adapter. Run dbt commands from this directory because source file paths and publication output paths are relative to the dbt working directory.

## Local setup

Install a compatible dbt-duckdb environment, copy `profiles.yml.example` to `profiles.yml`, and place the required BLS source files in `data/`.

Required source files are `cu.data.0.Current`, `cu.aspect`, and `cpi-basic-item-aggregation.csv`. These are local inputs and are not committed to the repository.

Install dbt packages with `dbt deps`, then run `dbt build`. The build executes model tests and the item hierarchy unit test. The marts post-hooks export the validated publication models to the repository-level `data/` directory.

## Published outputs

`models/marts/cpi.sql` writes `../data/cpi-monthly.csv`. `models/marts/item_structure.sql` writes `../data/cpi-categories.csv`.

Model and column descriptions in `models/schema.yml` are the maintained semantic definitions for these outputs. Do not edit generated files by hand.
