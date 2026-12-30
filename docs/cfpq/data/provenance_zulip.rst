.. _provenance_zulip:

zulip
=====

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - zulip
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/zulip.tar.gz>`_
   * - Source
     - `zulip <https://github.com/zulip/zulip>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 59854
     - 177068


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 39194
   * - Activity
     - 4910
   * - wasDerivedFrom
     - 18297
   * - specializationOf
     - 29409
   * - wasGeneratedBy
     - 28083
   * - used
     - 18297
   * - wasAssociatedWith
     - 9469
   * - wasAttributedTo
     - 29409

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
     - 209908

.. graph-queries:end
