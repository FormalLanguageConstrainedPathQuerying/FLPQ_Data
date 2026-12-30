"""Render the per-category graph tables and the per-class category
summaries from the registry and the CSV.

Every category page (``docs/<class>/<category>.rst``) carries one
list-table with a row per graph of the category. Every cell of the table
is machine-derivable, so the table is rendered — between the
``graph-table`` markers — instead of maintained by hand:

- ``Graph`` — a ``:ref:`` to the graph's data page (the page mapping is
  derived from the site, as in :mod:`site_model`);
- ``Num Nodes``/``Num Edges``/``Size (MB)`` — from the registry
  (``flpq_data/dataset/registry.json``; the size is rendered from the
  exact ``size_bytes`` with the shared MB formatting of
  ``utils/sizes.py``);
- the ``Reachable pairs`` count columns — from
  ``flpq_data/dataset/reachable_pairs.csv`` (the (column, grammar) pairs per
  category are ``GRAMMAR_COLUMNS``);
- ``Download`` — the archive name plus the dataset URL.

Rows are sorted by (num_nodes, name).

Every class index page (``docs/<class>/index.rst``) with at least one
category also carries a category summary table (``Category | Graphs``,
one row per category of the class, between the ``categories-summary``
markers); a class without categories keeps its placeholder prose.

This tool keeps the rendering accurate:

- check mode (default): report every region that disagrees with the
  registry and the CSV and exit non-zero, so it can gate a commit;
- ``--update``: rewrite the drifted regions.

The check is offline: it reads the bundled registry and the CSV only.

Usage (from any directory)::

    python utils/graph_tables.py [--update]
"""

import argparse
import pathlib
from typing import Optional, Sequence

from site_model import (
    CLASS_ORDER,
    DOCS_DIR,
    NOT_AVAILABLE,
    REACHABLE_PAIRS_CSV,
    _validation_problems,
    category_classes,
    category_order,
    category_page_path,
    class_pages,
    display_path,
    graph_pages,
    graph_to_category,
    load_rows,
    replace_marked_region,
)
from sizes import format_size_mb

from flpq_data.dataset.data import DATASET_URL
from flpq_data.dataset.registry import GraphInfo, categories, graph_info, graph_names

__all__ = [
    "BEGIN_MARKER",
    "END_MARKER",
    "GRAMMAR_COLUMNS",
    "SUMMARY_BEGIN_MARKER",
    "SUMMARY_END_MARKER",
    "render_category_table",
    "render_categories_summary",
    "_grammar_column_problems",
    "_registry_problems",
    "main",
]

#: The marker lines delimiting the generated graph table of a category
#: page. Plain reST comments, so they do not render.
BEGIN_MARKER = ".. graph-table:begin"
END_MARKER = ".. graph-table:end"

#: The marker lines delimiting the generated category summary table of a
#: class index page.
SUMMARY_BEGIN_MARKER = ".. categories-summary:begin"
SUMMARY_END_MARKER = ".. categories-summary:end"

#: Per category, the ordered (column header, grammar file) pairs of the
#: count columns of its graph table; a None grammar file means the per-graph
#: ``<graph>.cnf``.
GRAMMAR_COLUMNS: dict[str, list[tuple[str, Optional[str]]]] = {
    "biological_uniprot": [("Reachable pairs", None)],
    "c_alias_analysis": [("Reachable pairs", "c_alias.cnf")],
    "context_sensitive_data_flow": [("Reachable pairs", "aa.cnf")],
    "data_provenance": [("Reachable pairs", "prov_derivation.cnf")],
    "field_sensitive_alias": [("Reachable pairs", "vf.cnf")],
    "java_points_to": [("Reachable pairs", "java_points_to.cnf")],
    "name_resolution": [("Reachable pairs", "name_resolution.cnf")],
    "rdf": [
        ("Reachable pairs / subClassOf", "nested_parentheses_subClassOf.cnf"),
        ("Reachable pairs / subClassOf_type", "nested_parentheses_subClassOf_type.cnf"),
        ("Reachable pairs / type", "nested_parentheses_type.cnf"),
        (
            "Reachable pairs / broaderTransitive",
            "nested_parentheses_broaderTransitive.cnf",
        ),
    ],
    "taint_analysis_interleaved_dyck": [
        ("Reachable pairs / G_1^+", "g1_plus.mcfg"),
        ("Reachable pairs / G_2^+", "g2_plus.mcfg"),
    ],
}

#: Sentinel for a (graph, grammar) pair absent from the CSV (the grammar
#: does not apply to the graph) — distinct from a present-but-None count.
_MISSING = object()


