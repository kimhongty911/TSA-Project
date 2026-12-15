"""
Forecasting tools shared by the project notebooks (03 to 06).

Every forecasting method has the same shape:

    method(history, h)  ->  numpy array with h forecasts

`history` holds ONLY the months that are known at the forecast origin,
so a method can never see the months it is asked to forecast.
"""
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import SimpleExpSmoothing, Holt, ExponentialSmoothing
from statsmodels.tsa.statespace.sarimax import SARIMAX

HORIZON = 12   # we forecast 12 months ahead
SEASON = 12    # 12 months in one year
TARGET = "rice_price_khr_per_kg"


# --------------------------------------------------------------------------- data
def load_prepared_data(root, include_test=False):
    """
    Read the national monthly series prepared in notebook 02.

    The test months are left out unless include_test=True. Notebooks 03-05 keep
    the default, so the held-out test prices are not even loaded until the model
    choice has been frozen.
    Returns (price, split): two Series indexed by month.
    """
    table = pd.read_csv(Path(root) / "data" / "processed" / "rice_price_monthly.csv",
                        parse_dates=["month"], index_col="month")
    if not include_test:
        table = table[table["split"] != "test"]
    table = table.asfreq("MS")
    return table[TARGET], table["split"]


def forecast_origins(first_origin, last_month, h=HORIZON):
    """Every month from first_origin whose full h-month forecast ends by last_month."""
    last_origin = pd.Timestamp(last_month) - pd.DateOffset(months=h)
    return pd.date_range(first_origin, last_origin, freq="MS")


# ----------------------------------------------------------------------- accuracy
def mae(actual, forecast):
    """Mean Absolute Error: the average size of a miss, in KHR/kg."""
    return float(np.mean(np.abs(np.asarray(actual) - np.asarray(forecast))))


def rmse(actual, forecast):
    """Root Mean Squared Error: like MAE, but big misses count more."""
    return float(np.sqrt(np.mean((np.asarray(actual) - np.asarray(forecast)) ** 2)))


# ------------------------------------------------------------- baseline methods
def naive(history, h=HORIZON):
    """Every future month = the last known price."""
    return np.repeat(float(history.iloc[-1]), h)


def seasonal_naive(history, h=HORIZON, season=SEASON):
    """Each future month = the price in the same month one year earlier."""
    last_year = history.iloc[-season:].to_numpy()
    return np.array([last_year[k % season] for k in range(h)])


def drift(history, h=HORIZON):
    """Last price + the average monthly change over the whole history."""
    monthly_change = (history.iloc[-1] - history.iloc[0]) / (len(history) - 1)
    return float(history.iloc[-1]) + monthly_change * np.arange(1, h + 1)


# --------------------------------------------------------- additional models
def _fit_quietly(model, **fit_options):
    """Fit a statsmodels model without printing optimiser warnings."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return model.fit(**fit_options)


def ses(history, h=HORIZON):
    """Simple exponential smoothing: a weighted average, recent months weigh more."""
    fit = _fit_quietly(SimpleExpSmoothing(history, initialization_method="estimated"))
    return fit.forecast(h).to_numpy()


def holt_damped(history, h=HORIZON):
    """Holt's method: level + trend, with the trend slowly flattening (damped)."""
    fit = _fit_quietly(Holt(history, damped_trend=True, initialization_method="estimated"))
    return fit.forecast(h).to_numpy()


def holt_winters_damped(history, h=HORIZON, season=SEASON):
    """Holt-Winters: level + damped trend + additive yearly season."""
    model = ExponentialSmoothing(history, trend="add", damped_trend=True, seasonal="add",
                                 seasonal_periods=season, initialization_method="estimated")
    return _fit_quietly(model).forecast(h).to_numpy()


def sarima(history, h, order, seasonal_order):
    """Seasonal ARIMA with the orders chosen in notebook 04 (training data only)."""
    fit = _fit_quietly(SARIMAX(history, order=order, seasonal_order=seasonal_order), disp=False)
    return fit.forecast(h).to_numpy()


def sarima_with_interval(history, h, order, seasonal_order, level=0.95):
    """SARIMA forecast plus its prediction interval, as a table indexed by month."""
    fit = _fit_quietly(SARIMAX(history, order=order, seasonal_order=seasonal_order), disp=False)
    result = fit.get_forecast(h)
    bounds = result.conf_int(alpha=1 - level)
    return pd.DataFrame({"forecast": result.predicted_mean.to_numpy(),
                         "lower_95": bounds.iloc[:, 0].to_numpy(),
                         "upper_95": bounds.iloc[:, 1].to_numpy()},
                        index=future_months(history, h))


def all_methods(sarima_order, sarima_seasonal_order):
    """The seven methods we compare, by name."""
    return {
        "Naive": naive,
        "Seasonal naive": seasonal_naive,
        "Drift": drift,
        "SES": ses,
        "Holt (damped)": holt_damped,
        "Holt-Winters (damped)": holt_winters_damped,
        "SARIMA": lambda history, h: sarima(history, h, sarima_order, sarima_seasonal_order),
    }


# ------------------------------------------------------ rolling-origin evaluation
def future_months(history, h=HORIZON):
    """The h months that come right after the last known month."""
    return pd.date_range(history.index[-1] + pd.offsets.MonthBegin(), periods=h, freq="MS")


def rolling_origin_forecasts(price, origins, methods, h=HORIZON):
    """
    Pretend to stand at each origin month in turn. Give every method only the
    prices up to that month, forecast the next h months in one go (no actual
    values from inside the horizon are used), and store the actual price next
    to each forecast.

    Returns one row per (origin, target month, model).
    """
    rows = []
    for origin in origins:
        history = price.loc[:origin]            # information available at the origin
        months = future_months(history, h)
        for name, method in methods.items():
            for step, (month, value) in enumerate(zip(months, method(history, h)), start=1):
                rows.append({"origin": origin, "target_month": month, "step": step,
                             "model": name, "forecast": float(value),
                             "actual": float(price.loc[month])})
    return pd.DataFrame(rows)


def score_table(predictions):
    """MAE, RMSE and bias for every model, best (lowest MAE) first.
    bias = average of (actual - forecast): above 0 means the model forecast too low."""
    error = predictions["actual"] - predictions["forecast"]
    return (predictions.assign(error=error)
            .groupby("model")["error"]
            .agg(MAE=lambda e: e.abs().mean(),
                 RMSE=lambda e: np.sqrt((e ** 2).mean()),
                 bias="mean")
            .round(1)
            .sort_values(["MAE", "RMSE"]))


def mae_by_step(predictions):
    """MAE for each horizon step (1 = next month ... 12 = one year ahead)."""
    error = (predictions["actual"] - predictions["forecast"]).abs()
    return predictions.assign(abs_error=error).pivot_table(
        index="step", columns="model", values="abs_error", aggfunc="mean").round(1)
