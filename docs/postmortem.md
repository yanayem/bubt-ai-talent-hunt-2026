# Post-competition review

## What worked

The recorded public MAE improved from 229.53070 (V2) to 226.94369 (V18), a reduction of 2.58701. The largest recorded step was V13 to V17 (2.16064). The final private rank was 8th, one place above the previous public rank indicated by the leaderboard change. The gap to first place was 5.08571 private MAE. This was not a podium result.

## What did not work

Many early experiments explored similar boosting families, with highly correlated residuals and small improvements. Data-specific statistical hypotheses were explored later than ideal. The archived V18, V19 and V20 reports show that small exploratory improvements do not necessarily pass confirmation gates. V20's confirmed candidates failed the acceptance gate; the V18 reference was retained. A stronger validation estimate does not automatically make a model competitive.

## Lessons

Start with dataset forensics and the metric's mathematical implications, use a simple baseline, define hypotheses and acceptance criteria before tuning, inspect residual slices, test genuinely different model families, and stop unproductive branches. Maintain exact submission hashes and versioned score records. Do not assume that competitors overfit or exploited leakage: their methods are unknown. The causes of the performance gap remain hypotheses, not a proven causal explanation. A 222 public MAE is not a guaranteed target for any proposed technique.
