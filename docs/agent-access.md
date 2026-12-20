# Agent access

CPI Price Benchmark is designed for agents to use without a proprietary client or interactive website.

## Discovery

Start from the project homepage, `/llms.txt`, and the [CPI datasets page](/pages/data.html). The current downloadable distributions are linked directly from that page.

## Retrieval

Download the published CSV files over HTTPS: `/data/cpi-monthly.csv` for monthly CPI observations and `/data/cpi-categories.csv` for category hierarchy lookup. CSV is the currently published tabular format. No JSON distribution, parameterized API, or MCP endpoint is currently published.

## Interpretation

Read the [public data contract](/docs/data-contract.md) and [dbt model descriptions](/dbt/models/schema.yml) before using values. The monthly dataset represents CPI-U for U.S. city average, not seasonally adjusted, regular monthly observations. Confirm category relevance, geography, time period, units, date coverage, and missing-value conventions. Empty CSV fields represent missing values; blank Relative Importance values are not zero.

## Price comparison

When comparing an external Price series with CPI, assess whether the CPI category, geography, and time period are appropriate references for the product and market. Make the comparison method and limitations explicit. A difference from CPI does not prove overpricing, underpricing, or causation.

## Machine-readable metadata

The `metadata/` directory currently documents the intended metadata approach; it does not yet contain a published DCAT catalog or Schema.org Dataset record. Do not assume those metadata distributions exist. When added, they must describe the actual public CSV files and remain consistent with their schemas and coverage.
