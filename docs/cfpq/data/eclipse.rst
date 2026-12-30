.. _eclipse:

eclipse
=======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - eclipse
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/eclipse.tar.gz>`_
   * - Source
     - `link <https://dacapobench.sourceforge.net>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 41383
     - 40200


Edges Statistics
----------------

.. note::

   This graph has edges with labels :math:`\textit{load}_f` and :math:`\textit{store}_f` for all :math:`f \in \textit{Fields} = \{0, \ldots, 758\}`.

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - :math:`\textit{alloc}`
     - 7129
   * - :math:`\textit{assign}`
     - 27535
   * - :math:`\textit{load}_f`
     - 4575
   * - :math:`\textit{store}_f`
     - 961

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
     - 21830

.. graph-queries:end
