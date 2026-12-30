.. _provenance_scikit_learn:

scikit-learn
============

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - scikit-learn
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/scikit-learn.tar.gz>`_
   * - Source
     - `scikit-learn <https://github.com/scikit-learn/scikit-learn>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 11706
     - 35836


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 10524
   * - Activity
     - 967
   * - wasDerivedFrom
     - 3236
   * - specializationOf
     - 5368
   * - wasGeneratedBy
     - 5203
   * - used
     - 3236
   * - wasAssociatedWith
     - 1934
   * - wasAttributedTo
     - 5368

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
     - 217728

.. graph-queries:end
