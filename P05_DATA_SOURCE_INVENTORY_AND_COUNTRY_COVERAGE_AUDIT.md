# C10K — P05 DATA SOURCE INVENTORY AND COUNTRY-COVERAGE AUDIT DESIGN

**Document ID:** C10K-P05-DATA-SOURCE-INVENTORY-001  
**Version:** 0.1 — public-source inventory; availability audit pending  
**Date:** 30 December 2026  
**Status:** Source discovery completed for core public datasets; no bulk extraction, country-level coverage audit or panel construction yet  
**Research track:** P05 — Systemic Risk and Civilizational Resilience  
**Related output:** C10K-P05-COMPARATIVE-MATRIX-001

## 1. Purpose and decision

This inventory identifies public institutional datasets suitable for constructing the P05 commodity–country evidence panel. It records each source's analytical role, temporal frequency, known coverage, principal limitations and the checks required before use.

**Decision:** proceed with a staged data availability audit using FAO FPMA, World Bank Commodity Price Data, UN Comtrade, FAOSTAT, USDA PSD and IMF exchange-rate data. These sources complement one another; none alone provides a complete monthly history of production, inventories, border prices, retail prices, policy measures and household outcomes.

No country is selected or ranked in this document. Actual reporter/partner/commodity availability must be queried before selection.

## 2. Core source inventory

| Source ID | Dataset / institution | Primary use | Frequency / coverage indicated by source | Suitability and limitations |
|---|---|---|---|---|
| S73 | FAO GIEWS Food Price Monitoring and Analysis (FPMA) | Domestic wholesale/retail food prices; international food prices | FAO reports more than 2,900 monthly domestic retail/wholesale series across 126 countries and weekly/monthly prices for 90 internationally traded foods (January 2024 description). Tool launched in 2009. | Highest-priority domestic price source. Country/market/commodity coverage is uneven; 2007–2008 pre-launch period requires separate availability validation and may be incomplete. Prices are market-specific; do not assume a national representative CPI. |
| S74 | FAO Prices portal / FAOSTAT prices | International food prices; producer prices; food CPI | FAO describes monthly/annual producer price data for 193 countries and monthly CPI data for 204 countries; producer price indices annual for 151 countries. | Useful for price-stage separation and cross-checking. Definitions, base years, series continuity and monthly availability vary. Food CPI is not a commodity-specific retail price. |
| S75 | FAOSTAT Crops and Livestock Products / production statistics | Crop production, harvested area and yield | Dataset metadata reports national/global annual data from 1961 to 2024 for the referenced crop production dataset. | Strong long-run annual production backbone. Not monthly; crop calendars and marketing years must be respected. Country data may include estimates and revisions. |
| S76 | UN Comtrade API | Bilateral commodity imports/exports by reporter, partner, product and flow | API supports annual and monthly trade queries; monthly period format YYYYMM. Public preview is limited (up to 500 rows and one period per preview request); fuller API access has subscription tiers. | Core route/origin concentration source. Monthly availability varies by reporter, period and classification. HS revisions, mirror trade, re-exports, quantity units and late submissions require controls. Public preview is for discovery, not a complete bulk panel. |
| S77 | World Bank Commodity Markets — Pink Sheet | International benchmark prices for food, energy and fertilizer commodities | Monthly and annual historical price workbooks are published; monthly data are the intended cross-case benchmark. | High-priority common global price series. Each commodity has its own quotation, unit, benchmark and source; series discontinuities and revisions must be documented. Not a domestic price or a country-specific import unit value. |
| S78 | USDA Foreign Agricultural Service Production, Supply and Distribution (PSD) | Country-level production, supply, imports, exports, consumption and stocks for selected commodities | USDA describes PSD as official estimates/forecasts for key agricultural commodities, reviewed and updated monthly; many commodity histories extend to around 1960. Values are generally organized by marketing year. | Valuable commodity balance and stock source, complementary to FAOSTAT. It is an estimate/forecast system, not a single immutable observed dataset; vintages and revisions matter. Marketing-year values cannot be treated as monthly observations. |
| S79 | IMF Exchange Rates (ER) | Official/market exchange-rate context for domestic price transmission | IMF dataset provides annual, monthly and quarterly series; period-average and end-period rates. | Suitable for currency transmission controls. Country notes, regime changes and official versus parallel-market rates matter; the series is not a measure of household purchasing power. |
| S80 | FAO GIEWS / ASIS agricultural stress indicators | Crop/weather stress context and early warning | GIEWS describes rainfall, NDVI and Agricultural Stress Index products for identifying agricultural areas affected by dry spells/drought. | Contextual layer for harvest stress. Remote-sensing stress is not itself a yield loss or proof of causal contribution; geography, crop calendar and ground validation are required. |

