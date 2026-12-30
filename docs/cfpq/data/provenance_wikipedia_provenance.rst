.. _provenance_wikipedia_provenance:

wikipedia-provenance
====================

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - wikipedia-provenance
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/wikipedia-provenance.tar.gz>`_
   * - Source
     - `wikipedia-provenance <https://github.com/matthewgamble/wikipedia-provenance>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 316
     - 798


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - Entity
     - 294
   * - Activity
     - 18
   * - wasDerivedFrom
     - 59
   * - specializationOf
     - 125
   * - wasGeneratedBy
     - 100
   * - used
     - 59
   * - wasAssociatedWith
     - 18
   * - wasAttributedTo
     - 125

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
   * - prov_derivation
     - cfpq
     - Data-derivation chains: node pairs connected by a path matching the PROV derivation grammar (``wasDerivedFrom``, ``specializationOf``, ``wasGeneratedBy``, ``used``).
     - prov_derivation.cnf
     - :ref:`graphs_data_provenance`
     - 1732

.. graph-queries:end
