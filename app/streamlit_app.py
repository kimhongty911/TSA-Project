"""
Streamlit app for TSA301 Group G06: rice price forecasting in Cambodia.

The app only READS the files saved by the project notebooks (data/ and results/).
It does not fit any model, so its numbers always match the notebooks.

Run it from the repository folder:
    python -m pip install -r app/requirements.txt
    python -m streamlit run app/streamlit_app.py
"""
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]          # the repository folder
RESULTS = ROOT / "results"

BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#b8b8b8"
ACTUAL, FORECAST = "Actual price", "Forecast"

st.set_page_config(page_title="Rice price forecast, Cambodia", page_icon="🌾", layout="wide")


# ------------------------------------------------------------------ read the files
@st.cache_data
def load_data():
    """Read the files made by notebooks 02 to 06."""
    price = pd.read_csv(ROOT / "data" / "processed" / "rice_price_monthly.csv", parse_dates=["month"])
    price = price.rename(columns={"rice_price_khr_per_kg": "price"})

    forecast = pd.read_csv(RESULTS / "forecasts.csv", parse_dates=["month"])
    forecast = forecast.rename(columns={"forecast_khr_per_kg": "price"})

    scores = pd.read_csv(RESULTS / "model_comparison.csv")

    files = ["validation_baselines.csv", "validation_models.csv", "test_all_models.csv"]
    past = pd.concat([pd.read_csv(RESULTS / "predictions" / name, parse_dates=["origin", "target_month"])
                      for name in files], ignore_index=True)
    past["error"] = (past["actual"] - past["forecast"]).abs()
    return price, forecast, scores, past


def month_name(date):
    return f"{date:%B %Y}"


def khr(value):
    return f"{value:,.0f}"


# ------------------------------------------------------------------------ charts
def line_chart(table, band=None, start=None, marked=None):
    """
    Draw one line per series. `table` has the columns month, price and series.
    band = table with lower_95 and upper_95 (the shaded interval)
    start = month where the forecast starts (dashed line)
    marked = one-row table for the month to mark with a dot
    """
    x = alt.X("month:T", title=None, axis=alt.Axis(grid=False))
    y = alt.Y("price:Q", title="KHR per kg", scale=alt.Scale(zero=False))
    names = [name for name in (ACTUAL, FORECAST) if name in set(table["series"])]
    color = alt.Color("series:N", title=None,
                      scale=alt.Scale(domain=names, range=[{ACTUAL: BLUE, FORECAST: ORANGE}[n] for n in names]),
                      legend=alt.Legend(orient="top") if len(names) > 1 else None)
    layers = []
    if band is not None:
        layers.append(alt.Chart(band).mark_area(color=ORANGE, opacity=0.15).encode(
            x=x, y=alt.Y("lower_95:Q", title="KHR per kg", scale=alt.Scale(zero=False)), y2="upper_95:Q"))
    if start is not None:
        layers.append(alt.Chart(pd.DataFrame({"month": [start]})).mark_rule(
            color="#666666", strokeDash=[6, 4], strokeWidth=1.5).encode(x=x))

    layers.append(alt.Chart(table).mark_line(strokeWidth=2).encode(x=x, y=y, color=color))

    if marked is not None:
        layers.append(alt.Chart(marked).mark_circle(size=130, color=ORANGE, opacity=1, stroke="white", strokeWidth=2)
                      .encode(x=x, y=y))

    # Show a dot and a small box with the numbers for the point nearest to the mouse
    nearest = alt.selection_point(nearest=True, on="pointerover", empty=False)
    layers.append(alt.Chart(table).mark_circle(size=90).encode(
        x=x, y=y, color=color, opacity=alt.condition(nearest, alt.value(1), alt.value(0)),
        tooltip=[alt.Tooltip("month:T", title="Month", format="%B %Y"),
                 alt.Tooltip("series:N", title="Line"),
                 alt.Tooltip("price:Q", title="KHR per kg", format=",.0f")]).add_params(nearest))
    return alt.layer(*layers).properties(height=380)


def score_chart(scores, column, label):
    """One bar per model, lowest error first. The chosen model is orange."""
    table = scores[["model", "selected", column]].rename(columns={column: "error"}).sort_values("error")
    table["group"] = table["selected"].map({True: "Chosen model", False: "Other models"})
    base = alt.Chart(table).encode(
        y=alt.Y("model:N", sort=list(table["model"]), title=None, axis=alt.Axis(labelLimit=200)),
        x=alt.X("error:Q", title=f"{label}, KHR per kg (shorter bar = better)",
                axis=alt.Axis(tickCount=5)),
        tooltip=[alt.Tooltip("model:N", title="Model"), alt.Tooltip("error:Q", title=label, format=",.1f")])
    bars = base.mark_bar(size=22, cornerRadiusEnd=4).encode(
        color=alt.Color("group:N", title=None, legend=alt.Legend(orient="top"),
                        scale=alt.Scale(domain=["Chosen model", "Other models"], range=[ORANGE, GRAY])))
    numbers = base.mark_text(align="left", dx=6, color="#191919").encode(text=alt.Text("error:Q", format=",.1f"))
    return (bars + numbers).properties(height=300)


