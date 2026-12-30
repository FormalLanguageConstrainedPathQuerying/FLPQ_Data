.. _foaf:

foaf
====

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - foaf
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/foaf.tar.gz>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 256
     - 631


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - type
     - 174
   * - label
     - 78
   * - term_status
     - 75
   * - comment
     - 75
   * - isDefinedBy
     - 72
   * - domain
     - 55
   * - range
     - 55
   * - subPropertyOf
     - 13
   * - subClassOf
     - 10
   * - disjointWith
     - 8
   * - inverseOf
     - 8
   * - equivalentClass
     - 5
   * - title
     - 1
   * - description
     - 1
   * - equivalentProperty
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
     - 7
   * - nested_parentheses_subClassOf_type
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` and ``type`` edges.
     - nested_parentheses_subClassOf_type.cnf, nested_parentheses_subClassOf_type.rsm
     - :ref:`graphs_rdf`
     - 36
   * - nested_parentheses_type
     - cfpq
     - Nested-parentheses paths over the ``type`` edge.
     - nested_parentheses_type.cnf
     - :ref:`graphs_rdf`
     - 29

.. graph-queries:end
