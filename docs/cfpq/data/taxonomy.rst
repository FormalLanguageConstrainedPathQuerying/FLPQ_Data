.. _taxonomy:

taxonomy
========

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - taxonomy
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/taxonomy.tar.gz>`_
   * - Source
     - `.rdf.xz <https://ftp.uniprot.org/pub/databases/uniprot/current_release/rdf/taxonomy.rdf.xz>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 5728398
     - 14922125


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - type
     - 2508635
   * - partOfLineage
     - 2441076
   * - subClassOf
     - 2112637
   * - scientificName
     - 2112637
   * - narrowerTransitive
     - 2112633
   * - rank
     - 1882006
   * - otherName
     - 889344
   * - obsolete
     - 328439
   * - seeAlso
     - 145407
   * - depiction
     - 56228
   * - height
     - 56169
   * - width
     - 56169
   * - replaces
     - 53962
   * - replacedBy
     - 53962
   * - commonName
     - 41607
   * - mnemonic
     - 26101
   * - name
     - 17833
   * - strain
     - 11389
   * - synonym
     - 9457
   * - host
     - 6433
   * - imports
     - 1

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
   * - nested_parentheses_subClassOf
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` edge.
     - nested_parentheses_subClassOf.cnf
     - :ref:`graphs_rdf`
     - 151703
   * - nested_parentheses_subClassOf_type
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` and ``type`` edges.
     - nested_parentheses_subClassOf_type.cnf, nested_parentheses_subClassOf_type.rsm
     - :ref:`graphs_rdf`
     - 151706
   * - nested_parentheses_type
     - cfpq
     - Nested-parentheses paths over the ``type`` edge.
     - nested_parentheses_type.cnf
     - :ref:`graphs_rdf`
     - 4

.. graph-queries:end
