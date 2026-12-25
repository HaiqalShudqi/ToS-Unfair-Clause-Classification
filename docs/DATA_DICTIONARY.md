# Data dictionary

## Source dataset (not included), 19 columns

| Column | Meaning |
|---|---|
| `Unnamed: 0` | index retained from the source CSV |
| `A`, `CH`, `CR`, `J`, `LAW`, `LTD`, `PINC`, `TER`, `USE` | unfairness-category indicators, kept as published upstream |
| `document`, `document_ID` | agreement name and identifier |
| `text` | sentence (model input) |
| `label` | 0 = Not Unfair, 1 = Unfair |
| `A_targets`, `CH_targets`, `CR_targets`, `LTD_targets`, `TER_targets` | upstream rationale indexes; not used |

## Common output fields

| Field | Meaning |
|---|---|
| `_row_id` | zero-based row position in the source CSV |
| `partition` | train / validation / test |
| `experiment_id`, `model`, `context`, `seed` | run identity |
| `best_epoch` | epoch with the best validation F1 |
| `prob_unfair`, `y_pred` | softmax probability of class 1; prediction at 0.5 |
| `decision_score` | LinearSVC margin (TF-IDF; prediction at 0) |
| `precision_unfair`, `recall_unfair`, `f1_unfair` | metrics for class 1 |
| `pr_auc`, `pr_auc_average_precision` | average precision |
| `*_mean`, `*_sd` / `*_std` | mean and sample SD over three seeds |

## Statistical outputs

| Field | Meaning |
|---|---|
| `delta_f1_mean_seed`, `delta_f1_A_minus_B` | difference of seed-averaged F1 |
| `contrast` | "new - base" context |
| `interaction_effect` | (change for model A) − (change for model B) |
| `ci_2_5`, `ci_97_5` | 95% percentile bootstrap limits |
| `bootstrap_p`, `p_holm_9_comparisons` | raw and Holm-adjusted p-values |
| `A_correct_B_wrong`, `A_wrong_B_correct` | McNemar discordant counts |

## Diagnostic outputs

| Field | Meaning |
|---|---|
| `window_token_count`, `content_token_count`, `target_token_count` | input, content and target lengths |
| `target_position_bin` | early / middle / late third of the window |
| `window_length_bin` | 64-token bins |
| `*_at_050`, `*_at_tuned` | metrics at 0.5 and at the validation-selected threshold |
