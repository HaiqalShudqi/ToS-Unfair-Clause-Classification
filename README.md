# Evaluating Context Granularity in Transformer-Based Models for Unfair Clause Classification in Terms of Service

Code, notebooks and saved outputs for a study of how much surrounding context helps a model decide whether a Terms of Service (ToS) sentence is potentially unfair.

## Research objectives

1. Compare sentence-only, neighbouring-sentence and document-level context for unfair clause classification.
2. Test whether the effect of context differs between three Transformer encoders.
3. Situate the encoders against a TF-IDF + LinearSVC baseline under the same three settings.

## Main results (test set, mean ± SD of unfair-class F1 over 3 seeds)

| Encoder | Sentence-only | Neighbouring (±1) | Document-level |
|---|---|---|---|
| LegalBERT | 0.727 ± 0.043 (E1) | 0.694 ± 0.055 (E2) | 0.451 ± 0.033 (E3) |
| ModernBERT-base | 0.722 ± 0.028 (E4) | 0.711 ± 0.005 (E5) | 0.441 ± 0.023 (E6) |
| CaseLawModernBERT-base | 0.737 ± 0.025 (E7) | 0.713 ± 0.012 (E8) | 0.454 ± 0.010 (E9) |
| TF-IDF + LinearSVC (single fit) | 0.680 | 0.520 | 0.363 |

Primary inference (paired document-cluster bootstrap, 10,000 resamples, Holm correction):

- Document-level context scores lower than both other settings for all three encoders (adjusted p < 0.001).
- Neighbouring context scores lower than sentence-only for LegalBERT only (adjusted p < 0.001). The difference is not significant for ModernBERT or CaseLawModernBERT.
- No between-encoder difference and no encoder × context interaction is significant after correction.

