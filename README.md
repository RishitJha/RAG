# CAD GraphRAG Benchmark

A small benchmark comparing text RAG, graph-based retrieval, relational retrieval, and a router for answering engineering questions about 3D CAD parts.

## Methods

- BM25 text retrieval
- Dense-vector retrieval (Llama experiment only)
- Graph retrieval using Kuzu and generated Cypher
- Relational retrieval using SQLite and generated SQL
- Router with fallback when a query returns no result

This is graph-based retrieval, not a fully integrated graph-plus-vector GraphRAG system.

## Dataset

- 30 procedurally generated CAD parts
- 82 benchmark questions
- Categories: lookup, aggregate, topology, cross-source, and knowledge
- STEP export and re-import
- Rule-based geometric and feature extraction

## Preliminary Results

| Model | Cypher | Router | SQL | BM25 |
|---|---:|---:|---:|---:|
| Llama 3.1 8B | 0.561 | 0.780 | 0.768 | 0.488 |
| Qwen 2.5 7B | 0.634 | 0.780 | 0.805 | 0.451 |

Llama dense-vector retrieval achieved 0.488 overall accuracy.

These are preliminary results from one evaluation run, not evidence of general performance on arbitrary CAD models.

## Setup

Install Python dependencies:

    pip install -r requirements.txt

The notebook was developed in Google Colab. Local Ollama installation and the required language models must be set up separately.

## Limitations

- Synthetic dataset with only 30 parts.
- 82 questions generated from a limited number of templates.
- One evaluation run per configuration.
- Vector retrieval tested with Llama only.
- Topology reference answers were derived from SQL data and cross-checked with Cypher, not independently annotated from CAD geometry.
- The router falls back on empty results but does not verify incorrect non-empty answers.
- Real-world STEP validation remains future work.

## Status

Research prototype — preliminary benchmark, December 2026.
