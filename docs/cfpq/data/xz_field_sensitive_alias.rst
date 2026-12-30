.. _xz_field_sensitive_alias:

xz
==

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - xz
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/xz_field_sensitive_alias.tar.gz>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 2808
     - 3302


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - :math:`a`
     - 1521
   * - :math:`d`
     - 588
   * - :math:`f_i`
     - 1193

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
     - 205164

.. graph-queries:end