These statements rest on 15 test agreements. See [limitations](#limitations-and-reproducibility-notes).

## Dataset

ToS 100: 20,417 sentences from 100 agreements; 2,182 (10.7%) are labelled Unfair (1), the rest Not Unfair (0). The dataset is **not included** in this repository; see [data/README.md](data/README.md).

| Partition | Agreements | Sentences | Unfair |
|---|---:|---:|---:|
| Train | 70 | 14,358 | 1,532 |
| Validation | 15 | 3,004 | 324 |
| Test | 15 | 3,055 | 326 |

Splitting is by `document_ID` (seed 42), so no agreement spans two partitions.

## Experimental design

3 encoders × 3 context settings = 9 configurations (E1–E9), each trained with seeds 42, 43 and 44 (27 runs). All inputs are limited to 512 tokens.

| Model | Checkpoint |
|---|---|
| LegalBERT | `nlpaueb/legal-bert-base-uncased` |
| ModernBERT-base | `answerdotai/ModernBERT-base` |
| CaseLawModernBERT-base | `ai-law-society-lab/CaseLawModernBERT-base` |

| Context | Input |
|---|---|
| Sentence-only | The target sentence |
| Neighbouring (±1) | Previous + target + next sentence; the previous sentence has priority if space runs out |
| Document-level | The target plus the nearest whole sentences, alternating left and right, up to 512 tokens |

"Document-level" is therefore a target-preserving window drawn from the agreement, **not** the whole agreement. Full settings: [docs/EXPERIMENT_DESIGN.md](docs/EXPERIMENT_DESIGN.md).

## Repository structure

```text
├── data/            split assignments (no text) and dataset instructions
├── notebooks/       01–05 in execution order; archive/ for superseded notebooks
├── results/
│   ├── transformer/            27-run metrics, predictions, logs
│   ├── baseline_tfidf/         three-context baseline
│   ├── statistical_analysis/   primary seed-level inference
│   ├── category_analysis/      per-category recall
│   ├── diagnostic_analysis/    validation-only thresholds, position, window length
│   ├── sensitivity_analysis/   ensemble-probability bootstrap
│   ├── data_audit/             dataset and split summaries
│   └── archive/                superseded outputs, kept for provenance
├── tables/          manuscript performance table
├── metadata/        run configurations
├── scripts/         split rebuild and result verification
└── docs/            design, data, reproduction, migration, audit, manifest
```

## Notebooks, execution order and dependencies

| # | Notebook | Needs | Produces | Hardware |
|---|---|---|---|---|
| 01 | [Transformer training](notebooks/01_transformer_training_E1-E7.ipynb) | dataset CSV | split, E1–E7 runs, checkpoints | GPU |
| 02 | [Resume and complete](notebooks/02_transformer_resume_E8-E9.ipynb) | dataset, output of 01 | E8–E9 runs; final files for all 27 | GPU |
| 03 | [TF-IDF baseline](notebooks/03_tfidf_context_baseline.ipynb) | dataset, `data_split.csv` | baseline results | CPU |
| 04 | [Validation inference](notebooks/04_validation_inference_document_level.ipynb) | `data_split.csv`, E3/E6/E9 checkpoints from 02 | validation diagnostics | GPU |
| 05 | [Seed-level statistics](notebooks/05_statistical_analysis_seed_level.ipynb) | `test_predictions.csv`, `experiment_results.csv` | primary inference and paper table | CPU |

01 and 02 are **one experiment**. 03, 04 and 05 are independent of each other. Notebook comments are partly in Indonesian.

Superseded notebooks are in [notebooks/archive](notebooks/archive); see [docs/NOTEBOOK_MIGRATION.md](docs/NOTEBOOK_MIGRATION.md).

## Setup

```bash
git clone https://github.com/HaiqalShudqi/ToS-Unfair-Clause-Classification.git
cd ToS-Unfair-Clause-Classification
pip install -r requirements.txt
```

## Reproducing the experiments

**Check the saved results (CPU, no dataset):**

```bash
python scripts/verify_results.py
```

**Re-run the baseline or statistics:** rebuild the split, then run notebook 03 or 05 after pointing the input paths at your files.

```bash
python scripts/rebuild_data_split.py path/to/tos100_dataset.csv
```

**Retrain the Transformers (Kaggle, 2 × Tesla T4 used originally):**

1. Attach the dataset, set `DATA_PATH`, enable GPU and Internet, and run notebook 01.
2. The 27 runs do not fit in Kaggle's 12-hour session limit. Save the output of 01, including `checkpoints/`.
3. Attach that output as an input to notebook 02. It skips complete runs and trains the rest.
4. Attach the output of 02 to notebooks 04 and 05, and update the hard-coded `/kaggle/input/...` paths.

This is checkpoint-based continuation, not one uninterrupted run. Details: [docs/DATA_AND_REPRODUCTION.md](docs/DATA_AND_REPRODUCTION.md).

## Statistical analysis

- **Primary:** F1 per seed, averaged over seeds; paired cluster bootstrap over `document_ID` (B = 10,000); centred bootstrap p-values; Holm correction over each family of nine tests (encoder pairs, context contrasts, interactions).
- **Supplementary:** exact McNemar tests on three-seed probability ensembles. These treat sentences as independent.
- **Sensitivity:** the same bootstrap on ensemble predictions. This is a different estimand and is not interchangeable with the primary analysis.

## Results navigation

| Question | File |
|---|---|
| Performance per configuration | [tables/transformer_performance_seed_mean_sd.csv](tables/transformer_performance_seed_mean_sd.csv) |
| Context effects | [within_model_context_contrasts.csv](results/statistical_analysis/within_model_context_contrasts.csv) |
| Encoder comparisons | [model_pairwise_f1_bootstrap.csv](results/statistical_analysis/model_pairwise_f1_bootstrap.csv) |
| Interactions | [interaction_results_seed_level.csv](results/statistical_analysis/interaction_results_seed_level.csv) |
| Baseline | [tfidf_context_results.csv](results/baseline_tfidf/tfidf_context_results.csv) |
| Categories | [results/category_analysis](results/category_analysis) |
| Everything, with provenance | [docs/FILE_MANIFEST.csv](docs/FILE_MANIFEST.csv) |

## Limitations and reproducibility notes

- The test set has 15 agreements, so intervals are wide and small differences may go undetected. A non-significant result is not evidence of equivalence.
- The bootstrap resamples documents, not training seeds. Three seeds give a limited view of training variability.
- GPU training is not fully deterministic; retrained numbers can differ.
- TF-IDF context budgets count whitespace tokens, not subwords, so its windows differ from the Transformer windows.
- Category recall uses three-seed ensemble predictions and some categories have very few test sentences (A: 9).
- Decision thresholds tuned on validation data were not applied to the test set.
- Model checkpoints are not distributed; checkpoint revisions and exact library versions for training were not all recorded.

## Licence and data usage

Original code and documentation: [MIT](LICENSE). The dataset and pretrained models keep their own terms: see [DATASET_LICENSE_NOTICE.md](DATASET_LICENSE_NOTICE.md). Nothing here is legal advice on whether a clause is unfair.

## Citation

Use [CITATION.cff](CITATION.cff) for this repository and cite the dataset authors (Lippi et al., 2019; Ruggeri et al., 2022).

## Authors
Muhammad Haiqal Shudqi, Muhammad Farhan, Laksita Rachim Sheika Hafiza, Selvia Adzania, Shafadel Lestariyan Lainy
Department of Statistics, Institut Teknologi Sepuluh Nopember, Surabaya, Indonesia
