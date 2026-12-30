.. _provenance_sphinx:

sphinx
======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - sphinx
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/sphinx.tar.gz>`_
   * - Source
     - `sphinx <https://github.com/sphinx-doc/sphinx>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 13431
     - 43014


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 12337
   * - Activity
     - 999
   * - wasDerivedFrom
     - 4344
   * - specializationOf
     - 6515
   * - wasGeneratedBy
     - 6423
   * - used
     - 4344
   * - wasAssociatedWith
     - 1537
   * - wasAttributedTo
     - 6515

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
     - 304084

.. graph-queries:end
