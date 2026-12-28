<!-- detailed-plan -->
# Detailed plan — #205 [FEATURE] Add mcfg data

## User decisions (verbatim constraints)
- Labels renamed to `op_0/cp_0/ob_0/cb_0` (not `op--N`), applied consistently in graph MTX, `.mcfg` terminals, and `results.mtx`.
- Unify with respective CFL generators where possible.
- Go toolchain may be installed/used to run the reference tool.

## Scope
- Graphs (Table 4, arXiv:2411.06383, source `kobusgiovanna/interleaved-dyck-approximation/src/main/taint/*.dot`): `backflash, batterydoc, droidkongfu, fakebanker, fakedaum, faketaobao, jollyserv, loozfon, roidsec, uranai, zertsecurity, scipiex` (12). Exclude `phospy/simhosy/skullkey` (no Table-4 reference values; `results.mtx` required).
- Queries per graph: `g1_plus` (`G_1^+`, d=1) and `g2_plus` (`G_2^+`, d=2), representation `.mcfg` + `results.mtx` (distinct ordered reachable pairs `(u,v)`, `u!=v`, matching MCFL artifact semantics / Table 4 nnz).
- Category: `Taint analysis (interleaved Dyck)` (MCFPQ). (Confirm name in review; used consistently in CSV/docs.)

## Subtasks

- [done] **S1. MCFG generator (unify with CFL generators)** (commit: 33ce322)
  - Add `flpq_data/queries/mcfpq/generators/interleaved_dyck_grammar.py` with `g_d_plus_mcfg(d, paren_types, bracket_types, *, start_symbol="S") -> MCFG` producing the `G_d^+` grammar (d in {1,2}) matching the artifact/paper rules; labels passed as typed pairs like `dyck_grammar`.
  - Export via `mcfpq/generators/__init__.py` and `mcfpq/__init__.py`.
  - Tests: `tests/queries/mcfpq/generators/test_interleaved_dyck_grammar.py` (dimension/rank/start, terminals match input, round-trip via `mcfg_to_text/from_text`, validates, deterministic). Doctest example.
  - DoD: new tests pass; generator covers d=1,2.

- [done] **S2. Dot->MTX conversion helper** (commit: f902b04)
  - Add a small reusable utility (prefer `utils/` script or `flpq_data/graphs/readwrite` helper consistent with existing layout) that parses the taint `.dot` (`SRC->DST[label="op--N"]`), remaps node ids to contiguous 0-based ids in first-seen order (deterministic), renames labels `op--N->op_N` (`cp/ob/cb` likewise), writes `graph/<label>.mtx` (Boolean pattern, common dims).
  - Tests for parsing/remap/rename/dedup.
  - DoD: reproduces node/edge/label counts for sample graphs (e.g. loozfon 152/323).

- [done] **S3. Reference values (MCFL artifact)**
  - Fetch Zenodo artifact (10.5281/zenodo.13936483, `mcfl-artifact.zip`); minimally patch to emit pair lists for d=1/2 (counts already printed) while keeping original counting semantics.
  - Run for all 12 graphs with Go toolchain; capture pairs and verify nnz equals Table 4 (`G_1^+`/`G_2^+`): backflash 2625/2625, batterydoc 2804/2839, droidkongfu 2906/3361, fakebanker 249/251, fakedaum 1132/2276, faketaobao 57/59, jollyserv 155/164, loozfon 76/93, roidsec 12284/13052, uranai 143/143, zertsecurity 779/794, scipiex 1699/2115.
  - Record reproduction command/script and checksums in the issue comment; do not guess values.
  - DoD: pair files exist for all 12×2, counts match Table 4.

- [done] **S4. Build and validate graph archives**
  - For each graph build `<name>/` archive: 8-section `README.md` (source/provenance/license/caveats, label rename + node remap noted), `graph/*.mtx`, `queries/mcfpq/g1_plus|g2_plus/{*.mcfg,results.mtx}`, `queries/README.md` with `## mcfpq/g1_plus` and `## mcfpq/g2_plus`.
  - `results.mtx` written from S3 pairs remapped through S2 node map (same dims as graph).
  - Validate every archive with `flpq-check-archive`.
  - DoD: 12 archives pass validation.

- [done] **S5. Integrate dataset metadata**
  - Add 24 rows to `flpq_data/dataset/reachable_pairs.csv` via `utils/add_reachable_pairs.py` (or equivalent verified manual generation) — `query_class=mcfpq`, grammar `g1_plus.mcfg`/`g2_plus.mcfg`, category as chosen.
  - Update hardcoded tests: `tests/dataset/test_reachable_pairs.py`, `tests/dataset/test_registry.py` (and any count assertions) to reflect +12 graphs / +24 mcfpq rows.
  - Regenerate `registry.json` / upload archives to S3: BLOCKED on maintainer S3 credentials + publish flow; prepare archives/checksums and document exact commands. (Do not fake registry hashes.)
  - DoD: CSV/tests consistent locally; upload/registry steps documented.

