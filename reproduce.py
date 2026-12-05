"""Rebuild the submission in a fresh directory and compare it with the reference."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import pandas as pd
from IPython.display import display

ROOT = Path(__file__).resolve().parent


def run_notebook(notebook):
    namespace = {"__name__": "__main__", "display": display}
    for number, cell in enumerate(json.loads(notebook.read_text(encoding="utf-8"))["cells"], 1):
        if cell["cell_type"] == "code":
            source = "".join(cell["source"])
            exec(compile(source, f"{notebook.name}:cell-{number}", "exec"), namespace)


def reproduce(output):
    for record in pd.read_csv(ROOT / "input_manifest.csv").itertuples(index=False):
        source = ROOT / record.local_path
        if hashlib.sha256(source.read_bytes()).hexdigest() != record.sha256:
            raise ValueError(f"SHA-256 differs from manifest: {record.local_path}")
        destination = output / record.local_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
    os.chdir(output)
    os.environ["MPLBACKEND"] = "Agg"
    run_notebook(ROOT / "rap2b_analysis.ipynb")
    subprocess.run([sys.executable, str(ROOT / "audit_identifiers.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "verify_outputs.py"), str(output)], check=True)
    tables = sorted((ROOT / "results").rglob("*.csv")) + sorted((ROOT / "data/processed").glob("*.csv"))
    for reference in tables:
        relative = reference.relative_to(ROOT)
        pd.testing.assert_frame_equal(pd.read_csv(reference), pd.read_csv(relative),
                                      check_exact=False, rtol=1e-9, atol=1e-10, obj=str(relative))
    for relative in ["results/models/a549_model_configuration.json", "results/biology/a549_evidence_cards.md"]:
        if Path(relative).read_text(encoding="utf-8") != (ROOT / relative).read_text(encoding="utf-8"):
            raise ValueError(f"Reference differs: {relative}")
    print(f"MATCH: {len(tables)} reference tables, model configuration and five evidence cards.", flush=True)
    subprocess.run([sys.executable, str(ROOT / "build_documents.py"), str(output)], check=True)
    print("PASS: clean reproduction", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="New directory for outputs")
    args = parser.parse_args()
    base = ROOT / "reproduced"
    if args.out:
        directory = args.out.resolve()
        directory.mkdir(parents=True, exist_ok=False)
    else:
        base.mkdir(exist_ok=True)
        directory = Path(tempfile.mkdtemp(prefix="run-", dir=base))
    log = directory / "reproduction_log.txt"
    print(f"Output: {directory}", flush=True)
    # A child process isolates cwd, stdout and plotting state from the launcher.
    with log.open("w", encoding="utf-8") as stream:
        process = subprocess.run(
            [sys.executable, "-c", "from reproduce import reproduce; import sys; from pathlib import Path; reproduce(Path(sys.argv[1]))", str(directory)],
            cwd=ROOT, env={**os.environ, "PYTHONIOENCODING": "utf-8"}, stdout=stream, stderr=subprocess.STDOUT)
    if process.returncode:
        raise SystemExit(f"Reproduction failed. See {log}")
    print(f"PASS. See {log}")
