.. _commons_io:

commons_io
==========

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - commons_io
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/commons_io.tar.gz>`_
   * - Source
     - `commons_io homepage <https://commons.apache.org/io/>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 26188
     - 31214


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - :math:`\textit{alloc}`
     - 1022
   * - :math:`\textit{assign}`
     - 26735
   * - :math:`\textit{load}_i`
     - 2210
   * - :math:`\textit{store}_i`
     - 1247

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
   * - java_points_to
     - cfpq
     - Points-to pairs of a Java program: node pairs connected by a path matching the exhaustive points-to grammar (canonical grammar on the category page).
     - java_points_to.cnf, java_points_to.rsm, java_points_to_muravev2024.cnf
     - :ref:`graphs_java_points_to`
     - 24020

.. graph-queries:end
