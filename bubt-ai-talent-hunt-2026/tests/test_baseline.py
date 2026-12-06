import numpy as np
import pandas as pd
import pytest
from scripts.baseline import fit_baseline, make_submission, validate


def example():
    x = np.arange(60, dtype=float)
    train = pd.DataFrame({'id': np.arange(60), 'Row#': np.repeat(np.arange(6), 10), 'x': x, 'yield': 3*x+2})
    test = pd.DataFrame({'id': [60, 61, 62], 'Row#': [1, 2, 3], 'x': [10., 20., 30.]})
    sample = pd.DataFrame({'id': [62, 60, 61], 'yield': 0.})
    return train, test, sample


def test_submission_order():
    _, test, sample = example()
    assert make_submission(test, sample, [1, 2, 3])['yield'].tolist() == [3, 1, 2]


def test_bad_ids():
    train, test, sample = example()
    sample.loc[0, 'id'] = 999
    with pytest.raises(ValueError):
        validate(train, test, sample)


@pytest.mark.parametrize('group', [False, True])
def test_small_fit(group):
    report, submission = fit_baseline(*example(), folds=3, iterations=10, group=group)
    assert np.isfinite(report['oof_mae'])
    assert report['features'] == ['x']
    assert submission.id.tolist() == [62, 60, 61]
    assert np.isfinite(submission['yield']).all()
