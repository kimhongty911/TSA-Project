# Rice Price Forecasting in Cambodia Using Time Series Analysis

A Year-3 Time Series Analysis (TSA301) semester project at the Royal University of Phnom Penh (DSE), Group 6.
We use past monthly rice prices in Cambodia to **forecast the rice price for the next 12 months**, and we
compare seven models to find which one forecasts best.

---

## 1. Introduction

Rice is the most important food in Cambodia. It is the main food people eat every day, a big export,
and the income of millions of farmers. When the rice price changes a lot, it affects everyone:
farmers, sellers, the government, and poor families.

This project asks one simple question:

> **What will the rice price in Cambodia be in the next 12 months?**

To answer it, we study the history of monthly rice prices (2007–2026), find the patterns inside the
data, build several forecasting models, and test which model gives the best predictions. We do not
just trust one model: we **compare models with numbers** and choose the winner with evidence.

**Why it matters for Cambodia**
- **Farmers / millers:** decide the best time to sell or to store rice.
- **Traders:** plan how much to buy and keep.
- **Government (Ministry of Commerce, MAFF):** plan policy, stocks, and exports.
- **Food security agencies (WFP/FAO):** get early warning when prices may rise and hurt poor families.

---

## 2. Project goal

| Item | Our choice |
|---|---|
| **Target** (what we predict) | Monthly rice price in Cambodia, Riel (KHR) per kg (`c_rice` column) |
| **Frequency** | Monthly (12 values per year) |
| **Forecast horizon** | 12 months ahead (next 1 year) |
| **Success** | The model must **beat the simple benchmarks** on months it has not seen |

---

## 3. The data

- **Source:** World Bank, *Real-Time Prices* dataset (catalog 8655):
  https://microdata.worldbank.org/catalog/8655
  (It combines WFP, FAO and Cambodian national price data.)
- **Coverage:** Cambodia, 87 markets, **monthly, Jan 2007 → Nov 2026** (20,793 rows).
- **Main column we use:** `c_rice` (cleaned "close" rice price, **no missing months**).
- **File:** `Dataset/DataSet.csv` (about 30 MB). It is included in this repository so the notebook runs
  straight away. All credit for the data goes to the World Bank and its partners; this project is not
  endorsed by the World Bank.

---

## 4. Models we compare

We go from very simple models to stronger models. The simple ones are the **benchmarks** that the
stronger models must beat.

| # | Model | What it does | Why we include it |
|---|---|---|---|
| 1 | **Naive** | Every future month = last known price | Simplest benchmark |
| 2 | **Seasonal naive** | Each month = same month last year | Benchmark for a yearly pattern (also used inside MASE) |
| 3 | **Drift** | Last price + average monthly change | Benchmark with a trend |
| 4 | **SES** (Simple Exponential Smoothing) | Weighted average, recent months count more; flat forecast | Level only |
| 5 | **Holt (damped)** | Level + trend that slowly flattens | Captures the long rise in price |
| 6 | **Holt-Winters** (damped) | Level + trend + yearly season | Seasonal smoothing model |
| 7 | **SARIMA (1,1,1)(1,1,1)12** | Past prices + past errors + differencing, monthly and yearly | Classic seasonal statistical model |

---

## 5. Results

**1. The data:** the price has a **strong upward trend** (about 1,200 KHR/kg in 2007 to about 2,000 in
2026, with a peak of 2,811 in Jan 2024) but only **weak seasonality** (STL seasonal strength = 0.03 on a
0–1 scale). The big moves come from shocks such as the 2008 food crisis and the 2023–2024 spike.

**2. Test on the last 12 months** (Dec 2025 – Nov 2026, lower is better):

| Model | MAE | RMSE | MASE |
|---|---|---|---|
| Drift | 71.0 | 86.7 | 0.37 |
| Naive | 91.1 | 112.3 | 0.47 |
| SES | 91.1 | 112.3 | 0.47 |
| SARIMA | 136.4 | 146.2 | 0.71 |
| Holt (damped) | 161.9 | 192.7 | 0.84 |
| Holt-Winters | 209.5 | 223.8 | 1.09 |
| Seasonal naive | 224.0 | 292.4 | 1.17 |

**3. Rolling cross-validation** (6 test windows of 12 months, a fairer test than one window):

| Rank | Model | Mean MAE (KHR/kg) |
|---|---|---|
| 1 | **Naive** | **252.6** |
| 1 | SES | 252.6 |
| 3 | Holt (damped) | 258.0 |
| 4 | Holt-Winters | 259.5 |
| 5 | Drift | 273.6 |
| 6 | SARIMA | 279.3 |
| 7 | Seasonal naive | 429.2 |

**4. Best model: Naive** (tied with SES, which gives the same forecast here). Drift won the single test
window but dropped to 5th in cross-validation, so its win was partly luck.

