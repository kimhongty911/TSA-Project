# TSA301 — Rice Price Forecasting in Cambodia Using Time Series Analysis

DSE Year 3 — M1 | Group G06 | Royal University of Phnom Penh

**Live app:** [tsa-project-rice-price-cambodia-g06.streamlit.app](https://tsa-project-rice-price-cambodia-g06.streamlit.app) | **Slides:** [`docs/presentation.pdf`](docs/presentation.pdf)

Built on the lecturer's Project Scaffold v9 (TSA301 Final Project Guide v9, 15 December 2026).

## Project overview

Rice is Cambodia's main food and most important crop, so its price matters to farmers, millers, traders and poor
households. **Rice traders, millers and farmer cooperatives** must decide when to sell or store rice and how much stock
to keep, and the **Ministry of Commerce and MAFF** plan stocks, exports and support for poor households, all for the
year ahead.

**Objective:** forecast the **national average rice price (KHR per kg) for the next 12 months**, compare a baseline
with additional taught models under a fair, leakage-safe evaluation, and explain how the forecast and its uncertainty
can support those decisions.

**Main findings**
- The price has a strong upward trend, a **weak** yearly season and sudden shocks (2008, 2011, 2023–2025).
- On validation, **SARIMA(1,1,0)(1,0,1)12** was the best of seven models (MAE 68.4 KHR/kg), but only about 1% better
  than the Naive baseline. On the held-out test it again beat Naive slightly (222.9 vs 224.6 KHR/kg).
- **Forecast for Dec 2026 – Nov 2027:** about **2,040–2,100 KHR/kg** (roughly flat, a small rise). The 95% interval
  widens from 1,943–2,144 next month to 1,521–2,686 in Nov 2027, and in the test years the real uncertainty was even
  larger than these intervals.

## Team

| Name | Primary responsibility |
|---|---|
| Ty Kimhong | Coordination and GitHub repository; data and exploration (notebook 01, `data/README.md`) |
| Phearun Lidasaknita | Data preparation and baselines (notebooks 02–03) |
| Leang Serminh | Additional models (notebook 04, `src/forecasting.py`) |
| Tith Annchhengly | Validation, model selection and held-out test (notebook 05) |
| Thypheap Sachak Ponleu Pragna | Final forecast and presentation (notebook 06, `docs/presentation.pdf`) |

## Data and forecasting task

- **Source, licence and access date:** World Bank, *Monthly food price estimates by product and market*, Cambodia
  (Real Time Food Prices), KHM_2021_RTFP_v02_M, version 2026-11-17 —
  https://microdata.worldbank.org/catalog/8655. Open data: reuse allowed with attribution, no World Bank
  endorsement implied. Accessed 13 December 2026. Full record: [`data/README.md`](data/README.md).
- **Target variable:** the national average monthly rice price in Cambodia, defined exactly as follows.

| Item | Definition |
|---|---|
| Rice type | *Rice (mixed, low quality)*: the World Bank's name for the `rice` product in this dataset |
| Price variable | `c_rice`: the World Bank's monthly "close" price estimate for each market, complete for every market and month. The surveyed price (`rice`) has gaps, so we use it only to check `c_rice` |
| Markets and averaging | Simple (unweighted) average of the same 86 markets in 25 provinces, every month. The World Bank "Market Average" summary row is not used. The median of the markets gives almost the same series (training months: average gap 10 KHR/kg) |
| Unit | Cambodian riel per kilogram (KHR/kg), nominal (not adjusted for inflation) |
| Time index and frequency | Calendar month (first day of the month), monthly |
| Historical coverage | Jan 2007 – Nov 2026: 239 months, no gaps. Real survey prices: 23.9% of market-months; about 10% in 2007–2012 (9 markets), 22–34% in 2013–2019, 37–44% in 2020–2024, 12–17% in 2025–2026 |
| Forecast horizon | 12 months, issued again every month |
| Evaluation | Chronological: train, validation and test periods in date order (never shuffled), with rolling-origin 12-month forecasts |

- **Expected use of forecast:** timing of sales and storage, stock planning, early warning for household support.
- **Data quality and limitations:** no missing months, duplicates or missing values; the "Market Average" summary row
  is removed so it is not counted twice. The World Bank estimates the market-months without a survey with a
  machine-learning model (in the training months the estimates follow the surveyed prices closely: correlation 0.98).
  The last real rice survey is Sep 2026, so the Oct and Nov 2026 values are estimates.

## Methodology

| Step | Notebook | What we do |
|---|---|---|
| Problem and data audit | [01](notebooks/project/01_data_exploration.ipynb) | Decision, target, horizon; timestamp, duplicate and missing-value checks; **test dates reserved first** |
| Exploration (training months only) | [01](notebooks/project/01_data_exploration.ipynb) | Time plot, seasonal plots, lag plots, ACF/PACF, ADF and KPSS, STL (trend strength 0.71, seasonal strength 0.11) |
| Preparation | [02](notebooks/project/02_data_preparation.ipynb) | Simple average of the 86 markets per month; no filling or transformation; unusual months kept; saved to `data/processed/` |
| Baselines | [03](notebooks/project/03_baseline_forecasting.ipynb) | Naive, Seasonal naive, Drift |
| Additional models | [04](notebooks/project/04_model_implementation.ipynb) | SES, Holt (damped), Holt-Winters (damped), SARIMA. We tried 36 SARIMA orders on the training data and kept the lowest AIC (1786.4). The tests and charts agree: d = 1 (ADF, KPSS), p = 1 (PACF), q = 0 (ACF) |
| Validation, selection, test | [05](notebooks/project/05_model_evaluation.ipynb) | Fair-comparison checks, error checks, **frozen choice**, then one held-out test |
| Final forecast | [06](notebooks/project/06_final_forecast.ipynb) | Refit on all months, 12-month forecast with 95% interval, interval check, decision support |

**Split (by time, about 70/15/15):** train Jan 2007 – Nov 2020 (167 months), validation Dec 2020 – Nov 2023 (36),
test Dec 2023 – Nov 2026 (36).

**Forecast protocol (identical for every model):** every month is a forecast origin. At each origin a model is refitted
on all months up to the origin and forecasts the next **12 months in one go**; no actual price from inside those 12
months is used. A month's price counts as known once that month ends, and enters the history from the next origin on. Validation uses 25 origins (Nov 2020 – Nov 2022) and the test uses 25 origins (Nov 2023 – Nov 2025),
so each model is scored on 300 forecasts per period with MAE and RMSE in KHR per kg.

**Leakage safeguards**
- Test dates were fixed before any price pattern was explored; exploration and SARIMA order selection use training months only.
- Preparation learns nothing from the data (no filling, scaling or transforming), so no future information can enter.
- `load_prepared_data()` in `src/forecasting.py` leaves out the test months unless asked, so notebooks 03–05 never load them before the freeze.
- Every forecast uses only `price.loc[:origin]`; the code checks that all models are scored on exactly the same rows.
- Selection rule fixed in advance: lowest mean validation MAE (RMSE breaks ties). The choice was saved in
  `results/frozen_selection.json` and **committed (7329e69) before the test section was added and run**. We did not
  change the model after seeing the test.

**Note on earlier work:** before Guide v9 was released, our first exploratory version (one notebook, in the commit
history before 15 December) looked at the whole series, including what is now the test period. When we restructured
the project to follow the guide, we reserved the test period first, redid the exploration on training data only, and
chose the model with the fixed validation rule above.

## Results

Validation: 25 origins, target months Dec 2020 – Nov 2023. Test: 25 origins, target months Dec 2023 – Nov 2026.
Same protocol, horizon (12 months) and information for every model. MAE and RMSE in KHR per kg (lower is better).
Full table: [`results/model_comparison.csv`](results/model_comparison.csv).

| Model | Validation MAE | Validation RMSE | Test MAE | Test RMSE |
|---|---:|---:|---:|---:|
| **SARIMA(1,1,0)(1,0,1)12 — selected** | **68.4** | **110.6** | **222.9** | **297.8** |
| Naive baseline | 69.0 | 110.9 | 224.6 | 303.3 |
| SES | 69.0 | 110.9 | 224.6 | 303.3 |
| Drift | 71.3 | 110.4 | 261.9 | 346.6 |
| Seasonal naive | 84.5 | 125.2 | 434.7 | 493.0 |
| Holt (damped) | 87.6 | 131.0 | 213.2 | 280.0 |
| Holt-Winters (damped) | 97.3 | 143.6 | 221.1 | 284.1 |

**Interpretation**
- **Simple beats complex here.** SES chose α = 1, so it is the same as Naive: the price moves almost like a random walk.
  The season is weak, so the seasonal methods (Seasonal naive, Holt-Winters) add error instead of removing it.
- **SARIMA was chosen on validation** and is only about 1% better than Naive, on both validation and test. Its
  one-month-ahead validation errors are centred near zero and show no clear pattern (Ljung-Box p = 0.96 at 6 lags).
- **SARIMA still has weak points.** A small pattern is left in its training residuals (Ljung-Box p = 0.01 at lag 12; none
  of the 36 orders we tried passes), and its two yearly terms change a lot between refits because the season is weak. So
  the 95% interval may be too narrow. Details are in [notebook 05](notebooks/project/05_model_evaluation.ipynb).
- **The test years were much harder.** They start at the 2023–24 price spike, after which prices fell by about
  800 KHR/kg in 2025. Forecasts made at the high prices expected them to stay high, so every model forecast too
  high and the errors were about three times larger than in validation. Holt (damped) had the lowest test MAE, but
  we kept the frozen choice: switching now would be tuning on the test.
- **Errors grow with the horizon:** in the test, about 50 KHR/kg one month ahead and about 400 KHR/kg a year ahead.

Plots: [validation forecasts](results/figures/04_model_validation_forecasts.png),
[validation MAE by step](results/figures/05_validation_mae_by_step.png),
[test forecasts](results/figures/05_test_forecasts.png), [test MAE by step](results/figures/05_test_mae_by_step.png).

## Final forecast and decision support

SARIMA(1,1,0)(1,0,1)12 refitted on all 239 months (Jan 2007 – Nov 2026), forecast origin Nov 2026.
All 12 months: [`results/forecasts.csv`](results/forecasts.csv).

| Month | Forecast (KHR/kg) | 95% interval |
|---|---:|---|
| Dec 2026 | 2,044 | 1,943 – 2,144 |
| Feb 2027 | 2,040 | 1,799 – 2,280 |
| May 2027 | 2,062 | 1,675 – 2,448 |
| Aug 2027 | 2,091 | 1,597 – 2,586 |
| Nov 2027 | 2,103 | 1,521 – 2,686 |

![Rice price forecast, Dec 2026 – Nov 2027](results/figures/06_final_forecast.png)

- **Interpretation:** prices are expected to stay roughly flat, around 2,040–2,100 KHR/kg, with a small rise (+3% over the year).
- **Uncertainty:** in the test years the real price fell inside the model's 95% interval only 79% of the time
  (92% one month ahead, 64% twelve months ahead). The true uncertainty, especially a year ahead, is wider than the band.
- **Practical use:** the next 1–3 months are fairly reliable (test error about 50–120 KHR/kg) for buying and selling
  decisions. For the whole year, treat the forecast as a "no new shock" scenario: plan for prices anywhere between
  about 1,500 and 2,700 KHR/kg, do not hold large stocks in the hope of a big rise, and update the forecast every month.
- **Assumptions and limitations:** past patterns continue and no new shock happens (world rice markets, export bans or
  poor harvests can break this); a national average hides differences between markets; most values are World Bank
  estimates, including the last two months (Oct and Nov 2026).
- **Next improvements:** forecast single markets or provinces; add outside information (world rice prices, fuel
  prices, exchange rate); build intervals that are wide enough for shock periods.

## Repository setup and reproduction

1. Clone the repository (or download its ZIP) and open a terminal in its root folder.
2. Install the packages: `python -m pip install -r requirements.txt` (tested with **Python 3.13.5**, pandas 2.3.1,
   numpy 2.3.1, matplotlib 3.10.3, statsmodels 0.14.6, scipy 1.16.1, jupyter 1.1.1).
3. Run `jupyter notebook` and run the notebooks in `notebooks/project/` **in order: 01 → 02 → 03 → 04 → 05 → 06**.
   Notebooks 04 and 05 are the slowest (under a minute each). The data are already in `data/raw/`; to download them
   again, follow [`data/README.md`](data/README.md).
4. Google Colab: see [`docs/getting_started.md`](docs/getting_started.md) (the first cell of each notebook clones this repository).
5. Last checked on 1 January 2027: in a clean copy of this repository, all six notebooks run without errors in about one
   minute and reproduce every file in `results/` exactly.

### Streamlit app

[`app/streamlit_app.py`](app/streamlit_app.py) shows the forecast, the price history, the model comparison and the past
forecasts. It only reads the saved files in `data/` and `results/`; it does not fit any model.

Open it online: <https://tsa-project-rice-price-cambodia-g06.streamlit.app>. If the app is asleep, click the button on the page to wake it up. To run it on your computer:

```
python -m pip install -r app/requirements.txt
python -m streamlit run app/streamlit_app.py
```

### Repository structure

```
TSA-Project/
├── README.md, requirements.txt, .gitignore
├── data/
│   ├── README.md                      ← dataset record: source, licence, columns, checks
│   ├── raw/KHM_RTFP_mkt_2007_2026-11-17.csv
│   └── processed/rice_price_monthly.csv   ← made by notebook 02
├── notebooks/project/                 ← 01 to 06, run in order
├── app/                               ← Streamlit app (streamlit_app.py) and its requirements.txt
├── .streamlit/config.toml             ← colours of the app
├── src/forecasting.py                 ← forecasting methods, rolling-origin evaluation, metrics
├── results/
│   ├── README.md
│   ├── model_comparison.csv           ← one row per model: validation and test MAE/RMSE
│   ├── forecasts.csv                  ← Dec 2026 – Nov 2027 forecast with 95% interval
│   ├── frozen_selection.json          ← model choice frozen before the test
│   ├── model_settings.json            ← SARIMA orders chosen on training data
│   ├── predictions/                   ← every validation and test forecast
│   └── figures/                       ← labelled plots from notebooks 01–06
└── docs/                              ← proposal, presentation slides, contributions, checklist, rubrics, guides
```

**Checkpoint submissions (one dated tag per checkpoint)**

| Checkpoint | Due | Dated tag |
|---|---|---|
| A3.1 Problem and data | 21 Dec 2026 | `A3.1` |
| A3.2 Baseline and models | 25 Dec 2026 | `A3.2` (tag added in January 2027; notebooks 02–04 were finished in commit `41fa8e2`, 15 December) |
| A3.3 Validation and evaluation | 30 Dec 2026 | `A3.3` (tag added in January 2027; finished in commit `c6d2f22`, 15 December); the model choice was frozen in commit `7329e69` before the test in `c21acf7` |
| A4.1 Final portfolio | 4 Jan 2027 | `A4.1` |

## Contributions

See [team contributions](docs/team_contributions.md).

## References and AI use

- **Data:** Andrée, B. P. J. (2021). *Monthly food price estimates by product and market* (Version 2026-11-17).
  KHM_2021_RTFP_v02_M. Washington, DC: World Bank Microdata Library. https://doi.org/10.48529/2ZH0-JF55
- **Methods:** Hyndman, R. J. & Athanasopoulos, G., *Forecasting: Principles and Practice* (2nd and 3rd ed.),
  https://otexts.com/fpp3/ — baselines, exponential smoothing, ARIMA, time series cross-validation, STL strength measures.
- **Software:** pandas, numpy, matplotlib and statsmodels (`SimpleExpSmoothing`, `Holt`, `ExponentialSmoothing`,
  `SARIMAX`, `STL`, `adfuller`, `kpss`, `acorr_ljungbox`).
- **Course material:** TSA301 lecture slides and the lecturer's Project Scaffold v9 (structure, headings and prompts of
  the project notebooks and `docs/`).

