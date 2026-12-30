"""Render the per-graph Queries sections from the registry and the CSV.

Every graph page (``docs/<class>/data/<page>.rst``) carries a uniform
``Queries`` section with one row per query of the graph. Every cell of the
section is machine-derivable, so the section is rendered — between the
``graph-queries`` markers, at the end of the page after ``Edges
Statistics`` — instead of maintained by hand:

- ``Query``/``Class``/``Description``/``Representations`` — from the
  registry (``flpq_data/dataset/registry.json``; the description is the
  body of the query's section in the archive's ``queries/README.md``,
  recorded by :mod:`generate_registry`; Markdown inline-code spans in it
  are converted to reST literal text);
- ``Canonical grammar`` — a ``:ref:`` to the category page (whose
  "Canonical grammars" section documents the grammar) for CFPQ and MCFPQ
  queries, ``—`` otherwise;
- ``Reachable pairs`` — from
  ``flpq_data/dataset/reachable_pairs.csv`` (the row whose ``grammar``
  stem is the query name): the count, ``not available`` when the row
  exists with no computed value yet, ``—`` when the query has no CSV row.

Rows are in registry order (class, then name). A hand-written ``Queries``
section is removed when the region is written.

This tool keeps the rendering accurate:

- check mode (default): report every page whose region disagrees with the
  registry and the CSV and exit non-zero, so it can gate a commit;
- ``--update``: rewrite the drifted pages.

The check is offline: it reads the bundled registry and the CSV only.

Usage (from any directory)::

    python utils/graph_queries.py [--update]
"""

import argparse
import pathlib
import re
from typing import Optional, Sequence

from site_model import (
    DOCS_DIR,
    NOT_AVAILABLE,
    REACHABLE_PAIRS_CSV,
    category_pages,
    display_path,
    load_rows,
    page_to_graph,
    replace_marked_region,
)

from flpq_data.dataset.registry import GraphInfo, graph_info

__all__ = [
    "BEGIN_MARKER",
    "END_MARKER",
    "render_queries_section",
    "remove_handwritten_queries",
    "_validation_problems",
    "main",
]

#: The marker lines delimiting the generated Queries section of a graph
#: page. Plain reST comments, so they do not render.
BEGIN_MARKER = ".. graph-queries:begin"
END_MARKER = ".. graph-queries:end"

#: Sentinel for a query absent from the CSV (distinct from a present-but-
#: None count).
_MISSING = object()

#: A Markdown inline-code span (the descriptions come from the archives'
#: Markdown READMEs).
_CODE_SPAN_RE = re.compile(r"`([^`\n]+)`")


def _rest_description(description: str) -> str:
    """Returns the description as reST.

    The descriptions are the bodies of the query sections in the
    archives' Markdown READMEs, where a single-backtick span marks inline
    code. In reST a single-backtick span is interpreted text (resolved
    against the default role), so the spans are rewritten as literal
    text, which renders the same code styling.

    Parameters
    ----------
    description : str
        The registry description of a query.

    Returns
    -------
    text : str
        The description with the code spans as reST literal text.

    Examples
    --------
    >>> _rest_description("Paths over the `subClassOf` edge.")
    'Paths over the ``subClassOf`` edge.'
    """
    return _CODE_SPAN_RE.sub(r"``\1``", description)


def render_queries_section(info: GraphInfo, by_query: dict) -> str:
    """Renders the Queries section (heading + table) of one graph page.

    One row per registry query of the graph, in registry order (class,
    then name). The ``Reachable pairs`` cell is the CSV count of the row
    whose ``grammar`` stem is the query name, ``not available`` when that
    row exists with no computed value yet, or ``—`` when the query has no
    CSV row.

    Parameters
    ----------
    info : GraphInfo
        The registry record of the graph.
    by_query : dict
        (graph, query name) -> count or None (see the module docstring).

    Examples
    --------
    >>> from flpq_data.dataset.registry import GraphInfo, QueryInfo
    >>> info = GraphInfo(
    ...     "g", "c", 1, 1, 0.001, 1000, "0" * 64,
    ...     (QueryInfo("cfpq", "q1", ("cnf",), ("q1.cnf",), "desc"),),
    ... )
    >>> text = render_queries_section(info, {("g", "q1"): 7})
    >>> text.splitlines()[0]
    'Queries'
    >>> text.splitlines()[-1]
    '     - 7'

    Returns
    -------
    region : str
        The rendered section without the marker lines.
    """
    lines = [
        "Queries",
        "-------",
        "",
        ".. list-table::",
        "   :header-rows: 1",
        "",
        "   * - Query",
        "     - Class",
        "     - Description",
        "     - Representations",
        "     - Canonical grammar",
        "     - Reachable pairs",
    ]
    for query in info.queries:
        value = by_query.get((info.name, query.name), _MISSING)
        if value is _MISSING:
            count = "—"
        elif value is None:
            count = NOT_AVAILABLE
        else:
            count = str(value)
        if query.query_class in {"cfpq", "mcfpq"}:
            canonical = f":ref:`graphs_{info.category}`"
        else:
            canonical = "—"
        lines.append(f"   * - {query.name}")
        lines.append(f"     - {query.query_class}")
        lines.append(f"     - {_rest_description(query.description)}")
        lines.append(f"     - {', '.join(query.files)}")
        lines.append(f"     - {canonical}")
        lines.append(f"     - {count}")
    return "\n".join(lines)


