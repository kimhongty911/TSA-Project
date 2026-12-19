# A3.1 — Project proposal

- **Group and team members:** Group 6 — Ty Kimhong, Phearun Lidasaknita, Leang Serminh, Tith Annchhengly, Thypheap Sachak Ponleu Pragna (roles: team table in `README.md`)
- **Project title:** Rice Price Forecasting in Cambodia Using Time Series Analysis
- **Problem and intended decision-maker:** Rice is Cambodia's main food and crop, and its price affects farmers,
  millers, traders and poor households. Rice traders, millers and farmer cooperatives need to decide when to sell or
  store rice and how much stock to buy; the Ministry of Commerce and MAFF plan stocks, exports and support for poor
  households. All of them plan for the coming year.
- **Why a forecast is useful:** a 12-month price outlook, with its typical error and a 95% range, tells users whether
  prices are likely to stay flat, rise or fall, so they can time sales, size stocks and prepare support early instead
  of reacting after prices have moved.
- **Target variable and units:** national average monthly rice price in Cambodia, defined as:
  - **Rice type:** *Rice (mixed, low quality)*, the World Bank's name for the `rice` product in this dataset.
  - **Price variable:** `c_rice`, the World Bank's monthly "close" price estimate for each market (complete for every
    market and month). The surveyed price `rice` has gaps, so we use it only to check `c_rice`.
  - **Markets and averaging:** simple (unweighted) average of the same 86 markets in 25 provinces, every month; the
    World Bank "Market Average" summary row is not used.
  - **Unit:** Cambodian riel per kilogram (**KHR per kg**), nominal (not adjusted for inflation).
  - **Historical coverage:** Jan 2007 – Nov 2026, 239 months with no gaps; real survey prices for 23.9% of
    market-months (about 10% in 2007–2012, 37–44% in 2020–2024, 12–17% in 2025–2026).
- **Time index and frequency:** calendar month (first day of the month); **monthly**.
- **Forecast horizon (periods and meaning):** **12 months** ahead (one year), issued again every month with the newest price.
- **Dataset source, licence, time span, observation count:** World Bank, *Monthly food price estimates by product and
  market*, Cambodia, KHM_2021_RTFP_v02_M, version 2026-11-17 (https://microdata.worldbank.org/catalog/8655); open
  data, reuse allowed with attribution; Jan 2007 – Nov 2026; 239 months; 20,793 market-month rows (86 markets + one
  summary row). Details: `data/README.md`.
- **Data quality checks and initial plot(s):** no missing months, duplicates or missing `c_rice` values; same 86 markets
  every month; values 870 – 3,235 KHR/kg. Only 23.9% of prices are real survey prices (the rest are World Bank model
  estimates), but in the training months the estimates follow the surveyed prices closely (correlation 0.98).
  Plots: `results/figures/01_*.png` (notebook 01).
- **Initial observations and risks:** strong upward trend (trend strength 0.71), weak yearly season (seasonal strength
  0.11), price shocks (2008 food crisis, late 2011). Risks: sudden shocks that no model can foresee; estimated (not
  surveyed) values; the national average hides differences between markets.
- **Tentative baseline and model candidates:** baselines Naive, Seasonal naive and Drift; additional models SES, Holt
  (damped), Holt-Winters (damped) and SARIMA (added after the ARIMA lessons).
- **Evaluation plan (chronological):** split by date, never shuffled: train Jan 2007 – Nov 2020, validation
  Dec 2020 – Nov 2023, test Dec 2023 – Nov 2026. Rolling origin: at every month each model is refitted on the months up
  to that month and forecasts the next 12 months. Models are compared with MAE and RMSE (KHR per kg) on validation; the
  choice is frozen before the test period is used once.
- **Team roles and next steps:** see "Team" in `README.md` and `docs/team_contributions.md`. Suggested split:
  data and exploration (notebooks 01–02), baselines and models (03–04), evaluation (05), final forecast, README and
  presentation (06).
- **Repository URL:** https://github.com/kimhongty911/TSA-Project

## Topic registration (17 Dec)
- **Preferred topic and category:** Rice price forecasting in Cambodia — *Agricultural markets*
- **Preferred dataset link:** https://microdata.worldbank.org/catalog/8655
- **Alternative topic, category and dataset link:** Cambodia food price index forecasting (`c_food_price_index`,
  same World Bank dataset) — *Finance and economics*; backup data source: WFP Food Prices for Cambodia,
  https://data.humdata.org/dataset/wfp-food-prices-for-cambodia
- **Target / frequency / horizon / intended decision for each:**
  - Preferred: national rice price (KHR/kg) / monthly / 12 months / when to sell, store and stock rice; support planning.
  - Alternative: national food price index (Jan 2018 = 1) / monthly / 12 months / household food-cost and support planning.
- **Duplicate check (registration list):** passed (topic approved by the lecturer)
- **Approval status:** **Approved** (preferred topic: rice price forecasting in Cambodia)
- **Lecturer feedback:** "Specify the rice type, price variable, market or aggregation method, unit and historical
  coverage. Use chronological evaluation to validate the forecasts."
- **Our response (19 Dec):** the full target definition is now under "Target variable and units" above, in `README.md`
  and in `data/README.md`; notebook 01 prints the real survey coverage by year. The forecasts are validated
  chronologically, as described under "Evaluation plan" above.
- **Final test dates reserved before model-selection EDA:** Dec 2023 – Nov 2026 (notebook 01)

## Topic suggestions (Guide v9)
| Category | Example targets |
|---|---|
| Agricultural markets | Rice, cassava, pepper or vegetable prices |
| Crop production | Harvest volume or crop yield |
| Weather and climate | Temperature, rainfall, humidity |
| Smart farming and irrigation | Soil moisture, irrigation demand, greenhouse temperature |
| Energy | Electricity demand, solar generation, building power |
| Water resources | Water consumption, river level, reservoir inflow |
| Retail and e-commerce | Sales, demand, order volume |
| Transportation | Traffic counts, bus ridership, passenger volume |
| Environment | PM2.5, air quality index, waste collection |
| Tourism and hospitality | Visitor arrivals, hotel occupancy |
| Finance and economics | Exchange rates, inflation index, commodity prices |
| Public services and health | Permitted aggregate clinic visits or service demand |

Other suitable topics are welcome. Maximum two groups per category; no substantially identical dataset, target and objective combinations. Submit preferred and alternative topics by 17 Dec via the lecturer-announced registration channel. Target approval: 18 Dec. Pending groups may inspect data and set up GitHub, but should not finalize topic or models until approval. If still pending at A3.1, submit the best candidate and flag its status.