### AI use statement

We used **Claude**, an AI assistant made by Anthropic, for parts of this project. The table shows who did each part.

| Part of the project | Who did it |
|---|---|
| Choosing the topic and defining the problem (Cambodian rice prices, 12 months ahead, for traders, millers and planners) | Our team |
| Project plan and team roles, following the roadmap in the lecturer's Guide v9 | Our team |
| Finding and downloading the World Bank dataset | Our team |
| Main decisions throughout the project: keep the code simple, use the classical time series models taught in TSA301 instead of machine learning, follow the Guide v9 and scaffold, keep the open dataset in the repository | Our team |
| Running the notebooks and checking the results | Our team |
| Creating the GitHub repository and pushing the project | Our team |
| Proposal text (`docs/project_proposal.md`) | AI, from our topic and decisions; checked by our team |
| Python code, the explanations in the notebooks, and the written documentation (`README.md`, `data/README.md`, `results/README.md`, `docs/`) | AI, from our decisions and results; checked by our team |
| Presentation slides (`docs/presentation.pdf`) | AI, from our results |
| Streamlit app (`app/`) | AI, from our saved results |

Every number in this repository comes from running the notebooks on the World Bank data. We are responsible for all of
the content, and every member is preparing to explain, run and change any part of it in the individual defence.
