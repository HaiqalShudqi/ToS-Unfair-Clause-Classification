#!/usr/bin/env python3
"""Rebuild data_split.csv from your own copy of the ToS 100 CSV and the saved assignments.

Usage: python scripts/rebuild_data_split.py path/to/tos100_dataset.csv
Writes: data/data_split.csv (git-ignored; contains dataset text).
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

if len(sys.argv) != 2:
    sys.exit(__doc__)

source = pd.read_csv(sys.argv[1])
saved = pd.read_csv(ROOT / "data" / "split_assignments.csv")
if len(source) != len(saved):
    sys.exit(f"Row count differs: dataset has {len(source)}, split has {len(saved)}.")

source["_row_id"] = np.arange(len(source))
for column in ("document_ID", "label"):
    if not (source[column].to_numpy() == saved[column].to_numpy()).all():
        sys.exit(f"'{column}' differs from the saved split: wrong dataset version or row order.")

source["text"] = source["text"].fillna("").astype(str)
source["partition"] = saved["partition"].to_numpy()
target = ROOT / "data" / "data_split.csv"
source.to_csv(target, index=False)
print(f"Wrote {target}")
print(source.groupby("partition").size())
