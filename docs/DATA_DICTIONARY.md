# Data dictionary

The file `data/tos100_dataset.csv` has 20,417 rows and 19 columns. Each row represents one sentence from a Terms of Service document.

| Column | Meaning / use |
|---|---|
| `Unnamed: 0` | Original row/index field retained from the source CSV |
| `A` | Indicator for unfairness category A |
| `CH` | Indicator for unfairness category CH |
| `CR` | Indicator for unfairness category CR |
| `J` | Indicator for unfairness category J |
| `LAW` | Indicator for unfairness category LAW |
| `LTD` | Indicator for unfairness category LTD |
| `PINC` | Indicator for unfairness category PINC |
| `TER` | Indicator for unfairness category TER |
| `USE` | Indicator for unfairness category USE |
| `document` | Agreement/document name |
| `document_ID` | Identifier for the source agreement; used for group-aware splitting and cluster bootstrap |
| `label` | Binary target: 0 = Not Unfair, 1 = Unfair |
| `text` | Sentence text used as model input |
| `TER_targets` | Category-specific target/annotation field retained from source |
| `LTD_targets` | Category-specific target/annotation field retained from source |
| `A_targets` | Category-specific target/annotation field retained from source |
| `CH_targets` | Category-specific target/annotation field retained from source |
| `CR_targets` | Category-specific target/annotation field retained from source |

The upstream Memnet_ToS README states that the category columns represent identified unfairness categories. It documents legal-rationale target annotations for `A`, `CH`, `CR`, `LTD`, and `TER`; the other category columns are present as category indicators, but no rationale-target columns are provided for them in this CSV. The `*_targets` values encode positional indexes referring to the corresponding knowledge-base text files in the upstream project. Those knowledge-base files are not included in this repository, so the target indexes are retained as source fields but are not decoded here.

The abbreviations are kept exactly as published by the upstream dataset; do not expand them unless citing the original dataset documentation.

## Labels and category indicators

- `label = 0`: Not Unfair
- `label = 1`: Unfair

The category indicator columns are used for category-level descriptive analysis. They do not replace the binary classification target.
