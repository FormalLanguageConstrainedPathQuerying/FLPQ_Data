.. _people:

people
======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - people_pets
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/people.tar.gz>`_
   * - Source
     - `.rdf <http://owl.man.ac.uk/tutorial/people+pets.rdf>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 337
     - 640


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - type
     - 161
   * - label
     - 95
   * - comment
     - 95
   * - rest
     - 57
   * - first
     - 57
   * - subClassOf
     - 33
   * - onProperty
     - 33
   * - someValuesFrom
     - 25
   * - intersectionOf
     - 22
   * - equivalentClass
     - 21
   * - allValuesFrom
     - 6
   * - has_pet
     - 6
   * - range
     - 5
   * - unionOf
     - 4
   * - disjointWith
     - 4
   * - subPropertyOf
     - 3
   * - inverseOf
     - 3
   * - domain
     - 2
   * - complementOf
     - 2
   * - service_number
     - 1
   * - maxCardinality
     - 1
   * - drives
     - 1
   * - reads
     - 1
   * - minCardinality
     - 1
   * - is_pet_of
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
     - 24
   * - nested_parentheses_subClassOf_type
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` and ``type`` edges.
     - nested_parentheses_subClassOf_type.cnf, nested_parentheses_subClassOf_type.rsm
     - :ref:`graphs_rdf`
     - 51
   * - nested_parentheses_type
     - cfpq
     - Nested-parentheses paths over the ``type`` edge.
     - nested_parentheses_type.cnf
     - :ref:`graphs_rdf`
     - 29

.. graph-queries:end
