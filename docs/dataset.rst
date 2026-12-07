.. _dataset_catalog:

*******
Dataset
*******

.. only:: html

   :Release: |release|
   :Date: |today|

The dataset catalog: graphs and queries for experimental analysis of
formal-language-constrained path querying. The section is grouped by query
class — class → category → graph, as sketched in the :ref:`site structure
<site_structure>` of the FLPQ design. Storage is one self-contained archive
per graph carrying all of its queries of all classes; the class partition is
presentation-only. The section also documents how to contribute new data
(:doc:`contributing_data`) and the archive file layout
(:doc:`file_structure`).

.. toctree::
   :maxdepth: 1

   cfpq/index
   rpq/index
   mcfpq/index
   contributing_data
   file_structure

.. _reachable_pairs_csv:

Reachable pair counts
---------------------

Reference counts of reachable vertex pairs for every graph × grammar pair in
the dataset: a pair :math:`(u, v)` is reachable if some path from :math:`u`
to :math:`v` is labeled by a string in the language of the grammar's start
symbol. The counts are published per query in the Queries section of the
graph pages; the full table is available as a CSV file. It ships with the
package (``REACHABLE_PAIRS_CSV``), so the API works offline, and is
republished — versioned — on the dataset object storage at
``https://cfpq-data.storage.yandexcloud.net/<major>.0.0/reachable_pairs.csv``.

- **Package API**: ``from flpq_data.dataset import reachable_pairs, REACHABLE_PAIRS_CSV``.
  :func:`flpq_data.dataset.download_reachable_pairs` fetches the versioned copy
  from the object storage into the local data cache; once downloaded,
  :func:`flpq_data.dataset.reachable_pairs` reads it instead of the bundled
  table, so a table updated on the storage is used without reinstalling.
- **CSV file**: `reachable_pairs.csv <https://cfpq-data.storage.yandexcloud.net/6.0.0/reachable_pairs.csv>`_

Columns: ``graph``, ``grammar``, ``category``, ``query_class`` (one of
``cfpq``, ``rpq``, ``mcfpq`` — the names of the ``queries/<class>/``
directories in the graph archives), ``num_reachable_pairs`` (empty when not
yet available).
