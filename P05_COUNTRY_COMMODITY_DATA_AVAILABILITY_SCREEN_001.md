# C10K — P05 COUNTRY / COMMODITY DATA AVAILABILITY SCREEN

**Document ID:** C10K-P05-COUNTRY-COVERAGE-SCREEN-001  
**Version:** 0.1 — metadata-level screen; country-level raw extraction pending  
**Audit date:** 30 December 2026  
**Research track:** P05 — Systemic Risk and Civilizational Resilience  
**Comparison windows:** Case A (2007–2009); Case B (2021–2023)  
**Status:** Preliminary availability audit. This document records verified dataset-level coverage and named country-tool availability. It does not claim that monthly country–commodity observations have been downloaded, counted or validated.

## 1. Purpose and audit boundary

This is the first empirical screening pass following the P05 source inventory. It tests what can be established from public dataset metadata and official country-tool listings before attempting country selection.

The audit deliberately separates four states:

1. **Dataset coverage stated by publisher** — the publisher reports a country count, time span or frequency.
2. **Named country tool listed** — an official country-specific FPMA tool is publicly listed.
3. **Series-level coverage verified** — a specific country × market × commodity series has returned observations with start/end dates and units.
4. **Comparable panel validated** — actual observations, missingness and definitions have been checked across both historical windows.

Only states 1 and 2 are established in this version. States 3 and 4 remain open. A listed country tool is not proof that wheat, maize, rice or edible-oil prices exist continuously for every month.

## 2. Verified dataset-level availability

| Dataset / source | Publisher-stated coverage verified on 30 Dec 2026 | Frequency / time span | Country-level status | P05 use and limitation |
|---|---|---|---|---|
| FAO GIEWS FPMA | More than 2,900 monthly domestic retail/wholesale price series in 126 countries; about 90 internationally traded food series (FAO GIEWS page states this as of Jan 2024) | Weekly/monthly; first tool version March 2009 | Broad global coverage; named national tools listed below | Strong candidate for Case B domestic prices. Does not by itself establish 2007–08 domestic series. |
| FAOSTAT Crop production, yield, harvested area | FAOSTAT states coverage of over 245 countries/territories; crop dataset time coverage 1961–2024 | Annual; production [t], area [ha], yield [hg/ha] | Broad national coverage claimed by publisher; specific country-product cells still need extraction | Baseline production/harvest buffer. Annual observations only; no monthly crop output. |
| FAO prices / CPI and producer prices | FAO states monthly/annual producer prices for 193 countries, annual PPI for 151 countries, and monthly CPI/food CPI for 204 countries | Monthly and annual, depending on indicator | Broad publisher-stated coverage; exact series availability still needs testing | Possible domestic-price/CPI bridge for periods predating FPMA; CPI is not a substitute for commodity-specific retail prices. |
| World Bank Commodity Markets / Pink Sheet | Monthly and annual commodity-price workbooks are published on the Commodity Markets page; December 2026 files were listed on the audit date | Monthly and annual; exact series history and quotation breaks require workbook-level review | Global benchmark, not country domestic prices | Candidate global price benchmark. Preserve each series' exact unit, quotation and missing months. |
| IMF Exchange Rates (ER) | Dataset metadata explicitly provides annual, monthly and quarterly rates, including period average and end-of-period | Annual / monthly / quarterly | Country coverage and country-specific continuity not extracted in this pass | Candidate FX control. Official exchange rate may not capture parallel-market or foreign-exchange-access conditions. |
| UN Comtrade | API documentation and monthly period query structure are identified in the source inventory | Monthly trade query possible; actual reporter/product/month records not counted in this pass | Country-product coverage unverified | Bilateral supplier concentration cannot be calculated until reporter, partner, HS revision, flow and quantity records are extracted. |
| USDA PSD | Dataset identified for production, supply, imports, exports, consumption and stocks | Predominantly marketing-year balances; data are updated on a monthly release cycle | Commodity/country coverage varies; not audited here | Do not interpret monthly release cadence as monthly observations. Retain marketing-year and vintage metadata. |
| FAO GIEWS / ASIS | Rainfall, NDVI and Agricultural Stress Index tools are described by FAO; global ASIS online since 2014 | Seasonal / remote-sensing indicators | Geographic coverage varies by product and period | Contextual crop-stress indicators; stress is not direct proof of yield loss or causal attribution. |

## 3. Named national FPMA tools — verified listing

The official FAO FPMA page lists the following national tools:

| Country | ISO3 | National FPMA tool listed | Commodity/market series validated in this audit? |
|---|---|---:|---:|
| Costa Rica | CRI | Yes | No |
| El Salvador | SLV | Yes | No |
| Guatemala | GTM | Yes | No |
| Kyrgyzstan | KGZ | Yes | No |
| Tajikistan | TJK | Yes | No |
| Uzbekistan | UZB | Yes | No |
| Yemen | YEM | Yes | No |
| Zimbabwe | ZWE | Yes | No |

**Interpretation:** these eight records establish the existence of a named national FPMA tool on the FAO page. They do not establish the start date, end date, monthly observation count, market coverage, commodity grade, unit or continuity for any particular price series. They must not be treated as a country shortlist or as proof of suitability for the two case windows.

