.. _provenance_celery:

celery
======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - celery
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/celery.tar.gz>`_
   * - Source
     - `celery <https://github.com/celery/celery>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 6880
     - 21245


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 5625
   * - Activity
     - 991
   * - wasDerivedFrom
     - 2022
   * - specializationOf
     - 2897
   * - wasGeneratedBy
     - 2864
   * - used
     - 2022
   * - wasAssociatedWith
     - 1927
   * - wasAttributedTo
     - 2897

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
     - 25306

.. graph-queries:end
