"""Generate flpq_data/dataset/registry.json from the dataset on S3.

The registry is the machine-readable per-graph metadata of the current
dataset version: category, node and edge counts, archive size, sha256, and
the query list of every graph (see the "Graph registry" section of
``docs/flpq.rst``). Field sources:

- the graph list and ``category`` from ``reachable_pairs.csv``;
- ``num_nodes``/``num_edges`` from the MTX headers of the archive's
  ``graph/`` dir (the declared dimension and nnz — read streaming, without
  building the networkx graph);
- ``size_mb`` and ``sha256`` of the downloaded ``.tar.gz``;
- ``queries`` from the archive's ``queries/`` tree, each with the
  ``description`` from the body of the query's section in the archive's
  ``queries/README.md``.

The tool downloads every archive, so it runs locally only — never in CI
(no-network policy). Re-run it whenever the dataset changes (a new graph or
query), commit the result, and upload it to the bucket as
``<version>/registry.json`` with ``utils/upload_to_s3.py``.

Usage (from any directory)::

    python utils/generate_registry.py
"""

import argparse
import hashlib
import json
import pathlib
import shutil
import tarfile
import tempfile
from typing import Optional, Sequence

import requests
from config import MAIN_FOLDER
from site_model import load_rows

from flpq_data.config import DATASET_VERSION
from flpq_data.dataset.data import DATASET_URL
from flpq_data.graphs.readwrite.mtx import mtx_file_header
from flpq_data.tools.check_archive_structure import (
    QUERY_CLASSES,
    _graph_dimensions,
    parse_readme_sections,
    representation_files,
)

__all__ = [
    "REGISTRY_CSV",
    "_sha256",
    "archive_record",
    "build_record",
    "build_registry",
    "write_registry",
    "main",
]

#: The reachable-pairs CSV the graph list and categories are read from.
REGISTRY_CSV = MAIN_FOLDER / "flpq_data" / "dataset" / "reachable_pairs.csv"


def _sha256(path: pathlib.Path) -> str:
    """Returns the sha256 hex digest of a file, streamed in 1 MiB chunks.

    Parameters
    ----------
    path : Path
        The file to hash.

    Examples
    --------
    >>> import pathlib, tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     p = pathlib.Path(tmp) / "f"
    ...     p.write_bytes(b"abc")
    ...     _sha256(p)
    'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'

    Returns
    -------
    digest : str
        The lowercase hex sha256 of the file content.
    """
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def archive_record(graph_dir: pathlib.Path) -> dict:
    """Returns the archive-derived fields of one registry record.

    ``graph_dir`` is an unpacked graph archive (the single top-level
    directory of a ``.tar.gz``). The node count is the declared matrix
    dimension and the edge count the sum of the declared nnz — read from
    the MTX headers only (streaming, O(1) memory: building the networkx
    graph of a large archive exhausts RAM when several run concurrently);
    the query list walks the ``queries/`` tree with the class ->
    representation mapping of the structure checker.

    Parameters
    ----------
    graph_dir : Path
        The unpacked archive directory (holds ``graph/`` and ``queries/``).

    Examples
    --------
    >>> import pathlib, tempfile
    >>> root = pathlib.Path(tempfile.mkdtemp()) / "g"
    >>> _ = (root / "graph").mkdir(parents=True)
    >>> _ = (root / "graph" / "a.mtx").write_text(
    ...     "%%MatrixMarket matrix coordinate pattern general\\n"
    ...     "%%GraphBLAS type bool\\n2 2 1\\n0 1\\n"
    ... )
    >>> _ = (root / "queries" / "cfpq" / "q").mkdir(parents=True)
    >>> _ = (root / "queries" / "cfpq" / "q" / "q.cnf").write_text("S <- a S | eps\\n")
    >>> _ = (root / "queries" / "README.md").write_text(
    ...     "# Queries\\n\\n## cfpq/q\\n\\n- The query.\\n"
    ... )
    >>> record = archive_record(root)
    >>> record["num_nodes"], record["num_edges"]
    (2, 1)
    >>> record["queries"][0]["representations"]
    ['cnf']
    >>> record["queries"][0]["files"]
    ['q.cnf']
    >>> record["queries"][0]["description"]
    'The query.'

    Returns
    -------
    record : dict
        ``{"num_nodes": int, "num_edges": int, "queries": list[dict]}`` with
        one query entry per query dir: ``{"class", "name",
        "representations", "files", "description"}``, sorted by (class, name),
        with sorted, unique representation names and sorted representation
        filenames (canonical and variant files, excluding ``results.mtx``).

    Raises
    ------
    ValueError
        If the label matrices do not share one declared dimension, a MTX
        file does not follow the dataset format, or the queries README has
        no non-empty section for a query dir.
    """
    mtx_dir = graph_dir / "graph"
    dimensions = _graph_dimensions(mtx_dir)
    if len(dimensions) != 1:
        raise ValueError(
            f"All label matrices must declare the same dimensions, "
            f"found {sorted(dimensions)}"
        )
    rows, cols = dimensions.pop()
    num_edges = 0
    for mtx_file in sorted(mtx_dir.glob("*.mtx")):
        header = mtx_file_header(mtx_file)
        if header is None:
            raise ValueError(f"{mtx_file} does not follow the dataset MTX format")
        num_edges += header[2]

    queries_root = graph_dir / "queries"
    query_dirs: list[tuple[str, pathlib.Path]] = []
    for class_name in sorted(QUERY_CLASSES):
        class_dir = queries_root / class_name
        if not class_dir.is_dir():
            continue
        for query_dir in sorted(class_dir.iterdir()):
            if query_dir.is_dir():
                query_dirs.append((class_name, query_dir))

    readme_text = ""
    if query_dirs:
        readme_path = queries_root / "README.md"
        if not readme_path.is_file():
            raise ValueError(f"{readme_path}: missing queries README")
        readme_text = readme_path.read_text(encoding="utf-8")

    queries: list[dict] = []
    for class_name, query_dir in query_dirs:
        found = representation_files(query_dir, class_name)
        queries.append(
            {
                "class": class_name,
                "name": query_dir.name,
                "representations": sorted({f.form for f in found}),
                "files": [f.path.name for f in found],
                "description": _query_description(
                    readme_text, class_name, query_dir.name
                ),
            }
        )

    return {
        "num_nodes": rows,
        "num_edges": num_edges,
        "queries": queries,
    }


