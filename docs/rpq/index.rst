.. _rpq_queries:

***
RPQ
***

.. only:: html

   :Release: |release|
   :Date: |today|

Regular path queries (RPQ) constrain the paths of a labeled graph by a
regular language. Unlike CFPQ, RPQ has no named, parameterized templates: an
RPQ query is a regular expression in the dataset's canonical syntax, stored
per graph inside the self-contained graph archive under ``queries/rpq/`` (see
:ref:`file_structure`); an RPQ may also be represented by a regular RSM. The
graph catalog is shared across all query classes — the "Applicable graphs"
list below cross-links the per-graph pages without duplicating them.

Categories
----------

.. categories-summary:begin

.. list-table::
   :header-rows: 1

   * - Category
     - Graphs
   * - :ref:`graphs_social_networks`
     - 3

.. categories-summary:end

The category table has no ``Reachable pairs`` column: RPQ queries are per
graph (each query is a regular expression over that graph's own labels), so
no single grammar applies to the whole category. The per-query
reachable-pair counts live in the Queries section of the graph pages.

.. toctree::

   social_networks

Applicable graphs
-----------------

Graphs that carry at least one RPQ query, grouped by category.

.. applicable-graphs:begin

Social Networks
^^^^^^^^^^^^^^^

* :ref:`pokec`
* :ref:`wikidata`
* :ref:`yago2s`

.. applicable-graphs:end
