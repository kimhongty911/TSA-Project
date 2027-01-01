# Team contributions
Record actual contributions throughout the project. Link to commits, issues, notebooks or review evidence. Commit count alone is not proof of competence.

Members are listed by the roles in the README team table. Commit IDs refer to the history of this repository.

| Date | Member | Task and outcome | Evidence link | Next step |
|---|---|---|---|---|
| 2026-12-13 | All members (topic choice); Ty Kimhong (dataset, proposal) | Chose the topic, found and downloaded the World Bank RTFP dataset for Cambodia; filled the proposal form | `data/README.md`, `docs/project_proposal.md`; dataset first committed in `1f6cbc6` | Register the topic by 17 Dec |
| 2026-12-14 | Ty Kimhong | First full exploratory version (one notebook, 7 models); created the GitHub repository | commits `1f6cbc6`, `d5a48ba` | Follow the lecturer's Guide v9 |
| 2026-12-15 | Ty Kimhong | Restructured the repository to the lecturer's scaffold; data audit, test dates reserved, training-only EDA | `notebooks/project/01_data_exploration.ipynb`, `data/README.md`, commit `41fa8e2` | Data preparation |
| 2026-12-15 | Phearun Lidasaknita | Reproducible data preparation and split | `notebooks/project/02_data_preparation.ipynb`, `data/processed/rice_price_monthly.csv`, commit `41fa8e2` | Baselines |
| 2026-12-15 | Phearun Lidasaknita | Baselines (Naive, Seasonal naive, Drift) with a 25-origin, 12-month validation protocol | `notebooks/project/03_baseline_forecasting.ipynb`, commit `41fa8e2` | Additional models |
| 2026-12-15 | Leang Serminh | SES, Holt, Holt-Winters and SARIMA (orders by training AIC) on the same validation rows | `notebooks/project/04_model_implementation.ipynb`, `src/forecasting.py`, commit `41fa8e2` | Model selection |
| 2026-12-15 | Tith Annchhengly | Fair-comparison checks and error checks; model choice frozen (SARIMA) and committed before testing | `notebooks/project/05_model_evaluation.ipynb`, `results/frozen_selection.json`, commit `7329e69` | Held-out test |
| 2026-12-15 | Tith Annchhengly | Held-out test evaluation (25 origins) and model comparison table | `notebooks/project/05_model_evaluation.ipynb`, `results/model_comparison.csv`, commit `c21acf7` | Final forecast |
| 2026-12-15 | Thypheap Sachak Ponleu Pragna | Final 12-month forecast with 95% interval and interval check; README and results documentation | `notebooks/project/06_final_forecast.ipynb`, `results/forecasts.csv`, `README.md`, commit `c21acf7` | Presentation slides, defence practice |
| 2026-12-19 | Ty Kimhong | Recorded the topic approval; completed this contribution log; A3.1 submission | `docs/project_proposal.md`, `docs/checkpoint_checklist.md`, tag `A3.1` | Submit A3.2 by 25 Dec |
| 2026-12-19 | Ty Kimhong | Answered the lecturer's approval feedback: full target definition (rice type, price variable, averaging, unit, coverage) and the chronological evaluation plan; corrected the last real rice survey month (Sep 2026, not Oct); checked that all six notebooks rerun from a fresh clone and reproduce every result file | `docs/project_proposal.md`, `README.md`, `data/README.md`, `notebooks/project/01_data_exploration.ipynb`, tag `A3.1` | Each member reviews one notebook before A3.2 |
| 2026-12-27 | Thypheap Sachak Ponleu Pragna | Expanded the reasoning answers in notebook 06 | `notebooks/project/06_final_forecast.ipynb`, commit `93847b5` | Defence practice |
| 2027-01-01 | Ty Kimhong | Added the Streamlit app and the final slides (both made with AI help, see the README), updated the README and put the app online | `app/streamlit_app.py`, `docs/presentation.pdf`, commit `8893e79`, [live app](https://tsa-project-rice-price-cambodia-g06.streamlit.app) | Final submission |
