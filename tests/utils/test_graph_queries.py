import pathlib

import graph_queries
import pytest
from graph_queries import (
    BEGIN_MARKER,
    END_MARKER,
    remove_handwritten_queries,
    render_queries_section,
)

from flpq_data.dataset.data import DATASET_URL
from flpq_data.dataset.registry import GraphInfo, QueryInfo


def _q(cls: str, name: str, reps: tuple, desc: str) -> QueryInfo:
    return QueryInfo(
        query_class=cls,
        name=name,
        representations=reps,
        files=tuple(f"{name}.{rep}" for rep in reps),
        description=desc,
    )


def _info(name: str, category: str, queries: tuple) -> GraphInfo:
    return GraphInfo(
        name=name,
        category=category,
        num_nodes=1,
        num_edges=1,
        size_mb=0.001,
        size_bytes=1000,
        sha256="0" * 64,
        queries=queries,
    )


def _row(graph, grammar, category, query_class, count):
    return {
        "graph": graph,
        "grammar": grammar,
        "category": category,
        "query_class": query_class,
        "num_reachable_pairs": count,
    }


def test_render_queries_section():
    info = _info(
        "alpha",
        "c_alias_analysis",
        (
            _q("cfpq", "c_alias", ("cnf", "rsm"), "Alias analysis."),
            _q("rpq", "1", ("re",), "Friend paths."),
        ),
    )
    by_query = {("alpha", "c_alias"): 42, ("alpha", "1"): None}
    lines = render_queries_section(info, by_query).splitlines()

    assert lines[0] == "Queries"
    assert lines[1] == "-------"
    assert lines[6:12] == [
        "   * - Query",
        "     - Class",
        "     - Description",
        "     - Representations",
        "     - Canonical grammar",
        "     - Reachable pairs",
    ]
    # The cfpq row: the canonical-grammar ref, the comma-joined
    # representation files, and the count.
    i = lines.index("   * - c_alias")
    assert lines[i + 1 : i + 6] == [
        "     - cfpq",
        "     - Alias analysis.",
        "     - c_alias.cnf, c_alias.rsm",
        "     - :ref:`graphs_c_alias_analysis`",
        "     - 42",
    ]
    # The rpq row: no canonical grammar; a present-but-empty count renders
    # "not available".
    j = lines.index("   * - 1")
    assert lines[j + 1 : j + 6] == [
        "     - rpq",
        "     - Friend paths.",
        "     - 1.re",
        "     - —",
        "     - not available",
    ]


def test_render_queries_section_mcfpq_canonical_grammar():
    info = _info(
        "alpha",
        "taint_analysis_interleaved_dyck",
        (_q("mcfpq", "g1_plus", ("mcfg",), "Interleaved Dyck."),),
    )
    lines = render_queries_section(info, {("alpha", "g1_plus"): 42}).splitlines()
    i = lines.index("   * - g1_plus")
    assert lines[i + 1 : i + 6] == [
        "     - mcfpq",
        "     - Interleaved Dyck.",
        "     - g1_plus.mcfg",
        "     - :ref:`graphs_taint_analysis_interleaved_dyck`",
        "     - 42",
    ]


def test_render_queries_section_escapes_markdown_code_spans():
    info = _info(
        "alpha",
        "c_alias_analysis",
        (_q("cfpq", "q", ("cnf",), "Paths over the `subClassOf` edge."),),
    )
    lines = render_queries_section(info, {}).splitlines()
    # The Markdown span becomes reST literal text (single backticks would
    # be interpreted text, resolved against the default role).
    assert "     - Paths over the ``subClassOf`` edge." in lines


def test_render_queries_section_no_csv_row():
    info = _info("alpha", "c_alias_analysis", (_q("cfpq", "q", ("cnf",), "d."),))
    text = render_queries_section(info, {})
    assert text.splitlines()[-1] == "     - —"


def test_remove_handwritten_queries():
    text = (
        "alpha\n=====\n\nInfo\n----\n\n.. list-table::\n\n"
        "Edges Statistics\n----------------\n\n.. list-table::\n\n"
        "Queries\n-------\n\n.. list-table::\n\n   * - Query\n     - Language\n"
    )
    updated, changed = remove_handwritten_queries(text)
    assert changed
    assert "Queries" not in updated
    assert updated.endswith("Edges Statistics\n----------------\n\n.. list-table::\n")


def test_remove_handwritten_queries_absent():
    text = "alpha\n=====\n\nInfo\n----\n"
    updated, changed = remove_handwritten_queries(text)
    assert not changed
    assert updated == text


def test_remove_handwritten_queries_not_last_section_raises():
    text = (
        "alpha\n=====\n\nQueries\n-------\n\n.. list-table::\n\n"
        "Info\n----\n\n.. list-table::\n"
    )
    with pytest.raises(ValueError, match="not the last section"):
        remove_handwritten_queries(text)


def _make_docs(tmp_path: pathlib.Path) -> pathlib.Path:
    docs = tmp_path / "docs"
    (docs / "cfpq" / "data").mkdir(parents=True)
    (docs / "cfpq" / "index.rst").write_text(
        ".. _cfpq_queries:\n\nCFPQ\n****\n\n.. toctree::\n\n   c_alias_analysis\n"
    )
    (docs / "cfpq" / "c_alias_analysis.rst").write_text(
        ".. _graphs_c_alias_analysis:\n\nC alias analysis\n****************\n\n"
        ".. toctree::\n\n   data/g1\n   data/g2\n"
    )
    for cls in ("rpq", "mcfpq"):
        (docs / cls).mkdir()
        (docs / cls / "index.rst").write_text(f".. _{cls}_queries:\n\n")
    for page, name in [("g1", "alpha"), ("g2", "beta")]:
        (docs / "cfpq" / "data" / f"{page}.rst").write_text(
            f".. _{page}:\n\n{name}\n====\n\n"
            f"- `x.tar.gz <{DATASET_URL}{name}.tar.gz>`_\n\n"
            f"Edges Statistics\n----------------\n\n.. list-table::\n\n"
            f"   * - d\n     - 1\n"
        )
    return docs


