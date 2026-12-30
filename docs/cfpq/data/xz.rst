.. _xz:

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
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/xz.tar.gz>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 30492
     - 37173



Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - :math:`a`
     - 33720
   * - :math:`call_i`
     - 2281
   * - :math:`ret_i`
     - 1172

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
   * - aa
     - cfpq
     - Context-sensitive data-flow pairs: node pairs connected by a path matching the context-sensitive data-flow grammar (the ``call_i`` / ``ret_i`` families track calling contexts).
     - aa.cnf, aa.rsm
     - :ref:`graphs_context_sensitive_data_flow`
     - 358834

.. graph-queries:end
