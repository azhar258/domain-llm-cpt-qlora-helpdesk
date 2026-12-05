#  Domain-Specific LLM

## Locked project framing

**Enterprise variant:** Variant 5 - IT Helpdesk & Incident Resolution Bot  
**Focus:** Linux Server Operations and Incident Resolution  
**Pipeline:** Raw PDFs -> extraction and cleaning -> tokenization and packing -> continual pre-training -> evaluation -> instruction dataset -> QLoRA SFT -> final comparison

This repository is a learning-first scaffold. The final submission must still contain a fully executed notebook and exported HTML with visible outputs.

## Development rule

For every rubric item, complete five things:

1. Explain the purpose in your own words.
2. Implement the code.
3. Display evidence or output.
4. Interpret the result.
5. Mark the rubric checklist only after verification.

## Recommended execution orders

1. Put legitimate source PDFs in `data/00_source_pdfs/`.
2. Record every source in `data/source_manifest.csv`.
3. Extract page-by-page to `data/01_raw_text/`.
4. Clean, deduplicate, and language-filter into `data/02_clean_text/`.
5. Copy final cleaned corpus files to `submission/domain_corpus/`.
6. Split documents before tokenization; reserve 10 percent for CPT evaluation.
7. Tokenize with the selected model tokenizer, add BOS/EOS, pack, and save Parquet.
8. Inspect the base model and save baseline outputs for three fixed domain prompts.
9. Run CPT, log loss with a custom callback, plot the curve, and save the checkpoint.
10. Compare base and CPT perplexity on the same held-out split.
11. Run three general prompts for catastrophic-forgetting analysis.
12. Build and audit 50 final instruction-response pairs.
13. Split instruction data 80/20 and train Adapter B with QLoRA.
14. Re-run the same three domain prompts and compare all model stages.
15. Execute all notebook cells from a fresh runtime and export HTML.

## Key non-negotiable rules

- Use at least 300 PDF pages; target more than 300 valid pages for safety.
- Use the same domain corpus in Part A and Part B.
- Use the selected model tokenizer throughout; do not train or mix tokenizers.
- Keep the CPT evaluation documents untouched by training.
- Use the same three domain prompts at baseline and after QLoRA.
- Include detailed inferences, observations, and justifications.
- Final instruction responses must be at least 30 words and written in original wording.
- Spot-check 10-15 random pairs; this scaffold uses 15.
- Flag any instruction template occurring in more than 20 percent of pairs.
- The mandatory deliverables are the executed notebook, exported HTML, final JSONL, and cleaned corpus TXT files.

## Model selection

Do not fill `model.name_or_path` until the GPU check cell has been run. The base model must be small enough to make CPT practical on the available GPU, and the same compatible model/checkpoint should be used for QLoRA to minimize risk.