- [done] **S6. Docs**
  - `docs/mcfpq/index.rst`: add category toctree + categories summary; remove "no templates yet".
  - `docs/mcfpq/taint_analysis_interleaved_dyck.rst` (or agreed name): description, canonical `G_d^+` grammar (LaTeX + `.mcfg` excerpt) + generator reference, graph table/toctree.
  - `docs/mcfpq/data/<graph>.rst` per graph (info/stats/edges/queries via graph-queries block).
  - Run `utils/graph_tables.py --update` and `utils/graph_queries.py --update`; build docs.
  - DoD: `uv run make -C docs/ clean && uv run make -C docs/ html SPHINXOPTS="-W --keep-going"` passes.

- [done] **S7. Quality gate, review, handoff**
  - `uv run pytest -vv -s` (and coverage per run-tests skill) passes; `ruff`/format/ty per quality-gates skill pass.
  - Code review pass over diff; no stray /tmp artifacts in repo.
  - Record reproducibility notes + remaining blocked step (S3/S5 upload) on issue #205.
  - DoD: quality gate PASS; PR-ready.

## Notes / risks
- Go toolchain required for S3 (installed locally in /tmp during exploration; reproducible).
- `g_d_plus` naming/semantics must match the grammar that produced Table 4 (artifact `interleaved_dyck_{1,2}_dim` = paper `G_d^+` reference values); confirm in doc text.
- Large `scipiex/batterydoc/droidkongfu/fakedaum` runs are slow; compute with `-P4` and cache pair outputs.
- No registry/S3 upload without credentials.

## Reproduction and handoff (S3-S7)

1. Install Go 1.23.2 into `/tmp/opencode/go`; download `mcfl-artifact.zip` from
   Zenodo doi:10.5281/zenodo.13936483 into `/tmp/opencode/mcfl-src/`.
2. Patch `src/main/main.go`: `countReachablePairs` writes deduped
   `(start,end)` pairs from `reachableMap` to the optional third CLI argument
   (`pairsOutput`), without changing `dyckReachability` or the printed count.
   Build with `/tmp/opencode/go/bin/go build -o /tmp/opencode/mcfl` from
   `src/main/`.
3. Copy the 12 `*.dot` files into `src/main/taint/`; run `/tmp/opencode/run_all.sh`
   (`xargs -n2 -P4`, one job per graph x dimension, pair output in
   `/tmp/opencode/results/<graph>.d<d>.pairs`). All 24 counts match Table 4.
4. Build/validate archives into `/tmp/opencode/archives_final/` with
   `/tmp/opencode/build_archives.py <graph>...`; each archive passes
   `flpq-check-archive`. Archive sha256 digests:
   `backflash 680f1c342f004377b86f8a3b08324b0d8516fee55619c78f9184b612a12aae65`,
   `batterydoc 765dd8c4c4d7b86fbb42b67bcafa976615d5670f97c8d59316920f7c44ec13e3`,
   `droidkongfu 95025bc10493fa7684889fcae362c690899d2c4dc18612b3cb1a55fada25628a`,
   `fakebanker f11c2aede3f2a26e66498e48a470aed71521cc0dba7a32b7928867acc615b5a6`,
   `fakedaum 6b1fed5bd39e98b1e0783cb5ad6f43cd29bdea1c56afc900a235c73f923cfbb8`,
   `faketaobao 827bab1591b4b56009d59f7b63577a3de39c08f90fb2be6aa1b5c2ec1afbe96d`,
   `jollyserv a98ca17d101efae82b3cee49ef23285599943ad59a80eb1d6d510e36cac450f9`,
   `loozfon a4840fa9193b307d958d49fea924ced5ac26a8d794ab5b5fe37b5db8399eca43`,
   `roidsec 93f11802468a5b9051259e122fd7d14a4a6e508b5013fd421e982e7427597815`,
   `scipiex 04e4b2409a2ea4f638cc4b75183ab5a4517028f6c3e7823f2cca693005dba65d`,
   `uranai 786e46d21ea62205312b5d496dd5d0212430d1ff066587ac1553da968b077288`,
   `zertsecurity 0bd45b0c148b056674700c8239382ce47eb2d1dff620115d063eaf9c27b1640d`.
5. Remaining maintainer-only publish step (blocked on S3 credentials): with
   `AWS`/Yandex IAM environment variables, upload every archive via
   `utils/upload_to_s3.py /tmp/opencode/archives_final/<graph>.tar.gz
   --access-key-id "$KEY_ID" --secret-access-key "$SECRET"
   --key "6.0.0/graph/<graph>.tar.gz"`, then upload
   `flpq_data/dataset/reachable_pairs.csv` to `6.0.0/reachable_pairs.csv` and
   `flpq_data/dataset/registry.json` to `6.0.0/registry.json`, and finally run
   `python utils/generate_registry.py` to verify registry hashes against S3.
   The local `registry.json` already holds the real sha256/size of the local
   archives; no hashes were fabricated.
6. Local quality gate: `pytest --cov=flpq_data --cov-report=term-missing
   --cov-report=json && python utils/check_coverage.py` (823 passed, coverage
   98.86% line / 95.53% branch); `pre-commit run --all-files` (all hooks pass
   except `uv-lock` on this machine, which rewrites `revision = 5` to `3` —
   restore `uv.lock` afterwards); `ty check` and `pyright` clean;
   `make -C docs/ fresh` clean. CI link check remains network-bound.
