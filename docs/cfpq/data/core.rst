.. _core:

core
====

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - core
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/core.tar.gz>`_
   * - Source
     - `.owl <https://ftp.uniprot.org/pub/databases/uniprot/current_release/rdf/core.owl>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 1323
     - 2752


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - type
     - 706
   * - isDefinedBy
     - 387
   * - label
     - 269
   * - comment
     - 238
   * - first
     - 183
   * - rest
     - 183
   * - subClassOf
     - 178
   * - domain
     - 139
   * - range
     - 130
   * - seeAlso
     - 116
   * - onProperty
     - 49
   * - unionOf
     - 35
   * - subPropertyOf
     - 25
   * - distinctMembers
     - 14
   * - onClass
     - 13
   * - allValuesFrom
     - 12
   * - maxQualifiedCardinality
     - 10
   * - disjointWith
     - 8
   * - intersectionOf
     - 8
   * - equivalentClass
     - 8
   * - cardinality
     - 8
   * - qualifiedCardinality
     - 7
   * - someValuesFrom
     - 6
   * - onDataRange
     - 4
   * - inverseOf
     - 4
   * - oneOf
     - 3
   * - hasValue
     - 3
   * - maxCardinality
     - 2
   * - deprecated
     - 2
   * - versionInfo
     - 1
   * - minCardinality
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
     - 143
   * - nested_parentheses_subClassOf_type
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` and ``type`` edges.
     - nested_parentheses_subClassOf_type.cnf, nested_parentheses_subClassOf_type.rsm
     - :ref:`graphs_rdf`
     - 204
   * - nested_parentheses_type
     - cfpq
     - Nested-parentheses paths over the ``type`` edge.
     - nested_parentheses_type.cnf
     - :ref:`graphs_rdf`
     - 61

.. graph-queries:end
