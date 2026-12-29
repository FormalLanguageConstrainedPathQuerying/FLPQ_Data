.. _rpq_yago2s:

yago2s
======

.. contents:: Table of Contents

Info
----

.. list-table::
   :header-rows: 1

   * -
     -
   * - Full Name
     - yago2s
   * - Direct download
     - `.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/yago2s.tar.gz>`_
   * - Source
     - `YAGO2s <https://yago-knowledge.org/downloads/yago-2s>`_


Graph Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Num Nodes
     - Num Edges
   * - 25314540
     - 77869864


Edges Statistics
----------------

.. list-table::
   :header-rows: 1

   * - Edge Label
     - Num Edge Label
   * - linksTo
     - 38041748
   * - hasLongitude
     - 7466181
   * - hasLatitude
     - 7460415
   * - hasGeonamesEntityId
     - 7267069
   * - isPreferredMeaningOf
     - 2970027
   * - hasWikipediaArticleLength
     - 2886875
   * - hasWikipediaUrl
     - 2886312
   * - isLocatedIn
     - 1250704
   * - hasGender
     - 923364
   * - hasFamilyName
     - 838669
   * - hasGivenName
     - 827681
   * - wasBornOnDate
     - 805590
   * - wasCreatedOnDate
     - 722610
   * - isAffiliatedTo
     - 493085
   * - playsFor
     - 409703
   * - diedOnDate
     - 361932
   * - created
     - 277069
   * - hasNumberOfPeople
     - 230745
   * - hasWebsite
     - 226391
   * - wasBornIn
     - 189199
   * - hasArea
     - 129920
   * - actedIn
     - 127502
   * - hasWordnetDomain
     - 87104
   * - hasWonPrize
     - 72829
   * - hasGloss
     - 69598
   * - hasSynsetId
     - 68862
   * - hasDuration
     - 54741
   * - diedIn
     - 54171
   * - hasHeight
     - 50863
   * - isCitizenOf
     - 46015
   * - wasDestroyedOnDate
     - 43975
   * - directed
     - 41777
   * - hasPopulationDensity
     - 39408
   * - livesIn
     - 33610
   * - isConnectedTo
     - 33581
   * - hasMusicalRole
     - 32681
   * - graduatedFrom
     - 30388
   * - hasMotto
     - 27642
   * - happenedOnDate
     - 27408
   * - owns
     - 26540
   * - influences
     - 25819
   * - isMarriedTo
     - 25304
   * - wroteMusicFor
     - 24273
   * - hasWeight
     - 21256
   * - hasChild
     - 17320
   * - participatedIn
     - 16809
   * - hasPages
     - 15616
   * - happenedIn
     - 12500
   * - hasISBN
     - 10917
   * - isLeaderOf
     - 10695
   * - hasLength
     - 9010
   * - holdsPoliticalPosition
     - 6018
   * - edited
     - 5946
   * - hasAirportCode
     - 5714
   * - worksAt
     - 5134
   * - hasRevenue
     - 4114
   * - isPoliticianOf
     - 3751
   * - hasAcademicAdvisor
     - 3238
   * - hasThreeLetterLanguageCode
     - 2574
   * - hasCapital
     - 1937
   * - hasOfficialLanguage
     - 964
   * - dealsWith
     - 945
   * - hasBudget
     - 717
   * - hasGeonamesClassId
     - 672
   * - hasCurrency
     - 640
   * - exports
     - 579
   * - isKnownFor
     - 500
   * - isInterestedIn
     - 464
   * - imports
     - 391
   * - hasTLD
     - 270
   * - hasGDP
     - 241
   * - hasExport
     - 175
   * - hasExpenses
     - 174
   * - hasImport
     - 172
   * - hasLanguageCode
     - 156
   * - hasInflation
     - 155
   * - hasUnemployment
     - 145
   * - hasEconomicGrowth
     - 141
   * - hasGini
     - 130
   * - hasNumber
     - 104
   * - hasPoverty
     - 84
   * - hasConfidence
     - 80
   * - hasImdb
     - 9
   * - occursSince
     - 9
   * - startedOnDate
     - 9
   * - occursUntil
     - 7
   * - endedOnDate
     - 1
   * - hasNumberOfThings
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
   * - 1
     - rpq
     - Language: ``isMarriedTo · livesIn · isLocatedIn⁺ · dealsWith⁺``. Reference result: 4,904 pairs.
     - re, rsm
     - —
     - 4904
   * - 10
     - rpq
     - Language: ``isLocatedIn · hasCapital⁺ · created⁺``. Reference result: 1,719 pairs.
     - re, rsm
     - —
     - 1719
   * - 11
     - rpq
     - Language: ``isLocatedIn · hasCapital⁺ · owns⁺``. Reference result: 681,074 pairs.
     - re, rsm
     - —
     - 681074
   * - 12
     - rpq
     - Language: ``isLocatedIn · dealsWith⁺ · hasCapital⁺``. Reference result: 4,450,339 pairs.
     - re, rsm
     - —
     - 4450339
   * - 13
     - rpq
     - Language: ``isPoliticianOf · hasCapital⁺ · created⁺``. Reference result: 90 pairs.
     - re, rsm
     - —
     - 90
   * - 14
     - rpq
     - Language: ``isPoliticianOf · hasCapital⁺ · owns⁺``. Reference result: 2,794 pairs.
     - re, rsm
     - —
     - 2794
   * - 15
     - rpq
     - Language: ``isPoliticianOf · hasCapital⁺ · participatedIn⁺``. Reference result: 0 pairs.
     - re, rsm
     - —
     - 0
   * - 16
     - rpq
     - Language: ``wasBornIn · hasCapital⁺ · created⁺``. Reference result: 0 pairs.
     - re, rsm
     - —
     - 0
   * - 17
     - rpq
     - Language: ``wasBornIn · hasCapital⁺ · owns⁺``. Reference result: 0 pairs.
     - re, rsm
     - —
     - 0
   * - 18
     - rpq
     - Language: ``wasBornIn · hasCapital⁺ · participatedIn⁺``. Reference result: 0 pairs.
     - re, rsm
     - —
     - 0
   * - 19
     - rpq
     - Language: ``wasBornIn · dealsWith⁺ · hasCapital⁺``. Reference result: 31,150 pairs.
     - re, rsm
     - —
     - 31150
   * - 2
     - rpq
     - Language: ``happenedIn · hasCapital⁺ · created⁺``. Reference result: 11 pairs.
     - re, rsm
     - —
     - 11
   * - 20
     - rpq
     - Language: ``created · hasChild⁺ · isMarriedTo⁺``. Reference result: 3,451 pairs.
     - re, rsm
     - —
     - 3451
   * - 21
     - rpq
     - Language: ``created · influences⁺ · isMarriedTo⁺``. Reference result: 3,027 pairs.
     - re, rsm
     - —
     - 3027
   * - 22
     - rpq
     - Language: ``created · influences⁺ · hasChild⁺``. Reference result: 548 pairs.
     - re, rsm
     - —
     - 548
   * - 23
     - rpq
     - Language: ``created · isMarriedTo⁺ · hasChild⁺``. Reference result: 3,648 pairs.
     - re, rsm
     - —
     - 3648
   * - 24
     - rpq
     - Language: ``hasChild · influences⁺ · isMarriedTo⁺``. Reference result: 20,908 pairs.
     - re, rsm
     - —
     - 20908
   * - 25
     - rpq
     - Language: ``hasChild · influences⁺ · hasChild⁺``. Reference result: 6,716 pairs.
     - re, rsm
     - —
     - 6716
   * - 26
     - rpq
     - Language: ``hasChild · isMarriedTo⁺ · hasChild⁺``. Reference result: 1,640,425 pairs.
     - re, rsm
     - —
     - 1640425
   * - 27
     - rpq
     - Language: ``hasChild · hasChild⁺ · isMarriedTo⁺``. Reference result: 1,539,124 pairs.
     - re, rsm
     - —
     - 1539124
   * - 28
     - rpq
     - Language: ``influences · hasChild⁺ · isMarriedTo⁺``. Reference result: 2,424 pairs.
     - re, rsm
     - —
     - 2424
   * - 29
     - rpq
     - Language: ``influences · isMarriedTo⁺ · hasChild⁺``. Reference result: 3,064 pairs.
     - re, rsm
     - —
     - 3064
   * - 3
     - rpq
     - Language: ``happenedIn · hasCapital⁺ · owns⁺``. Reference result: 4,448 pairs.
     - re, rsm
     - —
     - 4448
   * - 30
     - rpq
     - Language: ``influences · influences⁺ · isMarriedTo⁺``. Reference result: 812,005 pairs.
     - re, rsm
     - —
     - 812005
   * - 31
     - rpq
     - Language: ``influences · influences⁺ · hasChild⁺``. Reference result: 252,933 pairs.
     - re, rsm
     - —
     - 252933
   * - 32
     - rpq
     - Language: ``isKnownFor · hasChild⁺ · isMarriedTo⁺``. Reference result: 14 pairs.
     - re, rsm
     - —
     - 14
   * - 33
     - rpq
     - Language: ``isKnownFor · isMarriedTo⁺ · hasChild⁺``. Reference result: 29 pairs.
     - re, rsm
     - —
     - 29
   * - 34
     - rpq
     - Language: ``isKnownFor · influences⁺ · isMarriedTo⁺``. Reference result: 8,224 pairs.
     - re, rsm
     - —
     - 8224
   * - 35
     - rpq
     - Language: ``isKnownFor · influences⁺ · hasChild⁺``. Reference result: 3,917 pairs.
     - re, rsm
     - —
     - 3917
   * - 36
     - rpq
     - Language: ``isMarriedTo · influences⁺ · isMarriedTo⁺``. Reference result: 59,204 pairs.
     - re, rsm
     - —
     - 59204
   * - 37
     - rpq
     - Language: ``isMarriedTo · influences⁺ · hasChild⁺``. Reference result: 17,986 pairs.
     - re, rsm
     - —
     - 17986
   * - 38
     - rpq
     - Language: ``isMarriedTo · hasChild⁺ · isMarriedTo⁺``. Reference result: 1,420,359 pairs.
     - re, rsm
     - —
     - 1420359
   * - 39
     - rpq
     - Language: ``isMarriedTo · isMarriedTo⁺ · hasChild⁺``. Reference result: 1,714,168 pairs.
     - re, rsm
     - —
     - 1714168
   * - 4
     - rpq
     - Language: ``happenedIn · hasCapital⁺ · participatedIn⁺``. Reference result: 2,902 pairs.
     - re, rsm
     - —
     - 2902
   * - 5
     - rpq
     - Language: ``happenedIn · dealsWith⁺ · hasCapital⁺``. Reference result: 52,122 pairs.
     - re, rsm
     - —
     - 52122
   * - 6
     - rpq
     - Language: ``isCitizenOf · hasCapital⁺ · created⁺``. Reference result: 0 pairs.
     - re, rsm
     - —
     - 0
   * - 7
     - rpq
     - Language: ``isCitizenOf · hasCapital⁺ · owns⁺``. Reference result: 88,062 pairs.
     - re, rsm
     - —
     - 88062
   * - 8
     - rpq
     - Language: ``isCitizenOf · hasCapital⁺ · participatedIn⁺``. Reference result: 12,249 pairs.
     - re, rsm
     - —
     - 12249
   * - 9
     - rpq
     - Language: ``isCitizenOf · dealsWith⁺ · hasCapital⁺``. Reference result: 369,903 pairs.
     - re, rsm
     - —
     - 369903

.. graph-queries:end
