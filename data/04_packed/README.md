# 04_packed

This directory is populated after the pretrained model tokenizer is selected.

Expected generated files:

- cpt_train.parquet
- cpt_eval.parquet

The tokenizer wraps documents with BOS and EOS boundaries, flattens each
split into a token stream, and slices the stream into fixed-length sequences.

These files must not be downloaded from another project because their token
IDs depend on the exact tokenizer and context length selected in this project.
