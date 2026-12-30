.. _name_resolution_jsonpath:

jsonpath
========

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - jsonpath
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/jsonpath.tar.gz>`_
   * - Source
     - `jsonpath <https://github.com/json-path/JsonPath>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 185421
     - 161488


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - eps
     - 86891
   * - pp_i
     - 4448
   * - psh_i
     - 32647
   * - vpp_i
     - 4190
   * - vpsh_i
     - 33312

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
   * - name_resolution
     - cfpq
     - Name-resolution paths in the stack graph: node pairs connected by a path matching the name-resolution grammar (push / pop transitions).
     - name_resolution.cnf
     - :ref:`graphs_name_resolution`
     - 59764

.. graph-queries:end
