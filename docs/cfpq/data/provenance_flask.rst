.. _provenance_flask:

flask
=====

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - flask
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/flask.tar.gz>`_
   * - Source
     - `flask <https://github.com/pallets/flask>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 1517
     - 4611


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 1362
   * - Activity
     - 132
   * - wasDerivedFrom
     - 456
   * - specializationOf
     - 694
   * - wasGeneratedBy
     - 667
   * - used
     - 456
   * - wasAssociatedWith
     - 150
   * - wasAttributedTo
     - 694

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
     - 8062

.. graph-queries:end
