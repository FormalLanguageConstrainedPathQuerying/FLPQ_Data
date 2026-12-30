.. _guava:

guava
=====

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - guava
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/guava.tar.gz>`_
   * - Source
     - `guava homepage <https://guava.dev/>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 129562
     - 168116


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - :math:`\textit{alloc}`
     - 4346
   * - :math:`\textit{assign}`
     - 143683
   * - :math:`\textit{load}_i`
     - 12981
   * - :math:`\textit{store}_i`
     - 7106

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
     - 26384496

.. graph-queries:end
