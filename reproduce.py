"""Reproduce the RAP2B notebook in a new directory and verify its outputs."""

import argparse
import hashlib
import json
import os
import shutil
import tempfile
import traceback
from contextlib import redirect_stdout, redirect_stderr
from datetime import date
from pathlib import Path
from unittest.mock import patch

import pandas as pd

ROOT = Path(__file__).resolve().parent
NOTEBOOK = ROOT / "rap2b_analysis.ipynb"
MANIFEST = ROOT / "input_manifest.csv"
CACHE = Path("results/biology/api_cache")
API_LOG = Path("results/biology/a549_api_request_log.csv")

SOURCES = {
    "kelly_table_2.xlsx": "https://pubmed.ncbi.nlm.nih.gov/32727735/",
    "Table_S2_Protein_Quant_Normalized.xlsx": "https://gygi.hms.harvard.edu/publications/ccle.html",
    "BioPlex_BaitPreyPairs_noFilters_293T_10K_Dec_2019.tsv": "https://bioplex.hms.harvard.edu/data/BioPlex_BaitPreyPairs_noFilters_293T_10K_Dec_2019.tsv",
    "BioPlex_3.0_293T_DirectedEdges.tsv": "https://bioplex.hms.harvard.edu/data/BioPlex_3.0_293T_DirectedEdges.tsv",
    "intact_rap2b.tsv": "https://www.ebi.ac.uk/intact/",
    "biogrid_rap2b.tsv": "https://thebiogrid.org/",
}


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def create_manifest():
    if MANIFEST.exists():
        raise FileExistsError(f"Manifest already exists: {MANIFEST}")
    raw_files = [Path("data/raw") / name for name in SOURCES]
    for relative in raw_files:
        if not (ROOT / relative).is_file():
            raise FileNotFoundError(relative)

    log = pd.read_csv(ROOT / API_LOG, dtype=str)
    cache_names = sorted(set(log["cache_file"]))
    if not cache_names:
        raise ValueError("API cache is empty; run the reference notebook first.")
    cache_files = [CACHE / name for name in cache_names]
    for relative in cache_files:
        if relative.parent != CACHE or not (ROOT / relative).is_file():
            raise FileNotFoundError(f"Missing or invalid cache file: {relative}")

    records = []

    def add_record(relative, source_url, access_date, kind):
        path = ROOT / relative
        records.append({
            "local_path": relative.as_posix(),
            "kind": kind,
            "source_url": source_url,
            "access_date": access_date,
            "size_bytes": path.stat().st_size,
            "sha256": sha256(path),
        })

    for relative in raw_files:
        print(f"\n{relative.name}")
        suggested = SOURCES[relative.name]
        url = input(f"Source/download URL [{suggested}]: ").strip() or suggested
        while True:
            access_date = input("Actual access date (YYYY-MM-DD; unknown if unavailable): ").strip()
            if access_date == "unknown":
                break
            try:
                date.fromisoformat(access_date)
                break
            except ValueError:
                print("Enter a valid ISO date or 'unknown'.")
        add_record(relative, url, access_date, "original_data")

    for relative in cache_files:
        record = json.loads((ROOT / relative).read_text(encoding="utf-8"))
        add_record(relative, record["url"], record["retrieved_at"][:10], "api_snapshot")

    add_record(Path("data/saint_int_3_6.zip"),
               "https://sourceforge.net/projects/saint-apms/files/SAINTexpress_v3.6_Win64_binaries.zip/download",
               "2026-12-14", "saint_output")
    pd.DataFrame(records).to_csv(MANIFEST, index=False)
    print(f"Created {MANIFEST.name}: {len(raw_files)} data files and {len(cache_files)} API snapshots.")


