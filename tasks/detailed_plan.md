<!-- detailed-plan -->
# Detailed plan — #204 Query forms × variants

## User decisions (verbatim constraints)
- Naming: `<query>_<variant>.<ext>`; bare `<query>.<ext>` = canonical.
- Registry: keep `representations` (form set), add sorted `files` list.
- Equivalence: terminal-set check for all variants + recorded small-graph evidence.
- Archives: "Looks like accepted desisions aligned with current archives structure. If no, log differences first. Then we discuss ho to habdle them." — S0 audits the 41 published archives against this model and logs differences on #204 before any republish decision.

## Scope
Generalize the implicit "one file per form" model to "one query = many forms × many variants per form" (e.g. `c_alias.cnf` + `c_alias_muravev2024.cnf` + `c_alias.rsm`, one shared `results.mtx`). Fix checker, registry, helpers, docs, skills/templates. Optimized-WCNF generator / CNF writer / MCFG converters are follow-up issues, not bundled.

## Subtasks

- [done] **S0. Audit published archives against the forms×variants model** (read-only)
  - Enumerate every query dir in the 41 `c_alias_analysis` + `java_points_to` archives (download tarballs to /tmp, verify sha256 vs registry, extract `queries/` only): filenames, canonical presence, variant presence/content identity (indexed vs bare), parseability, per-file terminal sets.
  - Full clean-tree `flpq-check-archive` run on cached target graphs (remove `.sha256` sidecar) + cache-dir run to confirm masking.
  - Sweep the 13 cached graphs for any other same-extension variants; state explicitly that non-cached archives are undetectable from `registry.json` (set-valued `representations`).
  - Log all differences vs the decided model as a comment on #204; record findings here. DoD: every difference listed with graph/file evidence; republish decision deferred to discussion.

- [done] **S1. Model in docs** (commit: 757cb8f) — define form/variant/canonical, variant charset, canonical-presence rule (pending S0), shared `results.mtx`. Update `docs/file_structure.rst`, `docs/flpq.rst`, `docs/reference/tools/`, `.github/ISSUE_TEMPLATE/new-data-template.md`, `add-grammar`/`add-graph` skills.

- [done] **S2. Checker** (commit: a6b4343) — allow `<dir>_<variant>`, reject non-prefixed typos, explicit duplicate detection; parse + terminal-set-check every variant; remove early-exit masking; strengthen `--partial`. Tests: `*_muravev2024.cnf`, second `.rsm`/`.re`/`.mcfg`, typo, cache-dir masking regression.

- [done] **S3. Registry** (commit: 560f6a7) — add `files` to `QueryInfo`/`registry.json`; `generate_registry.py` records sorted filenames, `representations` derived; regenerate; update tests.

- [done] **S4. Helpers** (commit: ed3212f) — `add_reachable_pairs.py` (canonical pick, key by query dir), `merge_archive.py` (add files to existing query dirs), `graph_queries.py`/`graph_tables.py` (render variants, no stem overwrite), `audit_info_tables.py` (include `mcfpq`).

- [done] **S5. Shared enumeration helper** (commit: 891b084) — one `forms → variants` listing utility in `flpq_data/`, reused by checker/registry/helpers.

- [done] **S6. Data decision** (no code change) — all 41 published archives pass the relaxed checker unchanged (37 re-downloaded and validated 2026-12-30, 4 cached verified in S2); the S3 regeneration diff-guard shows sha256/size/counts unchanged for all 128 graphs. **No repacking or re-uploading.**

- [done] **S7. Review + quality gate** — code review (one finding: registry.json key order from the cache round-trip, fixed in `0d83b7b`), `pytest` 849 passed, coverage 98.79% line / 95.95% branch, pre-commit clean, `ty` clean, fresh docs build clean; merge to `dev`. Last commit `Closes #204`.

## S0 findings (2026-12-30, branch `feature/204-query-forms-variants`)

Method: downloaded all 41 `c_alias_analysis` (20) + `java_points_to` (21)
6.0.0 tarballs from `cfpq-data.storage.yandexcloud.net`, verified sha256
against `registry.json` (41/41 match), extracted only `queries/` +
`README.md` to `/tmp/opencode/s0/extract/`; hashed every representation
file; parsed terminals with the checker's `_query_terminals`; ran
`flpq-check-archive` on clean copies of the 4 cached target graphs
(`bzip`, `avrora`, `fs`, `eclipse`) and on their cache dirs; swept all
13 cached graphs for duplicate-extension / non-canonical files.

### Aligned with the decided model — no republish needed on structure

- Every one of the 41 archives has exactly one query dir
  (`cfpq/c_alias` or `cfpq/java_points_to`) containing exactly
  `<query>.cnf`, `<query>_muravev2024.cnf`, `<query>.rsm`, `results.mtx`
  — i.e. canonical + one `<query>_<variant>` variant + second form +
  one shared `results.mtx`. Single top-level dir; no legacy `grammar/`.
- All 6 distinct filenames have exactly **one** content hash across all
  41 archives (e.g. `c_alias_muravev2024.cnf` identical in all 20,
  `java_points_to_muravev2024.cnf` in all 21). Canonical-presence rule
  is satisfiable: every form present has its bare-stem canonical file.
- All 123 representation files parse; terminal sets are identical
  within every query dir (canonical, variant, and RSM agree).
- `queries/README.md` has exactly one `## <class>/<query>` section per
  archive. `reachable_pairs.csv` uses the canonical `.cnf` only.

### Differences logged (docs / records / tooling, not archive bytes)

1. **Checker rejects all 41** (clean tree and `.tar.gz`): exactly one
   violation each — the `*_muravev2024.cnf` naming rule. Control
   (`generations`, clean) passes. Cache-dir runs report only the
   `.tar.gz`/`.sha256` "unexpected entry" violations — masking confirmed.
2. **Stale indexed-vs-bare claim.** `docs/cfpq/java_points_to.rst:244-249`
   and `utils/optimized_grammars_record.json` (5.0.0, `grammar/` layout)
   say the optimized variant follows an indexed or bare convention per
   archive. In 6.0.0 all 21 `java_points_to` graphs use indexed
   `load_N`/`store_N` labels and byte-identical indexed grammar files;
   the bare form no longer exists in the archives.
3. **Registry hides the variant.** All 41 registry entries read
   `representations: ["cnf", "rsm"]` — indistinguishable from a
   single-`.cnf` query. Variant presence is undetectable from
   `registry.json` (set-valued), so S0 could not sweep the other 87
   graphs for same-extension variants without downloading them
   (~19 GB uniprot alone). The 13 cached graphs show no other
   duplicate-extension files.
4. **No per-variant documentation.** `queries/README.md` describes the
   query dir only; the variant's provenance/equivalence evidence lives
   only in the category pages and the 5.0.0 record.

### Implication for S6

Archive bytes need no change: relaxing the checker (S2) + recording
`files` (S3) makes all 41 pass and visible. Republish only if a future
decision changes file contents/names. S1 must fix difference 2.
