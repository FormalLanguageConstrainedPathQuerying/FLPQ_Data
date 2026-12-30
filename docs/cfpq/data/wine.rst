.. _wine:

wine
====

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - wine
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/wine.tar.gz>`_
   * - Source
     - `.rdf <https://www.w3.org/TR/owl-guide/wine.rdf>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 733
     - 1839


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - type
     - 485
   * - rest
     - 252
   * - first
     - 252
   * - onProperty
     - 174
   * - subClassOf
     - 126
   * - hasValue
     - 115
   * - locatedIn
     - 65
   * - intersectionOf
     - 56
   * - hasMaker
     - 52
   * - hasFlavor
     - 43
   * - hasBody
     - 41
   * - hasSugar
     - 40
   * - oneOf
     - 31
   * - allValuesFrom
     - 28
   * - maxCardinality
     - 22
   * - range
     - 10
   * - domain
     - 7
   * - cardinality
     - 6
   * - subPropertyOf
     - 5
   * - distinctMembers
     - 5
   * - label
     - 3
   * - differentFrom
     - 3
   * - comment
     - 3
   * - minCardinality
     - 2
   * - madeFromGrape
     - 2
   * - inverseOf
     - 2
   * - someValuesFrom
     - 1
   * - disjointWith
     - 1
   * - imports
     - 1
   * - priorVersion
     - 1
   * - hasColor
     - 1
   * - yearValue
     - 1
   * - adjacentRegion
     - 1
   * - unionOf
     - 1
   * - hasVintageYear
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
     - 499
   * - nested_parentheses_subClassOf_type
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` and ``type`` edges.
     - nested_parentheses_subClassOf_type.cnf, nested_parentheses_subClassOf_type.rsm
     - :ref:`graphs_rdf`
     - 565
   * - nested_parentheses_type
     - cfpq
     - Nested-parentheses paths over the ``type`` edge.
     - nested_parentheses_type.cnf
     - :ref:`graphs_rdf`
     - 65

.. graph-queries:end