def _query_description(readme_text: str, class_name: str, name: str) -> str:
    """Returns the description of one query from the queries README.

    The description is the body of the ``## <class>/<name>`` section: the
    non-empty lines, a leading bullet stripped from each, joined with a
    single space. Bullet and plain body lines are both accepted (the
    published archives use both styles).

    Parameters
    ----------
    readme_text : str
        The text of the archive's ``queries/README.md``.
    class_name : str
        The query class (``cfpq``, ``rpq``, or ``mcfpq``).
    name : str
        The query name (the query dir name).

    Returns
    -------
    description : str
        The query description.

    Raises
    ------
    ValueError
        If the section is missing or its body is empty.
    """
    key = f"{class_name}/{name}"
    sections = parse_readme_sections(readme_text)
    if key not in sections:
        raise ValueError(f"queries/README.md has no section for {key}")
    description = " ".join(
        line.strip().removeprefix("- ").strip()
        for line in sections[key]
        if line.strip()
    )
    if not description:
        raise ValueError(f"queries/README.md section {key} has no description")
    return description


class _HashingReader:
    """A read-only stream wrapper that hashes and counts the bytes read."""

    def __init__(self, raw) -> None:
        self._raw = raw
        self.digest = hashlib.sha256()
        self.size = 0

    def read(self, size: int = -1) -> bytes:
        # Never return more than one chunk: tarfile/gzip may ask for
        # everything at once, and a multi-GB archive must not be
        # materialized in memory. Short reads are legal for raw streams.
        if size < 0:
            size = 1 << 20
        data = self._raw.read(size)
        self.digest.update(data)
        self.size += len(data)
        return data

    def read1(self, size: int = -1) -> bytes:
        return self.read(size)

    def tell(self) -> int:
        return self.size

    def seek(self, *args: object) -> int:
        raise OSError("the download stream is not seekable")

    def write(self, data: bytes) -> int:
        raise OSError("the download stream is read-only")

    def close(self) -> None:
        pass


