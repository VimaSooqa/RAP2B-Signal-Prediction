# Native SAINTexpress-int 3.6. Keep the two states in separate fits.
import hashlib
import os
import subprocess
import tempfile
import zipfile

saint_exe = os.environ.get("SAINTEXPRESS_INT")
saint_sha = "14f95d552651a7348ca7eddaFD9490b6b4eeabb64156b3aa99d702cee32ebaf9".lower()
if saint_exe:
    saint_exe = Path(saint_exe).resolve(strict=True)
    if hashlib.sha256(saint_exe.read_bytes()).hexdigest() != saint_sha:
        raise ValueError("Expected the reference Windows SAINTexpress-int 3.6 executable")

def saint_input(rows, state, variant, path):
    # The 116 columns are background positions, not identified A549 replicates.
    test = "RAP2B_" + state
    controls = [f"BG{i:03}" for i in range(1, 117)]
    rng = np.random.default_rng(stage2_seed)
    with (path / "bait.txt").open("w", encoding="ascii", newline="\n") as f:
        print(test, test, "T", sep="\t", file=f)
        for key in controls:
            print(key, key, "C", sep="\t", file=f)
    with ((path / "prey.txt").open("w", encoding="ascii", newline="\n") as pf,
          (path / "inter.txt").open("w", encoding="ascii", newline="\n") as f):
        for gene, y, data in rows[["Prey","NSAF","Background Values"]].itertuples(index=False, name=None):
            bg = np.asarray(data.split("|"), dtype=float)
            assert len(bg) == 116 and np.isfinite(bg).all() and bg.std() > 0
            assert np.isfinite(y) and not any(ch.isspace() for ch in gene)
            if variant == "reorder":
                bg = rng.permutation(bg)
            # Zero is an unused protein-length field in INT mode, never a signal.
            print(gene, 0, gene, sep="\t", file=pf)
            for key, value in zip([test] + controls, [y, *bg], strict=True):
                print(key, key, gene, format(10.0**float(value), ".12g"), sep="\t", file=f)

def saint_scores(rows, state, variant, cache):
    name = f"{variant}/{state}/"
    assert rows.Prey.is_unique
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)
        saint_input(rows, state, variant, path)
        args = ["inter.txt", "prey.txt", "bait.txt"]
        for file in args:
            digest = hashlib.sha256((path / file).read_bytes()).hexdigest()
            if digest != cache.read(name + file + ".sha256").decode("ascii"):
                raise ValueError(f"SAINT input changed: {name}{file}")
        with cache.open(name + "list.txt") as f:
            reference = pd.read_csv(f, sep="\t", keep_default_na=False)
        if saint_exe:
            subprocess.run([str(saint_exe), "-L116", "-R1", *args], cwd=path,
                           timeout=180, check=True, capture_output=True)
            result = pd.read_csv(path / "list.txt", sep="\t", keep_default_na=False)
            pd.testing.assert_frame_equal(result, reference, check_exact=True)
            print("Native SAINTexpress-int matched saved list.txt", state, variant, len(result))
        else:
            result = reference
        assert result.Prey.tolist() == rows.Prey.tolist()
        assert result.Bait.eq("RAP2B_" + state).all() and result.NumReplicates.eq(1).all()
        assert result.ctrlIntensity.str.split("|", regex=False).str.len().eq(116).all()
        scores = result.set_index("Prey")[["AvgP","SaintScore","BFDR"]]
        assert ((scores >= 0) & (scores <= 1)).all().all()
        return scores

saint_tables, saint_summary_rows = [], []
with zipfile.ZipFile("data/saint_int_3_6.zip") as saint_cache:
    for state in states:
        raw = panel.loc[panel.Bait.eq(stage2_target) & panel.Qualifier.eq(state)].sort_values("Prey")
        keep = raw.loc[raw.exclusion_reason.eq("Included")]
        base = saint_scores(raw, state, "base", saint_cache)
        reordered = saint_scores(raw, state, "reorder", saint_cache)
        pd.testing.assert_frame_equal(base, reordered, check_exact=True)
        refit = saint_scores(keep, state, "audited", saint_cache)
        tab = keep.set_index("Prey")[["FDR"]].rename(columns={"FDR":"Kelly_FDR"}).join(base).join(
            refit.add_prefix("audited_refit_")).rename_axis("gene").reset_index()
        tab.insert(1, "state", state)
        tab["Kelly_selected"] = tab.Kelly_FDR <= stage2_q
        tab["SAINT_selected"] = tab.BFDR <= stage2_q
        tab["refit_selected"] = tab.audited_refit_BFDR <= stage2_q
        tab["all_pass_in_state"] = bool(tab.SAINT_selected.all())
        saint_tables.append(tab)
        saint_summary_rows.append(dict(state=state, raw_n=len(raw), raw_pass=int((base.BFDR<=stage2_q).sum()),
            audited_n=len(tab), Kelly_pass=int(tab.Kelly_selected.sum()), SAINT_pass=int(tab.SAINT_selected.sum()),
            both=int((tab.Kelly_selected & tab.SAINT_selected).sum()), refit_pass=int(tab.refit_selected.sum()),
            changed_by_refit=int((tab.SAINT_selected != tab.refit_selected).sum()),
            min_BFDR=tab.BFDR.min(), max_BFDR=tab.BFDR.max(), all_pass=bool(tab.SAINT_selected.all())))
saint_table = pd.concat(saint_tables, ignore_index=True)
saint_table.to_csv(biology_dir / "a549_saint_int_comparison.csv", index=False)
saint_summary = pd.DataFrame(saint_summary_rows)
saint_summary.to_csv(biology_dir / "a549_saint_int_summary.csv", index=False)
saint_candidates = pd.MultiIndex.from_product([stage2_candidates, states], names=stage2_keys).to_frame(index=False).merge(
    saint_table, on=stage2_keys, how="left", validate="one_to_one")
saint_candidates.to_csv(biology_dir / "a549_saint_int_candidates.csv", index=False)
display(saint_summary)
display(saint_candidates[["gene","state","Kelly_FDR","SaintScore","BFDR","audited_refit_BFDR","all_pass_in_state"]].round(5))
