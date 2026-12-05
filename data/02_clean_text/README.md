# 02_clean_text

This directory is populated by the cleaning-pipeline cell.

Expected generated files:

- clean_pages.jsonl
- DOC001.txt
- DOC002.txt
- DOC003.txt

The cleaning pipeline performs:

1. Unicode and whitespace normalisation
2. Length filtering
3. Exact page deduplication
4. English-document filtering

The generated TXT files form the final cleaned domain corpus.