def stage_inputs(output):
    manifest = pd.read_csv(MANIFEST, dtype=str, keep_default_na=False)
    expected = {f"data/raw/{name}" for name in SOURCES}
    actual = set(manifest.loc[manifest["kind"] == "original_data", "local_path"])
    if actual != expected or manifest["local_path"].duplicated().any():
        raise ValueError("Manifest does not match the six required input files.")
    for record in manifest.itertuples(index=False):
        relative = Path(record.local_path)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"Invalid manifest path: {relative}")
        source = ROOT / relative
        destination = output / relative
        if source.stat().st_size != int(record.size_bytes) or sha256(source) != record.sha256:
            raise ValueError(f"Input differs from manifest: {relative}")
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
    shutil.copy2(MANIFEST, output / MANIFEST.name)
    mode = "native executable and reference comparison" if os.environ.get("SAINTEXPRESS_INT") else "verified inputs and archived native results"
    print(f"SAINTexpress-int mode: {mode}", flush=True)
    print(f"Verified and copied {len(manifest)} input files.", flush=True)


def run_notebook(output):
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    namespace = {"__name__": "__main__"}
    previous_dir = Path.cwd()
    os.environ["MPLBACKEND"] = "Agg"
    os.chdir(output)
    try:
        with (
            patch("requests.get", side_effect=RuntimeError("Uncached GET request: restore the reference cache")),
            patch("requests.post", side_effect=RuntimeError("Uncached POST request: restore the g:Profiler cache")),
        ):
            for number, cell in enumerate(notebook["cells"], 1):
                if cell["cell_type"] != "code":
                    continue
                print(f"\nExecuting notebook cell {number}", flush=True)
                code = "".join(cell["source"])
                exec(compile(code, f"{NOTEBOOK.name}:cell-{number}", "exec"), namespace)
    finally:
        os.chdir(previous_dir)
    if (output / MANIFEST.name).read_bytes() != MANIFEST.read_bytes():
        raise ValueError("Replay modified the input manifest. Freeze all required snapshots before reproduction.")


def output_files(directory):
    return {
        path.relative_to(directory)
        for folder in ("results", "data/processed")
        for path in (directory / folder).rglob("*")
        if path.is_file() and CACHE not in path.relative_to(directory).parents
        and path.suffix.lower() in {".csv", ".json", ".md", ".png"}
    }


