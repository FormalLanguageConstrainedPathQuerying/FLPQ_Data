.. _tomcat:

tomcat
======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - tomcat
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/tomcat.tar.gz>`_
   * - Source
     - `link <https://dacapobench.sourceforge.net>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 111327
     - 110884


Edges Statistics
----------------

.. note::

   This graph has edges with labels :math:`\textit{load}_f` and :math:`\textit{store}_f` for all :math:`f \in \textit{Fields} = \{0, \ldots, 2210\}`.

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - :math:`\textit{alloc}`
     - 22962
   * - :math:`\textit{assign}`
     - 69473
   * - :math:`\textit{load}_f`
     - 15198
   * - :math:`\textit{store}_f`
     - 3251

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
     - 82424

.. graph-queries:end
