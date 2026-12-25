# Audit report

Basis: the uploaded copy of the repository, seven notebooks and the result folder. The live GitHub repository could not be fetched, and **the manuscript was not supplied**.

## Part 1. Findings before restructuring

| Notebook | Purpose | Verdict |
|---|---|---|
| Final optimized pipeline | split, context construction, training | authoritative for E1–E7; session ended during E8 |
| Resume E8–E9 | completes E8, E9 | authoritative for the final 27-run files |
| Statistical analysis revised | ensemble-based statistics, sensitivity | superseded |
| 03 baseline TF-IDF | sentence-only baseline | superseded |
| Document-level validation inference | validation diagnostics | final, validation only |
| TF-IDF three-context | baseline for three settings | final |
| Statistics, seed-level final | primary inference | final |

The existing repository had one unified notebook without outputs, described statistics and checkpoint behaviour that did not match the supplied notebooks (it said temporary checkpoints are removed; 01/02 keep them), held no seed-level results, and included the dataset.

Consistency with the stated design: 9 configurations, 3 seeds, 512 tokens, document split with seed 42 and 70/15/15 agreement counts all match the code and outputs.

## Part 2. Issues to resolve before publication

1. **Check the manuscript's interaction claims.** Earlier ensemble analyses report one significant interaction (LegalBERT vs ModernBERT, document-level minus neighbouring; Holm p = 0.002 to 0.018). The final seed-level analysis finds none (that contrast: effect 0.027, 95% CI −0.005 to 0.063, Holm p = 1.0).
2. **Check claims about neighbouring context.** Only LegalBERT shows a significant drop from sentence-only.
3. **Check claims about encoder ranking.** No pairwise difference survives Holm correction. LegalBERT vs ModernBERT with neighbouring context has an unadjusted interval just below zero but adjusted p = 0.38.
4. **Check which baseline numbers are cited.** Sentence-only F1 is 0.680 (final) or 0.691 (superseded).
5. **Check any sensitivity-analysis numbers.** The only supplied sensitivity files use ensemble predictions, whose F1 differs from the seed mean (for E2: bootstrap mean 0.737 vs 0.697).
6. **Notebook 02 is truncated** (exactly 1,228,800 bytes). The final export cell is lost. Download it again from Kaggle.
7. **Manuscript tables cannot be checked.** `tables/` holds only the performance table; add other tables after comparing with the paper.
8. **No error-analysis artefact** was supplied, although the design lists one. False-positive and false-negative counts exist only in the validation diagnostics and TF-IDF confusion matrices.
9. **Unknown file:** `interaction_results_final_10000.csv` is produced by none of the notebooks. Its values match an earlier method that used the bootstrap mean as the point estimate (inference from the numbers). Archived; delete if not needed.
10. **Dataset rights** are unconfirmed, and the old repository included the CSV. Check the GitHub history.
11. **Incomplete metadata:** author names in `CITATION.cff`; checkpoint revisions; `transformers` version; confirmation that the CaseLawModernBERT ID matches the model cited in the paper (notebook 01 carries a comment asking for this).
12. **Methodology wording** the paper should match: "document-level" is a window of at most 512 tokens; early stopping patience is 2; TF-IDF counts whitespace tokens; category recall is ensemble-based.

No methodology was changed and no result values were edited.
