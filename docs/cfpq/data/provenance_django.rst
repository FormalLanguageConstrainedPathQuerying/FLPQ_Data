.. _provenance_django:

django
======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - django
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/django.tar.gz>`_
   * - Source
     - `django <https://github.com/django/django>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 23749
     - 68328


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 22523
   * - Activity
     - 996
   * - wasDerivedFrom
     - 4365
   * - specializationOf
     - 11427
   * - wasGeneratedBy
     - 11414
   * - used
     - 4365
   * - wasAssociatedWith
     - 1811
   * - wasAttributedTo
     - 11427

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
     - 615946

.. graph-queries:end
