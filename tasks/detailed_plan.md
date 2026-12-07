# Detailed Plan: Task B (#203) — Restructure the docs site by language class

Branch: `feature/203-class-based-site-restructure` (from `dev`, which
includes #202). Full quality gate at the end (tests + coverage ≥95%, style,
`uv run ty check`, warning-free fresh docs build `uv run make -C docs/
fresh`).

**Verified facts driving the plan** (reconnaissance, 2026-12-07):

- Registry: 116 graphs, 307 queries; `queries[]` = `{class, name,
  representations}`; 113 cfpq-only, 3 rpq-only (pokec, wikidata, yago2s),
  **0 multi-class** — the multi-class rule is forward-looking.
- 41 query entries carry `["cnf","cnf","rsm"]` (duplicated `cnf` — the
  optimized `_muravev2024.cnf` file; see bug #204). The generator must
  dedupe.
- `queries/README.md` sections carry per-query descriptions in both styles:
  bullet lines (CFPQ, e.g. skos) and plain lines (RPQ, e.g. yago2s:
  "Language: `…`. Reference result: N pairs."). The checker enforces only a
  non-empty body. `parse_readme_sections`
  (`flpq_data/tools/check_archive_structure.py:463`) is the ready-made
  parser.
- Three hand-written `Queries` sections (not two): `pokec`, `yago2s`,
  `wikidata` (112 rows) — all `Queries\n-------` + `Query | Language`
  table.
- 22 graph-page stems carry a category prefix (`provenance_*` ×18,
  `name_resolution_*` ×4) — page→graph mapping must stay URL-derived
  (`_URL_RE`), never filename-derived.
- Template labels: `nested_parentheses`, `dyck`, `c_alias`,
  `java_points-to` (hyphen). Inbound refs: 54 in `old_graphs` (20/20/14/0),
  3 in category pages ("Template for these grammars is described on the
  :ref:`X` page."), 4 in the CFPQ index "Grammar templates" table, 2 in
  `tutorial.rst` (216 `dyck`, 225 `java_points-to`).
- `graph_format_conversion` label (graphs/index.rst:15) is referenced from
  `tutorial.rst:113` and `reference/graphs/graphs_converters.rst:9` — it
  must move with the format-conversion content.
- `cfpq_queries` is referenced from `tutorial.rst:127` ("The grammar
  templates themselves are described in the :ref:`CFPQ section
  <cfpq_queries>`.").
- `GRAMMAR_COLUMNS` is defined in `utils/reachable_pairs_tables.py:74`,
  imported by `graph_tables.py`.
- Site model lives in `utils/reachable_pairs_tables.py`: `toctree_entries`,
  `category_order` (from `docs/graphs/index.rst` toctree), `category_pages`
  (`data/` entries of category-page toctrees), `page_to_graph` (Yandex URL
  regex), `graph_pages`, `graph_to_category`, `load_rows`,
  `_section_title` (title = line index 2), `replace_marked_region` (generic
  splicer), `_validation_problems` (structural + GRAMMAR_COLUMNS coverage).
- Markers: `.. graph-table:begin/end` (9 category pages), `..
  applicable-graphs:begin/end` (3 class indexes), `..
  reachable-pairs-tables:begin/end` (reachable_pairs.rst).
- `docs/reference/index.rst:26` `graphs/index` is `reference/graphs/index`
  (relative) — unaffected.
- `navigation_depth` at `docs/conf.py:208` (comment lines 205–207).
- `file_structure.rst` has no toctree; "Formats and conversion" fits after
  the MTX paragraph (line 75), before "Indexed labels" (line 77).
- `dataset.rst`: intro lines 12–17, toctree lines 19–28.
- `CHANGELOG.md` `[Unreleased]` exists and is empty.
- Disk: `/tmp` has ~10 GB free (tmpfs); `/mnt/storage` 430 GB free — the
  registry regeneration (S1) must run with `TMPDIR=/mnt/storage/tmp`
  (largest archive: wikidata, 5.4 GB tarball).

**Target tree** (storage unchanged; class partition is presentation-only):

```
docs/
├── dataset.rst            landing: new intro; toctree cfpq/index, rpq/index,
│                          mcfpq/index, contributing_data, file_structure;
│                          new "Reachable pair counts" subsection (CSV)
├── cfpq/
│   ├── index.rst          class page (label cfpq_queries): definition,
│   │                      formalism, file format, Categories summary
│   │                      (machine-rendered), table-conventions prose,
│   │                      toctree: 8 categories + indexed_grammars
│   ├── <8 category pages> moved from docs/graphs/; template labels +
│   │                      folded template content on "Canonical grammars"
│   ├── indexed_grammars.rst  moved from docs/queries/cfpq/
│   └── data/              113 CFPQ graph pages (from docs/graphs/data/)
├── rpq/
│   ├── index.rst          class page (label rpq_queries): toctree
│   │                      social_networks, Categories summary
│   ├── social_networks.rst  moved from docs/graphs/
│   └── data/              pokec, wikidata, yago2s
├── mcfpq/index.rst        class page (label mcfpq_queries), no categories
├── file_structure.rst     + "Formats and conversion" section (label
│                          graph_format_conversion)
├── contributing_data.rst  reworded to the new structure
└── old_graphs/            untouched; template-label refs keep resolving
```

Graph-page file location: under the class with the most queries for the
graph (today: all CFPQ graphs → `cfpq/data/`, all RPQ graphs →
`rpq/data/`; no multi-class graphs exist yet).

### S1: Registry `description` field + representations dedupe

**Code:** `utils/generate_registry.py` — in `archive_record`, parse the
archive's `queries/README.md` (reuse `parse_readme_sections` from
`flpq_data.tools.check_archive_structure`) and add `"description"` to each
query entry: the section body of `## <class>/<name>` — non-empty lines,
leading `- ` bullet stripped, joined with a single space; missing section
raises (all-or-nothing). Dedupe representations: `sorted(set(...))`.
`flpq_data/dataset/registry.py` — `QueryInfo` gains `description: str`
(+ docstring attribute); `_to_graph_info` maps `query["description"]`.
Regenerate `flpq_data/dataset/registry.json` (run with
`TMPDIR=/mnt/storage/tmp`; ~116 archives, background). Upload the new
registry to the bucket as `6.0.0/registry.json` via `utils/upload_to_s3.py`
(documented flow; credentials per the maintainer flow — ask the user if
unavailable).
**Tests:** extend `tests/utils/test_generate_registry.py` — description
extraction (bullet lines, plain lines, multi-line join, bullet stripping,
missing section raises), representations dedupe (`["cnf","cnf","rsm"]` →
`["cnf","rsm"]`); extend `tests/dataset/` for `QueryInfo.description`
(construction + `graph_info` mapping).
**Docs:** `docs/flpq.rst` "Graph registry" section — the JSON schema
example gains `"description"`; the "Field sources" paragraph states the
description comes from the archive's `queries/README.md` section for the
query.

**Spec:**
- Description parsing: `sections = parse_readme_sections(readme_text)`;
  `body = sections[f"{cls}/{name}"]`; `description = " ".join(
  line.strip().removeprefix("- ").strip() for line in body if
  line.strip())`; empty result or missing section → `ValueError` (the
  published archives are checker-validated, so a non-empty body is
  guaranteed; fail loud otherwise).
- `QueryInfo.description` is a plain `str` (may contain backticks/LaTeX —
  rendered as RST inline markup on the graph page; the README bodies are
  RST-safe by construction of the dataset).
- The regenerated registry must be byte-identical on re-run (deterministic
  JSON: sorted keys, `indent=2`, trailing newline — existing behavior).
- After regeneration, spot-check: `crypto` (c_alias description), `skos`
  (bullet style), `yago2s` (plain-line style), `apache` (deduped
  representations).

### S2: Fold the CFPQ template pages into the category pages

**Code:** none (docs-only).
**Tests:** warning-free fresh docs build (nitpicky — catches broken refs).
**Docs:** `docs/graphs/{rdf,c_alias_analysis,java_points_to}.rst` (fold),
`docs/queries/cfpq/data/{nested_parentheses,dyck,c_alias,java_points_to}.rst`
(delete), `docs/queries/cfpq/index.rst` (drop the "Grammar templates"
section), `docs/tutorial.rst` (re-point the `dyck` ref, line 216).

**Spec:**
- For each of the three kept template pages, move the unique content into
  the category page's "Canonical grammars" section and add the template
  label directly above the section heading (so the ~54 `old_graphs` refs
  and the category-page self-refs keep resolving):
  - `rdf.rst` ← `nested_parentheses.rst` (label `.. _nested_parentheses:`):
    the Grammar Parameters table (`types`, `eps`), the parameterized
    Grammar Template math, the Grammar Description paragraph, the Recursive
    State Machine (SVG image + code block). Drop the Info table (metadata
    already on the category page), the generic "Example Grammars" (the
    page's four concrete instantiations are the examples), and the
    "Template for these grammars is described on the :ref:`nested_parentheses`
    page." sentence.
  - `c_alias_analysis.rst` ← `c_alias.rst` (label `.. _c_alias:`): the
    Grammar Parameters table (`assigment_labels`, `dereference_labels`),
    the parameterized Grammar Template math, the Description paragraph, the
    RSM (SVG + code). Drop the Info table, the "Example Grammars" (identical
    to the page's concrete grammar), and the template-ref sentence.
  - `java_points_to.rst` ← `java_points_to.rst` (label
    `.. _java_points-to:`): the Grammar Parameters table (`fields`), the
    parameterized Grammar Template math, the Description paragraph, the RSM
    (SVG + code). Drop the Info table, the "Example Grammars" (the
    parameterized template + the optimized-variant section cover it), and
    the template-ref sentence.
- Section layout after the fold (per page): intro (existing, minus the
  template-ref sentence) → Parameters (table) → Template (parameterized
  math) → description paragraph → the existing concrete grammar(s) → RSM
  (image + code) → Optimized variant (existing, where present). Sub-heading
  style: `^^^^` under the section, consistent with the pages' existing
  "Optimized variant" sub-subsections.
- Delete the four template pages (`git rm`). The CFPQ index's hidden
  `data/*` glob no longer picks them up; the "Grammar templates" section
  (hand-written table with the four template refs) is removed from
  `docs/queries/cfpq/index.rst` in this subtask (its content now lives on
  the category pages).
- `docs/tutorial.rst:216` — re-point `:ref:`dyck`` to the API reference:
  "let's generate a Dyck grammar" → reference the
  `:obj:`dyck_grammar <flpq_data.queries.cfpq.generators.dyck_grammar.dyck_grammar>`_
  generator (the `dyck` label is dropped with the page; zero `old_graphs`
  refs to it). Line 225 (`:ref:`java_points-to``) keeps working — the label
  now sits on the category page.
- `docs/tutorial.rst:127` — "The grammar templates themselves are described
  in the :ref:`CFPQ section <cfpq_queries>`." → reword: the canonical
  grammars are described on the respective category pages of the
  :ref:`CFPQ section <cfpq_queries>` (label survives the move).

### S3: Move the tree + extract the shared site model

**Code:** `git mv` the tree (below). New `utils/site_model.py` — the shared
site model, extracted from `utils/reachable_pairs_tables.py` and adapted to
the new tree: `DOCS_DIR`, `REACHABLE_PAIRS_CSV`, `NOT_AVAILABLE`,
`CLASS_PAGES` (`{"cfpq": docs/cfpq/index.rst, "rpq": …, "mcfpq": …}`),
`toctree_entries`, `load_rows`, `replace_marked_region`, `display_path`,
`_URL_RE` + `page_to_graph` (scans `docs/<class>/data/*.rst`),
`graph_pages`, `category_order` (toctree entries of the class index pages,
in class order cfpq → rpq → mcfpq, filtered to registry category names),
`category_pages` (per (class, category): `data/` entries of the category
page toctree), `graph_to_category` (graph → (class, category) via the page
location; still raises on duplicates), `_section_title` (title = line index
2), `_validation_problems` (structural checks only — the GRAMMAR_COLUMNS
coverage check moves to `graph_tables.py` as
`_grammar_column_problems`). `utils/graph_tables.py` — imports the site
model from `site_model`; gains `GRAMMAR_COLUMNS` (moved from
`reachable_pairs_tables.py`); write target `docs/<class>/<category>.rst`.
`utils/reachable_pairs_tables.py` + `utils/applicable_graphs.py` — import
the site model from `site_model` (paths adapted); otherwise unchanged (they
are retired in S6). `utils/audit_info_tables.py` — default `--dir` becomes
the two per-class data dirs. `docs/conf.py` — `navigation_depth` 3 → 4,
comment updated.
**Tests:** adapt `tests/utils/test_graph_tables.py`,
`test_reachable_pairs_tables.py`, `test_applicable_graphs.py`,
`test_audit_info_tables.py` to the new layout (fixtures build the new
tree); the real-repo in-sync checks keep passing.
**Docs:** the tree move itself; `docs/graphs/index.rst` →
`docs/graph_formats.rst` (interim, `:orphan:`, carries the
`graph_format_conversion` label + Format-conversion section + the "Contents"
prose + the category-count table until S5/S7 redistribute them);
`docs/dataset.rst` toctree drops `graphs/index` (keeps `reachable_pairs`
until S7); `docs/cfpq/index.rst` toctree = 8 categories +
`indexed_grammars`; `docs/rpq/index.rst` gains a toctree (`social_networks`);
re-point the `:ref:`catalog <graphs>`` sentences in the three class index
intros (drop the ref — the section they introduce is retired in S6) and
`docs/utils.rst:207` (`:ref:`graphs`` → the CFPQ class page, which carries
the table-conventions prose from the interim page in this subtask).

**Spec (moves):**
- `git mv docs/graphs/{c_alias_analysis,rdf,java_points_to,field_sensitive_alias,context_sensitive_data_flow,data_provenance,name_resolution,biological_uniprot}.rst docs/cfpq/`
- `git mv docs/graphs/social_networks.rst docs/rpq/`
- `git mv docs/graphs/data docs/cfpq/data` then `mkdir docs/rpq/data && git mv docs/cfpq/data/{pokec,wikidata,yago2s}.rst docs/rpq/data/`
- `git mv docs/queries/cfpq/index.rst docs/cfpq/index.rst`; `git mv docs/queries/cfpq/indexed_grammars.rst docs/cfpq/indexed_grammars.rst`; `git mv docs/queries/rpq/index.rst docs/rpq/index.rst`; `git mv docs/queries/mcfpq/index.rst docs/mcfpq/index.rst`; `rmdir docs/queries/{cfpq/data,cfpq,rpq,mcfpq}` (emptied)
- `git mv docs/graphs/index.rst docs/graph_formats.rst`; `rmdir docs/graphs` (emptied)
- Category-page toctrees keep their `data/<stem>` entries (the `data/` dir
  moved with the class) — no per-page edits beyond the moves.
- The "Contents" prose of the interim page (table conventions: count
  columns, "not available" vs empty, Size (MB), Num Edges stored-only,
  canonical-grammar policy) moves to the CFPQ class page in this subtask
  (adapted: "the per-query counts then live in the per-graph tables of the
  reachable_pairs page" → "…in the Queries section of the graph page" —
  forward reference, rendered in S4); the category-count table moves
  hand-written to the CFPQ class page (machine-rendered in S5).
- `category_order` filtering: a toctree entry is a category iff it is a
  registry category name (`flpq_data.dataset.registry.categories()`);
  `indexed_grammars` is excluded automatically.
- `migrate_gdrive_to_s3.py` (historical one-shot, `("graphs/data",
  "old_graphs/data")`) is left untouched — it operates on the pre-move
  layout and is not re-run.

### S4: `utils/graph_queries.py` — machine-rendered Queries sections

**Code:** new `utils/graph_queries.py` (check/update pattern like the other
renderers; markers `.. graph-queries:begin` / `.. graph-queries:end`):
renders the uniform Queries section of every graph page from the registry
(queries: name, class, description, representations) + the CSV (reachable
pair counts). Table columns: `Query | Class | Description |
Representations | Canonical grammar | Reachable pairs`. Row per registry
query, in registry order (class, then name). Cells: Query = query name;
Class = `cfpq`/`rpq`/`mcfpq`; Description = registry description;
Representations = comma-joined; Canonical grammar = `:ref:` to the
category-page label (`graphs_<category>`) for CFPQ queries, `—` otherwise;
Reachable pairs = the CSV count for the (graph, query) row (matched
by the CSV `grammar` stem == query name), `not available` when the row
exists with an empty count, `—` when the graph has no CSV row for the
query. The region is inserted at the end of each graph page (after
`Edges Statistics`); the three hand-written `Queries` sections (pokec,
yago2s, wikidata) are removed and replaced by the rendered region.
**Tests:** new `tests/utils/test_graph_queries.py` — rendering (CFPQ row
with canonical-grammar ref, RPQ row with `—`, not-available, no-CSV-row),
marker round-trip, hand-written-section replacement, check mode on the real
repo is in sync.
**Docs:** all 116 graph pages gain the region (via `--update`);
`docs/utils.rst` gains a "Graph queries" section (tool doc, same shape as
the neighboring sections).

**Spec:**
- Query→CSV matching: `by_query = {(r["graph"], Path(r["grammar"]).stem):
  r["num_reachable_pairs"] for r in rows}`; a query with several
  representations has exactly one CSV row (the preferred representation,
  per `add_reachable_pairs.py`).
- The rendered section heading is `Queries` with a `-` underline (same
  level as `Info`/`Graph Statistics`/`Edges Statistics`), so the page's
  `.. contents::` picks it up.
- Validation (blocks the run, all-or-nothing): every registry query of a
  graph page must have a CSV row or be explicitly count-less (new queries
  without computed counts render `—` only if the CSV has no row — a CSV
  row with an empty count renders `not available`); a graph page without a
  registry record is a problem.
- `--update` writes only changed files; check mode reports drift per page.

### S5: Class index pages — Categories summary + conventions

**Code:** `utils/graph_tables.py` — new rendered region on each class index
page: markers `.. categories-summary:begin/end`, a `list-table`
(`Category | Graphs`) with one row per category of the class (in
`category_order`), Category cell = `:ref:` to the category page, Graphs
cell = the registry count. Rendered for cfpq (8 rows) and rpq (1 row);
mcfpq renders nothing (no categories — the page keeps its placeholder
prose).
**Tests:** extend `tests/utils/test_graph_tables.py` — summary rendering
(counts, refs, ordering), empty class, real-repo in sync.
**Docs:** `docs/cfpq/index.rst` — replace the hand-written category-count
table (moved in S3) with the rendered region; keep the table-conventions
prose (moved in S3); the page now reads: intro (definition/formalism/file
format) → Categories (rendered) → conventions prose → toctree.
`docs/rpq/index.rst` — Categories region (social_networks) + a sentence
that the category table has no count column (per-graph RPQ queries; the
per-query counts live in the graph-page Queries sections).
`docs/mcfpq/index.rst` — no region; placeholder prose kept.

**Spec:**
- The summary region sits between the intro and the toctree.
- Counts come from the registry (`categories()` membership) — the same
  source as the category tables, so no count is hand-maintained.
- The CFPQ conventions prose (from the interim page) is trimmed to what
  the CFPQ class needs; the RPQ page gets the short RPQ-specific variant.

### S6: Retire `applicable_graphs.py` + `reachable_pairs_tables.py`

**Code:** delete `utils/applicable_graphs.py`,
`utils/reachable_pairs_tables.py` and their tests
(`tests/utils/test_applicable_graphs.py`,
`tests/utils/test_reachable_pairs_tables.py`). Remove the
`applicable-graphs` regions (heading + intro + markers) from the three
class index pages. `utils/site_model.py` — absorb anything still imported
from the retired modules (nothing expected after S3; verify with a grep).
**Tests:** the deleted tests go; the remaining `tests/utils/` suite passes;
real-repo in-sync checks of the surviving tools still pass.
**Docs:** `docs/utils.rst` — delete the "Reachable pair counts"
(`_reachable_pairs_tables`) and "Applicable graphs" (`_applicable_graphs`)
sections; fix the cross-refs they hosted (the "Merge partial archives"
section's pointer to the renderers, the `graph_tables` section's
`GRAMMAR_COLUMNS` location → now in `graph_tables` itself, the
`reachable_pairs` ref at line 128 → the Dataset page's CSV subsection —
forward reference, the subsection lands in S7; until then point at the
`reachable_pairs` page which still exists).

**Spec:**
- The `reachable_pairs.rst` page still exists after S6 (deleted in S7); its
  marker region becomes static — acceptable for one subtask.
- Grep gate: no import of `reachable_pairs_tables` or `applicable_graphs`
  anywhere in `utils/` or `tests/` after the subtask.

### S7: Fold format conversion into `file_structure.rst`; retire `reachable_pairs.rst`

**Code:** none (docs-only).
**Tests:** warning-free fresh docs build.
**Docs:** `docs/file_structure.rst` — gains the "Formats and conversion"
section (label `graph_format_conversion` + the Formats / Memory
characteristics / RDF encoding / The NetworkX boundary / CSV removal
subsections) from `docs/graph_formats.rst`, placed after the MTX paragraph
(before "Indexed labels"); the self-reference `:doc:`/file_structure`` in
the Formats table is dropped. `docs/graph_formats.rst` deleted (its
"Contents" prose + count table already moved in S3/S5).
`docs/reachable_pairs.rst` deleted; `docs/dataset.rst` — toctree drops
`reachable_pairs`; intro rewritten to the new structure (the Dataset
section is grouped by query class — class → category → graph; storage is
one self-contained archive per graph; cross-ref `site_structure` in
`flpq.rst`); new "Reachable pair counts" subsection carrying the CSV
download + column documentation (adapted from the retired page's Download
section: package API, versioned object-storage copy, the five columns).
**Spec:**
- Re-point the last `:ref:`reachable_pairs`` (utils.rst, from S6) to the
  Dataset page's new subsection (give it a label, e.g.
  `.. _reachable_pairs_csv:`).
- The `graphs` label is gone (died with `graphs/index.rst` in S3); verify
  no dangling refs remain (the nitpicky build enforces this).

### S8: Contribution guardrails

**Code:** none (template + docs).
**Tests:** warning-free fresh docs build (contributing_data.rst).
**Docs:** `.github/ISSUE_TEMPLATE/new-data-template.md` — the Info table
gains a `Class` row: the query class(es) of the contributed queries
(`RPQ`, `CFPQ`, `MCFPQ`; comma-separated when several) — mandatory for a
new category, and stated otherwise so the multi-class rule (a graph is
listed under every class that has queries for it) is explicit at
contribution time. The "Queries and grammars" cases 2/3 gain: the
parameterization (if the grammar is parameterized) and the RSM (if
provided) must be supplied — they go to the category page's "Canonical
grammars" section. The "Description document" section notes that the
per-query `queries/README.md` description is published on the graph page
(its Queries section), so contributors write it knowing its audience.
`docs/contributing_data.rst` — reworded to the new structure: the intro
and "Contribution cases" paragraphs reflect the Class field, the
multi-class rule, and the graph-page publication of query descriptions
(the template stays the source of truth for the fields; the page explains
the flow).

**Spec:**
- No duplication: the template carries the field requirements;
  `contributing_data.rst` carries the flow and points at the template.
- The guardrail wording matches the "Contribution guardrails" subsection
  of `docs/flpq.rst` (the design doc, #202) — same rules, no drift.

### S9: Final docs sync + changelog

**Code:** none.
**Tests:** full quality gate (tests + coverage, style, `uv run ty check`,
fresh docs build).
**Docs:** `docs/utils.rst` — final consistency pass: the "Site model"
section (added in S3) and "Graph queries" (S4) are accurate; the
"Graph tables" section reflects `GRAMMAR_COLUMNS`'s new home and the
site-model import; no ref to a retired tool/page. `CHANGELOG.md`
`[Unreleased]` — Changed: the Dataset section is grouped by query class
(class → category → graph); graph pages gain a machine-rendered Queries
section; the registry records a per-query `description`; Added:
`utils/graph_queries.py`, `utils/site_model.py`; Removed: the top-level
Graphs and Reachable pairs sections, the CFPQ template pages (folded into
the category pages), `utils/applicable_graphs.py`,
`utils/reachable_pairs_tables.py`.

**Spec:**
- Changelog entries reference #203 (and #204 for the representations
  dedupe, which S1 ships).
- Final grep gates: no `:ref:`/`:doc:` to `graphs`, `reachable_pairs`,
  `dyck`, or the retired tool labels; no `applicable-graphs` /
  `reachable-pairs-tables` markers anywhere; `git grep -l
  'docs/graphs' utils/ tests/` clean (except the historical
  `migrate_gdrive_to_s3.py` + its tests).

## Commit sequence

1. S1 → `feat(203-S1): record per-query descriptions in the registry`
2. S2 → `docs(203-S2): fold the CFPQ template pages into the category pages`
3. S3 → `refactor(203-S3): move the docs tree to the per-class layout`
4. S4 → `feat(203-S4): render the graph-page Queries sections`
5. S5 → `docs(203-S5): give the class pages their category summaries`
6. S6 → `refactor(203-S6): retire the applicable-graphs and reachable-pairs-tables tools`
7. S7 → `docs(203-S7): fold format conversion into the file structure page and retire the reachable-pairs page`
8. S8 → `docs(203-S8): add the class-based design as contribution guardrails`
9. S9 → `docs(203-S9): final docs sync and changelog` + `Closes #203`

## Gate

- Warning-free fresh docs build after every subtask (nitpicky).
- Full quality gate before merge (S9); code review (whole-repo, task
  scope) in between; merge to `dev` (rebase + ff-only).
- S1's registry upload to S3 needs credentials — blocked work protocol if
  unavailable.
