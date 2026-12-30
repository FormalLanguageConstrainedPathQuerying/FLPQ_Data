.. _provenance_itsdangerous:

itsdangerous
============

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - itsdangerous
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/itsdangerous.tar.gz>`_
   * - Source
     - `itsdangerous <https://github.com/pallets/itsdangerous>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 425
     - 1315


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 380
   * - Activity
     - 40
   * - wasDerivedFrom
     - 122
   * - specializationOf
     - 206
   * - wasGeneratedBy
     - 186
   * - used
     - 122
   * - wasAssociatedWith
     - 53
   * - wasAttributedTo
     - 206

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
     - 2912

.. graph-queries:end
