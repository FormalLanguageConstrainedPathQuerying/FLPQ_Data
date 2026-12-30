import io
import pathlib
import tarfile

import pytest
from generate_registry import (
    _sha256,
    archive_record,
    build_record,
    build_registry,
    write_registry,
)


class _FakeResponse:
    """Minimal stand-in for ``requests.Response`` for the download tests."""

    def __init__(self, content: bytes) -> None:
        self.raw = io.BytesIO(content)

    def raise_for_status(self) -> None:
        pass

    def __enter__(self) -> "_FakeResponse":
        return self

    def __exit__(self, *args: object) -> None:
        pass


MTX = "%%MatrixMarket matrix coordinate pattern general\n%%GraphBLAS type bool\n"


README = (
    "# Queries\n"
    "\n"
    "## cfpq/q1\n"
    "\n"
    "- The first query.\n"
    "\n"
    "## cfpq/q2\n"
    "\n"
    "The second query.\n"
    "\n"
    "## rpq/r1\n"
    "\n"
    "- The third query.\n"
)


def _make_archive(root: pathlib.Path) -> None:
    """Builds a synthetic unpacked archive under root."""
    (root / "graph").mkdir(parents=True)
    (root / "graph" / "a.mtx").write_text(MTX + "3 3 2\n0 1\n1 2\n")
    (root / "graph" / "b.mtx").write_text(MTX + "3 3 1\n2 0\n")
    for query, files in {
        "cfpq/q1": ["q1.cnf", "q1.rsm", "results.mtx"],
        "cfpq/q2": ["q2.cnf", "results.mtx"],
        "rpq/r1": ["r1.re", "results.mtx"],
    }.items():
        (root / "queries" / query).mkdir(parents=True)
        for name in files:
            (root / "queries" / query / name).write_text("")
    (root / "queries" / "README.md").write_text(README)


