# Data and reproduction guide

## Data

See [data/README.md](../data/README.md). Required columns: `document_ID`, `document`, `text`, `label`, `A`, `CH`, `CR`, `J`, `LAW`, `LTD`, `PINC`, `TER`, `USE`.

## Original environment

| Item | Value |
|---|---|
| Training | Kaggle, 2 × Tesla T4, PyTorch 2.11.0+cu130 |
| Training run 1 (notebook 01) | started 2026-11-28; stopped by the session limit during E8 |
| Training run 2 (notebook 02) | 2026-11-29; restored 21 runs, trained 6 |
| Validation inference | 2026-12-24, one Tesla T4, about 30 minutes |

Exact `transformers` versions and Hugging Face checkpoint revisions were not recorded.

## Inputs to each notebook on Kaggle

Paths are hard-coded to the author's inputs. Update them before running.

| Notebook | Variable | Point it to |
|---|---|---|
| 01, 02 | `DATA_PATH` | dataset CSV |
| 02 | (automatic search) | a folder with `experiment_results.csv`, `test_predictions.csv`, `training_logs.csv`, `checkpoints/` |
| 03 | `DATA_PATH`, `SPLIT_PATH` | dataset CSV; `data_split.csv` |
| 04 | `CHECKPOINT_ROOT` | `checkpoints/` from notebook 02 (`E3`, `E6`, `E9` × 3 seeds) |
| 05 | `INPUT_ROOT` | any folder holding the complete `test_predictions.csv` and `experiment_results.csv` |

Keep those four file names: the notebooks search for them by name.

## Verification performed while organising this repository

Re-executed on CPU (numpy 2.5.4, pandas 3.0.6, scikit-learn 1.9.1, scipy 1.18.1):

| Item | Outcome |
|---|---|
| Split generation code | same partition for every row |
| Notebook 03 and archived A1 | all outputs match |
| Notebook 05 | all numeric outputs match (differences ≤ 3e-16) |
| Sensitivity and ensemble interaction cells of A2 | match |
| Threshold and target-position cells of notebook 04 | match |
| Window-length cell of notebook 04 | non-empty bins match; newer pandas omits the 18 empty rows |
| Category recall | matches |

Not re-run: Transformer training, validation inference, and the archived McNemar and earlier bootstrap cells.

The nine per-run validation files equal the combined file, which alone is included. Recomputed validation F1 at 0.5 matches the training logs within 0.001 (E6 seeds 43 and 44 differ slightly).

## After a new training run, check

- 27 result rows and 27 × 3,055 = 82,485 prediction rows
- no duplicate (`experiment_id`, `seed`, `_row_id`)
- no agreement in two partitions
- save new outputs separately; do not overwrite the committed results
