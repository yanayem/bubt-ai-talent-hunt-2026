# BUBT AI Talent Hunt 2026 | Wild Blueberry Yield Prediction

**An AI-assisted competitive machine learning case study by Yeasin Arafat Nayem**  
Bangladesh University of Business and Technology (BUBT) · Senior Level · Individual participation · 5 December 2026

![Task: Regression](https://img.shields.io/badge/task-regression-2563eb) ![Metric: MAE](https://img.shields.io/badge/metric-MAE-475569) ![Private rank: 8](https://img.shields.io/badge/private%20rank-8-0f766e) ![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB)

[Competition](https://www.kaggle.com/competitions/bubt-ai-talent-hunt-senior-level-2026) · [Experiment log](docs/experiments.md) · [Methodology](docs/methodology.md) · [Reproduction](docs/reproduction.md) · [Postmortem](docs/postmortem.md)

## Results

| Metric | Value | Evidence |
|---|---:|---|
| Final private rank | **8th** | Final leaderboard screenshot |
| Final private MAE | **237.04738** | Final leaderboard screenshot |
| Best reported public MAE | **226.94369** | Participant report, V18 |
| V18 exploratory OOF MAE | 236.67849 | Archived local correction-stage report |
| V18 selected fallback OOF MAE | 236.72830 | Archived local correction-stage report |
| Leader's private MAE | 231.96167 | Final leaderboard screenshot |

![Cropped final leaderboard row](assets/final-leaderboard-row.png)

*Cropped excerpt of the final leaderboard; the private split was approximately 80% of the test data. The participant reports V18 produced the best private score. The exact scored CSV has not been independently matched to the archived candidates. Public and private scores refer to different subsets; OOF is a training-data estimate, not a Kaggle score.*

![Reported public MAE history](assets/public-mae-history.png)

## Project overview

Predict numerical wild blueberry yield using pollinator, weather, and biological features. The provided data contains 15,000 training rows, 10,000 test rows, 17 predictors excluding `id`, and 777 distinct training target values. The objective is mean absolute error (MAE); lower is better.

The experiments progressed from gradient-boosted trees and seed ensembles to dataset forensics, biological residual modeling, and conditional density correction. V17 introduced the largest observed public-score improvement in the recorded history. V18 refined that approach. V19 has no confirmed official score; V20 is a post-competition investigation that did not establish a robust improvement over the V18 exploratory reference.

## Quick start

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

Obtain the competition ZIP through Kaggle and place it in `data/` (see [data instructions](data/README.md)). Run a new, independent MAE baseline:

```bash
python scripts/baseline.py --data data/bubt-ai-talent-hunt-senior-level-2026.zip --output runs/baseline
```

To reproduce the archived density-stage experiments, place your trusted V13/V18 result archives in `artifacts/` and run:

```bash
python scripts/run_density.py --version 18
python scripts/run_density.py --version 20
```

The runner creates an isolated local workspace, adapts historical paths in an execution copy, and saves an executed notebook plus reports. V18 requires V13; V20 requires V13 and V18. This is **not** an end-to-end retraining of the original ensemble. See [reproduction instructions](docs/reproduction.md) for earlier Kaggle notebook dependencies and hardware caveats.

## Repository layout

```text
notebooks/          # V1–V20 source history, including V16 stages and variants
scripts/            # Independent baseline and density reproduction runner
results/            # Aggregate metrics, archive diagnostics and CSV fingerprints
assets/             # Score history plot and cropped leaderboard evidence
docs/               # Methodology, experiment log, reproduction, postmortem
data/               # Local data instructions (raw data excluded)
artifacts/          # Private archive instructions and checksums
tests/              # Data/metric and runner checks
.github/workflows/  # Automated smoke tests on synthetic data
```

## Verification

The repository smoke tests passed (7/7). The new baseline ran on the original competition data (OOF MAE 240.89301). V18 and V20 were executed locally with the original saved inputs: their selected and exploratory CSVs matched the archived CSVs byte-for-byte, and their OOF metrics matched to floating-point precision. See [verification details](docs/verification.md). These checks do not establish the exact scored Kaggle CSV or fully nested end-to-end reproducibility.

## Limitations and responsible reporting

- Historical notebooks are preserved as research history; some are deadline/FAST variants, use Kaggle-specific paths, or reuse cached predictions. They are not all independently rerun.
- The density correction CV reuses V13 OOF predictions. Repeated split comparisons, overlapping folds and candidate selection can bias the estimates. The group check covers the correction stage only.
- The V18 archive's `submission.csv` is the V17 fallback, while `FINAL_EXPLORATORY.csv` is the narrower candidate. Neither is asserted to be the exact scored file without a Kaggle submission record.
- Competition data, row-level predictions and model artifacts are intentionally excluded; access and redistribution rights are not established by the event overview. Review Kaggle and organizer rules before publishing. No open-source license is asserted until the owner chooses one.
- This is a personal learning and portfolio project, not a winning solution or a claim of an independently validated scientific breakthrough. AI assistance was used for code, experiment design and documentation.

## Acknowledgements

Artificial Intelligence Club BUBT, competition organizers, and the open-source Python ML ecosystem. The competition is not affiliated with or endorsed by this repository.
