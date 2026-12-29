import pytest

import flpq_data
from flpq_data.graphs.readwrite.dot import (
    iter_edges_from_dot,
    iter_edges_from_dot_text,
    iter_normalized_edges,
    mtx_dir_from_dot,
    normalize_taint_label,
)

_DOT_LINES = [
    "digraph G {",
    '  4134 -> 4139 [label="op--0"]',
    "  // comment",
    '  4139 -> 4134 [label="cp--0"]',
    '  4134 -> 4139 [label="op--0"]',
    '  4139 -> 9000 [label="ob--2"]',
    '  9000 -> 4134 [label="cb--2"]',
    "}",
]


def test_iter_edges_from_dot_text():
    assert list(iter_edges_from_dot_text(_DOT_LINES)) == [
        ("4134", "op--0", "4139"),
        ("4139", "cp--0", "4134"),
        ("4134", "op--0", "4139"),
        ("4139", "ob--2", "9000"),
        ("9000", "cb--2", "4134"),
    ]


def test_iter_edges_from_dot(tmp_path):
    p = tmp_path / "g.dot"
    p.write_text("\n".join(_DOT_LINES) + "\n")
    assert list(iter_edges_from_dot(p)) == list(iter_edges_from_dot_text(_DOT_LINES))


@pytest.mark.parametrize(
    "label, expected",
    [
        ("op--0", "op_0"),
        ("cp--10", "cp_10"),
        ("ob--3", "ob_3"),
        ("cb--77", "cb_77"),
    ],
)
def test_normalize_taint_label(label, expected):
    assert normalize_taint_label(label) == expected


@pytest.mark.parametrize("label", ["op_0", "op--", "foo--0", "op--x"])
def test_normalize_taint_label_invalid(label):
    with pytest.raises(ValueError, match="Unexpected taint label"):
        normalize_taint_label(label)


def test_iter_normalized_edges_remap_rename_dedup():
    node_map = {}
    result = list(iter_normalized_edges(iter_edges_from_dot_text(_DOT_LINES), node_map))
    assert result == [
        (0, "op_0", 1),
        (1, "cp_0", 0),
        (1, "ob_2", 2),
        (2, "cb_2", 0),
    ]
    assert node_map == {"4134": 0, "4139": 1, "9000": 2}


def test_iter_normalized_edges_reuses_existing_node_map():
    node_map = {"4134": 0, "4139": 1, "9000": 2}
    result = list(iter_normalized_edges(iter_edges_from_dot_text(_DOT_LINES), node_map))
    assert (0, "op_0", 1) in result
    assert node_map == {"4134": 0, "4139": 1, "9000": 2}


def test_mtx_dir_from_dot(tmp_path):
    p = tmp_path / "g.dot"
    p.write_text("\n".join(_DOT_LINES) + "\n")
    node_map = {}
    out, returned = mtx_dir_from_dot(p, tmp_path / "graph", node_map=node_map)
    assert returned is node_map
    assert node_map == {"4134": 0, "4139": 1, "9000": 2}
    assert sorted(f.name for f in out.glob("*.mtx")) == [
        "cb_2.mtx",
        "cp_0.mtx",
        "ob_2.mtx",
        "op_0.mtx",
    ]
    assert flpq_data.mtx_file_header(out / "op_0.mtx") == (3, 3, 1)


def test_mtx_dir_from_dot_default_node_map(tmp_path):
    p = tmp_path / "g.dot"
    p.write_text("\n".join(_DOT_LINES) + "\n")
    out, node_map = mtx_dir_from_dot(p, tmp_path / "graph")
    assert node_map == {"4134": 0, "4139": 1, "9000": 2}
    assert list(flpq_data.iter_edges_from_mtx_dir(out)) == [
        (2, "cb_2", 0),
        (1, "cp_0", 0),
        (1, "ob_2", 2),
        (0, "op_0", 1),
    ]


def test_mtx_dir_from_dot_edges(tmp_path):
    node_map = {}
    edges = list(iter_normalized_edges(iter_edges_from_dot_text(_DOT_LINES), node_map))
    out = flpq_data.mtx_dir_from_edges(
        edges, tmp_path / "graph", dimension=len(node_map)
    )
    assert flpq_data.mtx_file_header(out / "op_0.mtx") == (3, 3, 1)
    assert flpq_data.mtx_file_header(out / "cp_0.mtx") == (3, 3, 1)
    assert list(flpq_data.iter_edges_from_mtx_dir(out)) == [
        (2, "cb_2", 0),
        (1, "cp_0", 0),
        (1, "ob_2", 2),
        (0, "op_0", 1),
    ]
