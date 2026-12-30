.. _file_structure:

**************
File structure
**************

.. only:: html

   :Release: |release|
   :Date: |today|

A graph is distributed as a self-contained archive ``<name>.tar.gz`` that
unpacks to a directory named after the graph. Every archive has the same
fixed structure::

   <name>/
   ├── README.md              description of the graph and of its files
   ├── graph/                 one MatrixMarket file per stored edge label
   │   └── <label>.mtx
   └── queries/               all queries for this graph, one directory each
       ├── README.md          describes every query
       ├── cfpq/              .cnf and/or .rsm representations
       ├── rpq/               .re and/or .rsm representations (regular only)
       └── mcfpq/             .mcfg representations (Datalog-like MCFG syntax)

- ``README.md`` answers the mandatory questions of the contribution
  templates — the templates are the source of truth for the fields, as with
  the statistics conventions.
- ``graph/`` is never empty; ``queries/`` carries at least one class
  directory (a present class directory may be empty) and its
  ``README.md``.
- A query is a directory ``queries/<class>/<query>/`` holding every
  representation of the language, plus exactly one ``results.mtx`` and
  nothing else. A **form** is a representation formalism, identified by
  file extension: ``.cnf`` (CNF template) and ``.rsm`` (recursive state
  automaton) for CFPQ, ``.re`` (regular expression) and ``.rsm`` for
  RPQ, ``.mcfg`` for MCFPQ. A query may use several forms, and each
  form may have several **variants** — files of the same extension
  defining the same language in different ways (e.g. an optimized
  WCNF grammar next to the plain one). The file named after the query
  directory, ``<query>.<ext>`` (e.g. ``queries/rpq/1/1.re``), is the
  **canonical** file of its form and must exist for every form present;
  each variant is named ``<query>_<variant>.<ext>`` (e.g.
  ``c_alias_muravev2024.cnf``), where ``<variant>`` is a single
  lowercase segment starting with a letter (``[a-z][a-z0-9]*``) that
  identifies the variant (its source or construction). All files in
  the directory — canonical files and variants of every form — must
  define the same language; the checker verifies that every file
  parses and that all files share one terminal set, and equivalence
  evidence for a variant (e.g. identical reachable-pair counts on
  small graphs) is recorded on the category page.
- ``results.mtx`` is a Boolean pattern matrix with the same dimensions as
  the graph matrices: entry ``(i, j)`` is present iff some path from node
  ``i`` to node ``j`` satisfies the query. It depends on the language, not
  on the representation or the variant, so one file serves all of them.
- ``queries/README.md`` has one ``## <class>/<query>`` section per query
  directory (path relative to ``queries/``), each with a non-empty
  description. The section describes the query (its language), not
  individual files; variant provenance and equivalence evidence live
  on the category page.
- A query's terminals resolve against its own graph's labels: a stored label
  or the reverse of one (see "Reversed edges" below). A terminal matching no
  stored label is legal but inert — materialization keeps it as-is and the
  query yields an empty result; the RDF category ships such non-applicable
  queries (e.g. ``generations`` has no ``subClassOf`` edges, so its
  ``nested_parentheses_subClassOf`` query is trivially empty). An RPQ
  representation in ``.rsm`` must be regular — no box transition may be
  labelled by a nonterminal.

A **partial archive** provides new queries for an existing graph, or new
representation files (a new form or a new variant) for a query the graph
already has: it unpacks to a directory named after that graph and contains
only ``queries/`` — the new query directories, or the affected query
directories carrying the added files (same layout) — plus a ``README.md``
fragment with one section per new query. It is validated with
``flpq-check-archive <name>.tar.gz --partial`` and merged into the existing
archive file-wise with :ref:`merge_archive`.

The pre-migration graphs on the :ref:`old_graphs` page use the old CSV
format instead.

Each file ``graph/<label>.mtx`` is a Boolean pattern matrix that holds
exactly the edges with that label::

   %%MatrixMarket matrix coordinate pattern general
   %%GraphBLAS type bool
   <num_nodes> <num_nodes> <num_edges>
   <tail> <head>
   ...

Node ids are 0-based integers, and the matrix dimensions equal the number of
nodes. A whole directory is loaded by
:obj:`graph_from_mtx_dir <flpq_data.graphs.readwrite.mtx.graph_from_mtx_dir>`.

.. _graph_format_conversion:

Formats and conversion
----------------------