def _extract_streaming(tf, extract_dir: pathlib.Path) -> pathlib.Path:
    """Extract only what :func:`archive_record` needs from a tar stream.

    ``queries/`` is extracted in full except for ``.mtx`` files (the
    per-query ``results.mtx``), which like ``graph/*.mtx`` are reduced
    to a stub holding only their first three lines — the header
    :func:`mtx_file_header` reads; ``archive_record`` never reads
    ``results.mtx`` bodies. Every other member is skipped. The archive
    must contain a single top-level directory.
    """
    top: Optional[str] = None
    for member in tf:
        parts = member.name.split("/")
        if top is None:
            top = parts[0]
        elif parts[0] != top:
            raise ValueError(
                "Archive must contain a single top-level directory, "
                f"found {top!r} and {parts[0]!r}"
            )
        if len(parts) < 2 or ".." in parts or not member.isfile():
            continue
        assert top is not None
        rel = parts[1:]
        dest = extract_dir / top / pathlib.Path(*rel)
        if rel[0] == "queries" and not rel[-1].endswith(".mtx"):
            source = tf.extractfile(member)
            if source is None:
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(source.read())
        elif rel[-1].endswith(".mtx"):
            source = tf.extractfile(member)
            if source is None:
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("wb") as out:
                for _ in range(3):
                    line = source.readline()
                    if not line:
                        break
                    out.write(line)
    if top is None:
        raise ValueError(
            "Archive must contain a single top-level directory, found none"
        )
    return extract_dir / top


def build_record(name: str, url: str, workdir: pathlib.Path) -> dict:
    """Downloads one archive and returns its full registry record fields.

    The archive is streamed from ``url`` (bounded connect/read timeouts,
    one retry) and hashed and sized as it passes through; only
    ``queries/`` and the MTX headers are materialized (see
    :func:`_extract_streaming`), so peak disk use is one archive's
    query tree regardless of graph size. The temp files are removed
    again, so ``workdir`` holds at most one graph at a time.

    Parameters
    ----------
    name : str
        The graph name (the archive is ``<name>.tar.gz``).
    url : str
        The public URL of the archive.
    workdir : Path
        A writable directory for the temp extraction.

    Returns
    -------
    record : dict
        The fields of :func:`archive_record` plus ``size_mb`` (the stored
        size in MB, three decimals), ``size_bytes`` (the exact stored size
        in bytes), and ``sha256`` (of the ``.tar.gz``).

    Raises
    ------
    RuntimeError
        If the download fails twice.
    ValueError
        If the archive does not contain a single top-level directory.
    """
    last_error: Optional[Exception] = None
    for _ in range(2):
        extract_dir = pathlib.Path(tempfile.mkdtemp(dir=workdir))
        try:
            with requests.get(url, stream=True, timeout=(30.0, 60.0)) as r:
                r.raise_for_status()
                reader = _HashingReader(r.raw)
                with tarfile.open(fileobj=reader, mode="r|gz") as tf:
                    root = _extract_streaming(tf, extract_dir)
                record = archive_record(root)
            record["size_mb"] = round(reader.size / 1_000_000, 3)
            record["size_bytes"] = reader.size
            record["sha256"] = reader.digest.hexdigest()
            return record
        except Exception as error:
            last_error = error
        finally:
            shutil.rmtree(extract_dir, ignore_errors=True)
    raise RuntimeError(f"download of {url} failed: {last_error}")


