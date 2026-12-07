"""The shared model of the docs site: classes, categories, and graph pages.

The site is organized by query class (``docs/<class>/index.rst``), each
class page listing its categories (``docs/<class>/<category>.rst``), each
category page listing its graph data pages (``docs/<class>/data/<page>.rst``).
Storage is one self-contained archive per graph; the class partition is
presentation-only.

The model is derived from the site itself: a toctree entry of a class index
page is a category iff it is a registry category name (this excludes
non-category pages such as ``indexed_grammars``); a category page's toctree
lists its data pages (``data/`` entries); and the archive name in a data
page's download URL is the graph name (page titles are not reliable, e.g.
``xz_field_sensitive_alias.rst`` is titled "xz").

The rendering tools (``graph_tables.py``, ``graph_queries.py``,
``reachable_pairs_tables.py``, ``applicable_graphs.py``) build on this
model; none of them re-derives the layout.

Usage: import from the tools, e.g.::

    from site_model import DOCS_DIR, category_order, graph_to_category
"""

import csv
import pathlib
import re

from config import MAIN_FOLDER

from flpq_data.dataset.registry import categories as registry_categories
from flpq_data.tools.check_archive_structure import QUERY_CLASSES

__all__ = [
    "CLASS_ORDER",
    "CLASS_PAGES",
    "DOCS_DIR",
    "NOT_AVAILABLE",
    "REACHABLE_PAIRS_CSV",
    "category_classes",
    "category_order",
    "category_page_path",
    "category_pages",
    "class_pages",
    "display_path",
    "graph_pages",
    "graph_to_category",
    "load_rows",
    "page_to_graph",
    "replace_marked_region",
    "toctree_entries",
    "_section_title",
    "_validation_problems",
]

DOCS_DIR = MAIN_FOLDER / "docs"
REACHABLE_PAIRS_CSV = MAIN_FOLDER / "flpq_data" / "dataset" / "reachable_pairs.csv"

#: The query classes in site order (the order of the class index pages).
CLASS_ORDER = ("cfpq", "rpq", "mcfpq")


def class_pages(docs_dir: pathlib.Path) -> dict[str, pathlib.Path]:
    """Maps each query class to its index page under docs_dir."""
    return {cls: docs_dir / cls / "index.rst" for cls in CLASS_ORDER}


#: Query class -> the class index page (of the repo's docs).
CLASS_PAGES: dict[str, pathlib.Path] = class_pages(DOCS_DIR)

#: The cell text for a (graph, grammar) pair that is in the CSV but has no
#: computed value yet.
NOT_AVAILABLE = "not available"

_URL_RE = re.compile(
    r"https://cfpq-data\.storage\.yandexcloud\.net/"
    r"\d+\.\d+\.\d+/graph/([^.]+)\.tar\.gz"
)


def display_path(path: pathlib.Path) -> str:
    """A short display path when possible, the full path otherwise.

    Paths under the repo root are shown relative to it; anything else
    (e.g. a test fixture in a temp dir) is shown as-is.
    """
    try:
        return str(path.relative_to(MAIN_FOLDER))
    except ValueError:
        return str(path)


