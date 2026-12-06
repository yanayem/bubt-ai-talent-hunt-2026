# Methodology

## Task and metric

The target is `yield`. The prediction file must contain `id,yield` in sample-submission order. MAE is the average absolute error, and the conditional median minimizes expected absolute loss. `id` is not a predictor; `Row#` is investigated as a possible group indicator, not assumed to be a verified independent source identifier.

## Pipeline

```mermaid
flowchart TD
    A[Competition data] --> B[Schema checks and EDA]
    B --> C[Random and group validation]
    C --> D[V7 boosted tree ensemble]
    D --> E[V13 biological residual blend]
    E --> F[V17 conditional density correction]
    F --> G[V18 bandwidth and blend screening]
    G --> H[V19 adaptive research]
    G --> I[V20 data forensics]
```

The V7/V13 stages use tree models, seed/ensemble predictions, and biological features such as fruitset, fruitmass and seeds. The V13 selected candidate uses a 10% biological/environment residual model blended with a V7 reference. V17 uses a Laplace-shaped score centered on the base prediction, target-frequency information and smoothed feature likelihood ratios. The weighted median of the resulting discrete score distribution is blended 75% with the base prediction. This is a heuristic density correction, not a calibrated Bayesian posterior. V18 evaluates alternative bandwidths, likelihood weights, prior scales and blend weights. The narrow candidate uses bandwidth 0.5 and 75% correction. The archive retains the V17 fallback when the acceptance gate fails.

## Validation

Historical experiments use random K-fold, group diagnostics, seed repeats, paired group bootstrap and acceptance thresholds. The correction-stage estimates reuse a fitted base OOF vector; they are not a fully nested evaluation of the entire pipeline. The V17 global target grid endpoints use all training targets, a limitation for strict fold-local validation. V18 includes a fold-grid comparison. Neither repeated targets nor low-cardinality features prove a specific data-generation process. A stronger future protocol would nest all feature fitting, model training and correction selection within outer folds, reserve a final untouched holdout, and avoid selecting on public scores.
