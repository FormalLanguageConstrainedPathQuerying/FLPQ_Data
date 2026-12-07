import pathlib

import pytest
from config import MAIN_FOLDER
from site_model import (
    _validation_problems,
    category_classes,
    category_order,
    category_pages,
    display_path,
    graph_pages,
    graph_to_category,
    load_rows,
    page_to_graph,
    replace_marked_region,
)

from flpq_data.dataset.data import DATASET_URL


def _make_docs(tmp_path: pathlib.Path) -> pathlib.Path:
    docs = tmp_path / "docs"
    (docs / "cfpq" / "data").mkdir(parents=True)
    # The class index toctree lists two registry categories and one
    # non-category page (filtered out of the category mappings).
    (docs / "cfpq" / "index.rst").write_text(
        ".. _cfpq_queries:\n\nCFPQ\n****\n\n"
        ".. toctree::\n   :maxdepth: 1\n\n"
        "   c_alias_analysis\n   indexed_grammars\n   rdf\n"
    )
    (docs / "cfpq" / "c_alias_analysis.rst").write_text(
        ".. _graphs_c_alias_analysis:\n\nC alias analysis\n****************\n\n"
        ".. toctree::\n\n   data/g1\n   data/g2\n"
    )
    (docs / "cfpq" / "rdf.rst").write_text(
        ".. _graphs_rdf:\n\nRDF\n***\n\n.. toctree::\n\n   data/g3\n"
    )
    for cls in ("rpq", "mcfpq"):
        (docs / cls).mkdir(exist_ok=True)
        (docs / cls / "index.rst").write_text(f".. _{cls}_queries:\n\n")
    for page, name in [("g1", "alpha"), ("g2", "beta"), ("g3", "gamma")]:
        (docs / "cfpq" / "data" / f"{page}.rst").write_text(
            f".. _{page}:\n\n{name}\n====\n\n"
            f"- `x.tar.gz <{DATASET_URL}{name}.tar.gz>`_\n"
        )
    return docs


def test_category_order_filters_non_categories(tmp_path):
    assert category_order(_make_docs(tmp_path)) == ["c_alias_analysis", "rdf"]


def test_category_classes(tmp_path):
    assert category_classes(_make_docs(tmp_path)) == {
        "c_alias_analysis": "cfpq",
        "rdf": "cfpq",
    }


def test_category_pages(tmp_path):
    assert category_pages(_make_docs(tmp_path)) == {
        ("cfpq", "c_alias_analysis"): ["g1", "g2"],
        ("cfpq", "rdf"): ["g3"],
    }


def test_page_to_graph_and_graph_to_category(tmp_path):
    docs = _make_docs(tmp_path)
    assert page_to_graph(docs) == {"g1": "alpha", "g2": "beta", "g3": "gamma"}
    assert graph_pages(docs) == {"alpha": "g1", "beta": "g2", "gamma": "g3"}
    assert graph_to_category(docs) == {
        "alpha": "c_alias_analysis",
        "beta": "c_alias_analysis",
        "gamma": "rdf",
    }


def test_graph_to_category_duplicate_raises(tmp_path):
    docs = _make_docs(tmp_path)
    # Point g3's download link at alpha: the same graph in two categories.
    (docs / "cfpq" / "data" / "g3.rst").write_text(
        f".. _g3:\n\ngamma\n=====\n\n- `x.tar.gz <{DATASET_URL}alpha.tar.gz>`_\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="listed in both"):
        graph_to_category(docs)


def test_page_to_graph_missing_link_raises(tmp_path):
    docs = _make_docs(tmp_path)
    (docs / "cfpq" / "data" / "g3.rst").write_text(
        ".. _g3:\n\ngamma\n=====\n", encoding="utf-8"
    )
    with pytest.raises(ValueError, match="no Yandex download link"):
        page_to_graph(docs)


def test_display_path(tmp_path):
    # A path under the repo root is shown relative to it (separator-agnostic
    # comparison: str(Path) is platform-native).
    rel = display_path(MAIN_FOLDER / "docs" / "x.rst")
    assert pathlib.PurePath(rel) == pathlib.PurePath("docs") / "x.rst"
    # A path outside the repo is shown as-is.
    outside = tmp_path / "x.rst"
    assert display_path(outside) == str(outside)


def test_load_rows_parses_query_class(tmp_path):
    p = tmp_path / "r.csv"
    p.write_text(
        "graph,grammar,category,query_class,num_reachable_pairs\n"
        "g1,a.cnf,c_alias_analysis,cfpq,42\n"
        "g2,r.re,rpq,rpq,\n",
        encoding="utf-8",
    )
    rows = load_rows(p)
    assert [r["query_class"] for r in rows] == ["cfpq", "rpq"]
    assert [r["num_reachable_pairs"] for r in rows] == [42, None]


def test_replace_marked_region_changed_flag():
    text = "intro\n<!--b-->\nold\n<!--e-->\noutro\n"
    updated, changed = replace_marked_region(text, "new", "<!--b-->", "<!--e-->")
    assert changed
    # Idempotent: replacing with the same region changes nothing.
    again, changed_again = replace_marked_region(updated, "new", "<!--b-->", "<!--e-->")
    assert not changed_again
    assert again == updated


def test_replace_marked_region_missing_markers():
    with pytest.raises(ValueError, match="not found"):
        replace_marked_region("no markers here\n", "x", "<!--b-->", "<!--e-->")


def test_replace_marked_region_out_of_order():
    with pytest.raises(ValueError, match="out of order"):
        replace_marked_region("<!--e-->\n<!--b-->\n", "x", "<!--b-->", "<!--e-->")


def _row(**overrides):
    row = {
        "graph": "alpha",
        "grammar": "a.cnf",
        "category": "c_alias_analysis",
        "query_class": "cfpq",
        "num_reachable_pairs": 3,
    }
    row.update(overrides)
    return row


def test_validation_problems_clean():
    assert _validation_problems([_row()], {"alpha": "c_alias_analysis"}) == []


def test_validation_problems_unknown_query_class():
    problems = _validation_problems(
        [_row(query_class="x")], {"alpha": "c_alias_analysis"}
    )
    assert any("unknown query_class" in p for p in problems)


def test_validation_problems_graph_not_listed():
    problems = _validation_problems([_row()], {})
    assert any("not listed in any docs category" in p for p in problems)


def test_validation_problems_category_mismatch():
    problems = _validation_problems([_row()], {"alpha": "rdf"})
    assert any("the docs say rdf" in p for p in problems)