def verify_outputs(output):
    reference = output_files(ROOT)
    generated = output_files(output)
    required = {
        Path("results/audit/a549_coverage.csv"),
        Path("results/metrics/a549_overall_metrics.csv"),
        Path("results/metrics/a549_state_mae_matrix.csv"),
        Path("results/models/a549_oof_predictions.csv"),
        Path("results/biology/a549_family_sharing_summary.csv"),
        Path("results/biology/a549_evidence_cards.md"),
        Path("results/biology/a549_final_biological_assessment.csv"),
        Path("results/figures/a549_observed_vs_predicted.png"),
        Path("results/figures/a549_ridge_residual_plot.png"),
        Path("results/figures/a549_feature_count_curve.png"),
        Path("results/biology/a549_known_partner_recall.csv"),
        Path("results/biology/a549_only_selection_permutation.csv"),
        Path("results/biology/a549_only_selection_permutation_draws.csv"),
        Path("results/biology/a549_kelly_fdr_reconstruction.csv"),
        Path("results/biology/a549_signal_selection_permutation.csv"),
        Path("results/biology/a549_signal_selection_permutation_draws.csv"),
        Path("results/models/a549_quantile_regression_predictions.csv"),
        Path("results/metrics/a549_model_comparison.csv"),
        Path("results/metrics/a549_oof_r2_by_state.csv"),
        Path("results/metrics/a549_cumulative_outlier_sensitivity.csv"),
        Path("results/figures/a549_cumulative_outlier_sensitivity.png"),
        Path("results/biology/a549_continuous_background_verdict_sensitivity.csv"),
        Path("results/biology/a549_empirical_background_comparison.csv"),
        Path("results/biology/a549_empirical_background_candidates.csv"),
        Path("results/biology/a549_verdict_threshold_sensitivity.csv"),
        Path("results/metrics/a549_quantile_regression.csv"),
        Path("results/metrics/a549_sample_size_power.csv"),
        Path("results/metrics/a549_outlier_sensitivity.csv"),
        Path("results/audit/a549_bait_state_coverage.csv"),
        Path("results/audit/a549_top_excluded.csv"),
        Path("results/biology/a549_state_delta_distribution.csv"),
        Path("results/figures/a549_state_delta_distribution.png"),
        Path("results/biology/a549_empirical_background_summary.csv"),
        Path("results/biology/a549_saint_int_summary.csv"),
        Path("results/biology/a549_saint_int_comparison.csv"),
        Path("results/biology/a549_saint_int_candidates.csv"),
        Path("results/metrics/hek293_two_bait_model.csv"),
        Path("results/biology/a549_pathway_enrichment.csv"),
        Path("results/biology/a549_pathway_enrichment_queries.json"),
    }
    if not required <= reference or not required <= generated:
        raise ValueError(f"Missing required reference outputs: {sorted(required - reference)}; regenerated: {sorted(required - generated)}")
    if reference != generated:
        raise ValueError(f"Output file sets differ. Missing: {sorted(reference - generated)}; new: {sorted(generated - reference)}")

    counts = {"csv": 0, "json": 0, "md": 0, "png": 0}
    for relative in sorted(reference):
        old, new = ROOT / relative, output / relative
        suffix = relative.suffix[1:]
        if suffix == "csv":
            a, b = pd.read_csv(old), pd.read_csv(new)
            if relative == API_LOG:
                if not b["cached"].astype(str).str.lower().eq("true").all():
                    raise ValueError("Replay did not use only cached API responses.")
                a, b = a.drop(columns="cached"), b.drop(columns="cached")
            pd.testing.assert_frame_equal(a, b, check_exact=False,
                                          rtol=1e-9, atol=1e-15, obj=str(relative))
        elif suffix == "json":
            if json.loads(old.read_text(encoding="utf-8")) != json.loads(new.read_text(encoding="utf-8")):
                raise ValueError(f"JSON differs: {relative}")
        elif suffix == "md":
            if old.read_text(encoding="utf-8") != new.read_text(encoding="utf-8"):
                raise ValueError(f"Markdown differs: {relative}")
        elif new.stat().st_size == 0:
            raise ValueError(f"Empty figure: {relative}")
        counts[suffix] += 1
    print(f"PASS: {counts['csv']} CSV tables, {counts['json']} JSON files, {counts['md']} Markdown files matched; {counts['png']} figures regenerated (not pixel-compared).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--init-manifest", action="store_true", help="Create the input manifest once")
    parser.add_argument("--out", type=Path, help="New output directory")
    args = parser.parse_args()
    if args.init_manifest:
        create_manifest()
        return
    if not NOTEBOOK.is_file() or not MANIFEST.is_file():
        raise FileNotFoundError("The notebook and input_manifest.csv must exist in the project root.")
    if args.out:
        output = args.out.resolve()
        if output == ROOT or ROOT / "results" in output.parents or ROOT / "data" in output.parents or output in {ROOT / "results", ROOT / "data"}:
            raise ValueError("Use a separate output directory outside results/ and data/.")
        output.mkdir(parents=True, exist_ok=False)
    else:
        base = ROOT / "reproduced"
        base.mkdir(exist_ok=True)
        output = Path(tempfile.mkdtemp(prefix="run-", dir=base))
    log = output / "reproduction_log.txt"
    print(f"Output: {output}", flush=True)
    try:
        with log.open("w", encoding="utf-8") as stream, redirect_stdout(stream), redirect_stderr(stream):
            try:
                stage_inputs(output)
                run_notebook(output)
                verify_outputs(output)
                print("PASS: clean reproduction", flush=True)
            except Exception:
                traceback.print_exc()
                raise
    except Exception:
        raise SystemExit(f"Reproduction failed. See {log}") from None
    print(f"PASS. See {log}")


if __name__ == "__main__":
    main()
