# Experimental design

## Research objective

Evaluate how context granularity affects binary classification of unfair clauses in Terms of Service documents, and whether the effect differs across Transformer encoders.

## Models and context settings

| Experiment | Encoder | Context |
|---|---|---|
| E1 | Legal-BERT | Sentence-only |
| E2 | Legal-BERT | Neighbouring-sentence |
| E3 | Legal-BERT | Document-level |
| E4 | ModernBERT-base | Sentence-only |
| E5 | ModernBERT-base | Neighbouring-sentence |
| E6 | ModernBERT-base | Document-level |
| E7 | CaseLawModernBERT-base | Sentence-only |
| E8 | CaseLawModernBERT-base | Neighbouring-sentence |
| E9 | CaseLawModernBERT-base | Document-level |

All three encoders use a maximum input length of 512 tokens.

## Data partition

A group-aware 70:15:15 split is performed by `document_ID`, using split seed 42. Thus, all sentences from a single agreement belong to exactly one partition.

The committed split contains 70 train agreements, 15 validation agreements, and 15 test agreements.

## Fine-tuning settings

The supplied configuration records:
- Maximum sequence length: 512
- Batch size: 16
- Learning rate: 2e-5
- Weight decay: 0.01
- Maximum epochs: 5
- Warmup ratio: 0.1
- Training seeds: 42, 43, 44
- Split seed: 42
- Class-weighted cross-entropy is used in the training pipeline to address class imbalance.

## Evaluation

The main unfair-class metrics are precision, recall, and F1-score. Additional metrics include accuracy, macro-F1, and PR-AUC.

Statistical analyses implemented in the notebook:
- McNemar exact test for paired correctness comparisons.
- Paired document-cluster bootstrap for uncertainty intervals and accuracy differences.
- Interaction analysis using differences-in-differences and document-cluster resampling.
- Category-level descriptive analysis.
- TF-IDF + LinearSVC classical baseline with C selected on validation F1.

## Reproduction caution

The committed CSV files are the saved outputs supplied for this repository. If training is rerun, differences may occur due to library versions, hardware, nondeterministic GPU kernels, or changes in upstream model checkpoints. Record the environment and checkpoint revisions when reporting regenerated results.
