"""Keep the reachable-pairs tables in sync with the CSV.

The reference counts live once, in
``flpq_data/dataset/reachable_pairs.csv`` (the single source of truth for
automatic processing); each row carries a ``query_class`` (``cfpq``,
``rpq``, or ``mcfpq`` — the names of the ``queries/<class>/`` directories
in the graph archives). This tool renders the per-graph tables of
``docs/reachable_pairs.rst`` (one section per graph category, one table
per graph, every query class rendered, between the
``reachable-pairs-tables`` markers); the count columns of the per-category
graph tables in ``docs/<class>/<category>.rst`` are rendered by
``utils/graph_tables.py`` (CFPQ rows only).

This tool keeps the rendering accurate:

- check mode (default): report every table region that disagrees with the
  CSV and exit non-zero, so it can gate a commit;
- ``--update``: rewrite the region.

The graph-to-category mapping is derived from the site itself (see
:mod:`site_model`): each category page's toctree lists its data pages, and
the archive name in a data page's download URL is the graph name (page
titles are not reliable).

Usage (from any directory)::

    python utils/reachable_pairs_tables.py [--update]
"""

import argparse
import pathlib
from typing import Optional, Sequence

from config import MAIN_FOLDER
from graph_tables import _grammar_column_problems
from site_model import (
    DOCS_DIR,
    NOT_AVAILABLE,
    REACHABLE_PAIRS_CSV,
    _section_title,
    _validation_problems,
    category_order,
    graph_to_category,
    load_rows,
    page_to_graph,
    replace_marked_region,
)

__all__ = [
    "BEGIN_MARKER",
    "END_MARKER",
    "render_tables_region",
    "update_reachable_pairs_page",
    "main",
]

REACHABLE_PAIRS_PAGE = DOCS_DIR / "reachable_pairs.rst"

#: The marker lines delimiting the generated region of reachable_pairs.rst.
#: They are plain reST comments, so they do not render.
BEGIN_MARKER = ".. reachable-pairs-tables:begin"
END_MARKER = ".. reachable-pairs-tables:end"


def render_tables_region(rows: list[dict], docs_dir: pathlib.Path) -> str:
    """Renders the per-category, per-graph table sections of reachable_pairs.rst.

    One section per category in :func:`site_model.category_order` order,
    titled like the category page; within a section, one subheading per
    graph (a ``:ref:`` targeting the graph's data page) followed by a
    list-table with the header Query | Reachable pairs and that graph's
    rows sorted by grammar file name (the extension makes the query class
    self-describing). A row without a computed value renders as
    ``not available``.

    Parameters
    ----------
    rows : list[dict]
        The CSV rows (see :func:`site_model.load_rows`); every row's graph
        must be listed in the docs (guaranteed by
        :func:`site_model._validation_problems` in the CLI flow).
    docs_dir : pathlib.Path
        The docs directory (for the category order and titles).

    Returns
    -------
    region : str
        The section text without the marker lines.
    """
    graph_page = {graph: page for page, graph in page_to_graph(docs_dir).items()}
    sections: list[str] = []
    for category in category_order(docs_dir):
        title = _section_title(docs_dir, category)
        cat_rows = [r for r in rows if r["category"] == category]
        lines = [title, "-" * len(title), ""]
        if not cat_rows:
            lines.append("No reachable-pair counts have been computed for this")
            lines.append("category yet.")
        else:
            by_graph: dict[str, list[dict]] = {}
            for row in cat_rows:
                by_graph.setdefault(row["graph"], []).append(row)
            for i, graph in enumerate(sorted(by_graph)):
                if i:
                    lines.append("")
                heading = f":ref:`{graph_page[graph]}`"
                lines += [heading, "~" * len(heading), ""]
                lines += [
                    ".. list-table::",
                    "   :header-rows: 1",
                    "   :align: left",
                    "",
                    "   * - Query",
                    "     - Reachable pairs",
                ]
                for row in sorted(by_graph[graph], key=lambda r: r["grammar"]):
                    value = (
                        NOT_AVAILABLE
                        if row["num_reachable_pairs"] is None
                        else str(row["num_reachable_pairs"])
                    )
                    lines += [
                        f"   * - {row['grammar']}",
                        f"     - {value}",
                    ]
        sections.append("\n".join(lines))
    return "\n\n".join(sections)


def update_reachable_pairs_page(text: str, region: str) -> tuple[str, bool]:
    """Returns text with the reachable-pairs marker region replaced.

    The content strictly between the BEGIN and END marker lines is
    replaced; the markers themselves stay in place, separated from the
    region by blank lines.

    Parameters
    ----------
    text : str
        The current source of reachable_pairs.rst.
    region : str
        The rendered sections (see :func:`render_tables_region`).

    Returns
    -------
    updated : str
        The new text.
    changed : bool
        Whether anything was replaced.

    Raises
    ------
    ValueError
        If either marker is missing or out of order.
    """
    return replace_marked_region(text, region, BEGIN_MARKER, END_MARKER)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Command-line entry point.

    Check mode (default) exits with code 1 when any rendering disagrees
    with the CSV; ``--update`` rewrites them instead.

    Returns
    -------
    status : int
        0 when everything is in sync (or was updated), 1 otherwise.
    """
    parser = argparse.ArgumentParser(
        description=(
            "Check or update the per-graph reachable-pairs tables "
            "(docs/reachable_pairs.rst) against the CSV."
        )
    )
    parser.add_argument(
        "--update",
        action="store_true",
        help="rewrite the tables from the CSV",
    )
    args = parser.parse_args(argv)

    rows = load_rows(REACHABLE_PAIRS_CSV)

    try:
        site_map = graph_to_category(DOCS_DIR)
    except ValueError as error:
        print(f"error: {error}")
        return 1

    # Validation problems block any update (all-or-nothing): a CSV row the
    # site cannot account for must be fixed in the CSV before anything is
    # rewritten.
    problems = _validation_problems(rows, site_map) + _grammar_column_problems(rows)
    if problems:
        print("\n".join(problems))
        print(f"FAILED: {len(problems)} problem(s).")
        return 1

    # Compute every update before writing anything.
    region = render_tables_region(rows, DOCS_DIR)
    page_text = REACHABLE_PAIRS_PAGE.read_text(encoding="utf-8")
    try:
        updated_page, _ = update_reachable_pairs_page(page_text, region)
    except ValueError as error:
        print(f"error: {error}")
        return 1

    if args.update:
        if updated_page != page_text:
            REACHABLE_PAIRS_PAGE.write_text(updated_page, encoding="utf-8")
            print(f"{REACHABLE_PAIRS_PAGE.relative_to(MAIN_FOLDER)}: region updated")
        print("OK: reachable-pairs tables are in sync with the CSV.")
        return 0

    problems = []
    if updated_page != page_text:
        problems.append(
            f"{REACHABLE_PAIRS_PAGE.relative_to(MAIN_FOLDER)}: the per-graph "
            "tables are out of sync with the CSV"
        )
    if problems:
        print("\n".join(problems))
        print(f"FAILED: {len(problems)} problem(s).")
        return 1
    print("OK: reachable-pairs tables are in sync with the CSV.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