**5. Forecast for Dec 2026 – Nov 2027:** about **2,047 KHR/kg** per month. The 95% range is
1,933 – 2,161 KHR/kg for next month and widens to 1,652 – 2,442 KHR/kg by Nov 2027.

![Rice price forecast for the next 12 months](results/figures/step7_future_forecast.png)

**Conclusion:** because the rice price is trend-dominated with weak seasonality, the more complex models
do not beat the simple ones. The best forecast from past prices alone is "next month will be about the
same as this month". A complex model is only useful if it beats the simple benchmarks, and here it does not.

**Limitations:** we used the national average (not one market), and price shocks come from world events
that past prices cannot predict. **Next step:** try one specific market, or add outside information such
as fuel or global rice prices.

---

## 6. Roadmap (step by step, mapped to the course)

All steps are in one notebook: `notebooks/rice_price_forecasting_all_steps.ipynb`.
When it runs, it saves its charts to `results/figures/` and its tables to `results/tables/`.

| Step | Course week | What we do | Saved results |
|---|---|---|---|
| 1. Data Preparation | W1–2 | Load the raw data, build one clean monthly rice series | `step1_rice_price_series.png` |
| 2. Exploration / EDA | W2 | Time plot, seasonal plot, average by month, unusual months | `step2_*.png` (3 charts) |
| 3. Autocorrelation & Stationarity | W3–4 | Lag plots, ACF/PACF, ADF test, differencing | `step3_*.png` (3 charts) |
| 4. Decomposition | W7 | STL: trend + seasonal + remainder, seasonal strength | `step4_stl_decomposition.png` |
| 5. Baselines & Accuracy | W5–6 | Time split, Naive / Seasonal naive / Drift, MAE / RMSE / MASE | `step5_baseline_forecasts.png`, `step5_baseline_scores.csv` |
| 6. Forecasting Models | W9–10 | SES, Holt (damped), Holt-Winters, SARIMA | `step6_model_forecasts.png`, `step6_model_scores.csv` |
| 7. Comparison & Conclusion | — | All 7 models, rolling cross-validation, best model, 12-month forecast, conclusion | `step7_best_model.png`, `step7_future_forecast.png`, `step7_test_comparison.csv`, `step7_cross_validation.csv`, `step7_future_forecast.csv` |

---

## 7. Workflow

The whole course follows one idea: **Choose → Forecast → Compare → Justify.**

```
  Load data
      ↓
  Clean (one national monthly series, check for gaps)
      ↓
  Split by TIME  →  TRAIN (older months)  |  TEST (newest 12 months)   ← never split randomly
      ↓
  Fit each model on TRAIN only
      ↓
  Forecast the TEST months
      ↓
  Measure the error (MAE, RMSE, MASE)
      ↓
  Compare all models in one table + rolling cross-validation
      ↓
  Pick the winner, forecast the next 12 months, explain, state limitations
```

**Golden rule:** the test months are hidden while training. We never let the model "see the future".

---

## 8. How we measure success

- **MAE:** average size of the error, in KHR/kg (easy to explain).
- **RMSE:** like MAE, but punishes big misses more.
- **MASE:** our MAE divided by the typical error of the seasonal naive method on the training data.
  Below 1 means we beat that benchmark.

---

## 9. Project structure

```
TSA-Project/
├── README.md                                      ← this file (overview)
├── requirements.txt                               ← Python packages
├── .gitignore
├── rice_price_forecasting_all_steps_colab.ipynb   ← the same notebook for Google Colab
├── Dataset/
│   └── DataSet.csv                                ← raw price data (World Bank)
├── notebooks/
│   └── rice_price_forecasting_all_steps.ipynb     ← the whole project, Steps 1–7
└── results/                                       ← made by the notebook when it runs
    ├── figures/                                   ← 12 charts (step1_… to step7_…)
    └── tables/                                    ← 5 tables (.csv)
```

## 10. How to run

**On your computer (Jupyter or VS Code):**

```
pip install -r requirements.txt
```

Then open `notebooks/rice_price_forecasting_all_steps.ipynb` and run all cells. It reads the data from
`Dataset/DataSet.csv` and saves every chart and table into `results/`.

**In Google Colab:**

1. Download `Dataset/DataSet.csv` from this repository.
2. Upload `rice_price_forecasting_all_steps_colab.ipynb` to Colab (File → Upload notebook).
3. Click **Runtime → Run all**.
4. When the **Choose Files** button appears, pick `DataSet.csv`.
   (Or put `DataSet.csv` in Google Drive and use the Drive option written in the notebook.)

The Colab version shows the same charts and tables, but does not save them into `results/`.

## 11. Tools & references

- **Python:** pandas, numpy, matplotlib, statsmodels.
- **Textbook:** Hyndman & Athanasopoulos, *Forecasting: Principles and Practice* (2nd ed.).
- **Data:** World Bank, Real-Time Prices (catalog 8655).
- **Course:** TSA301, Year 3, Royal University of Phnom Penh (DSE).
