# RAG source documents

This folder contains a plain-text company-policy document used by the LangChain RAG examples.

## How it works

The scripts read `company-policy.txt`, create a LangChain `Document`, split the text into chunks, and use it as their retrieval source. The text is therefore used as the grounding context for policy questions.

## Key points

- Keep source documents easy to inspect and verify.
- Document metadata should identify the source file and, when useful, department or page.
- Replace or add documents only after understanding each example's file path and ingestion behavior.
