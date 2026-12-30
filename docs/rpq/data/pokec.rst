.. _pokec:

pokec
=====

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - pokec
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/pokec.tar.gz>`_
   * - Source
     - `SNAP — Pokec social network <https://snap.stanford.edu/data/soc-Pokec.html>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 1632803
     - 30622564


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - friend
     - 30622564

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
   * - 1
     - rpq
     - Language: ``friend`` — exactly one directed friendship edge. Every path of length one in the graph satisfies the query, so the reference ``results.mtx`` is the ``friend`` adjacency matrix: 30,622,564 pairs.
     - 1.re, 1.rsm
     - —
     - 30622564

.. graph-queries:end
