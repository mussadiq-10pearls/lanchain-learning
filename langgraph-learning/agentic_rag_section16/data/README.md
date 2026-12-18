# Agentic RAG source PDFs

This folder contains PDF source documents used to populate the Agentic RAG Chroma index.

## How it works

`ingestion.py` discovers `.pdf` files in this directory, extracts page text, and stores text chunks in the `agentic_rag` collection. Source metadata includes file path and page number.

## Key points

- PDFs are local source material and may require licensing or handling checks.
- Scanned PDFs need OCR before `pypdf` extraction produces useful text.
- Re-run ingestion after changing, adding, or removing PDFs.
- PDF page extraction can preserve headings poorly; inspect the generated chunks when answers are weak.
