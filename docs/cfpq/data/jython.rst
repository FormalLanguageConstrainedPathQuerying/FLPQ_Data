.. _jython:

jython
======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - jython
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/jython.tar.gz>`_
   * - Source
     - `link <https://dacapobench.sourceforge.net>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 191895
     - 260034


Edges Statistics
----------------

.. note::

   This graph has edges with labels :math:`\textit{load}_f` and :math:`\textit{store}_f` for all :math:`f \in \textit{Fields} = \{0, \ldots, 1222\}`.

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - :math:`\textit{alloc}`
     - 30830
   * - :math:`\textit{assign}`
     - 210346
   * - :math:`\textit{load}_f`
     - 14685
   * - :math:`\textit{store}_f`
     - 4173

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
     - 561720

.. graph-queries:end
