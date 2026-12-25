# Experimental design

As implemented in notebooks 01/02 (training), 03 (baseline) and 05 (statistics).

## Configurations

| Encoder | Sentence-only | Neighbouring | Document-level |
|---|---|---|---|
| LegalBERT | E1 | E2 | E3 |
| ModernBERT-base | E4 | E5 | E6 |
| CaseLawModernBERT-base | E7 | E8 | E9 |

## Split

Agreements are assigned 70/15/15. The code draws 12,000 random permutations (seed 42) and keeps the one that best matches the corpus unfair rate and 70/15/15 sentence shares. It stops if any partition's unfair rate deviates by more than 2 percentage points (achieved maximum: 0.10).

## Context construction

Each agreement is tokenised once per tokenizer; offset mapping assigns tokens to sentences. Special tokens count toward the 512 limit. A target sentence is never truncated (the run stops instead).

- **Neighbouring:** previous then next sentence. A sentence that does not fit is cut, keeping the side nearest the target.
- **Document-level:** whole sentences at increasing distance, left then right. Expansion stops entirely at the first sentence that does not fit.

Mean input length in tokens: LegalBERT 40.7 / 117.8 / 481.0; ModernBERT and CaseLawModernBERT 39.1 / 112.9 / 483.0 (sentence-only / neighbouring / document-level).

## Training

| Setting | Value |
|---|---|
| Optimiser | AdamW, learning rate 2e-5, weight decay 0.01 |
| Schedule | linear warm-up (10%) and decay |
| Batch size | 16 (split across 2 GPUs with DataParallel) |
| Epochs | at most 5; early stopping, patience 2 |
| Model selection | best validation unfair-class F1 |
| Loss | cross-entropy with inverse-frequency class weights from the training split |
| Precision | fp16 autocast |
| Seeds | 42, 43, 44 |
| Test decision rule | probability ≥ 0.5 |

## Metrics

Accuracy, unfair-class precision, recall and F1, macro-F1, PR-AUC (average precision).

## TF-IDF + LinearSVC

Word unigrams and bigrams, `min_df=2`, `max_df=0.95`, sublinear TF, at most 100,000 features, balanced class weights. `C` in {0.1, 1, 10} chosen by validation F1 (1.0, 0.1, 0.1 for the three settings). Vectorizer and classifier are fitted on training data only. The 512 budget counts whitespace tokens.

## Statistical analysis

| Analysis | Unit | Notes |
|---|---|---|
| F1 confidence intervals and contrasts | document cluster, B = 10,000, seed 2026 | F1 per seed, then averaged |
| Interaction (difference-in-differences) | same resamples | nine tests, Holm |
| McNemar (supplementary) | sentence | three-seed ensemble; Holm within encoder |
| Sensitivity | document cluster, B = 10,000 | ensemble probabilities |

## Category and diagnostic analyses

- Category recall: share of Unfair sentences in each category that the three-seed ensemble detects. Categories can overlap.
- Validation diagnostics (E3, E6, E9): threshold that maximises validation F1, and performance by target position and window length. The test set is not used. Tuned-threshold scores are measured on the data used for tuning, so they are optimistic.

No standalone qualitative error analysis was supplied.
