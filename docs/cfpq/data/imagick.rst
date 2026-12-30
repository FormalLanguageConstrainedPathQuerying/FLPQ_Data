.. _imagick:

imagick
=======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - imagick
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/imagick.tar.gz>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 331177
     - 445544


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - :math:`a`
     - 372927
   * - :math:`call_i`
     - 49007
   * - :math:`ret_i`
     - 23610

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
     - 12687034

.. graph-queries:end
