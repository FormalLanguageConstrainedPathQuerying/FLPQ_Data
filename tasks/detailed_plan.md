# Detailed Plan: Task 197 — Integrate #196 wikidata data (social_networks category)

## Design (confirmed with the user)

Integrate the `wikidata` graph from the #196 contribution: a full archive
into the existing `social_networks` category, RPQ-only (112 queries).
Follows the #187 precedent (pokec/yago2s) end to end:

- **Data**: download → SHA256 → `flpq-check-archive` → S3 upload under
  `6.0.0/graph/` → `add_reachable_pairs.py` (112 rows) →
  `generate_registry.py` (full regen) → registry upload.
- **Docs**: per-graph page + category page row + `index.rst` count +
  rendered table regions. The `social_networks` category table keeps
  omitting the `Reachable pairs` column (per-graph RPQ queries; per-query
  counts live in the reachable-pairs page's per-graph tables).
- **License**: the contribution has mixed upstream provenance (source
  graph CC BY 4.0; MillenniumDB queries CC BY 4.0; Ring-RPQ collection
  GPL 3.0). Decision: the Ring-RPQ queries are used as **data** (short
  property-path expressions, not software); the GPL-3.0 of the upstream
  repository governs its code. The license docs are improved to state that
  the dataset is *distributed* under CC-BY 4.0 while per-graph upstream
  provenance and license are documented per-graph (`Source`/`License` rows
  of the Info table + the archive's README). The wikidata page is the first
  per-graph page to carry a `License` row.
- **Dataset description**: the #196 construction details ("Several
  modifications with raw dump we made": canonical Q endpoints, direct
  predicates only, Q-only endpoints, `#`/inverse/non-direct rejection,
  exact deduplication counts) and the caveats are migrated into the
  per-graph page as `Construction` and `Caveats` sections. The description
  explains the difference between the original Wikidata (RDF, more
  expressive) and this graph (directed Q-item/direct-property projection)
  at a high level, without technical details (user guidance, see Design
  Notes).
- **Empty-label matrices**: the 7,211 stored labels with zero edges are
  removed from the archive before publication (user guidance: they are a
  cleanup-bug artifact; a valid RDF property with no retained edge cannot
  occur on any graph RPQ). The archive is repackaged with an updated
  README; the new tarball gets a new SHA256 and full re-validation.
- **Edges Statistics**: all 1,393 stored labels (machine-generated from
  the archive's MTX headers, sorted by count descending — the yago2s
  convention).

Verified before planning:

- Archive size 5,485,523,808 bytes (~5.1 GiB), measured via the Drive
  download endpoint; SHA256 `f4ae0e5c…a84e41` per #196.
- `wikidata` is absent from `registry.json` and `reachable_pairs.csv`
  (the name is new).
- 34 GB free on `/home`: covers the 5.1 GB archive + ~15–20 GB unpacked
  (checker/tools unpack to a temp dir — `TMPDIR` pointed at `/home`); the
  local archive is deleted before the registry regen (which re-downloads
  all ~27 GB of archives) to keep peak disk usage safe.

## Reuse analysis

No new package code and no new maintenance utilities:

- S1 reuses `flpq-check-archive`, `utils/upload_to_s3.py`,
  `utils/add_reachable_pairs.py`, `utils/generate_registry.py` as-is.
- S3 reuses the yago2s per-graph page structure, the
  `graph_tables.py` / `reachable_pairs_tables.py` marked-region renderers,
  and the `docs/graphs/index.rst` Contents table.
- S2 reuses the existing `docs/license.rst` / `LICENSE-DATA.txt` structure
  (the latter is literalincluded into the former — one edit, one source).

## Subtasks

### S1: Integrate the wikidata graph data [done] 5327d7d

**Code:** No new package code. Maintenance ops only. Files changed:
`flpq_data/dataset/reachable_pairs.csv` (+112 rows),
`flpq_data/dataset/registry.json` (regenerated), and the data-count pins
(the #187 precedent): the graph count 115 -> 116
(`flpq_data/dataset/registry.py` `graph_names` doctest and
`tests/dataset/test_registry.py::test_graph_names_count_and_sorted`) and the
reachable-pairs CSV totals in
`tests/dataset/test_reachable_pairs.py` (total 195 -> 307, rpq 40 -> 152
with `wikidata` added to the rpq graph set, `social_networks` 40 -> 152,
available 191 -> 303).
**Tests:** No new tests (no code change). The existing offline in-sync
tests (graph-tables in-sync, registry/CSV consistency) must pass with the
new data.
**Docs:** None (S3 owns the docs).

**Spec:**
- Download `wikidata.tar.gz` from the Drive link in #196
  (`drive.usercontent.google.com/download?id=1vL7QuvsEfNLv9_VO-YQ3Zcj2h0KoPVPr&export=download&confirm=t`)
  to a scratch dir (5,485,523,808 bytes).
- Verify SHA256 == `f4ae0e5cf9c1afd1400a6d6b31386170655ec29ce1f7ec7536e01e8006a84e41`;
  a mismatch stops the task (ask the contributor).
- `flpq-check-archive` must pass (`TMPDIR` on `/mnt/storage/flpq_scratch/tmp`).
- Consistency check (streaming MTX headers): all 8,604 label matrices
  declare 92,510,251 × 92,510,251; sum of nnz == 609,358,925; exactly
  1,393 non-empty / 7,211 empty labels; 112 query dirs under
  `queries/rpq/`, each with `.re` + `.rsm` + `results.mtx`.
- Repackage (user guidance, see Design Notes): delete the 7,211 empty
  `graph/P*.mtx` files; update the archive README to match (1,393 stored
  labels; zero-edge list removed; caveats revised; high-level
  RDF→graph-projection explanation); re-tar as `wikidata.tar.gz`
  (top-level `wikidata/` dir preserved); compute the new SHA256; re-run
  `flpq-check-archive` on the repackaged archive.
- Upload the repackaged archive to S3 key `6.0.0/graph/wikidata.tar.gz`
  via `utils/upload_to_s3.py` (IAM keys provided by the user at this step).
- `python utils/add_reachable_pairs.py wikidata.tar.gz --graph wikidata
  --category social_networks` → 112 rows `wikidata,N.re,social_networks,rpq,<count>`.
- Delete the local archive (frees ~5.1 GB before the registry regen).
- `python utils/generate_registry.py` (re-downloads all archives from S3;
  long background run). Inspect the diff: only the new `wikidata` record
  may appear.
- Upload the regenerated registry to S3 key `6.0.0/registry.json`.

### S2: Improve the license docs for per-graph upstream licenses [done] c030a57

**Code:** None (docs only).
**Tests:** Skip (docs-only subtask).
**Docs:** `docs/license.rst` (intro paragraph), `LICENSE-DATA.txt`
(Attribution section — the single source literalincluded into the page).

**Spec:**
- State that the dataset is *distributed* under CC-BY 4.0, while individual
  graphs/queries derive from upstream sources that may carry their own
  licenses or terms of use; where an upstream source's terms differ from
  CC-BY 4.0, they are disclosed on the graph's documentation page (the
  `Source` and `License` rows of the Info table) and in the archive's
  README.
- Do not alter the CC-BY 4.0 license text itself.
- Keep both files consistent (the page literalincludes the file).

### S3: Wire the wikidata docs [done] 6967828

**Code:** None (docs only).
**Tests:** Skip (docs-only subtask); the docs build gate and the
graph-tables in-sync test must pass.
**Docs:**
- New `docs/graphs/data/wikidata.rst`: intro (what the graph is), Info
  (Full Name, Direct download, Source, License), Construction, Caveats,
  Graph Statistics, Edges Statistics (all 1,393 non-empty labels + note on
  the 7,211 empty ones), Queries (112 rows: Query | Language).
- `docs/graphs/social_networks.rst`: toctree entry `data/wikidata`; the
  table row is rendered by `graph_tables.py --update`.
- `docs/graphs/index.rst`: social_networks count 2 → 3.
- `docs/reachable_pairs.rst`: region regenerated by
  `reachable_pairs_tables.py --update` (adds the wikidata per-graph table,
  112 rows).
- `docs/flpq.rst`: the shared-catalog page count 115 → 116 (one new
  per-graph data page).
- `docs/queries/rpq/index.rst`: the Applicable graphs region regenerated
  by `applicable_graphs.py --update` (gains `wikidata`; the CFPQ and MCFPQ
  regions are unchanged — wikidata is RPQ-only).

**Spec:**
- Info `Source`: the Figshare dump, the MillenniumDB Path Query Challenge
  paper + repository, and the Ring-RPQ paper + repository (links from
  #196).
- Info `License`: source graph CC BY 4.0 as displayed on Figshare;
  MillenniumDB queries (rpq/1–23) CC BY 4.0; Ring-RPQ queries
  (rpq/24–112) from a collection distributed under GPL-3.0, used as data.
- Construction: the four #196 modification bullets with their exact counts
  (endpoint filtering removed 646,775,892 triples; deduplication removed
  1,035,142 duplicates; 609,358,925 edges remain; self-loops and
  differently labelled parallel edges preserved; isolated Q vertices
  retained), plus the label outcome: of 8,604 encountered direct
  properties, 1,393 occur on at least one retained edge and are stored;
  the 7,211 without a retained edge are not stored.
- Caveats: the high-level RDF→graph-projection difference (Wikidata is
  RDF, more expressive than a directed graph; this graph keeps only what a
  graph can carry); direct properties without a retained edge are not
  stored (they cannot occur on any walk); language deduplication;
  independent endpoint variables; empty-answer removal. The three #196
  shorthand items are not documented: "missing mappings" is covered by the
  projection explanation; "1 GB result cap" and "one manual long-query
  exclusion" are undocumented and unverifiable.
- Edges Statistics: generated from the archive's MTX headers (label,
  count), sorted by count descending; all 1,393 stored labels.
- Queries: 112 rows generated from the archive's `.re` files (the archive
  is the source of truth; #196 lists the same languages).

### S4: Changelog [done]

**Code:** None (docs only).
**Tests:** Skip (docs-only subtask).
**Docs:** `CHANGELOG.md` — `[Unreleased]` / `Added` entry for the wikidata
graph (stats, 112 RPQ queries, provenance) and the license-docs
improvement; references #196, #197.

**Spec:**
- Follow the #187 changelog entry style (the social_networks entry under
  `[6.2.0]`).
