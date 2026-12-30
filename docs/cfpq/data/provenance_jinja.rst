.. _provenance_jinja:

jinja
=====

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - jinja
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/jinja.tar.gz>`_
   * - Source
     - `jinja <https://github.com/pallets/jinja>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 1202
     - 3722


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 1040
   * - Activity
     - 127
   * - wasDerivedFrom
     - 410
   * - specializationOf
     - 527
   * - wasGeneratedBy
     - 503
   * - used
     - 410
   * - wasAssociatedWith
     - 178
   * - wasAttributedTo
     - 527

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
     - 7436

.. graph-queries:end
