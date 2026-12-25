# Notebook migration

Notebook code is unchanged. Only file names and locations changed, plus the recovery noted for notebook 02.

| Supplied file | Now | Status |
|---|---|---|
| `tos100-final-optimized-experimental-pipeline (4).ipynb` | `notebooks/01_transformer_training_E1-E7.ipynb` | final, first session |
| `tos100-resume-e8-e9-final-pipeline (3).ipynb` | `notebooks/02_transformer_resume_E8-E9.ipynb` | final, second session; recovered |
| `tfidf-three-context-experiment (2).ipynb` | `notebooks/03_tfidf_context_baseline.ipynb` | final baseline |
| `tos100-document-level-validation-inference (2).ipynb` | `notebooks/04_validation_inference_document_level.ipynb` | final diagnostic |
| `tos100-statistical-analysis-seed-level-final (2).ipynb` | `notebooks/05_statistical_analysis_seed_level.ipynb` | primary statistics |
| `03-baseline-tfidf-svm (1).ipynb` | `notebooks/archive/A1_tfidf_sentence_only_baseline.ipynb` | superseded |
| `tos100-statistical-analysis-revised (3).ipynb` | `notebooks/archive/A2_statistical_analysis_ensemble.ipynb` | superseded; source of sensitivity files |
| `ToS100_Unified_Research_Pipeline.ipynb` (old repository) | `notebooks/archive/A3_unified_pipeline_unexecuted.ipynb` | no saved outputs; produced none of the supplied results as far as can be shown |

## Why 01 and 02 stay separate

They are two Kaggle sessions of one experiment. 02 repeats the setup, restores the 21 finished runs, trains E8 and E9, and applies a completeness check before analysis. Merging them would hide how the results were produced. Notebook 01 ends inside training because of the time limit, so its later cells have no output.

The statistics cells inside 01/02 (B = 2,000, ensemble predictions) are superseded by notebook 05.

## Baselines

| | A1 (superseded) | 03 (final) |
|---|---|---|
| Contexts | sentence-only | all three |
| Final fit | train + validation | train only |
| Sentence-only test F1 | 0.691 | 0.680 |
| Bootstrap intervals | yes | no |

Do not mix numbers from the two. A1's intervals do not apply to the models in 03.

## Old repository folders

`baseline/` → `results/archive/sentence_only_tfidf/`; `statistical_analysis/` and `tables/ieee_results_table_revised.csv` → `results/archive/ensemble_statistics/`; `data_audit/`, `category_analysis/`, `sensitivity_analysis/`, `metadata/` → under `results/` or `metadata/`; duplicated `results/metadata/` removed; `results/metadata/repository_summary.json` dropped (hand-made summary now covered by the README).
