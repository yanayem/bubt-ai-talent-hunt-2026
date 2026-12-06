"""Run V17–V20 with trusted saved archives in a fresh local workspace."""
import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from jupyter_client.kernelspec import KernelSpecManager

ROOT = Path(__file__).resolve().parents[1]
DATA_NAME = 'bubt-ai-talent-hunt-senior-level-2026.zip'
REQUIRED = {17: [13], 18: [13], 19: [13, 18], 20: [13, 18]}


def adapt_notebook(nb, workspace):
    # Source cells are preserved in the repository. Only the execution copy is patched.
    # as_posix avoids backslash escapes in generated Python on Windows.
    path = Path(workspace).resolve().as_posix()
    if any(c in path for c in "'\"\n\r\\"):
        raise ValueError('Use a workspace path without quotes, newlines or backslashes')
    for cell in nb.cells:
        if cell.cell_type == 'code':
            cell.source = cell.source.replace('/mnt/data', path).replace('/kaggle/', path + '/_unused_kaggle/')
    return nb


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def run(version, data, artifacts, output, timeout):
    inputs = [(Path(data).resolve(), DATA_NAME)] + [
        (Path(artifacts).resolve() / f'V{v}_Complete_Results.zip', f'V{v}_Complete_Results.zip')
        for v in REQUIRED[version]]
    for src, _ in inputs:
        if not src.is_file():
            raise FileNotFoundError(f'Missing required trusted input: {src}')
    output = Path(output).resolve()
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise FileExistsError(f'Choose a new empty output directory: {output}')
    output.mkdir(parents=True, exist_ok=True)
    workspace = output / 'workspace'
    workspace.mkdir()
    checksums = {}
    for src, name in inputs:
        shutil.copy2(src, workspace / name)
        checksums[name] = digest(src)
    (output / 'input_hashes.json').write_text(json.dumps(checksums, indent=2), encoding='utf-8')
    expected = dict(line.split('  ', 1)[::-1] for line in (ROOT / 'artifacts/input_checksums.sha256').read_text().splitlines())
    for name, h in checksums.items():
        if expected.get(name) != h:
            print(f'Warning: {name} differs from archived input fingerprint.', file=sys.stderr)
    entry = next(x for x in json.loads((ROOT / 'notebooks/manifest.json').read_text()) if x['version'] == str(version))
    nb = adapt_notebook(nbformat.read(ROOT / entry['path'], as_version=4), workspace)
    # Use the current interpreter rather than a potentially unrelated global kernel.
    kernel_root = output / 'kernels'
    kernel_dir = kernel_root / 'repo-python'
    kernel_dir.mkdir(parents=True)
    (kernel_dir / 'kernel.json').write_text(json.dumps({'argv': [sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}'],
        'display_name': 'Repository Python', 'language': 'python'}), encoding='utf-8')
    from jupyter_client import KernelManager
    km = KernelManager(kernel_name='repo-python', kernel_spec_manager=KernelSpecManager(kernel_dirs=[str(kernel_root)]))
    client = NotebookClient(nb, km=km, timeout=timeout, resources={'metadata': {'path': str(workspace)}})
    try:
        client.execute()
    finally:
        nbformat.write(nb, output / 'executed.ipynb')
    print(f'Completed V{version}. Results and executed notebook: {output}')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--version', type=int, choices=sorted(REQUIRED), required=True)
    p.add_argument('--data', type=Path, default=ROOT / 'data' / DATA_NAME)
    p.add_argument('--artifacts', type=Path, default=ROOT / 'artifacts')
    p.add_argument('--output', type=Path)
    p.add_argument('--timeout', type=int, default=1800, help='Per-cell timeout in seconds')
    a = p.parse_args()
    run(a.version, a.data, a.artifacts, a.output or ROOT / 'runs' / f'v{a.version}', a.timeout)


if __name__ == '__main__':
    main()
