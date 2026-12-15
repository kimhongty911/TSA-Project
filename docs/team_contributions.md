# Team contributions
Record actual contributions throughout the project. Link to commits, issues, notebooks or review evidence. Commit count alone is not proof of competence.

> **To the team:** the rows below list the work that is already in the repository. Fill in the **Member** column with
> who really did each task (and add a row for every review or meeting), so each person can show their own work at the
> individual defence.

| Date | Member | Task and outcome | Evidence link | Next step |
|---|---|---|---|---|
| 2026-12-13 | [fill in] | Chose the topic, found and downloaded the World Bank RTFP dataset for Cambodia; filled the proposal form | `data/README.md`, `docs/project_proposal.md` | Register the topic by 17 Dec |
| 2026-12-14 | [fill in] | First full exploratory version (one notebook, 7 models); created the GitHub repository | commit history before 15 Dec | Follow the lecturer's Guide v9 |
| 2026-12-15 | [fill in] | Restructured the repository to the lecturer's scaffold; data audit, test dates reserved, training-only EDA | `notebooks/project/01_data_exploration.ipynb` | Data preparation |
| 2026-12-15 | [fill in] | Reproducible data preparation and split | `notebooks/project/02_data_preparation.ipynb`, `data/processed/rice_price_monthly.csv` | Baselines |
| 2026-12-15 | [fill in] | Baselines (Naive, Seasonal naive, Drift) with a 25-origin, 12-month validation protocol | `notebooks/project/03_baseline_forecasting.ipynb` | Additional models |
| 2026-12-15 | [fill in] | SES, Holt, Holt-Winters and SARIMA (orders by training AIC) on the same validation rows | `notebooks/project/04_model_implementation.ipynb`, `src/forecasting.py` | Model selection |
| 2026-12-15 | [fill in] | Fair-comparison checks and error checks; model choice frozen (SARIMA) and committed before testing | `notebooks/project/05_model_evaluation.ipynb`, `results/frozen_selection.json`, commit 7329e69 | Held-out test |
| 2026-12-15 | [fill in] | Held-out test evaluation (25 origins) and model comparison table | `notebooks/project/05_model_evaluation.ipynb`, `results/model_comparison.csv` | Final forecast |
| 2026-12-15 | [fill in] | Final 12-month forecast with 95% interval and interval check; README and results documentation | `notebooks/project/06_final_forecast.ipynb`, `results/forecasts.csv`, `README.md` | Presentation slides, defence practice |
| | | | | |
