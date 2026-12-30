.. _perlbench_field_sensitive_alias:

perlbench
=========

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - perlbench
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/perlbench_field_sensitive_alias.tar.gz>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 38091
     - 55437


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - :math:`a`
     - 30536
   * - :math:`d`
     - 8520
   * - :math:`f_i`
     - 16381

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
     - 851737865

.. graph-queries:end
