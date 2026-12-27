"""Read (and normalize) labeled directed edges from a DOT file."""

import logging
import pathlib
import re
from typing import Dict, Iterable, Iterator, Tuple, Union

__all__ = [
    "iter_edges_from_dot_text",
    "iter_edges_from_dot",
    "normalize_taint_label",
    "iter_normalized_edges",
    "mtx_dir_from_dot",
]

_EDGE_LINE = re.compile(r'\s*(\d+)\s*->\s*(\d+)\s*\[label="([^"]+)"\]')
_TAINT_LABEL = re.compile(r"^(op|cp|ob|cb)--(\d+)$")


def iter_edges_from_dot_text(text: Iterable[str]) -> Iterator[Tuple[str, str, str]]:
    """Yields the edges of a DOT edge stream.

    Each edge line has the form ``SRC->DST[label="LABEL"]`` with numeric node
    ids. Header, brace, comment, and other non-edge lines are ignored.

    Parameters
    ----------
    text : Iterable[str]
        The lines of a DOT file.

    Examples
    --------
    >>> list(iter_edges_from_dot_text([
    ...     "digraph g {",
    ...     '  10 -> 20 [label="op--0"]',
    ...     '  20 -> 10 [label="cp--0"]',
    ...     "}",
    ... ]))
    [('10', 'op--0', '20'), ('20', 'cp--0', '10')]

    Returns
    -------
    edges : Iterator[Tuple[str, str, str]]
        The ``(u, label, v)`` edge tuples in file order, with node ids as
        digit strings.
    """
    for line in text:
        match = _EDGE_LINE.search(line)
        if match is not None:
            yield match.group(1), match.group(3), match.group(2)

    logging.info("Stream edges from DOT text")


def iter_edges_from_dot(
    path: Union[pathlib.Path, str],
) -> Iterator[Tuple[str, str, str]]:
    """Yields the edges of a DOT file (see :func:`iter_edges_from_dot_text`).

    Parameters
    ----------
    path : Path or str
        The path to the DOT file.

    Examples
    --------
    >>> import pathlib, tempfile
    >>> p = pathlib.Path(tempfile.mkdtemp()) / "g.dot"
    >>> _ = p.write_text('digraph g { 1 -> 2 [label="op--0"] }\\n')
    >>> list(iter_edges_from_dot(p))
    [('1', 'op--0', '2')]

    Returns
    -------
    edges : Iterator[Tuple[str, str, str]]
        The ``(u, label, v)`` edge tuples in file order.
    """
    with open(path, "r", encoding="utf-8") as f:
        yield from iter_edges_from_dot_text(f)

    logging.info(f"Stream edges from {path=}")


def normalize_taint_label(label: str) -> str:
    """Renames an interleaved-Dyck taint label from ``op--0`` to ``op_0``.

    Parameters
    ----------
    label : str
        A label of the form ``(op|cp|ob|cb)--N``.

    Examples
    --------
    >>> normalize_taint_label("op--0")
    'op_0'
    >>> normalize_taint_label("cb--12")
    'cb_12'

    Returns
    -------
    label : str
        The normalized label, usable as an ``.mcfg`` terminal.

    Raises
    ------
    ValueError
        If the label does not match the expected taint-label syntax.
    """
    match = _TAINT_LABEL.fullmatch(label)
    if match is None:
        raise ValueError(
            f"Unexpected taint label {label!r} (expected (op|cp|ob|cb)--N)"
        )
    return f"{match.group(1)}_{match.group(2)}"


def iter_normalized_edges(
    edges: Iterable[Tuple[str, str, str]],
    node_map: Dict[str, int],
) -> Iterator[Tuple[int, str, int]]:
    """Normalizes and remaps an edge stream, deduplicating edges.

    Node ids are assigned consecutive 0-based integers in first-seen order and
    recorded in ``node_map`` (which may be pre-populated, e.g. when remapping
    query results against the same node ids). Labels are normalized with
    :func:`normalize_taint_label`; duplicate ``(u, label, v)`` edges are
    dropped.

    Parameters
    ----------
    edges : Iterable[Tuple[str, str, str]]
        The ``(u, label, v)`` edge tuples (node ids as digit strings).
    node_map : Dict[str, int]
        A mapping from original node id to 0-based index, updated in place.

    Examples
    --------
    >>> node_map = {}
    >>> edges = iter_normalized_edges(
    ...     [("10", "op--0", "20"), ("10", "op--0", "20"), ("20", "cp--0", "10")],
    ...     node_map,
    ... )
    >>> list(edges)
    [(0, 'op_0', 1), (1, 'cp_0', 0)]
    >>> node_map
    {'10': 0, '20': 1}

    Returns
    -------
    edges : Iterator[Tuple[int, str, int]]
        The normalized, remapped, duplicate-free edge tuples in first-seen
        order.
    """
    seen: set[Tuple[str, str, str]] = set()
    for u, label, v in edges:
        edge = (u, label, v)
        if edge in seen:
            continue
        seen.add(edge)
        for node in (u, v):
            if node not in node_map:
                node_map[node] = len(node_map)
        yield node_map[u], normalize_taint_label(label), node_map[v]

    logging.info(f"Normalize {len(node_map)} nodes")


def mtx_dir_from_dot(
    path: Union[pathlib.Path, str],
    dest: Union[pathlib.Path, str],
    *,
    node_map: Dict[str, int] | None = None,
) -> Tuple[pathlib.Path, Dict[str, int]]:
    """Writes a taint DOT graph as a directory of MatrixMarket files.

    Edges are read from ``path``, labels are normalized (``op--N`` to
    ``op_N``), node ids are remapped to contiguous 0-based integers in
    first-seen order, and the result is written as one Boolean MTX per label.

    Parameters
    ----------
    path : Path or str
        The path to the DOT file.
    dest : Path or str
        The directory where the MatrixMarket files will be saved.
    node_map : Dict[str, int], optional
        A mapping from original node id to 0-based index, updated in place.
        Pass a shared mapping to remap query results against the same ids.

    Examples
    --------
    >>> import pathlib, tempfile
    >>> p = pathlib.Path(tempfile.mkdtemp()) / "g.dot"
    >>> _ = p.write_text('digraph g { 10 -> 20 [label="op--0"] }\\n')
    >>> out, node_map = mtx_dir_from_dot(p, p.parent / "graph")
    >>> node_map
    {'10': 0, '20': 1}
    >>> sorted(f.name for f in out.glob("*.mtx"))
    ['op_0.mtx']

    Returns
    -------
    dest : Path
        Path to the directory where the MatrixMarket files were saved.
    node_map : Dict[str, int]
        The original-node-id to 0-based-index mapping.
    """
    from flpq_data.graphs.readwrite.mtx import mtx_dir_from_edges

    if node_map is None:
        node_map = {}
    edges = list(iter_normalized_edges(iter_edges_from_dot(path), node_map))
    out = mtx_dir_from_edges(edges, dest, dimension=len(node_map))
    return out, node_map
