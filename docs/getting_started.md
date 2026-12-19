# Getting started — TSA301 M1 project (Group 6, rice price forecasting)

## GitHub setup
1. The repository is https://github.com/kimhongty911/TSA-Project. Every team member is invited as a collaborator, and the lecturer is given access.
2. Use individual GitHub accounts, record meaningful contributions in `docs/team_contributions.md`, and record a commit SHA or dated tag for each checkpoint.
3. Do not commit secrets or personal data. The lecturer's separate Learning Materials and the lecture slides are kept out of Git (see `.gitignore`).

## Local Jupyter
From the repository root:
```sh
python -m pip install -r requirements.txt
jupyter notebook
```
Open `notebooks/project/` and run the notebooks **in order: 01 → 02 → 03 → 04 → 05 → 06** (Kernel → Restart & Run All in each).
The setup cell in every notebook finds the repository root by itself. Notebooks 04 and 05 are the slowest, under a
minute each (they refit every model at 25 forecast origins).

We tested the workflow with Python 3.13.5 and the exact package versions in `requirements.txt`.

## Google Colab alternative
1. In Colab: **File → Open notebook → GitHub**, paste the repository link and open a notebook from `notebooks/project/`.
2. In the first code cell, remove the `#` in front of the two lines below and run it. It downloads the whole project
   (including the data) and moves into the project folder:
   ```python
   !git clone https://github.com/kimhongty911/TSA-Project.git
   %cd TSA-Project
   ```
3. Run the rest of the notebook. Colab already has pandas, numpy, matplotlib and statsmodels; if a result differs,
   run `%pip install -r requirements.txt` and restart the runtime.
4. Run the notebooks in order (01 → 06). Colab runtimes are temporary: save results back to GitHub if you change anything.

## Learning and reproducibility
The lecturer's separate examples are for practice only and are not part of this repository. Our own work follows Final
Project Guide v9 and its rubrics: see `scaffold_workflow.md`, `checkpoint_checklist.md` and `assessment_rubrics.md`.
To check reproducibility, clone the repository into a new folder and run notebooks 01 → 06; the results in `results/`
should be the same.
