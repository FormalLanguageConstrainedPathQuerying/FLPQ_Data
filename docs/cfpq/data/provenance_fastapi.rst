.. _provenance_fastapi:

fastapi
=======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - fastapi
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/fastapi.tar.gz>`_
   * - Source
     - `fastapi <https://github.com/fastapi/fastapi>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 6455
     - 16487


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 6346
   * - Activity
     - 100
   * - wasDerivedFrom
     - 183
   * - specializationOf
     - 3177
   * - wasGeneratedBy
     - 3173
   * - used
     - 183
   * - wasAssociatedWith
     - 148
   * - wasAttributedTo
     - 3177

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
     - 8814

.. graph-queries:end
