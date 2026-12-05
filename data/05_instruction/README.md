# 05_instruction

This directory stores instruction-generation requests, candidate outputs,
quality-audit evidence, manual review, and final instruction datasets.

Starter files:

- generation_prompt_template.txt
- instruction_candidates.jsonl

Expected generated files:

- generation_requests.jsonl
- instruction_candidate_audit.csv
- instruction_candidates_valid.jsonl
- spot_check_review.csv
- instruction_dataset.jsonl
- instruction_dataset_audit.csv
- instruction_train.jsonl
- instruction_eval.jsonl
- qlora_train_formatted.parquet
- qlora_eval_formatted.parquet

The candidate JSONL must initially contain more than 50 grounded candidates.
The notebook audits response length, sentence count, question type, source
references, exact duplicates, near duplicates, verbatim overlap, and template
frequency before selecting the final 50 pairs.
