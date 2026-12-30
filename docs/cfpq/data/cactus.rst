.. _cactus:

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
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/cactus.tar.gz>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 359200
     - 580297


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - :math:`a`
     - 393126
   * - :math:`call_i`
     - 123500
   * - :math:`ret_i`
     - 63671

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
     - 47806209

.. graph-queries:end
