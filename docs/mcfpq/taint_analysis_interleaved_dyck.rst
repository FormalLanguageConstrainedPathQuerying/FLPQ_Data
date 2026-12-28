.. _graphs_taint_analysis_interleaved_dyck:

Taint Analysis (Interleaved Dyck)
*********************************

.. only:: html

   :Release: |release|
   :Date: |today|

Android taint-analysis dataflow graphs from the interleaved-Dyck benchmark
suite used by Conrado et al., "Program Analysis via Multiple Context Free
Language Reachability" (POPL 2025,
`arXiv:2411.06383 <https://arxiv.org/abs/2411.06383>`_, Table 4). The source
`.dot` graphs are distributed in
`kobusgiovanna/interleaved-dyck-approximation
<https://github.com/kobusgiovanna/interleaved-dyck-approximation>`_ under
``src/main/taint/`` and originate from TaintBench
(`taintbench.github.io <https://taintbench.github.io>`_).

Edge labels ``op--N``, ``cp--N``, ``ob--N``, ``cb--N`` are stored as
``op_N``, ``cp_N``, ``ob_N``, ``cb_N`` for compatibility with the ``.mcfg``
terminal syntax; node ids are remapped to contiguous 0-based ids in
first-seen order. Each pair of matched ``op_i``/``cp_i`` labels forms a
parenthesis type and each pair of matched ``ob_j``/``cb_j`` labels forms a
bracket type; unmatched labels remain in the graph but cannot take part in
a derivation.

.. toctree::

   data/backflash
   data/batterydoc
   data/droidkongfu
   data/fakebanker
   data/fakedaum
   data/faketaobao
   data/jollyserv
   data/loozfon
   data/roidsec
   data/scipiex
   data/uranai
   data/zertsecurity

.. graph-table:begin

.. list-table::

   * - Graph
     - Num Nodes
     - Num Edges
     - Reachable pairs / G_1^+
     - Reachable pairs / G_2^+
     - Size (MB)
     - Download
   * - :ref:`loozfon`
     - 152
     - 323
     - 76
     - 93
     - 0.007
     - `loozfon.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/loozfon.tar.gz>`_ 📥
   * - :ref:`faketaobao`
     - 222
     - 450
     - 57
     - 59
     - 0.008
     - `faketaobao.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/faketaobao.tar.gz>`_ 📥
   * - :ref:`zertsecurity`
     - 281
     - 710
     - 779
     - 794
     - 0.013
     - `zertsecurity.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/zertsecurity.tar.gz>`_ 📥
   * - :ref:`fakebanker`
     - 434
     - 1103
     - 249
     - 251
     - 0.015
     - `fakebanker.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/fakebanker.tar.gz>`_ 📥
   * - :ref:`jollyserv`
     - 488
     - 998
     - 155
     - 164
     - 0.017
     - `jollyserv.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/jollyserv.tar.gz>`_ 📥
   * - :ref:`backflash`
     - 544
     - 2048
     - 2625
     - 2625
     - 0.029
     - `backflash.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/backflash.tar.gz>`_ 📥
   * - :ref:`roidsec`
     - 553
     - 2026
     - 12284
     - 13052
     - 0.086
     - `roidsec.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/roidsec.tar.gz>`_ 📥
   * - :ref:`uranai`
     - 568
     - 1246
     - 143
     - 143
     - 0.019
     - `uranai.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/uranai.tar.gz>`_ 📥
   * - :ref:`droidkongfu`
     - 734
     - 1983
     - 2906
     - 3361
     - 0.042
     - `droidkongfu.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/droidkongfu.tar.gz>`_ 📥
   * - :ref:`fakedaum`
     - 1144
     - 2603
     - 1132
     - 2276
     - 0.043
     - `fakedaum.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/fakedaum.tar.gz>`_ 📥
   * - :ref:`batterydoc`
     - 1674
     - 4790
     - 2804
     - 2839
     - 0.078
     - `batterydoc.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/batterydoc.tar.gz>`_ 📥
   * - :ref:`scipiex`
     - 1809
     - 5820
     - 1699
     - 2115
     - 0.090
     - `scipiex.tar.gz <https://cfpq-data.storage.yandexcloud.net/6.0.0/graph/scipiex.tar.gz>`_ 📥

.. graph-table:end

Canonical grammars
------------------

The two query languages are the dimension-1 and dimension-2 underapproximations
:math:`L(G_1^+)` and :math:`L(G_2^+)` of interleaved Dyck reachability from
Section 3.4 of arXiv:2411.06383. Both are instantiated per graph from its
matched parenthesis and bracket types by
:func:`g_d_plus_mcfg <flpq_data.queries.mcfpq.generators.interleaved_dyck_grammar.g_d_plus_mcfg>`,
which returns an :math:`(d+1)`-MCFG of rank 2 with start symbol :math:`S`.
Unmatched graph labels and the inert ``normal`` terminal do not generate
derivations.

For :math:`G_1^+` (query ``g1_plus``, dimension 1), each parenthesis type
``(op_i, cp_i)`` yields the rules ``PoI(op_i)`` and
``P(x1, cp_i) <- PoI(x1)``, and each bracket type ``(ob_j, cb_j)`` yields
``BoJ(ob_j)`` and ``B(x1, cb_j) <- BoJ(x1)`` (where ``I`` and ``J`` are the
numeric label ids). Together with ``S(eps)``, ``S(normal)``, concatenation
``S(x1 y1) <- S(x1), S(y1)`` and the interleaving rules
``S(y1 x1 y2) <- S(x1), P(y1, y2)`` and
``S(y1 x1 y2) <- S(x1), B(y1, y2)``, these form the 2-MCFL of dimension 1.

For :math:`G_2^+` (query ``g2_plus``, dimension 2), the rank-2 nonterminals
``S2`` and ``T2`` track two interleaved streams of parentheses and brackets:
``S2(x1, cp_i) <- PoI(x1)``, ``T2(x1, cb_j) <- BoJ(x1)``, and ``S(x1 cp_i)`` /
``S(x1 cb_j)`` provide the entry into ``S``, while the recursive ``S2``/``T2``
rules interleave two arity-2 derivations with an ``S`` derivation. The
``.mcfg`` files in each graph's ``queries/mcfpq/g1_plus/`` and
``queries/mcfpq/g2_plus/`` directories are the full instantiated grammars.
