"""Independent, reproducible MAE baseline; not the historical V18 model."""
import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import GroupKFold, KFold
from sklearn.metrics import mean_absolute_error
from threadpoolctl import threadpool_limits


def read_data(path):
    path = Path(path)
    names = ('train.csv', 'test.csv', 'sample_submission.csv')
    if path.is_dir():
        return tuple(pd.read_csv(path / name) for name in names)
    with zipfile.ZipFile(path) as archive:
        return tuple(pd.read_csv(archive.open(name)) for name in names)


def validate(train, test, sample):
    if not {'id', 'yield'} <= set(train) or 'id' not in test or 'yield' in test:
        raise ValueError('Unexpected train/test schema')
    if list(sample.columns) != ['id', 'yield']:
        raise ValueError('Expected sample columns id,yield')
    if any(not d.id.is_unique or d.id.isna().any() for d in (train, test, sample)):
        raise ValueError('IDs must be unique and nonmissing')
    if set(sample.id) != set(test.id) or set(train.id) & set(test.id):
        raise ValueError('Sample IDs must match test; train/test IDs must be disjoint')
    if set(train) - {'yield'} != set(test):
        raise ValueError('Feature schema mismatch')
    features = [c for c in test if c not in ('id', 'Row#')]
    if not features:
        raise ValueError('No predictors')
    for frame in (train[features + ['yield']], test[features]):
        if not np.isfinite(frame.to_numpy(dtype=float)).all():
            raise ValueError('Expected finite numerical data')
    return features


def make_submission(test, sample, predictions):
    predictions = np.asarray(predictions, dtype=float)
    if predictions.shape != (len(test),) or not np.isfinite(predictions).all():
        raise ValueError('Invalid prediction vector')
    out = sample[['id']].merge(pd.DataFrame({'id': test.id, 'yield': predictions}),
                               on='id', how='left', validate='one_to_one', sort=False)
    if not out.id.equals(sample.id.reset_index(drop=True)) or out['yield'].isna().any():
        raise ValueError('Submission alignment failed')
    return out


def fit_baseline(train, test, sample, folds=5, seed=42, group=False, iterations=350):
    features = validate(train, test, sample)
    X, T, y = train[features], test[features], train['yield'].to_numpy(float)
    if group:
        if 'Row#' not in train or train['Row#'].nunique() < folds:
            raise ValueError('Not enough Row# groups')
        splits = GroupKFold(folds).split(X, y, train['Row#'])
    else:
        splits = KFold(folds, shuffle=True, random_state=seed).split(X)
    oof = np.full(len(train), np.nan)
    pred = np.zeros(len(test))
    scores = []
    with threadpool_limits(limits=2):
        for fold, (a, b) in enumerate(splits, 1):
            model = HistGradientBoostingRegressor(loss='absolute_error', max_iter=iterations,
                    learning_rate=.05, max_leaf_nodes=31, l2_regularization=2,
                    early_stopping=False, random_state=seed)
            model.fit(X.iloc[a], y[a])
            oof[b] = model.predict(X.iloc[b])
            pred += model.predict(T) / folds
            scores.append({'fold': fold, 'mae': float(mean_absolute_error(y[b], oof[b]))})
    report = {'model': 'HistGradientBoostingRegressor', 'validation': 'GroupKFold' if group else 'KFold',
              'seed': seed, 'features': features, 'folds': scores,
              'oof_mae': float(mean_absolute_error(y, oof)), 'iterations': iterations,
              'note': 'Independent baseline; not historical V18 or an official leaderboard score.'}
    return report, make_submission(test, sample, pred)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--output', type=Path, default=Path('runs/baseline'))
    parser.add_argument('--folds', type=int, default=5)
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--iterations', type=int, default=350)
    parser.add_argument('--group', action='store_true')
    args = parser.parse_args()
    if args.output.exists() and any(args.output.iterdir()):
        parser.error('Output directory is not empty; choose a new one')
    report, submission = fit_baseline(*read_data(args.data), folds=args.folds,
        seed=args.seed, group=args.group, iterations=args.iterations)
    args.output.mkdir(parents=True, exist_ok=True)
    submission.to_csv(args.output / 'submission.csv', index=False)
    (args.output / 'report.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
