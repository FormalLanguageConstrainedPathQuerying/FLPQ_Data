.. _cfpq_queries:

****
CFPQ
****

.. only:: html

   :Release: |release|
   :Date: |today|

Context-free path queries (CFPQ) constrain the paths of a labeled graph by a
context-free language: a pair :math:`(u, v)` is reachable if some path from
:math:`u` to :math:`v` is labeled by a string of the language. A query is
specified by a grammar template instantiated per graph from its stored labels;
one query may carry several representations of the same language (a CFG or an
RSM). The canonical grammar of each category is documented on the category
page; the static-analysis grammars use a compact indexed form (see
:doc:`indexed_grammars`).

Categories
----------

.. categories-summary:begin

.. list-table::
   :header-rows: 1

   * - Category
     - Graphs
   * - :ref:`graphs_c_alias_analysis`
     - 20
   * - :ref:`graphs_rdf`
     - 20
   * - :ref:`graphs_java_points_to`
     - 21
   * - :ref:`graphs_field_sensitive_alias`
     - 10
   * - :ref:`graphs_context_sensitive_data_flow`
     - 10
   * - :ref:`graphs_data_provenance`
     - 18
   * - :ref:`graphs_name_resolution`
     - 4
   * - :ref:`graphs_biological_uniprot`
     - 10

.. categories-summary:end

The per-category tables are machine-rendered from the registry and the
reachable-pairs CSV (:ref:`graph_tables`), so no cell is maintained by hand.
Each table includes one count column per grammar language applicable to that
category, each headed ``Reachable pairs`` (or
``Reachable pairs / <grammar>`` in categories with several languages, such
as RDF). Each cell shows the number of vertex pairs reachable with respect
to the respective language (i.e. the number of pairs ``(u, v)`` for which
some string in the language labels a path from :math:`u` to :math:`v`). The
count depends on the language, not on a particular grammar: several grammars
may generate the same language and yield the same count. A cell reading
"not available" means the value has not been computed yet; an empty cell
means the grammar does not apply to that graph. Each table also has a
``Size (MB)`` column: the download size of the graph's archive, in
megabytes. ``Num Edges`` counts stored edges only — reversed edges are not
stored in the archives and are not part of the count (:ref:`file_structure`).

The canonical grammar behind each column is documented once on the
respective category page, in its "Canonical grammars" section — a grammar
is canonical for the whole category, so the per-graph pages do not repeat
it.

.. toctree::

   c_alias_analysis
   rdf
   java_points_to
   field_sensitive_alias
   context_sensitive_data_flow
   data_provenance
   name_resolution
   biological_uniprot
   indexed_grammars