def render_category_table(
    category: str,
    graphs: dict[str, GraphInfo],
    rows: list[dict],
    pages: dict[str, str],
) -> str:
    """Renders the graph table of one category page.

    One row per graph of ``graphs`` (the category's registry records),
    sorted by (num_nodes, name). The count columns are
    ``GRAMMAR_COLUMNS[category]`` (none when the category is absent): a
    cell is the count of the (graph, grammar) pair, ``not available`` when
    the pair exists with no computed value yet, or empty when the grammar
    does not apply to the graph.

    Parameters
    ----------
    category : str
        The category stem; selects the count columns.
    graphs : dict[str, GraphInfo]
        The category's registry records, graph name -> record.
    rows : list[dict]
        The reachable-pairs CSV rows (see :func:`site_model.load_rows`).
    pages : dict[str, str]
        Graph name -> data-page stem (see :func:`site_model.graph_pages`).

    Examples
    --------
    >>> from flpq_data.dataset.registry import GraphInfo
    >>> info = GraphInfo("g", "c", 2, 3, 0.002, 2000, "x" * 64, ())
    >>> text = render_category_table(
    ...     "c", {"g": info},
    ...     [{"graph": "g", "grammar": "g.cnf", "category": "c",
    ...       "query_class": "cfpq", "num_reachable_pairs": 7}],
    ...     {"g": "page"},
    ... )
    >>> text.splitlines()[0]
    '.. list-table::'

    Returns
    -------
    region : str
        The rendered ``list-table`` text without the marker lines.

    Raises
    ------
    KeyError
        If a graph has no data page in ``pages``.
    """
    columns = GRAMMAR_COLUMNS.get(category, [])
    by_pair: dict[tuple[str, str], Optional[int]] = {
        (r["graph"], r["grammar"]): r["num_reachable_pairs"] for r in rows
    }
    lines = [".. list-table::", ""]
    header = (
        ["Graph", "Num Nodes", "Num Edges"]
        + [header for header, _ in columns]
        + ["Size (MB)", "Download"]
    )
    lines.append(f"   * - {header[0]}")
    lines += [f"     - {cell}" for cell in header[1:]]
    for name in sorted(graphs, key=lambda n: (graphs[n].num_nodes, n)):
        info = graphs[name]
        cells = [f":ref:`{pages[name]}`", str(info.num_nodes), str(info.num_edges)]
        for _, grammar_file in columns:
            grammar = grammar_file if grammar_file is not None else f"{name}.cnf"
            value = by_pair.get((name, grammar), _MISSING)
            if value is _MISSING:
                cells.append("")
            elif value is None:
                cells.append(NOT_AVAILABLE)
            else:
                cells.append(str(value))
        cells.append(format_size_mb(info.size_bytes))
        cells.append(f"`{name}.tar.gz <{DATASET_URL}{name}.tar.gz>`_ 📥")
        lines.append(f"   * - {cells[0]}")
        lines += [f"     - {cell}" if cell else "     -" for cell in cells[1:]]
    return "\n".join(lines)


def render_categories_summary(category_names: list[str], counts: dict[str, int]) -> str:
    """Renders the category summary table of one class index page.

    One row per category of the class, in the given order: a ``:ref:`` to
    the category page and the registry count of its graphs.

    Parameters
    ----------
    category_names : list[str]
        The class's category stems, in site order.
    counts : dict[str, int]
        Category -> number of registry graphs.

    Examples
    --------
    >>> text = render_categories_summary(["c", "d"], {"c": 2, "d": 3})
    >>> text.splitlines()[0]
    '.. list-table::'
    >>> text.splitlines()[-1]
    '     - 3'

    Returns
    -------
    region : str
        The rendered ``list-table`` text without the marker lines.
    """
    lines = [
        ".. list-table::",
        "   :header-rows: 1",
        "",
        "   * - Category",
        "     - Graphs",
    ]
    for category in category_names:
        lines.append(f"   * - :ref:`graphs_{category}`")
        lines.append(f"     - {counts[category]}")
    return "\n".join(lines)


def _grammar_has_column(
    columns: list[tuple[str, Optional[str]]], graph: str, grammar: str
) -> bool:
    """Returns whether a (column header, grammar file) pair covers grammar.

    A None grammar file means the per-graph ``<graph>.cnf``. A variant
    file (``<query>_<variant>.<ext>``) is covered by the column of its
    canonical file.
    """
    stem = pathlib.PurePosixPath(grammar).stem
    for _, g in columns:
        if g is None:
            if grammar == f"{graph}.cnf" or stem.startswith(f"{graph}_"):
                return True
        elif grammar == g or stem.startswith(pathlib.PurePosixPath(g).stem + "_"):
            return True
    return False


def _grammar_column_problems(rows: list[dict]) -> list[str]:
    """Returns the CFPQ/MCFPQ rows with no count column in their category table.

    The graph tables render CFPQ and MCFPQ counts, and every such row must be
    covered by a ``GRAMMAR_COLUMNS`` entry of its category.
    """
    problems: list[str] = []
    for row in rows:
        if row["query_class"] not in {"cfpq", "mcfpq"}:
            continue
        columns = GRAMMAR_COLUMNS.get(row["category"])
        if columns is None:
            problems.append(
                f"CSV category {row['category']} has no count columns "
                "in GRAMMAR_COLUMNS"
            )
        elif not _grammar_has_column(columns, row["graph"], row["grammar"]):
            problems.append(
                f"CSV row {row['graph']}/{row['grammar']} has no count column "
                f"in category {row['category']}"
            )
    return problems