- The last subtask's commit carries `Closes #197` as a standalone line.

## Design Notes

### Empty-label matrices (user guidance, 2026-12-02)

[USER GUIDANCE]: "New details: all labels with empty matrices must be removed. Original wikidata is RDF. RDF momre expressible then just graph. We filter out labels that valid RDF labels, but can not be used in any graph RPQ. Empty matrices is an cleanup bug atefact. Graph description should be respectively improved to explai differences between original Wikidata and our graph. But without technical details."

Consequences:

- The contributed archive is repackaged before publication: the 7,211
  empty `graph/P*.mtx` files are deleted and the archive README is updated
  to match. The published tarball is the repackaged one
  (5,485,330,850 bytes, SHA256
  `c3b8367a2692aaf17800a1d9ff7a8ded4c1bdd88e4999a643d324ad1106539e2`);
  the original Drive artifact is validated but not uploaded.
- The description (archive README + per-graph docs page) explains the
  difference between the original Wikidata (an RDF knowledge base, more
  expressive than a directed graph) and this graph (a directed
  Q-item/direct-property projection) at a high level, without technical
  details. A direct property with no retained edge is not stored because
  it cannot occur on any walk of this graph.
- The #196 shorthand caveats "missing mappings", "1 GB result cap", and
  "one manual long-query exclusion" are not carried into the docs: the
  first is covered by the projection explanation; the other two have no
  elaboration in the archive or upstream sources.
