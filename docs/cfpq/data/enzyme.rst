.. _enzyme:

enzyme
======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - enzyme
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/enzyme.tar.gz>`_
   * - Source
     - `link <http://purl.uniprot.org/core/Enzyme>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 48815
     - 86543


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - type
     - 14989
   * - comment
     - 11954
   * - altLabel
     - 10088
   * - subClassOf
     - 8163
   * - broaderTransitive
     - 8156
   * - activity
     - 6825
   * - label
     - 6825
   * - prefLabel
     - 6788
   * - narrowerTransitive
     - 6781
   * - cofactorLabel
     - 1831
   * - replacedBy
     - 1411
   * - obsolete
     - 1375
   * - replaces
     - 1356
   * - imports
     - 1

.. graph-queries:begin

Queries
-------

.. list-table::
   :header-rows: 1

   * - Query
     - Class
     - Description
     - Representations
     - Canonical grammar
     - Reachable pairs
   * - nested_parentheses_broaderTransitive
     - cfpq
     - Nested-parentheses paths over the ``broaderTransitive`` edge.
     - nested_parentheses_broaderTransitive.cnf
     - :ref:`graphs_rdf`
     - 14267542
   * - nested_parentheses_subClassOf
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` edge.
     - nested_parentheses_subClassOf.cnf
     - :ref:`graphs_rdf`
     - 394
   * - nested_parentheses_subClassOf_type
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` and ``type`` edges.
     - nested_parentheses_subClassOf_type.cnf, nested_parentheses_subClassOf_type.rsm
     - :ref:`graphs_rdf`
     - 396
   * - nested_parentheses_type
     - cfpq
     - Nested-parentheses paths over the ``type`` edge.
     - nested_parentheses_type.cnf
     - :ref:`graphs_rdf`
     - 3

.. graph-queries:end
