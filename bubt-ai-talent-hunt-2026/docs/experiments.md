# Experiment history

The following entries describe the preserved source notebooks, not a claim that every version was submitted. Public MAEs are participant-reported. V19 has no verified official score; V20 is post-competition.

| Version | Approach | Notebook |
|---|---|---|
| V01 | Initial regression baseline (RMSE default; historical) | [Source](../notebooks/01_Yield_Regression.ipynb) |
| V02 | MAE-optimized baseline | [Source](../notebooks/02_Yield_MAE_Optimized_V2.ipynb) |
| V03 | Isolated workers and CPU fallback | [Source](../notebooks/03_Yield_MAE_V3_1_Stable.ipynb) |
| V04 | Feature variants and ensemble | [Source](../notebooks/04_Yield_MAE_V4.ipynb) |
| V05 | Advanced features and tuning | [Source](../notebooks/05_Yield_MAE_V5.ipynb) |
| V06 | Nested validation and fast GPU/CPU configuration | [Source](../notebooks/06_Yield_MAE_V6_FAST_Dual_GPU.ipynb) |
| V07 | Repeated-seed error-aware ensemble | [Source](../notebooks/07_Yield_MAE_V7_Final.ipynb) |
| V08 | Optuna search | [Source](../notebooks/08_Yield_MAE_V8_Deadline_Optuna.ipynb) |
| V09 | Full-data OOF blending | [Source](../notebooks/09_Yield_MAE_V9_Final.ipynb) |
| V10 | Reuse-first seed and correction experiments | [Source](../notebooks/10_Yield_MAE_V10_Fixed.ipynb) |
| V11 | Seed augmentation | [Source](../notebooks/11_Yield_MAE_V11_V7_Optimized.ipynb) |
| V12 | Dataset forensics | [Source](../notebooks/12_Yield_V12_Dataset_Forensics.ipynb) |
| V13 | Biological-aware hybrid ensemble | [Source](../notebooks/13_Yield_MAE_V13_Biological_Hybrid.ipynb) |
| V14 | Fixed fusion | [Source](../notebooks/14_Yield_MAE_V14_Fixed.ipynb) |
| V15 | Conditional quantiles and local models | [Source](../notebooks/15_Yield_MAE_V15_1_Stable.ipynb) |
| V16a | Preprocessing ablation | [Source](../notebooks/16a_V16_Stage1_Data_Preprocessing.ipynb) |
| V16b | Preprocessing confirmation | [Source](../notebooks/16b_V16_Stage2_Deadline.ipynb) |
| V17 | Conditional density correction | [Source](../notebooks/17_Yield_MAE_V17_Density_Correction.ipynb) |
| V18 | Optimized density and conservative fallback | [Source](../notebooks/18_Yield_MAE_V18_Optimized_Density.ipynb) |
| V19 | Joint/adaptive density (research candidate) | [Source](../notebooks/19_Yield_MAE_V19_Joint_Adaptive_Density.ipynb) |
| V20 | Post-competition data-centric investigation | [Source](../notebooks/20_Yield_MAE_V20_Deep_Data_Forensics.ipynb) |

## Comparable correction-stage results

| Version / candidate | OOF MAE | Status |
|---|---:|---|
| V13 selected bio/environment residual blend | 238.26670 | Archived selection |
| V17 conservative density blend | 236.72830 | Archived selection |
| V18 narrow 75% blend | 236.67849 | Exploratory; did not pass gate |
| V18 selected | 236.72830 | V17 fallback |
| V19 adaptive 75% blend | 236.61753 | Exploratory; did not pass gate |
| V20 selected | 236.67849 | V18 narrow reference retained |
| V20 exploratory prior median bins | 236.68653 | No robust gain |

See the actual aggregate [reports](../results/diagnostics/) and [public history](../results/public_history.csv). Earlier validation protocols differ; do not compare every historical CV value as if obtained under one protocol.
