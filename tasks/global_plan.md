# Global Plan: Class-based site restructure

Restructure the docs site around the query classes (CFPQ / RPQ / MCFPQ):
class → graph category → graph, with reachable-pair counts integrated into
that structure. Storage is unchanged: one self-contained archive per graph
carrying all its queries of all classes; the class partition is
presentation-only.

## Tasks

- **A** (#202): Design doc — rework the "Site structure" section of
  `docs/flpq.rst` to record the approved design; fix the stale "shared graph
  catalog" wording in the "Query classes" section. Docs-only task (no code
  gates; still one branch, commit-per-subtask, review, docs-build gate).
- **B** (#203): Implementation — the full restructure per the design (tree
  move, template fold, machine-rendered Queries sections, registry
  `description` field, reachable-pairs retirement, contribution guardrails).

## Dependency

A → B. B branches from `dev` after A merges. (#197 wikidata already merged
into `dev` — the restructure includes the wikidata graph.)

## Shared infrastructure (built in B, consumed across B's subtasks)

- **Registry `queries[].description`** — `utils/generate_registry.py`
  captures the per-query description from each archive's `queries/README.md`
  (keeps the docs build offline; the descriptions live only in the archives
  today).
- **`utils/graph_queries.py`** — renders the uniform graph-page Queries
  section (name · class · description · representations · canonical-grammar
  link · reachable-pair count) from the registry + CSV.
- **Shared site-model helper** — factored out of `utils/graph_tables.py`
  (class/category/graph membership from the registry); consumed by
  `graph_tables.py`, `graph_queries.py`, and the class-index generators.
- **`utils/sizes.py`** — existing archive-size helper, reused by the new
  table generators.
- **Marker convention** — machine-generated blocks in RST pages are fenced
  by `.. start:: <marker>` / `.. end:: <marker>` comments, regenerated in
  place by the utils scripts (same convention as the existing tables).

## Retirements (B)

- `docs/queries/cfpq/data/{nested_parentheses,dyck,c_alias,java_points_to}.rst`
  — folded into the category pages (labels preserved on the category pages so
  the ~48 inbound refs, incl. `old_graphs`, keep resolving).
- `docs/reachable_pairs.rst` — counts move to category tables + graph pages;
  CSV download + column docs → short subsection on the Dataset landing page.
- `utils/applicable_graphs.py`, `utils/reachable_pairs_tables.py` — retired;
  `GRAMMAR_COLUMNS` absorbed into `utils/graph_tables.py`.
- Top-level "Graphs" and "Reachable pairs" sections — gone; the
  format-conversion content of `docs/graphs/index.rst` folds into
  `docs/file_structure.rst`.

## Notes

- One feature branch per task; merge to `dev` after code review + quality
  gate; each subtask commit carries `<issue>-S<n>`; the last subtask commit
  of a task carries `Closes #<own issue>`.
- Task A is docs-only: the gate is a warning-free docs build (no tests /
  coverage / type-check requirements, no package code touched).
- Task B's gate is the full quality gate (tests + coverage ≥95%, style,
  `uv run ty check`, warning-free docs build).
- The utils generators are not gated in pre-commit/CI (maintainer
  convention); keep their check modes green per commit.
- `docs/old_graphs/` pages are `:orphan:` legacy but still built — their
  refs to the template labels must keep resolving (hence label preservation).
