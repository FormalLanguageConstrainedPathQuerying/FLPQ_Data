.. _provenance_pandas:

pandas
======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - pandas
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/pandas.tar.gz>`_
   * - Source
     - `pandas <https://github.com/pandas-dev/pandas>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 13696
     - 42255


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 12551
   * - Activity
     - 1000
   * - wasDerivedFrom
     - 3739
   * - specializationOf
     - 6416
   * - wasGeneratedBy
     - 6394
   * - used
     - 3739
   * - wasAssociatedWith
     - 2000
   * - wasAttributedTo
     - 6416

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
     - 154646

.. graph-queries:end
