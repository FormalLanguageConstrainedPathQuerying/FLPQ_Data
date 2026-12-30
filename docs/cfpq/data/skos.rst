.. _skos:

skos
====

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - skos
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/skos.tar.gz>`_
   * - Source
     - `.rdf <https://www.w3.org/2009/08/skos-reference/skos.rdf>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 144
     - 252


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - type
     - 70
   * - label
     - 32
   * - definition
     - 32
   * - isDefinedBy
     - 32
   * - subPropertyOf
     - 24
   * - comment
     - 13
   * - scopeNote
     - 11
   * - inverseOf
     - 8
   * - range
     - 6
   * - domain
     - 5
   * - contributor
     - 3
   * - disjointWith
     - 3
   * - creator
     - 2
   * - example
     - 2
   * - first
     - 2
   * - rest
     - 2
   * - seeAlso
     - 1
   * - title
     - 1
   * - description
     - 1
   * - unionOf
     - 1
   * - subClassOf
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
   * - nested_parentheses_subClassOf
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` edge.
     - nested_parentheses_subClassOf.cnf
     - :ref:`graphs_rdf`
     - 1
   * - nested_parentheses_subClassOf_type
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` and ``type`` edges.
     - nested_parentheses_subClassOf_type.cnf, nested_parentheses_subClassOf_type.rsm
     - :ref:`graphs_rdf`
     - 30
   * - nested_parentheses_type
     - cfpq
     - Nested-parentheses paths over the ``type`` edge.
     - nested_parentheses_type.cnf
     - :ref:`graphs_rdf`
     - 29

.. graph-queries:end
