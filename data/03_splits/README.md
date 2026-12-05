# 03_splits

This directory is populated by the document-level CPT split cell.

Expected generated files:

- cpt_train_pages.jsonl
- cpt_eval_pages.jsonl
- document_split_manifest.csv

The split is performed before tokenization and packing to prevent source
document leakage between continual-pretraining data and held-out perplexity
evaluation data.
