# Agent access

CPI Price Benchmark is designed for agents to use without a proprietary client or interactive website.

## Discovery

Start from the project homepage, `/llms.txt`, and the [CPI datasets page](/pages/data.html). The current downloadable distributions are linked directly from that page. The machine-readable dataset catalog is available at [`/metadata/catalog.jsonld`](/metadata/catalog.jsonld), published as DCAT in JSON-LD.

## Retrieval

Download the published CSV files over HTTPS: `/data/cpi-monthly.csv` for monthly CPI observations and `/data/cpi-categories.csv` for category hierarchy lookup. CSV is the currently published tabular format. No JSON data distribution, parameterized API, or MCP endpoint is currently published. The JSON-LD file is catalog metadata, not a copy of the observations.

## Interpretation

Read the [public data contract](/docs/data-contract.md) and [dbt model descriptions](/dbt/models/schema.yml) before using values. The monthly dataset represents CPI-U for U.S. city average, not seasonally adjusted, regular monthly observations. Confirm category relevance, geography, time period, units, date coverage, and missing-value conventions. Empty CSV fields represent missing values; blank Relative Importance values are not zero.

## Price comparison

When comparing an external Price series with CPI, assess whether the CPI category, geography, and time period are appropriate references for the product and market. Make the comparison method and limitations explicit. A difference from CPI does not prove overpricing, underpricing, or causation.

## Machine-readable metadata

The public catalog at `/metadata/catalog.jsonld` describes the two published datasets and their CSV distributions using the W3C DCAT vocabulary. Model and column semantics remain maintained in `dbt/models/schema.yml`; the catalog adds public identifiers, landing pages, formats, media types, and download URLs. Keep the catalog synchronized with the actual published files and the public data contract.
