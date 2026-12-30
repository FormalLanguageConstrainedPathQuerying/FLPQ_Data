.. _provenance_airflow:

airflow
=======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - airflow
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/airflow.tar.gz>`_
   * - Source
     - `airflow <https://github.com/apache/airflow>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 90673
     - 257831


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 55968
   * - Activity
     - 4956
   * - wasDerivedFrom
     - 29337
   * - specializationOf
     - 42997
   * - wasGeneratedBy
     - 42327
   * - used
     - 29337
   * - wasAssociatedWith
     - 9912
   * - wasAttributedTo
     - 42997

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
     - 91350

.. graph-queries:end