def remove_handwritten_queries(text: str) -> tuple[str, bool]:
    """Returns text without a hand-written ``Queries`` section.

    The section is the ``Queries`` heading (underlined with ``-``) and
    its body, up to the next section heading or end of file. A Queries
    section that is not the last section of the page is an error (the
    merge must be done by hand).

    Parameters
    ----------
    text : str
        The current source of a graph page.

    Returns
    -------
    updated : str
        The page text without the section (a single trailing newline).
    changed : bool
        Whether a section was removed.

    Raises
    ------
    ValueError
        If the Queries section is not the last section of the page.
    """
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if (
            line == "Queries"
            and i + 1 < len(lines)
            and lines[i + 1].strip()
            and set(lines[i + 1].strip()) == {"-"}
        ):
            end = len(lines)
            for j in range(i + 2, len(lines) - 1):
                if (
                    lines[j].strip()
                    and lines[j + 1].strip()
                    and set(lines[j + 1].strip()) <= {"-", "=", "~", "^"}
                ):
                    end = j
                    break
            if end != len(lines):
                raise ValueError(
                    "the hand-written Queries section is not the last "
                    "section of the page"
                )
            return "\n".join(lines[:i]).rstrip("\n") + "\n", True
    return text, False


def _validation_problems(rows: list[dict], page_graph: dict[str, str]) -> list[str]:
    """Returns the registry/CSV/docs disagreements the renderer cannot account for.

    Every graph page must have a registry record; every CSV row must
    match a registry query of its graph (the ``grammar`` stem is the
    query name, or a ``<query>_<variant>`` variant of it). A registry
    query without a CSV row is not a problem: it renders ``—`` (a new
    query without a computed count yet).
    """
    problems: list[str] = []
    for page, graph in page_graph.items():
        try:
            info = graph_info(graph)
        except FileNotFoundError:
            problems.append(f"graph page {page} has no registry record")
            continue
        known = {q.name for q in info.queries}
        for row in rows:
            if row["graph"] != graph:
                continue
            stem = pathlib.PurePosixPath(row["grammar"]).stem
            if stem not in known and not any(
                stem.startswith(name + "_") for name in known
            ):
                problems.append(
                    f"CSV row {graph}/{row['grammar']} does not match any "
                    f"registry query of {graph}"
                )
    return problems


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Command-line entry point.

    Check mode (default) exits with code 1 when any Queries section
    disagrees with the registry and the CSV; ``--update`` rewrites the
    sections instead.

    Returns
    -------
    status : int
        0 when all Queries sections are in sync (or were updated), 1
        otherwise.
    """
    parser = argparse.ArgumentParser(
        description=(
            "Check or update the per-graph Queries sections "
            "(docs/<class>/data/*.rst) against the registry and the "
            "reachable-pairs CSV."
        )
    )
    parser.add_argument(
        "--update",
        action="store_true",
        help="rewrite the sections from the registry and the CSV",
    )
    args = parser.parse_args(argv)

    rows = load_rows(REACHABLE_PAIRS_CSV)

    try:
        cat_pages = category_pages(DOCS_DIR)
        page_graph = page_to_graph(DOCS_DIR)
    except ValueError as error:
        print(f"error: {error}")
        return 1

    # Keyed by (graph, query name): a variant row (``<query>_<variant>``)
    # resolves to its query, and the first row for a query wins (the CSV
    # is sorted, so the canonical file precedes its variants).
    known_names: dict[str, set[str]] = {}
    for graph in set(page_graph.values()):
        try:
            known_names[graph] = {q.name for q in graph_info(graph).queries}
        except FileNotFoundError:
            continue
    by_query: dict[tuple[str, str], str] = {}
    for row in rows:
        stem = pathlib.PurePosixPath(row["grammar"]).stem
        names = known_names.get(row["graph"], set())
        query_name = stem
        for name in sorted(names, key=len, reverse=True):
            if stem == name or stem.startswith(name + "_"):
                query_name = name
                break
        by_query.setdefault((row["graph"], query_name), row["num_reachable_pairs"])

    # Validation problems block any update (all-or-nothing, like the other
    # renderers): a record the other sources cannot account for must be
    # fixed before anything is rewritten.
    problems = _validation_problems(rows, page_graph)
    if problems:
        print("\n".join(problems))
        print(f"FAILED: {len(problems)} problem(s).")
        return 1

    updates: list[tuple[pathlib.Path, str, str]] = []
    for (cls, _category), pages in sorted(cat_pages.items()):
        for page in pages:
            path = DOCS_DIR / cls / "data" / f"{page}.rst"
            text = path.read_text(encoding="utf-8")
            region = render_queries_section(graph_info(page_graph[page]), by_query)
            if BEGIN_MARKER in text:
                # The region is machine-managed; the hand-written section
                # was already removed when the region was first written.
                try:
                    updated, _ = replace_marked_region(
                        text, region, BEGIN_MARKER, END_MARKER
                    )
                except ValueError as error:
                    print(f"error: {display_path(path)}: {error}")
                    return 1
            else:
                try:
                    text, _ = remove_handwritten_queries(text)
                except ValueError as error:
                    print(f"error: {display_path(path)}: {error}")
                    return 1
                updated = (
                    text.rstrip("\n")
                    + f"\n\n{BEGIN_MARKER}\n\n{region}\n\n{END_MARKER}\n"
                )
            updates.append((path, text, updated))

    if args.update:
        for path, text, updated in updates:
            if updated != text:
                path.write_text(updated, encoding="utf-8")
                print(f"{display_path(path)}: Queries section updated")
        print("OK: Queries sections are in sync with the registry and the CSV.")
        return 0

    problems = [
        f"{display_path(path)}: the Queries section is out of sync "
        "with the registry and the CSV"
        for path, text, updated in updates
        if updated != text
    ]
    if problems:
        print("\n".join(problems))
        print(f"FAILED: {len(problems)} problem(s).")
        return 1
    print(
        f"OK: {len(updates)} Queries section(s) in sync with the registry and the CSV."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
