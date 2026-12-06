# ToS 100 — Unfair Clause Classification

**Research project:** *Evaluating Context Granularity in Transformer-Based Models for Unfair Clause Classification in Terms of Service*

This repository contains the dataset file used in the project, a unified end-to-end notebook, the saved Transformer experiment outputs, and instructions for reproducing the analysis.

The repository is organized so that another researcher can clone/download it, add it as a Kaggle Input (or run locally with suitable hardware), and access the data and precomputed outputs without searching for separate files.

---

## Repository contents

```text
ToS-Unfair-Clause-Classification/
│
├── README.md
├── requirements.txt
├── environment.yml
├── .gitignore
├── CITATION.cff
├── LICENSE
├── DATASET_LICENSE_NOTICE.md
│
├── data/
│   └── tos100_dataset.csv
│
├── docs/
│   ├── DATA_AND_REPRODUCTION.md
│   ├── DATA_DICTIONARY.md
│   ├── EXPERIMENT_DESIGN.md
│   └── FILE_MANIFEST.csv
│
├── notebooks/
│   └── ToS100_Unified_Research_Pipeline.ipynb
│
└── results/
    │
    ├── README.md
    │
    ├── baseline/
    │   ├── tfidf_svm_bootstrap_ci.csv
    │   ├── tfidf_svm_test_metrics.csv
    │   ├── tfidf_svm_test_predictions.csv
    │   └── tfidf_svm_validation_tuning.csv
    │
    ├── category_analysis/
    │   ├── category_distribution.csv
    │   └── category_level_results.csv
    │
    ├── data_audit/
    │   ├── class_distribution.csv
    │   └── dataset_audit.csv
    │
    ├── metadata/
    │   ├── experiment_config.json
    │   ├── export_manifest.csv
    │   └── repository_summary.json
    │
    ├── sensitivity_analysis/
    │   ├── f1_sensitivity_10000.csv
    │   └── interaction_sensitivity_10000.csv
    │
    ├── statistical_analysis/
    │   ├── bootstrap_results_revised.csv
    │   ├── interaction_results_corrected_10000.csv
    │   └── mcnemar_results_revised.csv
    │
    ├── tables/
    │   └── ieee_results_table_revised.csv
    │
    └── transformer/
        ├── classification_reports.csv
        ├── data_split.csv
        ├── data_split_summary.csv
        ├── experiment_results.csv
        ├── test_predictions.csv
        └── training_logs.csv
```

### What's included?

| Item | Description |
|---|---|
| `data/tos100_dataset.csv` | The ToS 100 sentence-level dataset used in the supplied experiment |
| `notebooks/ToS100_Unified_Research_Pipeline.ipynb` | Unified notebook for data audit, split, Transformer experiments, statistical analysis, and TF-IDF + LinearSVC baseline |
| `results/transformer/experiment_results.csv` | Per-experiment, per-seed evaluation metrics for the 27 Transformer runs |
| `results/transformer/test_predictions.csv` | Test predictions and unfair-class probabilities for all Transformer runs |
| `results/transformer/data_split.csv` | Saved train/validation/test assignment used by the experiments |
| `results/transformer/training_logs.csv` | Epoch-level training and validation logs |
| `results/metadata/experiment_config.json` | Main hyperparameters, model IDs, contexts, and seed settings |
| `docs/` | Data dictionary, experimental design, and reproduction instructions |

The repository includes precomputed Transformer outputs so that users can inspect the reported experiments and run the statistical analysis without necessarily retraining all models. The notebook also contains the training pipeline for reproducing the model runs.

---

## Dataset overview

The included CSV contains:

- **20,417** sentence records
- **100** Terms of Service documents/agreements
- **19** columns
- Binary target: `0 = Not Unfair`, `1 = Unfair`
- **18,235** Not Unfair records and **2,182** Unfair records

The dataset is sentence-level: each row represents a sentence associated with a ToS document. `document_ID` identifies the source agreement and is used for group-aware data splitting.