def build_registry(
    workdir: pathlib.Path, cache_path: Optional[pathlib.Path] = None
) -> dict:
    """Builds the full registry of the current dataset version.

    The graph list and categories come from :data:`REGISTRY_CSV` (one
    category per graph — a conflict is an error); every archive is fetched
    sequentially from ``DATASET_URL`` (one at a time, so peak disk use is
    a single archive's query tree). All-or-nothing: if any archive fails,
    nothing is returned and the failures are listed in the error.

    When ``cache_path`` is given, successful per-graph records are
    persisted there after each graph, so a long run interrupted by a
    failure or a kill resumes from the last completed graph instead of
    re-downloading the whole dataset. The cache is keyed by graph name
    under the current (immutable) dataset version prefix.

    Parameters
    ----------
    workdir : Path
        A writable directory for the per-graph temp files.

    Returns
    -------
    registry : dict
        ``{"version": DATASET_VERSION, "graphs": {<name>: {"category",
        "num_nodes", "num_edges", "size_mb", "size_bytes", "sha256",
        "queries"}}}`` with graph names in sorted order.

    Raises
    ------
    ValueError
        If a graph has conflicting categories in the CSV.
    RuntimeError
        If any archive cannot be downloaded or processed; nothing is
        returned, so callers can treat generation as all-or-nothing.
    """
    rows = load_rows(REGISTRY_CSV)
    category: dict[str, str] = {}
    for row in rows:
        existing = category.setdefault(row["graph"], row["category"])
        if existing != row["category"]:
            raise ValueError(
                f"Graph {row['graph']} has conflicting categories: "
                f"{existing} and {row['category']}"
            )

    names = sorted(category)
    records: dict[str, dict] = {}
    failures: list[str] = []
    cache: dict[str, dict] = {}
    if cache_path is not None and cache_path.is_file():
        cache = json.loads(cache_path.read_text(encoding="utf-8"))
    for name in names:
        if name in cache:
            records[name] = cache[name]
            continue
        try:
            records[name] = build_record(name, DATASET_URL + f"{name}.tar.gz", workdir)
        except Exception as error:
            failures.append(f"{name}: {error}")
            continue
        if cache_path is not None:
            cache[name] = records[name]
            cache_path.write_text(
                json.dumps(cache, indent=2, sort_keys=True) + "\n", encoding="utf-8"
            )

    if failures:
        raise RuntimeError(
            "could not build the registry for:\n  " + "\n  ".join(sorted(failures))
        )

    graphs = {
        name: {
            "category": category[name],
            "num_nodes": records[name]["num_nodes"],
            "num_edges": records[name]["num_edges"],
            "size_mb": records[name]["size_mb"],
            "size_bytes": records[name]["size_bytes"],
            "sha256": records[name]["sha256"],
            # Rebuild each query in canonical key order: cached records
            # round-trip through sort_keys JSON and would otherwise
            # reorder the keys of registry.json.
            "queries": [
                {
                    "class": query["class"],
                    "name": query["name"],
                    "representations": query["representations"],
                    "files": query["files"],
                    "description": query["description"],
                }
                for query in records[name]["queries"]
            ],
        }
        for name in names
    }
    return {"version": DATASET_VERSION, "graphs": graphs}


def write_registry(registry: dict, path: pathlib.Path) -> None:
    """Writes the registry as deterministic JSON (2-space indent, newline).

    Parameters
    ----------
    registry : dict
        The registry as returned by :func:`build_registry`.
    path : Path
        The destination file (overwritten).

    Examples
    --------
    >>> import pathlib, tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     p = pathlib.Path(tmp) / "registry.json"
    ...     write_registry({"version": "6.0.0", "graphs": {}}, p)
    ...     p.read_text()
    '{\\n  "version": "6.0.0",\\n  "graphs": {}\\n}\\n'
    """
    path.write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Command-line entry point.

    Builds the registry of the current dataset version and writes it to
    ``flpq_data/dataset/registry.json``.

    Returns
    -------
    status : int
        0 on success, 1 when the registry cannot be built.
    """
    parser = argparse.ArgumentParser(
        description=(
            "Generate flpq_data/dataset/registry.json from the dataset on "
            "object storage (downloads every archive)."
        )
    )
    parser.parse_args(argv)

    try:
        with tempfile.TemporaryDirectory() as workdir:
            cache_path = (
                pathlib.Path(tempfile.gettempdir())
                / f"flpq-registry-cache-{DATASET_VERSION}.json"
            )
            registry = build_registry(pathlib.Path(workdir), cache_path=cache_path)
    except RuntimeError as error:
        print(f"error: {error}")
        return 1

    path = MAIN_FOLDER / "flpq_data" / "dataset" / "registry.json"
    write_registry(registry, path)
    total_mb = sum(g["size_mb"] for g in registry["graphs"].values())
    print(
        f"Wrote {path.relative_to(MAIN_FOLDER)}: {len(registry['graphs'])} "
        f"graph(s), version {registry['version']}, {total_mb:.1f} MB total."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
