#!/usr/bin/env python3
"""Check the committed results against the committed predictions. No GPU or dataset needed.

Usage (from anywhere): python scripts/verify_results.py
"""
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import (accuracy_score, average_precision_score, f1_score,
                             precision_score, recall_score)

ROOT = Path(__file__).resolve().parents[1]
failures = []


def read(path):
    return pd.read_csv(ROOT / path)


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failures.append(name)


def metrics(y, pred, score):
    return [accuracy_score(y, pred), precision_score(y, pred, zero_division=0),
            recall_score(y, pred, zero_division=0), f1_score(y, pred, zero_division=0),
            average_precision_score(y, score)]


COLS = ["accuracy", "precision_unfair", "recall_unfair", "f1_unfair", "pr_auc"]

split = read("data/split_assignments.csv")
test_ids = set(split.loc[split.partition == "test", "_row_id"])
docs = split.groupby("partition").document_ID.agg(set)
check("no document appears in two partitions",
      sum(map(len, docs)) == len(set().union(*docs)))

pred = read("results/transformer/test_predictions.csv")
saved = read("results/transformer/experiment_results.csv").set_index(["experiment_id", "seed"])
groups = pred.groupby(["experiment_id", "seed"])
check("27 runs, each covering exactly the test rows",
      len(groups) == 27 and all(set(g._row_id) == test_ids and len(g) == len(test_ids)
                                for _, g in groups))
check("per-run metrics match experiment_results.csv",
      all(np.allclose(metrics(g.label, (g.prob_unfair >= 0.5).astype(int), g.prob_unfair),
                      saved.loc[key, COLS].astype(float), atol=1e-8)
          for key, g in groups))

table = read("tables/transformer_performance_seed_mean_sd.csv").set_index("experiment_id")
grouped = saved.reset_index().groupby("experiment_id")
check("paper table means and SDs match the runs",
      all(np.allclose(grouped[c].mean(), table[c + "_mean"]) and
          np.allclose(grouped[c].std(), table[c + "_sd"]) for c in COLS))

tp = read("results/baseline_tfidf/tfidf_test_predictions.csv")
tr = read("results/baseline_tfidf/tfidf_context_results.csv").set_index("context")
check("TF-IDF metrics match predictions", all(
    np.allclose(metrics(g.label, g.y_pred, g.decision_score),
                tr.loc[c, COLS[:4] + ["pr_auc_average_precision"]].astype(float))
    for c, g in tp.groupby("context")))

for row in read("docs/FILE_MANIFEST.csv").itertuples():
    data = (ROOT / row.path).read_bytes() if (ROOT / row.path).exists() else b""
    if hashlib.sha256(data).hexdigest() != row.sha256:
        check("checksum " + row.path, False)

print(f"\n{len(failures)} failure(s)")
raise SystemExit(bool(failures))
