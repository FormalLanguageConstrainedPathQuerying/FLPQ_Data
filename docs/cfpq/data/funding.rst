.. _funding:

funding
=======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - funding
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/funding.tar.gz>`_
   * - Source
     - `link <http://purl.org/cerif/frapo/Funding>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 778
     - 1086


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - type
     - 304
   * - label
     - 231
   * - comment
     - 229
   * - subClassOf
     - 90
   * - subPropertyOf
     - 76
   * - range
     - 40
   * - description
     - 39
   * - domain
     - 37
   * - inverseOf
     - 17
   * - rest
     - 6
   * - first
     - 6
   * - unionOf
     - 3
   * - rights
     - 1
   * - date
     - 1
   * - imports
     - 1
   * - title
     - 1
   * - creator
     - 1
   * - contributor
     - 1
   * - versionInfo
     - 1
   * - seeAlso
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
     - 27
   * - nested_parentheses_subClassOf_type
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` and ``type`` edges.
     - nested_parentheses_subClassOf_type.cnf, nested_parentheses_subClassOf_type.rsm
     - :ref:`graphs_rdf`
     - 58
   * - nested_parentheses_type
     - cfpq
     - Nested-parentheses paths over the ``type`` edge.
     - nested_parentheses_type.cnf
     - :ref:`graphs_rdf`
     - 31

.. graph-queries:end