Graphs can be converted between the formats below without building an
in-memory NetworkX graph: the conversion runs over an **edge stream** — a
lazy iterator of ``(u, label, v)`` tuples in the TXT ``FROM LABEL TO`` order
— with one streaming reader and one streaming writer per format, composed by
:obj:`convert_graph <flpq_data.graphs.converters.convert_graph>`. This keeps
peak memory at O(1) for the common case (an MTX directory to TXT or ``.g``
text), where routing through a ``networkx.MultiDiGraph`` costs several
gigabytes on the largest graphs (#138: ~4 GiB of RAM for ~100 MB of input).

Formats
^^^^^^^

.. list-table::
   :header-rows: 1

   * - Format
     - On disk
     - Node ids
     - Direction
   * - ``mtx``
     - a directory with one Boolean MatrixMarket file per label (the layout above)
     - non-negative integers
     - both
   * - ``txt``
     - one edge per line, ``FROM LABEL TO``, optional quoting
     - strings
     - both
   * - ``rdf``
     - Turtle (the encoding below)
     - strings
     - both
   * - ``g``
     - FastMatrixCFPQ ``.g`` text: ``u v label`` lines plus auto-generated reverse edges; an indexed family ``X_0, X_1, ...`` collapses to ``X_i`` with the index as a fourth column
     - non-negative integers
     - write-only
   * - ``graph``
     - not on disk — an in-memory ``networkx.MultiDiGraph``
     - whatever the graph holds
     - read-only

Memory characteristics
^^^^^^^^^^^^^^^^^^^^^^

- Every reader and writer streams: one edge is held in memory at a time, so
  ``mtx`` → ``txt`` / ``g`` / ``rdf`` runs in O(1) RAM (the #138 case).
- Writing ``mtx`` is a single pass over the source with one temporary file
  per label (O(1) RAM, O(E) disk); it requires integer node ids (digit
  strings are accepted, anything else is an error).
- An ``rdf`` **source** is materialized: rdflib has no streaming parser, so
  reading RDF costs O(E) RAM. It is the only unavoidable materialization.
- Archive validation (``flpq-check-archive``) streams the ``graph/`` check in
  O(1) in edges — it consumes the same streaming reader as the conversion
  path rather than materializing a graph (#188, #189).

RDF encoding
^^^^^^^^^^^^

The RDF writer emits valid RDF 1.1 Turtle, one triple per line::

   <urn:flpq:node:0> <urn:flpq:label:load_5> <urn:flpq:node:1> .

Nodes are IRIs ``urn:flpq:node:<id>``, predicates IRIs
``urn:flpq:label:<label>``, with the variable components percent-encoded; the
writer streams line by line without an in-memory RDF store. The reader accepts
this encoding and, for backwards compatibility, the legacy form that older
versions of ``graph_to_rdf`` emitted — blank-node endpoints with a
``Literal`` predicate, which is not valid RDF 1.1 (predicates must be IRIs)
and only round-tripped inside rdflib.

RDF is a set of triples: parallel edges with identical ``(u, label, v)``
collapse on write — a format-inherent limitation the legacy form shared. The
other formats preserve parallel edges.

The NetworkX boundary
^^^^^^^^^^^^^^^^^^^^^

NetworkX stays where it earns its place: the random graph generators, the
adjacency-based utilities (:obj:`add_reverse_edges <flpq_data.graphs.utils.add_reverse_edges>`,
:obj:`filter_edges <flpq_data.graphs.utils.filter_edges>`, ...), query
materialization, and the existing ``graph_from_*`` / ``graph_to_*`` API, which
builds or consumes a ``networkx.MultiDiGraph``. The conversion path above
never materializes one.

CSV removal
^^^^^^^^^^^

The former CSV format (one edge per line, ``from to label``) is removed in
6.0.0: it was the same line-per-edge format as TXT with only the column order
different — a footgun, not a feature — and no dataset archive uses it
(archives are MTX-only). Use ``txt`` instead; ``graph_from_csv`` /
``graph_to_csv`` are gone, and the ``pandas`` dependency that only they used
is dropped.

Indexed labels
--------------

Some graphs have families of labels that differ only in a numeric suffix,
e.g. ``load_0``, ``load_1``, ..., ``load_857``. In the per-graph pages and
in grammars such a family is written once with a placeholder subscript
(``load_f`` or ``load_i``) and a note that lists the index set. Each stored
label has its own file named after the label itself (``load_5.mtx`` holds
the edges labeled ``load_5``).

Reversed edges
--------------

For every edge label ``L`` there is a reversed label ``L_r``: an edge ``(u, v)`` labeled
``L`` corresponds to an edge ``(v, u)`` labeled ``L_r``. Reversed edges are
not stored in the archives; they are derived by
:obj:`add_reverse_edges <flpq_data.graphs.utils.add_reverse_edges>`, and the
"Edges Statistics" tables of the per-graph pages list the stored labels
only. ``Num Edges`` — in the registry, the per-category tables, and the
per-graph pages — counts stored edges only: reversed edges are not part of
the count.