def _make_csv(tmp_path: pathlib.Path) -> pathlib.Path:
    csv = tmp_path / "reachable_pairs.csv"
    csv.write_text(
        "graph,grammar,category,query_class,num_reachable_pairs\n"
        "alpha,c_alias.cnf,c_alias_analysis,cfpq,3\n"
        "beta,c_alias.cnf,c_alias_analysis,cfpq,4\n",
        encoding="utf-8",
    )
    return csv


def _patch_registry(monkeypatch) -> None:
    monkeypatch.setattr(
        graph_queries,
        "graph_info",
        lambda name: _info(
            name,
            "c_alias_analysis",
            (_q("cfpq", "c_alias", ("cnf",), "Alias analysis."),),
        ),
    )


def test_main_check_update_check(tmp_path, monkeypatch, capsys):
    docs = _make_docs(tmp_path)
    monkeypatch.setattr(graph_queries, "DOCS_DIR", docs)
    monkeypatch.setattr(graph_queries, "REACHABLE_PAIRS_CSV", _make_csv(tmp_path))
    _patch_registry(monkeypatch)

    page = docs / "cfpq" / "data" / "g1.rst"

    # Out of sync (no region yet) -> exit 1.
    assert graph_queries.main([]) == 1
    assert "out of sync" in capsys.readouterr().out

    # --update writes the region at the end of the page.
    assert graph_queries.main(["--update"]) == 0
    text = page.read_text(encoding="utf-8")
    assert BEGIN_MARKER in text and END_MARKER in text
    assert ":ref:`graphs_c_alias_analysis`" in text
    assert "     - 3" in text
    # The region is the last thing on the page.
    assert text.index(BEGIN_MARKER) > text.index("Edges Statistics")
    capsys.readouterr()

    # Now in sync (the marker round-trip is stable).
    assert graph_queries.main([]) == 0
    assert "in sync" in capsys.readouterr().out


def test_main_replaces_handwritten_queries(tmp_path, monkeypatch, capsys):
    docs = _make_docs(tmp_path)
    page = docs / "cfpq" / "data" / "g1.rst"
    page.write_text(
        page.read_text(encoding="utf-8")
        + "Queries\n-------\n\n.. list-table::\n\n   * - Query\n     - Language\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(graph_queries, "DOCS_DIR", docs)
    monkeypatch.setattr(graph_queries, "REACHABLE_PAIRS_CSV", _make_csv(tmp_path))
    _patch_registry(monkeypatch)

    assert graph_queries.main(["--update"]) == 0
    text = page.read_text(encoding="utf-8")
    # The hand-written section is gone; the rendered region is in its place.
    assert "Language" not in text
    assert text.count(BEGIN_MARKER) == 1
    assert "     - 3" in text
    capsys.readouterr()
    assert graph_queries.main([]) == 0


def test_main_handwritten_queries_not_last_section(tmp_path, monkeypatch, capsys):
    docs = _make_docs(tmp_path)
    # A hand-written Queries section followed by another section: the merge
    # must be done by hand, and the tool reports it instead of crashing.
    page = docs / "cfpq" / "data" / "g1.rst"
    page.write_text(
        ".. _g1:\n\nalpha\n====\n\n"
        f"- `x.tar.gz <{DATASET_URL}alpha.tar.gz>`_\n\n"
        "Queries\n-------\n\n.. list-table::\n\n   * - Query\n     - Language\n\n"
        "Edges Statistics\n----------------\n\n.. list-table::\n\n   * - d\n     - 1\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(graph_queries, "DOCS_DIR", docs)
    monkeypatch.setattr(graph_queries, "REACHABLE_PAIRS_CSV", _make_csv(tmp_path))
    _patch_registry(monkeypatch)

    assert graph_queries.main([]) == 1
    assert "not the last section" in capsys.readouterr().out


def test_main_page_without_registry_record(tmp_path, monkeypatch, capsys):
    docs = _make_docs(tmp_path)

    def _missing(name):
        raise FileNotFoundError(f"No graph with {name=} found")

    monkeypatch.setattr(graph_queries, "DOCS_DIR", docs)
    monkeypatch.setattr(graph_queries, "REACHABLE_PAIRS_CSV", _make_csv(tmp_path))
    monkeypatch.setattr(graph_queries, "graph_info", _missing)

    assert graph_queries.main([]) == 1
    assert "no registry record" in capsys.readouterr().out


def test_main_orphan_csv_row_is_reported(tmp_path, monkeypatch, capsys):
    docs = _make_docs(tmp_path)
    csv = _make_csv(tmp_path)
    csv.write_text(
        csv.read_text(encoding="utf-8") + "alpha,ghost.cnf,c_alias_analysis,cfpq,1\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(graph_queries, "DOCS_DIR", docs)
    monkeypatch.setattr(graph_queries, "REACHABLE_PAIRS_CSV", csv)
    _patch_registry(monkeypatch)

    assert graph_queries.main([]) == 1
    assert "does not match any registry query" in capsys.readouterr().out


def test_check_mode_on_the_real_repo_is_in_sync():
    # Offline gate: every Queries section matches the registry and the CSV.
    assert graph_queries.main([]) == 0