# -------------------------------------------------------------------------- page
price, forecast, scores, past = load_data()
last = price.iloc[-1]                                # the newest known month
test_start = price.loc[price["split"] == "test", "month"].iloc[0]

st.title("Rice price forecast for Cambodia")
st.write("National average price of rice (mixed, low quality) in Cambodian riel per kilogram (KHR/kg). "
         "TSA301 final project, Group G06, Royal University of Phnom Penh.")

tab_forecast, tab_history, tab_models, tab_past, tab_about = st.tabs(
    ["Forecast", "Price history", "Compare models", "Try a past forecast", "About"])

# ---------------------------------------------------------------- tab 1: forecast
with tab_forecast:
    st.subheader(f"The next 12 months: {month_name(forecast['month'].iloc[0])} to {month_name(forecast['month'].iloc[-1])}")
    chosen_month = st.selectbox("Choose a month", list(forecast["month"]), format_func=month_name)
    row = forecast[forecast["month"] == chosen_month].iloc[0]
    months_ahead = int(row.name) + 1

    change = row["price"] - last["price"]
    sarima_test = past[(past["model"] == "SARIMA") & (past["origin"] >= test_start - pd.DateOffset(months=1))]
    usual_miss = sarima_test.loc[sarima_test["step"] == months_ahead, "error"].mean()

    a, b, c, d = st.columns(4)
    a.metric(f"Last known price, {last['month']:%b %Y}", khr(last["price"]))
    b.metric(f"Forecast, {chosen_month:%b %Y}", khr(row["price"]), f"{change:+,.0f} from {last['month']:%b %Y}",
             delta_color="off")
    c.metric("95% interval", f"{khr(row['lower_95'])} – {khr(row['upper_95'])}")
    d.metric(f"Average error, {months_ahead} month{'s' if months_ahead > 1 else ''} ahead", khr(usual_miss),
             help="How far SARIMA forecasts were from the real price in the test years (Dec 2023 – Nov 2026).")

    recent = price[price["month"] >= "2019-01-01"].assign(series=ACTUAL)
    st.altair_chart(line_chart(pd.concat([recent, forecast.assign(series=FORECAST)]), band=forecast,
                               start=last["month"], marked=forecast[forecast["month"] == chosen_month]), width="stretch")
    st.caption("All numbers are in KHR per kg. Orange line: SARIMA forecast. Orange dot: the month you chose. "
               "Shaded area: 95% interval. Dashed line: the last known month.")

    st.markdown("""
**How to use it**
- **Next 1–3 months:** fairly reliable. It can help with buying and selling decisions.
- **Whole year:** read it as "roughly flat prices if there is no new shock". Plan for prices between about 1,500 and 2,700 KHR/kg.
- **Be careful:** in the test years, the real price was inside the 95% interval only 79% of the time. The real uncertainty is larger than the shaded area.
""")
    with st.expander("See all 12 months as a table"):
        table = forecast[["month", "price", "lower_95", "upper_95"]].copy()
        table["month"] = table["month"].dt.strftime("%b %Y")
        table.columns = ["Month", "Forecast (KHR/kg)", "95% lower", "95% upper"]
        st.dataframe(table, hide_index=True, width="stretch")
        st.download_button("Download the forecast (CSV)", (RESULTS / "forecasts.csv").read_bytes(),
                           "rice_price_forecast.csv", "text/csv")

# ----------------------------------------------------------------- tab 2: history
with tab_history:
    st.subheader("Rice price since 2007")
    first_year, last_year = int(price["month"].dt.year.min()), int(price["month"].dt.year.max())
    years = st.slider("Years to show", first_year, last_year, (first_year, last_year))
    shown = price[price["month"].dt.year.between(*years)]
    highest, lowest = shown.loc[shown["price"].idxmax()], shown.loc[shown["price"].idxmin()]

    a, b, c = st.columns(3)
    a.metric("Average price", khr(shown["price"].mean()))
    b.metric(f"Highest, {highest['month']:%b %Y}", khr(highest["price"]))
    c.metric(f"Lowest, {lowest['month']:%b %Y}", khr(lowest["price"]))
    st.altair_chart(line_chart(shown.assign(series=ACTUAL)), width="stretch")
    st.caption("All numbers are in KHR per kg, for the years you chose.")
    st.markdown("""
- **Trend:** strong. The price has about doubled since 2007.
- **Season:** weak. Prices are usually lowest in January and highest in November, but the difference is small.
- **Shocks:** sudden jumps in 2008, 2011 and 2023, and a sharp fall in 2025.
""")

