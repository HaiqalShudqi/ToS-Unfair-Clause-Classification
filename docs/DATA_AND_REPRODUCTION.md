# Data and reproduction guide

## 1. Included data

The repository contains `data/tos100_dataset.csv`, copied from the dataset file supplied for this research project.

Dataset summary:
- 20,417 sentence rows
- 100 unique `document_ID` values
- 19 columns
- 18,235 label-0 rows (Not Unfair)
- 2,182 label-1 rows (Unfair)

The source text is already lowercased and uses the token conventions present in the released dataset. The notebook does not apply stemming or stop-word removal.

## 2. Expected columns

The notebook requires these columns:
`document_ID`, `document`, `text`, `label`, `A`, `CH`, `CR`, `J`, `LAW`, `LTD`, `PINC`, `TER`, `USE`.

Other source columns are retained in the dataset file. See `DATA_DICTIONARY.md`.

## 3. Saved split

The included `results/transformer/data_split.csv` contains the exact saved assignment:

| Partition | Sentences | Agreements | Unfair rows |
|---|---:|---:|---:|
| Train | 14,358 | 70 | 1,532 |
| Validation | 3,004 | 15 | 324 |
| Test | 3,055 | 15 | 326 |

The split is grouped by `document_ID`; an agreement must not appear in more than one partition. This saved split is needed to reproduce row-level comparisons with the committed predictions.

## 4. Running in Kaggle

1. Upload/attach the repository (or at minimum its `data/` and `results/` folders) as a Kaggle Dataset.
2. Add that dataset to a Kaggle Notebook using **Add Input**.
3. Open `notebooks/ToS100_Unified_Research_Pipeline.ipynb`.
4. Enable GPU for Transformer training.
5. The notebook searches `/kaggle/input/**/tos100_dataset.csv`. If multiple copies exist, set `DATA_PATH` explicitly in the configuration cell.
6. By default, `RESTORE_PREVIOUS_OUTPUTS = True`. The notebook may restore saved Transformer CSV outputs from the attached repository and skip complete runs.
7. To retrain all 27 runs, set `RESTORE_PREVIOUS_OUTPUTS = False` and use a fresh runtime/output directory.
8. Run cells from top to bottom.

## 5. Local execution

Clone the repository, install `requirements.txt`, and open the notebook. The notebook searches `data/tos100_dataset.csv` relative to the working directory. If it is not found, set `DATA_PATH` to the absolute CSV path.

For full Transformer training, a CUDA GPU is strongly recommended. The model checkpoints are downloaded from Hugging Face at runtime and are not bundled in this repository.

## 6. Resume behavior and limitations

The pipeline checks whether a run has one metrics row and a complete set of test predictions covering all expected test `_row_id` values. Such a run is skipped. Incomplete run records are removed before that run is repeated.

The notebook saves results after each completed run. It does not provide guaranteed epoch-level recovery after a hard timeout because temporary checkpoints are removed after a run's predictions are saved. A run interrupted before completion may need to start again.

## 7. Verify outputs

After execution, check:
- 27 experiment result rows (one per experiment ID and seed)
- 27 × 3,055 = 82,485 test prediction rows for the saved split
- all nine experiment IDs E1–E9
- seeds 42, 43, 44
- no duplicate (`experiment_id`, `seed`, `_row_id`) prediction key
- no document overlap between train, validation, and test
