.. _cactus_field_sensitive_alias:

cactus
======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - cactus
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/cactus_field_sensitive_alias.tar.gz>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 22350
     - 28318


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - :math:`a`
     - 12468
   * - :math:`d`
     - 5060
   * - :math:`f_i`
     - 10790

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
   * - vf
     - cfpq
     - Field-sensitive alias pairs: node pairs connected by a path matching the field-sensitive alias grammar (the ``f_i`` family distinguishes struct fields).
     - vf.cnf, vf.rsm
     - :ref:`graphs_field_sensitive_alias`
     - 37625324

.. graph-queries:end