## 4. Cross-window implications

### Case A — 2007–2009

- The FPMA launch date (March 2009) makes it an unsuitable sole source for the 2007–2008 domestic-price period.
- FAO's CPI and producer-price datasets may provide longer monthly/annual national series, but CPI is an index for a basket, not a wheat-flour, maize-meal or rice market price.
- World Bank monthly international benchmarks are a candidate for the global price layer; individual series history and units still need workbook-level extraction.
- FAOSTAT annual production can establish harvest context, not within-year timing.
- UN Comtrade monthly trade availability must be checked by reporter, partner, product classification and flow.

### Case B — 2021–2023

- FPMA is a plausible source for monthly domestic market prices, but each country × market × commodity series still needs direct validation.
- FAO food CPI may help track broad consumer-price transmission but must remain distinct from retail commodity prices.
- World Bank benchmarks and IMF monthly exchange rates provide potential common controls, subject to series-level checks.
- Comtrade bilateral quantities and values are required before supplier concentration or rerouting claims can be quantified.
- USDA PSD and FAOSTAT remain annual/marketing-year production and balance sources, not monthly observations.

## 5. Data extraction status and reproducibility

### Completed in this pass

- Checked official FAO FPMA tool description and country-tool listing.
- Checked official FAO GIEWS data-tools description for the reported January 2024 FPMA database scale.
- Checked FAO Prices coverage summary for CPI and producer-price families.
- Checked FAOSTAT catalogue metadata for crop production time span and native units.
- Checked IMF ER dataset metadata for frequency and rate types.
- Checked World Bank Commodity Markets page for the existence of monthly and annual price workbooks in December 2026.
- Attempted to inspect individual UN Comtrade preview API records through the available public retrieval interface. The endpoint did not return accessible records in this pass; therefore no Comtrade observation counts or country-product availability claims are made.

### Not completed

- No raw monthly country–commodity series downloaded.
- No observation counts, expected counts or missing-share calculations.
- No series-level start/end dates or units recorded for the eight FPMA country tools.
- No country-level Comtrade partner matrix or supplier concentration calculation.
- No IMF country series extraction.
- No Pink Sheet workbook-level series audit or quotation-break register.
- No candidate country selected or ranked.

### Reproducibility rule

For each next query, record: source URL/API endpoint; extraction timestamp; query parameters; reporter/country; partner; product code and classification revision; flow; period; returned row count; earliest/latest period; native unit; quantity/value fields; missingness; and response/file checksum where available. Preserve raw data separately from normalized analytical data.

## 6. Next operational extraction sequence

1. **Global benchmarks:** inspect the December 2026 World Bank monthly workbook's Description and Monthly Prices sheets; record exact wheat, maize, rice, fertilizer and energy series, units, start/end periods and missing markers.
2. **FAO domestic series:** query the global FPMA tool for the eight listed countries and record only actual returned country-market-commodity series. Do not assume every staple is present.
3. **FAO CPI bridge:** identify exact monthly food CPI series for those countries and verify the earliest observation and definition; keep these separate from commodity prices.
4. **IMF ER:** extract monthly period-average and end-period rates for the same countries; record country notes and any breaks.
5. **UN Comtrade:** test monthly wheat, maize and rice imports for selected reporters in both windows, first at total-partner level and then by partner; log HS revisions, quantity units and preview limits. If the public preview interface remains inaccessible, use an authorized API client or downloadable official bulk data and document the method.
6. **FAOSTAT / USDA PSD:** obtain annual crop production and marketing-year balances for the same candidate countries; align crop calendars without converting annual values into artificial monthly observations.
7. **Only after these steps:** build a country coverage matrix and assess whether the required contrasting profiles can be represented by comparable data.

## 7. Decision gate

No country is selected, preferred or ranked in version 0.1. The eight countries in section 3 are an FPMA tool-discovery set only. A country can enter a comparative case shortlist only after actual series-level coverage, units, time continuity, source definitions and cross-window comparability are demonstrated.

## 8. Sources checked

- FAO GIEWS FPMA Tool: https://www.fao.org/giews/food-prices/price-tool/en/
- FAO GIEWS Data & Tools: https://www.fao.org/giews/data-tools/en/
- FAO Prices: https://www.fao.org/prices/en/
- FAOSTAT Crop production, yield, harvested area catalogue: https://data.fao.org/catalog/iso/d24a448b-3b62-4c09-8c1d-4a39bb599876
- IMF Exchange Rates (ER): https://data.imf.org/Datasets/ER
- World Bank Commodity Markets: https://www.worldbank.org/en/research/commodity-markets
- UN Comtrade API documentation: https://comtrade.un.org/en/api-docs
- USDA PSD Online: https://apps.fas.usda.gov/psdonline/app/index.html
- FAO GIEWS / ASIS: https://www.fao.org/giews/data-tools/en/

**Integrity note:** Publisher-stated coverage and named tool listings are metadata-level evidence. They are not equivalent to a completed extraction of observations. All unverified country-product cells remain explicitly unknown.