See [`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md) for column descriptions.

### Dataset provenance and rights

The dataset file is included to make this research repository convenient to run. Its original source is the ToS 100 / Memnet_ToS dataset. See [`DATASET_LICENSE_NOTICE.md`](DATASET_LICENSE_NOTICE.md) for source and redistribution notes.

**Important:** the repository maintainer must confirm that redistribution of the original dataset is permitted by the dataset's upstream terms before making this repository public. This repository does not assign a new license to third-party dataset content.

---

## Experimental design

The experiment compares three Transformer encoders under three context settings:

| Model | Sentence-only | Neighbouring-sentence | Document-level |
|---|---:|---:|---:|
| Legal-BERT | E1 | E2 | E3 |
| ModernBERT-base | E4 | E5 | E6 |
| CaseLawModernBERT-base | E7 | E8 | E9 |

All Transformer conditions use a maximum input length of **512 tokens**. The same document-level split is used across configurations.

- Data split: 70% train, 15% validation, 15% test, grouped by `document_ID`
- Split seed: 42
- Training seeds: 42, 43, 44
- Total Transformer runs: 9 configurations × 3 seeds = 27 runs
- Main metrics: accuracy, unfair precision, unfair recall, unfair F1, macro-F1, and PR-AUC
- Statistical analysis: McNemar test, document-cluster bootstrap, and interaction analysis
- Classical baseline: TF-IDF + LinearSVC

The detailed design is described in [`docs/EXPERIMENT_DESIGN.md`](docs/EXPERIMENT_DESIGN.md).

---

## Quick start — Kaggle (recommended)

### Option A: Run the saved analysis first

This is the quickest way to inspect the saved Transformer outputs and run downstream analysis without repeating all Transformer training.

1. Download this repository as a ZIP from GitHub, or add the repository files as a Kaggle Dataset.
2. In Kaggle, create a new Notebook.
3. Add this repository as a Kaggle Input. The input should contain:
   - `data/tos100_dataset.csv`
   - `results/transformer/experiment_results.csv`
   - `results/transformer/test_predictions.csv`
   - `results/transformer/data_split.csv`
   - `results/transformer/training_logs.csv`
4. Open `notebooks/ToS100_Unified_Research_Pipeline.ipynb` in Kaggle.
5. Enable GPU if you plan to run or resume Transformer training.
6. Keep `RESTORE_PREVIOUS_OUTPUTS = True` in the configuration cell. The notebook attempts to restore the precomputed run records and predictions from the attached input.
7. Run cells from top to bottom.

The notebook checks that each experiment/seed has one result record and a complete test prediction set before skipping it. Statistical analysis and the TF-IDF + LinearSVC baseline are then executed.

### Option B: Re-run all 27 Transformer runs from scratch

1. Follow steps 1–5 above.
2. Set `RESTORE_PREVIOUS_OUTPUTS = False` in the configuration cell.
3. Start with a fresh Kaggle session/output directory.
4. Run the notebook from top to bottom with GPU enabled.

This option retrains all nine configurations for three seeds. It can take a long time and requires sufficient GPU time and disk space.

### Option C: Run locally

Clone the repository:

```bash
git clone https://github.com/HaiqalShudqi/ToS-Unfair-Clause-Classification.git
cd ToS-Unfair-Clause-Classification
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Open the notebook:

```bash
jupyter lab notebooks/ToS100_Unified_Research_Pipeline.ipynb
```

The notebook attempts to find `data/tos100_dataset.csv` automatically. For Transformer training, use a CUDA-capable GPU and ensure Hugging Face model downloads are accessible. CPU-only execution is not recommended for the full experiment.

---

## Model checkpoints

The model weights are **not** stored in this GitHub repository. The notebook downloads the checkpoints from Hugging Face when required:

| Model | Checkpoint |
|---|---|
| Legal-BERT | `nlpaueb/legal-bert-base-uncased` |
| ModernBERT-base | `answerdotai/ModernBERT-base` |
| CaseLawModernBERT-base | `ai-law-society-lab/CaseLawModernBERT-base` |

Check the exact CaseLawModernBERT checkpoint against the version used in the original experiment and manuscript before reproducing training. The model ID is recorded in `results/metadata/experiment_config.json` and the notebook configuration.

---

## Outputs

The notebook writes generated files to `tos100_experiment/` under the runtime output directory. Outputs include:

- Dataset audit and class/category summaries
- Data split and split summary
- Per-seed Transformer metrics and mean/standard-deviation summary
- Classification reports and test predictions
- Training logs
- Bootstrap, McNemar, and interaction-analysis tables
- IEEE summary table
- TF-IDF + LinearSVC tuning results, test metrics, predictions, and bootstrap interval
- A reporting ZIP containing selected result tables

The precomputed artifacts committed in `results/` are the saved Transformer experiment artifacts supplied for this repository. Statistical-analysis outputs and baseline outputs are generated by the notebook when it is run; they are not represented as precomputed files unless present in the repository.

---

## Reproducibility and interpretation notes

1. Use the included `data_split.csv` when comparing against the supplied Transformer predictions. Regenerating the split may change row assignments and invalidate direct row-level comparisons.
2. The saved test predictions contain 27 run-level predictions, each covering the same test rows.
3. The saved results are the supplied experiment outputs; they should not be silently replaced by newly trained outputs.
4. Bootstrap resampling is document-clustered by `document_ID`, not independently by sentence.
5. The main bootstrap iteration count in the supplied experiment configuration is 2,000. The interaction analysis uses its separately configured 10,000 iterations in the notebook.
6. The baseline uses the same split; C is selected using validation F1, then the test set is evaluated.
7. A run interrupted before a complete prediction file is saved may need to be repeated. The current pipeline removes temporary model checkpoints after a run's predictions are saved; it does not guarantee epoch-level recovery after a hard runtime interruption.
8. The repository is a research reproduction resource, not a legal determination of whether a particular clause is unfair.

---

## Citation

If you use this repository, cite the research project and the upstream dataset/model sources. The `CITATION.cff` file provides a placeholder citation that the repository owner should complete before publication.

## Issues and contributions

Please open a GitHub Issue for reproducibility problems, incorrect paths, missing dependencies, or discrepancies between saved outputs and regenerated results.

## File integrity

SHA-256 checksums and file sizes for the included dataset and saved experiment artifacts are listed in [`docs/FILE_MANIFEST.csv`](docs/FILE_MANIFEST.csv). Use these values to verify that downloaded files have not changed.