def toctree_entries(path: pathlib.Path) -> list[str]:
    """Returns the entries of the first toctree in path, in order.

    Options (``:maxdepth:``, ``:hidden:``) are skipped; the toctree ends at
    the first non-blank line at column 0 or at end of file.

    Parameters
    ----------
    path : pathlib.Path
        A reStructuredText docs page.

    Examples
    --------
    >>> import pathlib, tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     p = pathlib.Path(tmp) / "t.rst"
    ...     n = p.write_text(
    ...         ".. toctree::\\n   :hidden:\\n\\n"
    ...         "   data/a\\n   data/b\\n\\nNext section\\n"
    ...     )
    ...     toctree_entries(p)
    ['data/a', 'data/b']
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    entries: list[str] = []
    in_toc = False
    for line in lines:
        if line.strip() == ".. toctree::":
            in_toc = True
            continue
        if in_toc:
            if line.strip() and line[0] not in " \t":
                break
            entry = line.strip()
            if entry and not entry.startswith(":"):
                entries.append(entry)
    return entries


def _registry_category_names() -> set[str]:
    """The category names of the bundled registry."""
    return set(registry_categories())


def category_order(docs_dir: pathlib.Path) -> list[str]:
    """Returns the ordered category stems of the site.

    The toctree entries of the class index pages in :data:`CLASS_ORDER`
    order, filtered to the registry category names (a toctree entry is a
    category iff the registry knows it — this excludes non-category pages
    such as ``indexed_grammars``).
    """
    names = _registry_category_names()
    order: list[str] = []
    for cls in CLASS_ORDER:
        for entry in toctree_entries(class_pages(docs_dir)[cls]):
            if entry in names:
                order.append(entry)
    return order


def category_classes(docs_dir: pathlib.Path) -> dict[str, str]:
    """Maps each category to the query class whose index page lists it."""
    names = _registry_category_names()
    mapping: dict[str, str] = {}
    for cls in CLASS_ORDER:
        for entry in toctree_entries(class_pages(docs_dir)[cls]):
            if entry in names:
                mapping[entry] = cls
    return mapping


def category_page_path(docs_dir: pathlib.Path, category: str) -> pathlib.Path:
    """The docs page of a category (under its class)."""
    return docs_dir / category_classes(docs_dir)[category] / f"{category}.rst"


def category_pages(docs_dir: pathlib.Path) -> dict[tuple[str, str], list[str]]:
    """Maps each (class, category) to the ordered data-page stems of its toctree."""
    names = _registry_category_names()
    pages: dict[tuple[str, str], list[str]] = {}
    for cls in CLASS_ORDER:
        for category in toctree_entries(class_pages(docs_dir)[cls]):
            if category not in names:
                continue
            entries = toctree_entries(docs_dir / cls / f"{category}.rst")
            pages[(cls, category)] = [
                e[len("data/") :] for e in entries if e.startswith("data/")
            ]
    return pages


def page_to_graph(docs_dir: pathlib.Path) -> dict[str, str]:
    """Maps every data-page stem to its graph name.

    The graph name is the archive name in the page's Yandex download URL;
    page titles are not reliable (e.g. ``xz_field_sensitive_alias.rst`` is
    titled "xz").

    Raises
    ------
    ValueError
        If a data page has no Yandex download link.
    """
    mapping: dict[str, str] = {}
    for (cls, _), pages in category_pages(docs_dir).items():
        for page in pages:
            text = (docs_dir / cls / "data" / f"{page}.rst").read_text(encoding="utf-8")
            match = _URL_RE.search(text)
            if match is None:
                raise ValueError(f"no Yandex download link in {cls}/data/{page}.rst")
            mapping[page] = match.group(1)
    return mapping


def graph_pages(docs_dir: pathlib.Path) -> dict[str, str]:
    """Maps every graph name to its shared docs page stem.

    The inverse of :func:`page_to_graph`.

    Parameters
    ----------
    docs_dir : pathlib.Path
        The docs directory.

    Returns
    -------
    mapping : dict[str, str]
        Graph name -> data-page stem.
    """
    return {graph: page for page, graph in page_to_graph(docs_dir).items()}


def graph_to_category(docs_dir: pathlib.Path) -> dict[str, str]:
    """Maps every graph name to its category (derived from the site).

    Raises
    ------
    ValueError
        If a graph is listed in two categories.
    """
    page_graph = page_to_graph(docs_dir)
    mapping: dict[str, str] = {}
    for (_, category), pages in category_pages(docs_dir).items():
        for page in pages:
            name = page_graph[page]
            if name in mapping:
                raise ValueError(
                    f"graph {name} is listed in both {mapping[name]} and {category}"
                )
            mapping[name] = category
    return mapping


def load_rows(csv_path: pathlib.Path) -> list[dict]:
    """Returns the CSV rows with ``num_reachable_pairs`` as int or None.

    Parameters
    ----------
    csv_path : pathlib.Path
        The reachable_pairs.csv file.

    Examples
    --------
    >>> import pathlib, tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     p = pathlib.Path(tmp) / "r.csv"
    ...     n = p.write_text(
    ...         "graph,grammar,category,query_class,num_reachable_pairs\\n"
    ...         "g1,c_alias.cnf,c_alias_analysis,cfpq,42\\n"
    ...         "g2,c_alias.cnf,c_alias_analysis,cfpq,\\n"
    ...     )
    ...     rows = load_rows(p)
    ...     [r["num_reachable_pairs"] for r in rows]
    [42, None]
    """
    rows: list[dict] = []
    with csv_path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            val = row["num_reachable_pairs"]
            rows.append(
                {
                    "graph": row["graph"],
                    "grammar": row["grammar"],
                    "category": row["category"],
                    "query_class": row["query_class"],
                    "num_reachable_pairs": int(val) if val else None,
                }
            )
    return rows


def _section_title(docs_dir: pathlib.Path, category: str) -> str:
    """Returns the title line of a category page."""
    lines = (
        category_page_path(docs_dir, category).read_text(encoding="utf-8").splitlines()
    )
    return lines[2].strip()


def replace_marked_region(
    text: str, region: str, begin_marker: str, end_marker: str
) -> tuple[str, bool]:
    """Returns text with the region between two marker lines replaced.

    The content strictly between the BEGIN and END marker lines is
    replaced; the markers themselves stay in place, separated from the
    region by blank lines. This is the generic helper behind every
    marker-delimited rendering tool.

    Parameters
    ----------
    text : str
        The current source text.
    region : str
        The rendered region.
    begin_marker : str
        The line that opens the replaced region.
    end_marker : str
        The line that closes the replaced region.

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

    Examples
    --------
    >>> text = "intro\\n<!--b-->\\nold\\n<!--e-->\\noutro\\n"
    >>> replace_marked_region(text, "new", "<!--b-->", "<!--e-->")[0].splitlines()
    ['intro', '<!--b-->', '', 'new', '', '<!--e-->', 'outro']
    """
    lines = text.splitlines()

    def marker_index(marker: str) -> int:
        for i, line in enumerate(lines):
            if line.strip() == marker:
                return i
        raise ValueError(f"markers {begin_marker!r}/{end_marker!r} not found")

    begin = marker_index(begin_marker)
    end = marker_index(end_marker)
    if begin > end:
        raise ValueError("markers are out of order")
    new_lines = lines[: begin + 1] + [""] + region.splitlines() + [""] + lines[end:]
    updated = "\n".join(new_lines)
    if text.endswith("\n"):
        updated += "\n"
    return updated, updated != text


def _validation_problems(rows: list[dict], site_map: dict[str, str]) -> list[str]:
    """Returns the CSV rows the site cannot account for.

    Every row must have a known ``query_class`` and a graph that the docs
    list in the row's category. (The count-column coverage of the CFPQ rows
    is a concern of the category graph tables and is checked by
    ``graph_tables._grammar_column_problems``.)
    """
    problems: list[str] = []
    for row in rows:
        if row["query_class"] not in QUERY_CLASSES:
            problems.append(
                f"CSV row {row['graph']}/{row['grammar']} has unknown "
                f"query_class {row['query_class']!r} "
                f"(expected one of {sorted(QUERY_CLASSES)})"
            )
        expected = site_map.get(row["graph"])
        if expected is None:
            problems.append(
                f"CSV graph {row['graph']} is not listed in any docs category"
            )
        elif expected != row["category"]:
            problems.append(
                f"CSV says {row['graph']} is in {row['category']}, "
                f"the docs say {expected}"
            )
    return problems
