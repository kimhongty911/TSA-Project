# Results

All files here are made by the project notebooks (run them in order 01 → 06). Units are KHR per kg; months are
the first day of the month; the forecast horizon is 12 months.

## Main files

| File | Made by | Contents |
|---|---|---|
| `model_comparison.csv` | notebook 05 | One row per model: validation MAE/RMSE (25 origins, Dec 2020 – Nov 2023), test MAE/RMSE/bias (25 origins, Dec 2023 – Nov 2026), protocol, horizon and which model was selected |
| `forecasts.csv` | notebook 06 | **Future** forecast Dec 2026 – Nov 2027 from the selected SARIMA, with 95% prediction interval bounds, unit, model and forecast origin (Nov 2026) |
| `frozen_selection.json` | notebook 05 | The model choice, its settings and the evaluation protocol, frozen (and committed) **before** the test months were used |
| `model_settings.json` | notebook 04 | SARIMA orders chosen by the lowest AIC on the training months |

## Forecast evidence (`predictions/`)

One row per origin, target month, step and model, with the forecast and the actual price:

- `validation_baselines.csv`: Naive, Seasonal naive, Drift (notebook 03)
- `validation_models.csv`: SES, Holt (damped), Holt-Winters (damped), SARIMA (notebook 04)
- `test_all_models.csv`: all seven models on the test period, after the freeze (notebook 05)

These are validation and test forecasts, not future forecasts. The future forecast is `forecasts.csv`.

## Figures (`figures/`)

| File | Shows |
|---|---|
| `01_surveyed_share_by_year.png` | How much of the data is real survey prices, by year |
| `01_estimated_vs_surveyed.png` | Estimated series vs surveyed prices (training months) |
| `01_training_time_plot.png` | Time plot of the training months |
| `01_training_seasonal_plots.png` | Seasonal plot and average price by month (training months) |
| `01_training_lags_acf.png` | Lag plots, ACF and PACF (training months) |
| `01_training_stl.png` | STL decomposition (training months) |
| `03_baseline_validation_forecasts.png` | Baseline forecasts from every validation origin vs actual |
| `03_baseline_mae_by_step.png` | Baseline validation MAE by months ahead |
| `04_model_validation_forecasts.png` | SES, Holt, Holt-Winters and SARIMA forecasts from every validation origin |
| `05_validation_mae_by_step.png` | Validation MAE by months ahead, all models |
| `05_validation_one_step_errors.png` | One-month-ahead validation errors of the two best models |
| `05_sarima_order_acf_pacf.png` | ACF and PACF of the monthly price change, used to explain the SARIMA orders |
| `05_sarima_training_residuals.png` | SARIMA training residuals and their ACF |
| `05_test_forecasts.png` | Selected model and Naive on the test period |
| `05_test_mae_by_step.png` | Test MAE by months ahead |
| `06_final_forecast.png` | Final forecast Dec 2026 – Nov 2027 with 95% interval |

The model was never tuned on the test results.