# ------------------------------------------------------------------ tab 3: models
with tab_models:
    st.subheader("Which model makes the smallest errors?")
    left, right = st.columns(2)
    period = left.radio("Period", ["Validation (used to choose the model)", "Test (used once, at the end)"])
    measure = right.radio("Error measure", ["MAE", "RMSE"], horizontal=True,
                          help="MAE is the average size of an error. RMSE gives more weight to big errors.")
    part = "validation" if period.startswith("Validation") else "test"
    st.altair_chart(score_chart(scores, f"{part}_{measure}", measure), width="stretch")

    if part == "validation":
        st.markdown("**SARIMA has the lowest validation MAE (68.4), so we chose it.** It is only about 1% better than "
                    "Naive (69.0), which just repeats the last price. On RMSE, Drift is slightly lower (110.4 against "
                    "110.6), but our rule uses MAE.")
    else:
        st.markdown("**Errors are about three times larger in the test years,** because prices peaked in 2024 and fell "
                    "sharply in 2025. Holt has the lowest test error, but we keep SARIMA: we chose it before seeing the "
                    "test, and changing now would not be fair.")

    with st.expander("See all scores as a table"):
        table = scores[["model", "validation_MAE", "validation_RMSE", "test_MAE", "test_RMSE"]].copy()
        table.columns = ["Model", "Validation MAE", "Validation RMSE", "Test MAE", "Test RMSE"]
        st.dataframe(table, hide_index=True, width="stretch")

    st.markdown("""
| Model | How it works |
|---|---|
| Naive | Repeats the last price |
| Seasonal naive | Repeats the price from the same month last year |
| Drift | Last price + the average monthly change |
| SES | Weighted average of past prices; recent months count more |
| Holt (damped) | SES + a trend that slowly gets weaker |
| Holt-Winters (damped) | Holt + a yearly pattern |
| SARIMA(1,1,0)(1,0,1,12) | Predicts the monthly change from last month's change and a small yearly pattern |
""")

# ----------------------------------------------------------- tab 4: past forecasts
with tab_past:
    st.subheader("Go back in time and compare a forecast with the real price")
    st.write("Choose a starting month. The model sees only the prices up to that month and forecasts the next 12 months.")
    left, right = st.columns(2)
    origins = sorted(past["origin"].unique())
    origin = left.selectbox("Starting month", origins, index=origins.index(pd.Timestamp("2022-11-01")),
                            format_func=lambda date: month_name(pd.Timestamp(date)))
    origin = pd.Timestamp(origin)
    model = right.selectbox("Model", list(scores["model"]))

    at_origin = past[past["origin"] == origin]
    rows = at_origin[at_origin["model"] == model].sort_values("step")
    naive_error = at_origin.loc[at_origin["model"] == "Naive", "error"].mean()

    a, b, c = st.columns(3)
    a.metric("Average error over the 12 months", khr(rows["error"].mean()))
    b.metric("Naive's average error (baseline)", khr(naive_error))
    c.metric("Error in the first month", khr(rows["error"].iloc[0]))

    end = rows["target_month"].iloc[-1]
    actual = price[price["month"].between(origin - pd.DateOffset(months=36), end)].assign(series=ACTUAL)
    lines = pd.DataFrame({"month": rows["target_month"], "price": rows["forecast"], "series": FORECAST})
    st.altair_chart(line_chart(pd.concat([actual, lines]), start=origin), width="stretch")
    used_for = "validation" if origin < test_start - pd.DateOffset(months=1) else "test"
    st.caption(f"All numbers are in KHR per kg. Dashed line: the starting month. This forecast is part of the {used_for} period. "
               "One starting month can be lucky or unlucky, so we compare models over 25 starting months.")

    with st.expander("See the 12 months as a table"):
        table = rows[["target_month", "forecast", "actual", "error"]].round(0).copy()
        table["target_month"] = table["target_month"].dt.strftime("%b %Y")
        table.columns = ["Month", "Forecast", "Actual", "Error"]
        st.dataframe(table, hide_index=True, width="stretch")

# ------------------------------------------------------------------- tab 5: about
with tab_about:
    st.subheader("About this project")
    st.markdown(f"""
**Question:** what will the national average rice price in Cambodia be in each of the next 12 months? The forecast is
made for rice traders, millers, farmer cooperatives and public planners.

**Data:** World Bank, *Monthly food price estimates by product and market* (Real Time Food Prices), Cambodia, version
2026-11-17, [catalog 8655](https://microdata.worldbank.org/catalog/8655). We use the simple average of 86 markets for each
month, {price['month'].iloc[0]:%b %Y} to {last['month']:%b %Y} ({len(price)} months). The World Bank does not endorse this work.

**Method:** we split the months by time into training (2007 – Nov 2020), validation (Dec 2020 – Nov 2023) and test
(Dec 2023 – Nov 2026). Seven models were compared on the same 25 starting months. We chose the model on validation,
saved the choice, and only then used the test.

**Limits**
- Only 23.9% of the market prices come from real surveys. The World Bank estimates the others, including the last two months.
- The models use past prices only, so they cannot see a new shock coming, such as an export ban or a bad harvest.
- A national average hides differences between markets.
- Prices are not adjusted for inflation.

**AI use:** we used Claude, an AI assistant made by Anthropic, to help build this project, including this app.
The README explains which parts.

**Code:** [github.com/kimhongty911/TSA-Project](https://github.com/kimhongty911/TSA-Project)
""")