def test_sha256(tmp_path):
    p = tmp_path / "f"
    p.write_bytes(b"abc")
    assert _sha256(p) == (
        "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )


def test_archive_record(tmp_path):
    root = tmp_path / "g"
    _make_archive(root)
    record = archive_record(root)
    assert record["num_nodes"] == 3
    assert record["num_edges"] == 3
    assert record["queries"] == [
        {
            "class": "cfpq",
            "name": "q1",
            "representations": ["cnf", "rsm"],
            "files": ["q1.cnf", "q1.rsm"],
            "description": "The first query.",
        },
        {
            "class": "cfpq",
            "name": "q2",
            "representations": ["cnf"],
            "files": ["q2.cnf"],
            "description": "The second query.",
        },
        {
            "class": "rpq",
            "name": "r1",
            "representations": ["re"],
            "files": ["r1.re"],
            "description": "The third query.",
        },
    ]


def test_archive_record_dedupes_representations(tmp_path):
    root = tmp_path / "g"
    _make_archive(root)
    # A second .cnf in the query dir (the optimized-variant grammar of the
    # c_alias/java_points_to archives) must not duplicate the format.
    (root / "queries" / "cfpq" / "q1" / "q1_optimized.cnf").write_text("")
    record = archive_record(root)
    q1 = next(q for q in record["queries"] if q["name"] == "q1")
    assert q1["representations"] == ["cnf", "rsm"]
    assert q1["files"] == ["q1.cnf", "q1.rsm", "q1_optimized.cnf"]


def test_archive_record_description_joins_lines(tmp_path):
    root = tmp_path / "g"
    _make_archive(root)
    (root / "queries" / "README.md").write_text(
        "# Queries\n\n## cfpq/q1\n\n- First part.\n- Second part.\n\n"
        "## cfpq/q2\n\nPlain line.\n\n## rpq/r1\n\n- The third query.\n"
    )
    record = archive_record(root)
    q1 = next(q for q in record["queries"] if q["name"] == "q1")
    assert q1["description"] == "First part. Second part."


@pytest.mark.parametrize(
    ("readme", "message"),
    [
        (None, "missing queries README"),
        (
            "# Queries\n\n## cfpq/q2\n\n- x.\n\n## rpq/r1\n\n- x.\n",
            "no section for cfpq/q1",
        ),
        (
            "# Queries\n\n## cfpq/q1\n\n## cfpq/q2\n\n- x.\n\n## rpq/r1\n\n- x.\n",
            "no description",
        ),
    ],
)
def test_archive_record_bad_readme(tmp_path, readme, message):
    root = tmp_path / "g"
    _make_archive(root)
    if readme is not None:
        (root / "queries" / "README.md").write_text(readme)
    else:
        (root / "queries" / "README.md").unlink()
    with pytest.raises(ValueError, match=message):
        archive_record(root)


def test_archive_record_mixed_dimensions(tmp_path):
    root = tmp_path / "g"
    (root / "graph").mkdir(parents=True)
    (root / "graph" / "a.mtx").write_text(MTX + "3 3 1\n0 1\n")
    (root / "graph" / "b.mtx").write_text(MTX + "2 2 1\n0 1\n")
    with pytest.raises(ValueError, match="same dimensions"):
        archive_record(root)


def test_archive_record_without_queries_dir(tmp_path):
    root = tmp_path / "g"
    (root / "graph").mkdir(parents=True)
    (root / "graph" / "a.mtx").write_text(MTX + "2 2 1\n0 1\n")
    record = archive_record(root)
    assert record["num_nodes"] == 2
    assert record["num_edges"] == 1
    assert record["queries"] == []


def test_write_registry(tmp_path):
    p = tmp_path / "registry.json"
    write_registry({"version": "6.0.0", "graphs": {}}, p)
    assert p.read_text() == '{\n  "version": "6.0.0",\n  "graphs": {}\n}\n'


def _rows(graph_categories: list[tuple[str, str]]) -> list[dict]:
    return [
        {
            "graph": graph,
            "grammar": "g.cnf",
            "category": category,
            "query_class": "cfpq",
            "num_reachable_pairs": 1,
        }
        for graph, category in graph_categories
    ]


def test_build_registry_success(monkeypatch, tmp_path):
    import generate_registry

    monkeypatch.setattr(
        generate_registry, "load_rows", lambda path: _rows([("g2", "c2"), ("g1", "c1")])
    )

    def fake_build_record(name, url, workdir):
        assert url.endswith(f"{name}.tar.gz")
        return {
            "num_nodes": 1,
            "num_edges": 0,
            "size_mb": 0.001,
            "size_bytes": 1000,
            "sha256": "x" * 64,
            "queries": [],
        }

    monkeypatch.setattr(generate_registry, "build_record", fake_build_record)
    registry = build_registry(tmp_path)
    assert registry["version"] == generate_registry.DATASET_VERSION
    assert list(registry["graphs"]) == ["g1", "g2"]
    assert registry["graphs"]["g1"]["category"] == "c1"
    assert registry["graphs"]["g2"]["category"] == "c2"
    assert registry["graphs"]["g1"]["size_bytes"] == 1000


def test_build_registry_category_conflict(monkeypatch, tmp_path):
    import generate_registry

    monkeypatch.setattr(
        generate_registry,
        "load_rows",
        lambda path: _rows([("g1", "c1"), ("g1", "c2")]),
    )
    with pytest.raises(ValueError, match="conflicting categories"):
        build_registry(tmp_path)


def test_build_registry_resumes_from_cache(monkeypatch, tmp_path):
    import generate_registry

    monkeypatch.setattr(
        generate_registry, "load_rows", lambda path: _rows([("g1", "c1"), ("g2", "c2")])
    )
    cache = tmp_path / "cache.json"
    calls = []

    def fake_build_record(name, url, workdir):
        calls.append(name)
        return {
            "num_nodes": 1,
            "num_edges": 0,
            "size_mb": 0.001,
            "size_bytes": 1000,
            "sha256": "x" * 64,
            "queries": [],
        }

    monkeypatch.setattr(generate_registry, "build_record", fake_build_record)
    build_registry(tmp_path, cache_path=cache)
    assert calls == ["g1", "g2"]

    def boom(name, url, workdir):
        raise RuntimeError("must not be called")

    monkeypatch.setattr(generate_registry, "build_record", boom)
    registry = build_registry(tmp_path, cache_path=cache)
    assert list(registry["graphs"]) == ["g1", "g2"]


def test_build_registry_all_or_nothing(monkeypatch, tmp_path):
    import generate_registry

    monkeypatch.setattr(
        generate_registry, "load_rows", lambda path: _rows([("g1", "c1"), ("g2", "c2")])
    )

    def fake_build_record(name, url, workdir):
        if name == "g2":
            raise RuntimeError("boom")
        return {
            "num_nodes": 1,
            "num_edges": 0,
            "size_mb": 0.001,
            "size_bytes": 1000,
            "sha256": "x" * 64,
            "queries": [],
        }

    monkeypatch.setattr(generate_registry, "build_record", fake_build_record)
    with pytest.raises(RuntimeError, match="g2: boom"):
        build_registry(tmp_path)


def _tarball_bytes(root: pathlib.Path) -> bytes:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as tarball:
        tarball.add(root, arcname=root.name)
    return buffer.getvalue()


def test_build_record_streams_queries_and_headers(monkeypatch, tmp_path):
    import generate_registry

    root = tmp_path / "g"
    _make_archive(root)
    payload = _tarball_bytes(root)

    def fake_get(url, stream=None, timeout=None):
        assert timeout == (30.0, 60.0)
        return _FakeResponse(payload)

    monkeypatch.setattr(generate_registry.requests, "get", fake_get)
    record = build_record("g", "https://example.com/g.tar.gz", tmp_path)
    assert record["num_nodes"] == 3
    assert record["num_edges"] == 3
    assert record["size_bytes"] == len(payload)
    assert record["sha256"] == _sha256_bytes(payload)
    assert record["queries"][0]["files"] == ["q1.cnf", "q1.rsm"]
    # The graph bodies are never materialized: only the workdir is left.
    assert list(tmp_path.iterdir()) == [root]


def _sha256_bytes(data: bytes) -> str:
    import hashlib

    return hashlib.sha256(data).hexdigest()


def test_build_record_ignores_results_mtx_body(monkeypatch, tmp_path):
    import generate_registry

    root = tmp_path / "g"
    _make_archive(root)
    # A results.mtx body archive_record never reads: only its header
    # matters, and the streaming extraction must not materialize it.
    (root / "queries" / "cfpq" / "q1" / "results.mtx").write_text(
        MTX + "3 3 2\n" + "0 1\n" * 100_000
    )
    payload = _tarball_bytes(root)

    def fake_get(url, stream=None, timeout=None):
        return _FakeResponse(payload)

    monkeypatch.setattr(generate_registry.requests, "get", fake_get)
    record = build_record("g", "https://example.com/g.tar.gz", tmp_path)
    assert record["num_nodes"] == 3
    assert record["num_edges"] == 3
    assert record["queries"][0]["files"] == ["q1.cnf", "q1.rsm"]


def test_build_record_retries_once(monkeypatch, tmp_path):
    import generate_registry

    root = tmp_path / "g"
    _make_archive(root)
    payload = _tarball_bytes(root)
    calls = []

    def fake_get(url, stream=None, timeout=None):
        calls.append(url)
        if len(calls) == 1:
            raise ConnectionError("stalled")
        return _FakeResponse(payload)

    monkeypatch.setattr(generate_registry.requests, "get", fake_get)
    record = build_record("g", "https://example.com/g.tar.gz", tmp_path)
    assert record["num_nodes"] == 3
    assert len(calls) == 2


def test_build_record_failure_raises(monkeypatch, tmp_path):
    import generate_registry

    def fake_get(url, stream=None, timeout=None):
        raise ConnectionError("stalled")

    monkeypatch.setattr(generate_registry.requests, "get", fake_get)
    with pytest.raises(RuntimeError, match="download of .* failed"):
        build_record("g", "https://example.com/g.tar.gz", tmp_path)
