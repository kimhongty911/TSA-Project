# Independent project checkpoints
Status updated by Group 6 on 1 January 2027. *Items in italics are still open.*

## Registration — Due 17 Dec (ungraded)
- [x] Preferred and alternative topics, sources and categories registered; no duplicate *(topic approved)*
- [x] Category limit checked (maximum two groups); substantially identical dataset/target/objective combinations excluded *(topic approved)*
- [x] Status recorded; first suitable proposal gets priority; target approval 18 Dec *(Approved with feedback; feedback and our response recorded in `project_proposal.md`)*
- [x] Preliminary data checks and setup may continue while pending; do not finalize topic or model until approved; flag pending status in A3.1

## A3.1 — Due 21 Dec (5%)
Work in `notebooks/project/01_data_exploration.ipynb`.
- [x] Real-world decision, target, units, frequency and forecast horizon *(full target definition: rice type, price variable, averaging, unit, coverage)*
- [x] Data source, access/licence, date range, observation count, missing values, duplicate timestamps and gaps *(survey coverage by year in notebook 01)*
- [x] Reserve final test dates before target-pattern exploration for model selection; use training data for modelling EDA
- [x] Initial time plot with labelled axes/units and interpretation; suitable dataset justification
- [x] GitHub README, proposal, team roles, contribution log and data documentation *(tag `A3.1`)*

## A3.2 — Due 25 Dec (5%)
Complete project notebooks 02–04.
- [x] Chronological train/validation/test split with dates; test kept untouched
- [x] Naive or seasonal naive baseline appropriate to horizon
- [x] At least one additional previously learned model (e.g. SES, AR or MA), justified
- [x] Comparable preliminary validation predictions, MAE/RMSE and plot
- [x] Runnable notebook and dependency information; meaningful commits and contribution log *(contribution log completed 19 Dec)*

Submit the repository link via the lecturer-announced channel; grant lecturer access. Advanced models are not required at this stage.

## A3.3 — Due 30 Dec (5%)
Complete project notebook 05.
- [x] Forecast origins, horizon, timestamp alignment and observation availability documented consistently for all models
- [x] Preprocessing and model selection use training/validation only; no test-based tuning
- [x] Freeze model selection and evaluation protocol before held-out test evaluation; report final test results without repeatedly tuning on them *(frozen in commit 7329e69)*
- [x] MAE and RMSE, comparison table, plots, residual/error checks as appropriate, limitations and decision-use interpretation
- [x] Update team contributions and record checkpoint commit/tag *(tag `A3.3`, added in January 2027)*

## A4.1 / A4.2 — Due 4 Jan 2027 (20% + 10%)
Complete project notebook 06 and verify the entire project workflow.
- [x] Complete README, data provenance/retrieval, notebooks, dependency versions and run order
- [x] `results/model_comparison.csv`, `results/forecasts.csv` and labelled plots in `results/figures/`
- [x] Forecast dates, units, intended decision, uncertainty and limitations explained
- [ ] `docs/presentation.pdf` and contribution evidence; every member prepared for individual defence *(slides are in `docs/presentation.pdf`; each member is still practising for the defence)*
- [x] AI assistance, external code and data acknowledged; optional deployment is ungraded *(AI use statement in README: who did which part; the Streamlit app is online)*
- [ ] Repository accessible; checkpoint commit/tag recorded; each member ready to demonstrate work *(the repository is public; tag `A4.1` marks the final version; each member is still practising)*

For **each** checkpoint, submit the repository link with a dated commit or tag via the lecturer-announced channel. The registration is ungraded. See `assessment_rubrics.md` for the existing criteria and five performance levels.
