# Reproduction guide

## Supported local commands

Use Python 3.10–3.12 and install `requirements.txt`. The new independent baseline reads a competition ZIP or extracted directory and evaluates a five-fold HistGradientBoosting MAE model. It is not a reconstruction of the final ensemble. Run `python scripts/baseline.py --help` for options.

The density runner supports V17, V18, V19 and V20. It requires the original competition ZIP and trusted saved result archives. It stages inputs into a new run directory, replaces the `/mnt/data` fallback path and disables historical Kaggle mount lookups in the execution copy, executes cells with the current Python kernel, and preserves the source notebook. It refuses to overwrite a nonempty output directory. Example:

```bash
python scripts/run_density.py --version 18 --output runs/v18-reproduction
python scripts/run_density.py --version 20 --output runs/v20-reproduction
```

| Notebook | Required saved inputs (in addition to competition data) |
|---|---|
| V17 / V18 | V13_Complete_Results.zip |
| V19 / V20 | V13_Complete_Results.zip and V18_Complete_Results.zip |
| V10 | V7 and V9 result archives |
| V11 / V12 / V13 | V7 result archive |
| V14 | V11 and V13 result archives |
| V15 | V13 result archive |
| V16b | V13; V14 optional for comparison |

For earlier notebooks use Kaggle, attach the original competition data and appropriate archived result datasets, and adjust input slugs as needed. V7 exports `V7_Results.zip`; the later notebooks expect `V7_Complete_Results.zip` (the supplied copies have the same content). Earlier notebooks may need `requirements-legacy.txt`, GPU drivers, CPU fallback, or version-specific changes. They are retained for provenance, not guaranteed portable. Do not run all historical notebooks blindly: they can be expensive and write overlapping outputs.

## Scored file identity

`results/submission_hashes.csv` records SHA-256 of the original CSV bytes. The V18 selected fallback matches V17 conservative byte-for-byte; the V18 exploratory CSV is different. Match your downloaded scored submission to these hashes before asserting which exact candidate produced 237.04738. A CSV re-export can change its byte hash even when numerical values are unchanged; compare aligned IDs and predictions in that case. No scored submission has been independently matched in this repository.

## Safety and permissions

Some original notebooks use `np.load(..., allow_pickle=True)` to read trusted saved result archives. Never use unknown archives. Do not publish raw competition data or per-row predictions without authorization. The supplied event overview does not grant redistribution rights. Keep the repository private until publication rules are confirmed.