## 3. Source access and provenance

- **S73 — FAO FPMA:** https://www.fao.org/giews/food-prices/price-tool/en/ and https://www.fao.org/giews/data-tools/en  
  The FPMA tool was introduced in 2009. FAO's data-tools page describes the scale of the monthly domestic and international price series. The pre-2009 window must not be presumed covered.
- **S74 — FAO Prices:** https://www.fao.org/prices/en/  
  FAO distinguishes international prices, domestic producer prices, food CPI, and FPMA wholesale/retail prices.
- **S75 — FAOSTAT production dataset:** https://data.fao.org/catalog/iso/d24a448b-3b62-4c09-8c1d-4a39bb599876 and https://faostat.fao.org/  
  The cited production dataset metadata reports annual coverage from 1961 to 2024 and was revised in December 2025. Check the selected domain's current metadata and revision date at extraction.
- **S76 — UN Comtrade API:** https://comtrade.un.org/en/api-docs  
  The official API documentation supports annual and monthly frequency. The public preview is limited and cannot substitute for full availability and extraction checks.
- **S77 — World Bank Pink Sheet:** https://www.worldbank.org/en/research/commodity-markets  
  The official Commodity Markets page links monthly and annual historical workbooks. Preserve the workbook version/date and the commodity-description sheet.
- **S78 — USDA PSD:** https://apps.fas.usda.gov/psdonline/app/index.html and https://apps.fas.usda.gov/opendatawebv2/  
  USDA describes country-level production, supply and distribution forecast data, monthly updates, and downloadable datasets/API.
- **S79 — IMF Exchange Rates:** https://data.imf.org/Datasets/ER  
  IMF metadata describes annual, monthly and quarterly frequency, period average and end-of-period rates.
- **S80 — FAO GIEWS / ASIS:** https://www.fao.org/giews/data-tools/en  
  GIEWS describes remote sensing indicators including rainfall, NDVI and ASI for agricultural stress monitoring.

## 4. Cross-case coverage implications

### Case A — 2007–2009
- **International benchmark prices:** World Bank monthly Pink Sheet is the first candidate for a consistent global series; verify individual commodity history and units.
- **Domestic prices:** FPMA began in 2009, so the most acute 2007–2008 portion may not have equivalent country-market series in that tool. Seek national statistical offices, central banks, historical FAO/World Bank reports and archived market bulletins for each candidate country.
- **Production:** FAOSTAT annual data and USDA PSD market-year estimates provide long-run coverage, but neither provides monthly crop output.
- **Trade:** UN Comtrade supports monthly query structure, but actual reporter/product availability and historical classification must be checked.
- **Stocks:** USDA PSD provides market-year balance estimates for selected commodities; retain data vintages and do not infer monthly stock changes from annual balances.
- **Exchange rates:** IMF ER monthly series can support currency controls, subject to country-specific notes.

### Case B — 2021–2023
- **Domestic prices:** FPMA offers a stronger potential monthly market-price layer, subject to country/market/commodity availability.
- **International prices:** World Bank Pink Sheet can provide global benchmarks; use FAO international price series as an independent comparison where definitions align.
- **Production and balances:** FAOSTAT annual data and USDA PSD can cross-check harvest and supply/demand developments.
- **Trade routes/origins:** UN Comtrade bilateral monthly trade is a core starting point; route/port attribution will need port authority, shipping and corridor sources.
- **Fertilizer:** World Bank commodity series can supply international benchmark price context; country-level fertilizer trade and use must be separately sourced and product-specific.
- **Exchange rates:** IMF ER provides monthly official exchange-rate series; assess parallel-market exposure where relevant.

## 5. Candidate-country coverage audit — required schema

Before selecting countries, construct one record per country and indicator family:

| Field | Required value |
|---|---|
| country_iso3 | ISO 3166-1 alpha-3 |
| country_name | Official country name |
| case_window | A, B or both |
| commodity | wheat / maize / rice / vegetable oil / fertilizer product |
| source_id | S73–S80 or a documented national source |
| indicator | exact series/measure |
| frequency | monthly / annual / marketing year / irregular |
| start_period | earliest validated observation |
| end_period | latest validated observation |
| observation_count | actual count returned |
| expected_count | expected count for that frequency/window |
| missing_share | calculated missing share, with formula |
| unit | native unit |
| geography | national / market / port / subnational |
| price_stage | international / border / wholesale / retail / farmgate / not applicable |
| revisions | yes/no/unknown and vintage notes |
| comparability | compatible / conditionally compatible / not comparable |
| evidence_grade | A/B/C/D per the comparative matrix |
| caveat | definition, break, coverage or quality limitation |

### Minimum availability gates

