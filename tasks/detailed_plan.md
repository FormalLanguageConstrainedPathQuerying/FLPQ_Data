# Detailed Plan: Task A (#202) — Rework the site-structure design doc

Branch: `feature/202-site-structure-design` (from `dev`). Docs-only task:
the gate is a warning-free fresh docs build (`uv run make -C docs/ fresh`);
no package code, tests, or coverage involved.

**Reuse analysis** (per the `reusing` skill): no new pages, no code. Both
subtasks edit existing sections of `docs/flpq.rst` in place — the "Site
structure" section (lines ~336–375) is rewritten, not replaced by a new
page; the "Query classes" section gets one sentence fixed. The `flpq` page
remains the single home of the site-structure design (the stale intro
sentence in `docs/dataset.rst` is deliberately NOT touched here — it is in
Task B's scope, S7). The only new label is `site_structure` (the section
currently has none; the "Query classes" section and Task B's pages need a
stable cross-ref target). Refs kept in the rewritten text point only at
targets that survive Task B: `file_structure`, `graph_tables`
(`docs/utils.rst`); refs to `graphs`, `cfpq_queries`, `reachable_pairs` are
dropped (their targets are retired/moved by #203).

### S1: Rewrite the "Site structure" section to the approved class-based design

**Code:** none (docs-only).
**Tests:** no code changes; verification = warning-free fresh docs build
(`uv run make -C docs/ fresh`, nitpicky — catches any broken ref introduced
by the rewrite).
**Docs:** `docs/flpq.rst` — the "Site structure" section (heading at line
336, body through line 375 incl. the "Reachable pair counts"
sub-subsection).

**Spec:**
- Add a `.. _site_structure:` label directly above the "Site structure"
  heading.
- Replace the section body with the approved design, in this order:
  1. **Opening paragraph.** The Dataset section is grouped by query class:
     class → graph category → graph (e.g. CFPQ → C alias analysis →
     crypto). Storage is unchanged: each graph is one self-contained
     archive carrying all of its queries of all classes (cross-ref
     `file_structure`); the class partition is presentation-only.
  2. **Tree diagram** (code-block, text) of the target Dataset section:
     CFPQ (class page: definition, formalism, file format, category
     summary) with its 8 categories (C alias analysis, RDF, Java
     points-to, Field-sensitive alias, Context-sensitive data flow, Data
     provenance, Name resolution, Biological (UniProt)) plus the standalone
     "Indexed grammars" concept page, one category expanded to show the
     graph level (C alias analysis → crypto: graph page with Info / Stats /
     Edges / Queries); RPQ (class page + Social networks category); MCFPQ
     (class page, no categories yet); Contributing data; File structure
     (gains the format-conversion content of the former Graphs index page).
  3. **Top-level sections.** No top-level "Graphs" or "Reachable pairs"
     section: the format-conversion content of the former Graphs index page
     folds into `file_structure`; the reachable-pair counts integrate into
     the class → category → graph structure (see below). Keep the existing
     sentence that there is no separate benchmarks section.
  4. **"One home per fact"** sub-subsection: graph page = the query's home
     (uniform machine-rendered Queries section: name, class, description
     from the archive's `queries/README.md`, representations,
     canonical-grammar link, reachable-pair count); category page = the
     canonical-grammar home (its "Canonical grammars" section documents
     parameterization, the concrete grammar, the RSM if any, the optimized
     variant if any); class page = conceptual only (definition, formalism,
     file format, category summary — no per-query or per-graph data).
  5. **"No templates level"** sub-subsection: the template ↔ category
     mapping is 1:1 (each named template is canonical for exactly one
     category; none is shared), so the CFPQ template pages fold into the
     category pages' "Canonical grammars" sections (parameter tables and
     RSMs move to C alias analysis, RDF, Java points-to); the `dyck`
     template page is dropped (no data in the dataset; the generator is
     documented in the API reference); `indexed_grammars` stays a standalone
     concept page under CFPQ; the template labels move onto the category
     pages so existing inbound references keep resolving.
  6. **"Reachable pair counts"** sub-subsection (rewrite of the current
     one): the standalone reachable-pairs page is retired; counts live in
     the category tables (one column per canonical grammar) and in the
     graph-page Queries sections; the flat CSV remains the single source of
     truth for automatic processing (with `category` and `query_class`
     columns so it is self-describing) and is offered as a download from a
     short subsection on the Dataset landing page; a `utils/` generator
     renders the tables from the CSV and the registry (keep the existing
     `:ref:`graph_tables`` cross-ref — its target in `docs/utils.rst`
     survives Task B), so no count is hand-maintained in two places.
  7. **"Multi-class graphs"** sub-subsection: a graph carrying queries of
     several classes is listed under every class that has queries for it —
     one shared graph page, listed in each class's category table; the page
     file lives under the class with the most queries for the graph.
  8. **"Navigation"** sub-subsection: the sidebar navigation depth grows
     from 3 to 4 (`navigation_depth` in `docs/conf.py`) to accommodate
     section → class → category → graph.
  9. **"Contribution guardrails"** sub-subsection: the design is the
     guardrail for new data contributions — the issue template gains a
     Class field (mandatory for a new category; otherwise it states the
     query class(es) of the graph, making the multi-class rule explicit);
     the new-category and new-grammar-for-existing-category cases must
     supply the parameterization (if parameterized) and the RSM (if
     provided) for the category page's "Canonical grammars" section; the
     per-query `queries/README.md` description is published on the graph
     page, so contributors write it knowing its audience.
- Drop the old body's claims that are superseded: the shared graph catalog
  next to per-class sections, per-class "Applicable graphs" lists rendered
  from the reachable-pairs registry, per-graph tables on the reachable
  pairs page, and `navigation_depth = 3`.
- Keep the section's position in the document (between the MCFPQ format
  discussion and "Package structure") and its heading underline style.

### S2: Fix the stale "shared graph catalog" sentence in "Query classes"

**Code:** none (docs-only).
**Tests:** no code changes; verification = warning-free fresh docs build
(`uv run make -C docs/ fresh`).
**Docs:** `docs/flpq.rst` — the "Query classes" section, the final sentence
of the paragraph at lines ~44–51.

**Spec:**
- Replace the sentence "The existing data — the :ref:`graphs <graphs>`
  catalog, the :ref:`query templates <cfpq_queries>`, and the
  :ref:`reachable pair counts <reachable_pairs>` — is CFPQ and RPQ data;
  the shared graph catalog is reused by all classes." with wording that
  matches the approved design: the existing data is CFPQ and RPQ data; on
  the site, graphs are grouped under the query classes that have queries
  for them (cross-ref `site_structure`), and a graph carrying queries of
  several classes is listed under every one of them.
- Do not keep the `graphs`, `cfpq_queries`, or `reachable_pairs` refs:
  their targets are retired or moved by Task B (#203), and this task lands
  first — leaving them would break the build on `dev` after B merges.
- Leave the rest of the paragraph (the shared query-pattern description)
  untouched.

## Commit sequence

1. S1 → `docs(202-S1): record the class-based site structure design in flpq.rst`
2. S2 → `docs(202-S2): fix the stale shared-graph-catalog sentence in the query classes section`
   + `Closes #202`

## Gate

- Fresh docs build warning-free (nitpicky) after each commit.
- Code review (whole-repo, task scope) → merge to `dev` (rebase + ff-only).
