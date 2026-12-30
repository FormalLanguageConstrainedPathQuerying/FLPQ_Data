.. _geospecies:

geospecies
==========

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - geospecies
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/geospecies.tar.gz>`_
   * - Source
     - `.rdf.gz <http://rdf.geospecies.org/geospecies.rdf.gz>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 450609
     - 2201518


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - other
     - 690009
   * - isNotUSDA_ExpectedIn
     - 127098
   * - hasNoUSDA_ExpectationOf
     - 127055
   * - closeMatch
     - 96779
   * - type
     - 89062
   * - hasUSDA_ExpectationOf
     - 65724
   * - isUSDA_ExpectedIn
     - 65681
   * - seeAlso
     - 64717
   * - hasUnknownExpectationOf
     - 58850
   * - isUnknownAboutIn
     - 58850
   * - attributionName
     - 39820
   * - attributionURL
     - 39820
   * - morePermissions
     - 39812
   * - license
     - 39807
   * - isExpectedIn
     - 24814
   * - hasExpectationOf
     - 24801
   * - hasLowExpectationOf
     - 21665
   * - isUnexpectedIn
     - 21665
   * - prefLabel
     - 20941
   * - hasGeoSpeciesPage
     - 20875
   * - broaderTransitive
     - 20867
   * - inKingdom
     - 20867
   * - narrowerTransitive
     - 20830
   * - inPhylum
     - 20789
   * - hasOrderName
     - 20739
   * - inClass
     - 20739
   * - hasFamilyName
     - 20522
   * - inOrder
     - 20522
   * - hasPhylumName
     - 18956
   * - hasClassName
     - 18928
   * - hasUUID
     - 18891
   * - hasKingdomName
     - 18886
   * - hasCanonicalName
     - 18878
   * - hasGenusName
     - 18878
   * - hasScientificName
     - 18878
   * - hasSpecificEpithet
     - 18878
   * - inFamily
     - 18878
   * - hasITIS
     - 15903
   * - hasNomenclaturalCode
     - 15504
   * - hasScientificNameAuthorship
     - 14592
   * - hasWikipediaArticle
     - 12933
   * - hasCommonName
     - 12618
   * - hasWikispeciesArticle
     - 11754
   * - hasNCBI
     - 10898
   * - hasSubfamilyName
     - 9144
   * - hasUSDA_Growth
     - 4565
   * - hasBugGuidePage
     - 3833
   * - isBugGuidePageOf
     - 3833
   * - relatedMatch
     - 1996
   * - sameAs
     - 1861
   * - hasGBIF
     - 1685
   * - altLabel
     - 1608
   * - hasSubgenusName
     - 1155
   * - hasGBIFPage
     - 1115
   * - hasBBCPage
     - 309
   * - hasBioLib
     - 267
   * - hasBioLibPage
     - 267
   * - speciesReference
     - 229
   * - hasProject
     - 72
   * - hasToLPage
     - 72
   * - humanVirusHasPossibleMosquitoVector
     - 65
   * - isPossibleMosquitoVectorOfVirus
     - 65
   * - hasCounty
     - 54
   * - hasContinent
     - 52
   * - hasCountry
     - 52
   * - hasCountyName
     - 52
   * - hasStateProvince
     - 52
   * - hasStateProvinceName
     - 52
   * - lat
     - 52
   * - long
     - 52
   * - hasSpecies
     - 51
   * - isAligned
     - 49
   * - hasTreeBaseID
     - 46
   * - hasSubspeciesName
     - 43
   * - hasBBC_Ecozone
     - 39
   * - hasBBC_EcozoneName
     - 39
   * - hasContinentName
     - 39
   * - hasCountryName
     - 39
   * - hasGeodeticDatum
     - 39
   * - hasLocalityName
     - 39
   * - hasLocationName
     - 39
   * - hasObservation
     - 39
   * - hasOmernik_3_Ecozone
     - 39
   * - hasOmernik_4_Ecozone
     - 39
   * - parentFeature
     - 39
   * - wasObservedIn
     - 37
   * - hasLocation
     - 34
   * - hasDateRange
     - 26
   * - hasDayOfYear
     - 26
   * - humanMalarialParasiteHasPossibleMosquitoVector
     - 25
   * - hasObservationOf
     - 24
   * - hasGNI
     - 22
   * - hasGNIPage
     - 21
   * - vocabulary
     - 16
   * - target
     - 14
   * - License
     - 13
   * - hasCollector
     - 13
   * - hasEndDayOfYear
     - 13
   * - hasObservationMethod
     - 13
   * - hasStartDayOfYear
     - 13
   * - exampleResource
     - 12
   * - comment
     - 8
   * - hasEOL
     - 8
   * - subset
     - 7
   * - hasSite
     - 6
   * - siteFamily
     - 3
   * - siteOrder
     - 3
   * - hasFamilyInfoContributor
     - 2
   * - summary
     - 2
   * - dataDumpLocation
     - 1
   * - dimension
     - 1
   * - hasArticle
     - 1
   * - isPossibleMosquitoVectorOfHumanMalaria
     - 1
   * - statItem
     - 1
   * - uriRegexPattern
     - 1
   * - value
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
   * - nested_parentheses_broaderTransitive
     - cfpq
     - Nested-parentheses paths over the ``broaderTransitive`` edge.
     - nested_parentheses_broaderTransitive.cnf
     - :ref:`graphs_rdf`
     - 226669749
   * - nested_parentheses_subClassOf
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` edge.
     - nested_parentheses_subClassOf.cnf
     - :ref:`graphs_rdf`
     - 0
   * - nested_parentheses_subClassOf_type
     - cfpq
     - Nested-parentheses paths over the ``subClassOf`` and ``type`` edges.
     - nested_parentheses_subClassOf_type.cnf, nested_parentheses_subClassOf_type.rsm
     - :ref:`graphs_rdf`
     - 85
   * - nested_parentheses_type
     - cfpq
     - Nested-parentheses paths over the ``type`` edge.
     - nested_parentheses_type.cnf
     - :ref:`graphs_rdf`
     - 85

.. graph-queries:end
