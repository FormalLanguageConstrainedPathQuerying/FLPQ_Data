.. _travel:

travel
======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - travel
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/travel.tar.gz>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 131
     - 277


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - type
     - 90
   * - subClassOf
     - 30
   * - first
     - 24
   * - rest
     - 24
   * - disjointWith
     - 20
   * - onProperty
     - 15
   * - someValuesFrom
     - 10
   * - domain
     - 10
   * - range
     - 10
   * - comment
     - 9
   * - equivalentClass
     - 7
   * - intersectionOf
     - 7
   * - differentFrom
     - 6
   * - hasValue
     - 3
   * - oneOf
     - 2
   * - minCardinality
     - 2
   * - inverseOf
     - 2
   * - hasPart
     - 2
   * - hasAccommodation
     - 1
   * - unionOf
     - 1
   * - complementOf
     - 1
   * - versionInfo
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
     - 33
   * - nested_parentheses_subClassOf_type
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` and ``type`` edges.
     - nested_parentheses_subClassOf_type.cnf, nested_parentheses_subClassOf_type.rsm
     - :ref:`graphs_rdf`
     - 52
   * - nested_parentheses_type
     - cfpq
     - Nested-parentheses paths over the ``type`` edge.
     - nested_parentheses_type.cnf
     - :ref:`graphs_rdf`
     - 19

.. graph-queries:end
