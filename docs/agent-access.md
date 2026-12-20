# Agent access

CPI Price Benchmark is intended to be usable by agents without requiring a proprietary client or an interactive website.

## Discovery

Start from the project homepage and this document. Follow dataset catalog and documentation links to identify the relevant CPI series and its downloadable distribution.

## Retrieval

Use the published HTTPS file URL directly. CSV is the baseline format for tabular observations; JSON is suitable for compact category lookups and hierarchical metadata. Do not assume an API or MCP endpoint exists.

## Interpretation

Read the dataset description and data dictionary before using any values. Confirm the population, geography, seasonal adjustment, frequency, units, date coverage, category definition, and missing-value conventions. Preserve the source and release information when reusing the data.

## Price comparison

When comparing an external Price series with CPI, first assess whether the CPI category, geography, and time period are appropriate proxies for the product and market. Make the comparison method and limitations explicit. Do not interpret a difference from CPI as proof of overpricing, underpricing, or causation.

## Machine-readable metadata

The project intends to publish standards-based dataset metadata alongside the files. Metadata must describe actual public distributions and must remain consistent with the exported data. A machine-readable description does not replace reading the statistical methodology.
