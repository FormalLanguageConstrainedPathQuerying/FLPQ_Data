.. _provenance_superset:

superset
========

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - superset
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/superset.tar.gz>`_
   * - Source
     - `superset <https://github.com/apache/superset>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 76348
     - 222575


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 45602
   * - Activity
     - 4840
   * - wasDerivedFrom
     - 26615
   * - specializationOf
     - 37077
   * - wasGeneratedBy
     - 35069
   * - used
     - 26615
   * - wasAssociatedWith
     - 9680
   * - wasAttributedTo
     - 37077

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
   * - prov_derivation
     - cfpq
     - Data-derivation chains: node pairs connected by a path matching the PROV derivation grammar (``wasDerivedFrom``, ``specializationOf``, ``wasGeneratedBy``, ``used``).
     - prov_derivation.cnf
     - :ref:`graphs_data_provenance`
     - 97460

.. graph-queries:end
