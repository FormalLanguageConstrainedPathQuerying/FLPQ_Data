.. _provenance_sampleproject:

sampleproject
=============

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - sampleproject
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/sampleproject.tar.gz>`_
   * - Source
     - `sampleproject <https://github.com/pypa/sampleproject>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 148
     - 447


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 106
   * - Activity
     - 25
   * - wasDerivedFrom
     - 40
   * - specializationOf
     - 64
   * - wasGeneratedBy
     - 58
   * - used
     - 40
   * - wasAssociatedWith
     - 50
   * - wasAttributedTo
     - 64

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
     - 342

.. graph-queries:end