def _registry_problems(rows: list[dict], site_map: dict[str, str]) -> list[str]:
    """Returns the registry/CSV/docs disagreements the renderer cannot account for.

    Every registry graph must be listed in the docs (in its registry
    category) and carry at least one reachable-pairs row; every CSV row
    must name a registry graph; every docs category must have at least
    one registry graph. Together with
    :func:`site_model._validation_problems` (CSV vs docs), the three
    sources are cross-checked pairwise.
    """
    problems: list[str] = []
    registry = categories()
    registry_names = {name for names in registry.values() for name in names}
    csv_graphs = {r["graph"] for r in rows}
    for name in graph_names():
        info = graph_info(name)
        expected = site_map.get(name)
        if expected is None:
            problems.append(f"registry graph {name} is not listed in any docs category")
        elif expected != info.category:
            problems.append(
                f"registry says {name} is in {info.category}, the docs say {expected}"
            )
        if name not in csv_graphs:
            problems.append(f"registry graph {name} has no reachable-pairs row")
    for row in rows:
        if row["graph"] not in registry_names:
            problems.append(f"CSV graph {row['graph']} is not in the registry")
    for category in sorted(set(site_map.values())):
        if not registry.get(category):
            problems.append(f"docs category {category} has no registry graphs")
    return problems


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Command-line entry point.

    Check mode (default) exits with code 1 when any region disagrees with
    the registry and the CSV; ``--update`` rewrites the regions instead.

    Returns
    -------
    status : int
        0 when all graph tables and category summaries are in sync (or
        were updated), 1 otherwise.
    """
    parser = argparse.ArgumentParser(
        description=(
            "Check or update the per-category graph tables "
            "(docs/<class>/<category>.rst) and the per-class category "
            "summaries (docs/<class>/index.rst) against the registry and "
            "the reachable-pairs CSV."
        )
    )
    parser.add_argument(
        "--update",
        action="store_true",
        help="rewrite the tables from the registry and the CSV",
    )
    args = parser.parse_args(argv)

    rows = load_rows(REACHABLE_PAIRS_CSV)

    try:
        site_map = graph_to_category(DOCS_DIR)
        pages = graph_pages(DOCS_DIR)
    except ValueError as error:
        print(f"error: {error}")
        return 1

    # Validation problems block any update (all-or-nothing): a record the
    # other sources cannot account for must be fixed before anything is
    # rewritten.
    problems = (
        _validation_problems(rows, site_map)
        + _grammar_column_problems(rows)
        + _registry_problems(rows, site_map)
    )
    if problems:
        print("\n".join(problems))
        print(f"FAILED: {len(problems)} problem(s).")
        return 1

    registry = categories()
    order = category_order(DOCS_DIR)
    cat_cls = category_classes(DOCS_DIR)
    counts = {category: len(names) for category, names in registry.items()}

    table_updates: list[tuple[pathlib.Path, str, str]] = []
    for category in order:
        path = category_page_path(DOCS_DIR, category)
        text = path.read_text(encoding="utf-8")
        graphs = {name: graph_info(name) for name in registry.get(category, [])}
        region = render_category_table(category, graphs, rows, pages)
        try:
            updated, _ = replace_marked_region(text, region, BEGIN_MARKER, END_MARKER)
        except ValueError as error:
            print(f"error: {display_path(path)}: {error}")
            return 1
        table_updates.append((path, text, updated))

    summary_updates: list[tuple[pathlib.Path, str, str]] = []
    for cls in CLASS_ORDER:
        cats = [c for c in order if cat_cls[c] == cls]
        if not cats:
            continue  # no categories: the page keeps its placeholder prose
        path = class_pages(DOCS_DIR)[cls]
        text = path.read_text(encoding="utf-8")
        region = render_categories_summary(cats, counts)
        try:
            updated, _ = replace_marked_region(
                text, region, SUMMARY_BEGIN_MARKER, SUMMARY_END_MARKER
            )
        except ValueError as error:
            print(f"error: {display_path(path)}: {error}")
            return 1
        summary_updates.append((path, text, updated))

    if args.update:
        for path, text, updated in table_updates:
            if updated != text:
                path.write_text(updated, encoding="utf-8")
                print(f"{display_path(path)}: table updated")
        for path, text, updated in summary_updates:
            if updated != text:
                path.write_text(updated, encoding="utf-8")
                print(f"{display_path(path)}: category summary updated")
        print(
            "OK: graph tables and category summaries are in sync "
            "with the registry and the CSV."
        )
        return 0

    problems = [
        f"{display_path(path)}: the graph table is out of sync "
        "with the registry and the CSV"
        for path, text, updated in table_updates
        if updated != text
    ] + [
        f"{display_path(path)}: the category summary is out of sync with the registry"
        for path, text, updated in summary_updates
        if updated != text
    ]
    if problems:
        print("\n".join(problems))
        print(f"FAILED: {len(problems)} problem(s).")
        return 1
    print(
        f"OK: {len(table_updates)} graph table(s) and "
        f"{len(summary_updates)} category summary(ies) in sync "
        "with the registry and the CSV."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
