# Files to keep out of the public repository

| File | Reason |
|---|---|
| `tos100_dataset.csv` / `dataset.csv` | redistribution rights unconfirmed |
| `data_split.csv` | full dataset text; rebuild with `scripts/rebuild_data_split.py` |
| nine `tokens_*.pkl` files (about 121 MB together) | token IDs reconstruct the text; large; pickle files are unsafe to load from untrusted sources |
| `E{3,6,9}_seed{42,43,44}_validation_predictions.csv` | same content as the combined file |
| `experiment_summary_mean_std.csv` | byte-identical to the archived `pipeline_ieee_results_table.csv`; needed only if you re-run A2 as written (optional input) |
| `checkpoints/`, `*.safetensors`, `*.bin`, `*.pt` | model weights |
| Kaggle output ZIPs, `.ipynb_checkpoints/`, `__pycache__/` | temporary files |

If the dataset or `data_split.csv` was ever committed to the GitHub repository, deleting it in a new commit leaves it in the history. Rewrite the history (for example with `git filter-repo`) or start a fresh repository.