1. At least one shared staple commodity has a consistent international benchmark price series across both case windows.
2. Selected country has monthly exchange rates and at least one domestic food-price measure over a sufficiently overlapping period, or a documented alternative source.
3. Bilateral trade records exist for the relevant commodity and country for enough months to reconstruct supplier concentration; gaps and mirror-data use are recorded.
4. Production and stock measures are available on an annual/marketing-year basis and their timing can be aligned to crop calendars.
5. Country selection is not based on exposure alone: data continuity and comparability must be demonstrated.
6. If Case A domestic price coverage is materially weaker than Case B, report asymmetric evidence rather than silently substituting an incompatible series.

## 6. Commodity series inventory — first-pass priority

| Priority | Series family | Minimum commodity set | Primary source candidates | Frequency | Key caveat |
|---|---|---|---|---|---|
| 1 | International food benchmarks | Wheat, maize, rice, vegetable oils | World Bank Pink Sheet; FAO international prices | Monthly | Benchmark definitions and units differ by product. |
| 1 | Domestic food prices | Wheat flour/bread, maize meal, rice, edible oil where locally relevant | FAO FPMA; national statistical offices | Monthly/weekly where available | Market-specific prices are not identical to CPI. |
| 1 | Bilateral trade | Wheat, maize, rice, vegetable oils | UN Comtrade; national customs | Monthly where reported | HS code revisions, net/gross weight, re-exports and mirror data. |
| 1 | Production and stocks | Wheat, maize, rice | USDA PSD; FAOSTAT | Marketing year / annual | Estimate vintages and marketing-year definitions. |
| 2 | Energy | Crude oil, natural gas, coal, relevant regional gas benchmark | World Bank Pink Sheet; national/energy agency series | Monthly | Gas markets are regional; a single global gas price is misleading. |
| 2 | Fertilizer | Urea, ammonia, DAP/MAP, potash where data support | World Bank Pink Sheet; national trade/industry data | Monthly prices; trade periodicity varies | Products and nutrient content are not interchangeable. |
| 2 | Currency | USD exchange rate; parallel rate if documented | IMF ER; central bank; specialist national sources | Monthly | Official rate may not reflect import access or street-market FX. |
| 2 | Freight/logistics | Relevant bulk freight indices, route/port data | UNCTAD, port authorities, maritime sources | Monthly/irregular | Global freight indices do not map directly to a specific country route. |
| 3 | Weather/crop stress | Rainfall anomalies, NDVI/ASI, drought indicators | FAO GIEWS/ASIS, WMO, national meteorological services | Seasonal/monthly | Stress indicator is not yield impact attribution. |
| 3 | Household access | Food expenditure, income, food security, transfers | Household surveys, WFP, national statistical offices | Survey/irregular | Definitions and survey waves may not align with monthly price series. |

## 7. Extraction and data management protocol

1. Freeze the source landing page, dataset name, extraction date, data vintage and licence/terms.
2. Query data availability before bulk extraction; record the query parameters and returned observation counts.
3. Preserve raw source files read-only with checksums where practical.
4. Normalize country, commodity, unit and time identifiers in a separate derived layer.
5. Keep annual, monthly and marketing-year observations distinct.
6. Maintain an explicit series-break register for classification changes, rebasing, revised definitions and source discontinuities.
7. Use UN Comtrade mirror flows only with a flag and do not silently replace missing reporter data.
8. Maintain both source-native and converted values; record every conversion formula.
9. Do not fill missing data in the evidence layer. Imputation, if later justified, must be a separate reproducible analytical step.
10. Re-run the availability audit before any country shortlist is approved.

## 8. Current findings and unresolved work

**Established at source-discovery stage**
- There are public institutional sources for monthly international commodity prices, domestic food prices, monthly bilateral trade queries, annual crop production, market-year commodity balances and monthly exchange rates.
- These datasets have different frequencies and definitions; the proposed panel therefore requires multiple sources.
- FPMA's launch in 2009 creates a material potential coverage asymmetry for Case A's 2007–2008 domestic-price evidence.
- USDA PSD is monthly updated but its commodity balances are generally market-year estimates/forecasts; monthly update frequency must not be confused with monthly observation frequency.

**Not yet established**
- Which candidate countries have continuous monthly FPMA prices in both windows.
- Which country-product combinations have complete monthly Comtrade records.
- Exact monthly history for every Pink Sheet series and any quotation breaks.
- Country-level fertilizer import/use coverage and consistency.
- Comparable household outcome data across both periods.
- Port-level route and freight exposure for the candidate countries.

**Next step:** run a country-by-country, commodity-by-commodity availability query and produce the first candidate coverage table. Do not name a preferred country set until this audit is complete.
