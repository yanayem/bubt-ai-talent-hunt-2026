# Local verification

The repository was checked during packaging using the original privately held competition ZIP and trusted V13/V18 result archives. No row-level outputs from these checks are published.

| Check | Observed result |
|---|---|
| Notebook schema validation and smoke tests | 7 passed |
| Independent HistGradientBoosting baseline | OOF MAE 240.8930136977922 |
| V18 selected fallback | OOF MAE 236.72829513703255 |
| V18 narrow exploratory | OOF MAE 236.67849360151007 |
| V20 selected V18 reference | OOF MAE 236.67849360151007 |
| V20 exploratory prior median bins | OOF MAE 236.6865292585493 |

V18 and V20 were executed through `scripts/run_density.py` using a local Python kernel. For V18, both `submission.csv` and `FINAL_EXPLORATORY.csv` matched the original archive byte-for-byte. For V20, both `submission.csv` and `V20_EXPLORATORY.csv` matched the original archive byte-for-byte. All compared IDs and numerical predictions were identical. The reports match archived MAEs to floating-point precision. The baseline was newly trained from the original data, with no saved predictions.

The local environment used Python 3.13.5; observed core package versions are recorded in `requirements-tested.txt`. The other historical notebooks, V17/V19 local runner modes, GitHub Actions on the remote service, and Kaggle execution were not rerun during packaging. The verified correction-stage reproduction is not an independent retraining of V7/V13 or proof of official score identity.
