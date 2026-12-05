# Assignment 1A Rubric and Compliance Checklist

Use this as a live checklist. A box should be checked only when the notebook contains code, visible output, and written interpretation.

## Project-wide requirements

- [ ] Exact enterprise label used: Variant 5 - IT Helpdesk & Incident Resolution Bot (Linux Server Operations focus)
- [ ] Same domain corpus used in CPT and instruction fine-tuning
- [ ] Same selected model tokenizer used throughout
- [ ] Model chosen according to verified GPU capacity
- [ ] Reproducibility seed reported
- [ ] Detailed inference or justification follows every major result

## Part A - Step 1: Collection, extraction, and cleaning [2]

- [ ] Source manifest includes title, publisher, URL, page count, access date, and checksum
- [ ] At least 300 PDF pages verified before extraction
- [ ] PDFs extracted page-by-page
- [ ] One raw TXT file saved per source document
- [ ] Length filter implemented and threshold justified
- [ ] Deduplication implemented and method justified
- [ ] English-language filter implemented and method justified
- [ ] Counts reported before and after each cleaning step
- [ ] Percentage reduction reported for each cleaning step
- [ ] Cleaning step with greatest corpus-size impact identified
- [ ] Raw-versus-cleaned examples displayed
- [ ] Final cleaned TXT files copied to `submission/domain_corpus/`

## Part A - Step 2: Tokenization and packing [2]

- [ ] CPT 90/10 split performed at document level before tokenization
- [ ] Pretrained tokenizer loaded from selected model
- [ ] No custom tokenizer trained
- [ ] BOS and EOS IDs inspected and reported
- [ ] Each document wrapped with BOS/EOS boundaries
- [ ] Document token IDs flattened into one stream per split
- [ ] Fixed-length sequence packing implemented
- [ ] Context/block length stated and justified
- [ ] Packed dataset saved as Parquet
- [ ] Total token count reported
- [ ] Average document length in tokens reported
- [ ] Number of packed sequences reported
- [ ] Parquet schema and sample row displayed

## Part A - Step 3: Model loading and architecture [2]

- [ ] Model loaded with `AutoModelForCausalLM.from_pretrained()`
- [ ] Actual precision and gradient-checkpointing settings reported
- [ ] Total parameters reported
- [ ] Trainable parameters reported
- [ ] Number of decoder layers reported
- [ ] Number of attention heads reported
- [ ] Hidden size reported
- [ ] Head dimension calculated and reported
- [ ] `lm_head` output dimension checked against vocabulary size
- [ ] Three fixed domain prompts defined
- [ ] Base-model outputs for all three prompts saved before CPT

## Part A - Step 4: CPT training and loss [2]

- [ ] Packed data wrapped in a PyTorch Dataset class
- [ ] Hyperparameter table shown
- [ ] Learning rate, batch size, accumulation, warmup, steps/epochs, and sequence length justified
- [ ] Custom `TrainerCallback` captures loss at every logging step
- [ ] Loss-versus-step plot displayed
- [ ] Starting loss discussed relative to expected pretrained range
- [ ] Lowest/final loss and percentage change reported
- [ ] Plateau region identified and interpreted
- [ ] Instability, spikes, or divergence checked
- [ ] Final CPT model and tokenizer saved to persistent storage

## Part A - Step 5: Evaluation [2]

### Domain perplexity
- [ ] Same untouched evaluation split used for both models
- [ ] Standard no-gradient cross-entropy loop used
- [ ] Base-model perplexity reported
- [ ] CPT-model perplexity reported
- [ ] Percentage perplexity reduction calculated
- [ ] Result interpreted honestly, without forcing the expected 10-40 percent range

### Catastrophic forgetting
- [ ] Three general-domain prompts unrelated to Linux/IT used
- [ ] Base and CPT outputs presented side-by-side
- [ ] Retained/Degraded verdict assigned for every prompt
- [ ] Verdict justified using correctness, coherence, and relevance

## Part B1 - Instruction dataset [2]

- [ ] Cleaned TXT files from Part A used as the source
- [ ] 40-50 final quality pairs included; target is 50
- [ ] JSONL contains only `instruction` and `response` keys
- [ ] Every answer is source-grounded
- [ ] Exact LLM generation prompt included in notebook, if used
- [ ] Required sentence included exactly: "Each response must be a concise 1–3 sentence answer in your own words. Do not copy text verbatim."
- [ ] Every final response contains at least 30 words
- [ ] Factual, procedural, and comparative questions included
- [ ] Coverage matrix shows representation across all source documents
- [ ] Duplicate and near-duplicate checks performed
- [ ] Verbatim-copy checks performed
- [ ] Template families classified
- [ ] Any template above 20 percent automatically flagged
- [ ] 10-15 pairs randomly spot-checked; target is 15
- [ ] Spot-check includes source support, correctness, wording, length, and type
- [ ] Final data split 80 percent training / 20 percent evaluation
- [ ] Train/evaluation counts reported

## Part B2 - QLoRA [2]

- [ ] CPT checkpoint from Part A used
- [ ] 4-bit quantization configured with BitsAndBytes
- [ ] PEFT LoRA configuration shown
- [ ] One permitted adapter selected
- [ ] Adapter B settings used unless a documented reason supports another choice: r=16, alpha=32, q_proj/v_proj
- [ ] Model chat template used for SFT formatting
- [ ] `SFTTrainer` used
- [ ] Number and percentage of trainable adapter parameters reported
- [ ] Training/evaluation losses shown
- [ ] Final adapter and tokenizer/config saved

## Part B3 - Evaluation [1]

- [ ] Same three domain prompts reused exactly
- [ ] Base, CPT, and CPT+QLoRA outputs compared
- [ ] Factual correctness discussed
- [ ] Procedural ordering discussed
- [ ] Comparative distinction discussed
- [ ] Difference between CPT gains and SFT gains explained

## Submission

- [ ] `Assignment_1A_CPT_QLoRA.ipynb` executes from top to bottom
- [ ] Notebook outputs are visible
- [ ] HTML exported after final clean execution
- [ ] `instruction_dataset.jsonl` included
- [ ] `domain_corpus/*.txt` included
- [ ] No absolute local paths or hidden credentials remain
- [ ] Final folder opens cleanly and all referenced files exist
