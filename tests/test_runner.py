import json
from pathlib import Path
import nbformat
import pytest
from scripts.run_density import adapt_notebook, run

ROOT = Path(__file__).resolve().parents[1]


def test_manifest():
    for item in json.loads((ROOT / 'notebooks/manifest.json').read_text()):
        n = nbformat.read(ROOT / item['path'], as_version=4)
        nbformat.validate(n)
        assert all(not c.get('outputs') for c in n.cells)


def test_adapt(tmp_path):
    n = nbformat.v4.new_notebook(cells=[nbformat.v4.new_code_cell("a='/mnt/data/foo'; b='/kaggle/input/foo'")])
    n = adapt_notebook(n, tmp_path)
    assert str(tmp_path.as_posix()) in n.cells[0].source
    assert '/mnt/data/foo' not in n.cells[0].source


def test_missing_inputs(tmp_path):
    with pytest.raises(FileNotFoundError):
        run(18, tmp_path / 'missing.zip', tmp_path, tmp_path / 'run', 30)
    assert not (tmp_path / 'run').exists()
