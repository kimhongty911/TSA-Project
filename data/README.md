# Data documentation

Our raw data file is in `raw/`, exactly as downloaded (only the folder is ours). The processed series that
notebooks 03–06 use is in `processed/` and is rebuilt by `notebooks/project/02_data_preparation.ipynb`.

## Dataset record

- **Dataset title:** *Monthly food price estimates by product and market*, Cambodia (World Bank Real Time Food Prices, RTFP)
- **Provider:** World Bank, Development Data Group (DECDG). Price sources: World Food Programme (via HDX), FAO and national sources.
- **Source URL:** https://microdata.worldbank.org/catalog/8655 (DOI: https://doi.org/10.48529/2ZH0-JF55)
- **Dataset ID / version:** KHM_2021_RTFP_v02_M, version **2026-11-17**
- **File:** `raw/KHM_RTFP_mkt_2007_2026-11-17.csv` (original World Bank file name)
- **Access date:** 13 December 2026
- **Licence / permission:** "Open data access". Under the World Bank Terms of Use for datasets, the data may be copied,
  shared and adapted **with attribution**; users must not suggest that the World Bank endorses their work; the data
  are provided "as is". This is why the file can be kept in this repository.
- **Citation:** Andrée, B. P. J. (2021). *Monthly food price estimates by product and market* (Version 2026-11-17).
  KHM_2021_RTFP_v02_M. Washington, DC: World Bank Microdata Library. https://doi.org/10.48529/2ZH0-JF55

## Retrieval steps

1. Open https://microdata.worldbank.org/catalog/8655 and click **Get Microdata**.
2. Download the CSV file for Cambodia. The World Bank updates this dataset regularly; a newer version will have more
   months and revised estimates. To reproduce **our** results exactly, use the version-2026-11-17 file in `raw/`.
3. Save it as `data/raw/KHM_RTFP_mkt_2007_2026-11-17.csv`.
4. Run `notebooks/project/02_data_preparation.ipynb`. It writes `data/processed/rice_price_monthly.csv`.

## Time range, frequency and observation count

- **Time range:** January 2007 – November 2026, **monthly** (dated on the first day of each month), **239 months**.
- **Rows:** 20,793 = 87 "markets" × 239 months. These are **86 real markets in 25 provinces** plus one
  **"Market Average"** row per month, which is a World Bank summary, not a market.
- **Columns:** 137 (prices for 16 food products in several versions, plus location and coverage information).

## Column definitions and units (columns we use)

| Column | Meaning | Unit / format |
|---|---|---|
| `price_date` | Month of the price | date, first day of the month |
| `country` | Country | always "Cambodia" |
| `adm1_name` | Province | text |
| `mkt_name` | Market ("Market Average" = World Bank summary row) | text |
| `currency` | Currency of the prices | always "KHR" (Cambodian riel) |
| `rice` | Price of rice (mixed, low quality) that was **really surveyed**; empty when there was no survey | KHR per kg |
| `c_rice` | Monthly price **estimate** ("close" price) of the same rice, complete for every market and month: **our target** | KHR per kg |
| `last_survey_point` | Last month with a real survey in this file, for **any** product (for rice it is Sep 2026) | text ("Oct 2026") |

Not used: `o_rice`, `h_rice`, `l_rice` (the catalog says open, high, low and close estimates of each month's price are
provided), `rice_fao` and `c_rice_fao` (FAO's rice series), `inflation_rice`, `trust_rice`, and the other 15 products.

**Which rice?** The World Bank catalog names the product `rice` **"Rice (mixed, low quality)"**, unit kg; the file's
`components` column also lists it as `rice (1 KG)`. The catalog does not say whether the prices are retail or
wholesale, so we do not claim either. `rice_fao` is a different series ("Rice (Mix)", from FAO) that we do not use.

## Primary forecasting target and horizon

| Item | Definition |
|---|---|
| Target | National average monthly rice price in Cambodia |
| Rice type | Rice (mixed, low quality) |
| Price variable | `c_rice`, the World Bank's monthly "close" price estimate for each market. We do not use the surveyed price `rice` as the target: it exists for only 23.9% of market-months, so its average would mix different markets from month to month. We use it to check `c_rice` (training months: correlation 0.98, average gap 30 KHR/kg) |
| Markets and averaging | Simple (unweighted) average of the same 86 markets in 25 provinces, each month on its own. The World Bank "Market Average" row is not used: it is a summary, not a market, and the catalog does not say how it is calculated. The median of the 86 markets gives almost the same series (training months: average gap 10 KHR/kg) |
| Unit | Cambodian riel per kilogram (KHR/kg), nominal: not adjusted for inflation |
| Historical coverage | Jan 2007 – Nov 2026, 239 months, no gaps (real survey coverage: see the quality checks below) |
| Horizon | 12 months ahead, re-issued every month |
| Evaluation | Chronological: train, validation and test periods in date order (never shuffled); rolling-origin 12-month forecasts |

## Quality checks (notebook 01) and planned handling

| Check | Result | Handling |
|---|---|---|
| Missing months / unexpected dates | 0 / 0 | none needed |
| Duplicate market-months | 0 | none needed |
| Markets per month | 86 in every month | none needed |
| Missing `c_rice` values | 0 | none needed |
| Value range | 870 – 3,235 KHR/kg, all positive | plausible, kept |
| "Market Average" summary row | 239 rows | **removed**, so it is not counted twice |
| Real survey coverage | only **23.9%** of market-months have a surveyed price; the World Bank estimates the rest with a machine-learning model. By year: about 10% in 2007–2012 (9 markets surveyed), 22–34% in 2013–2019, 37–44% in 2020–2024, 12–17% in 2025–2026 (table in notebook 01) | documented as a limitation; we checked the estimates against the surveyed prices (training months: correlation 0.98, average gap 30 KHR/kg) |
| Last real rice survey | Sep 2026 (the file's `last_survey_point`, Oct 2026, is for all products) | documented: the Oct and Nov 2026 values are estimates |
| Unusual months | large monthly moves in Feb 2008 and Oct 2011 – Jan 2012 (training data) | **kept**: real price shocks, not errors |

Nothing is filled in, removed (except the summary row) or transformed. Estimated values may be revised by the World Bank
when new survey prices arrive, so they may contain a little information from later months; we cannot control this.

## Suitability for training, validation and test

239 months contain 19 full yearly cycles, which is more than the 5+ years suggested for monthly data. The split
(about 70/15/15) leaves 3 full years each for validation and test, longer than the 12-month horizon:

| Part | Months | Count | Use |
|---|---|---:|---|
| Train | Jan 2007 – Nov 2020 | 167 | fit models, exploratory analysis |
| Validation | Dec 2020 – Nov 2023 | 36 | compare and choose models (25 forecast origins) |
| Test | **Dec 2023 – Nov 2026** | 36 | final check, used once (25 forecast origins) |

**Reserved test dates:** Dec 2023 – Nov 2026, fixed in notebook 01 before any price pattern was explored.

## Processed data

`processed/rice_price_monthly.csv` (made by notebook 02):

| Column | Meaning |
|---|---|
| `month` | first day of the month |
| `rice_price_khr_per_kg` | national average rice price, KHR per kg (rounded to 2 decimals) |
| `split` | `train`, `validation` or `test` |
