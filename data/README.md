# Data

The ToS 100 sentence-level CSV is not redistributed here (see [the notice](../DATASET_LICENSE_NOTICE.md)).

1. Obtain ToS 100 from the upstream project, <https://github.com/federicoruggeri/Memnet_ToS> (`local_database/ToS_100`).
2. Check it matches the version used here: 20,417 rows, 100 `document_ID` values, 2,182 rows with `label = 1`, 19 columns. The study's CSV has SHA-256 `7339d56c227e7db3785a3d7aa274b5cdba556c9c20fb4d931eef214dedbfab8e`. An upstream copy may differ in layout; this has not been compared.
3. Run `python scripts/rebuild_data_split.py path/to/tos100_dataset.csv` to create `data/data_split.csv`.

`split_assignments.csv` holds `_row_id` (zero-based row position in the study CSV), `document_ID`, `label` and `partition`. It contains no text.
