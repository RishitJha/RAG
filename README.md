# CAD GraphRAG Benchmark

A research prototype exploring graph-based retrieval, relational retrieval, text retrieval, and LLM-assisted feature recognition for engineering questions about 3D CAD parts.

## 1. Project Overview

The project investigates two related tasks:

1. **CAD question answering:** Retrieving geometric and topological information from structured CAD data to answer engineering questions.
2. **CAD feature recognition:** Identifying machining features in STEP models using rule-based geometry analysis and LLM-based approaches with different levels of contextual information.

The project is a benchmark and experimental prototype, not a production-ready CAD recognition system.

## 2. CAD Question-Answering Methods

The initial benchmark compares:

- BM25 text retrieval
- Dense-vector retrieval (Llama experiment only)
- Graph retrieval using Kuzu and generated Cypher
- Relational retrieval using SQLite and generated SQL
- Router with fallback when a query returns no result

This is graph-based retrieval, not a fully integrated graph-plus-vector GraphRAG system.

### Dataset

- 30 procedurally generated CAD parts
- 82 benchmark questions
- Categories: lookup, aggregate, topology, cross-source, and knowledge
- STEP export and re-import
- Rule-based geometric and feature extraction

### Preliminary Results

| Model | Cypher | Router | SQL | BM25 |
|---|---:|---:|---:|---:|
| Llama 3.1 8B | 0.561 | 0.780 | 0.768 | 0.488 |
| Qwen 2.5 7B | 0.634 | 0.780 | 0.805 | 0.451 |

Llama dense-vector retrieval achieved 0.488 overall accuracy.

These are preliminary results from individual evaluation runs, not evidence of general performance on arbitrary CAD models.

## 3. CAD Feature Recognition Experiments

A second experimental track evaluates whether language models can identify machining features from CAD-derived information.

The experiments compare different recognition configurations:

- **All definitions:** Full feature definitions supplied to the model.
- **Names only:** Feature names supplied without full definitions.
- **RAG:** Retrieval-augmented contextual information.
- **Hybrid names:** A hybrid recognition configuration using retrieved feature-name context.
- **Hybrid RAG:** A hybrid configuration combining retrieval context and feature information.
- **Rule-based:** Geometric rule-based recognition used as a baseline.

These configurations are experimental approaches. Their results should not be interpreted as proof that retrieval alone improves recognition in every setting.

### Evaluation datasets

| Dataset | Parts | Description |
|---|---:|---|
| Generated | 30 | Procedurally generated benchmark parts |
| Test | 11 | Additional STEP test parts with varied machining features |
| Real | 5–6 | Small real-world STEP evaluation samples, depending on the run |

The 11 additional test models include examples involving:

- Plate pockets and flanges
- Fillets with different radii
- Countersinks
- Counterbores
- Slots
- Mixed machining features

### Evaluation metrics

| Metric | Meaning |
|---|---|
| Type precision | Proportion of predicted feature types that are correct |
| Type recall | Proportion of reference feature types successfully identified |
| Type F1 | Harmonic mean of type precision and recall |
| JSON validity | Proportion of outputs that follow the expected JSON structure |
| Exact part match | Proportion of parts whose predicted feature set exactly matches the reference |

Type F1 evaluates feature-type recognition, whereas exact part match is a stricter whole-part measure.

### Selected experimental observations

One Qwen 2.5 7B hybrid RAG run achieved:

| Dataset | Type precision | Type recall | Type F1 | JSON valid | Exact part match |
|---|---:|---:|---:|---:|---:|
| Generated (30 parts) | 0.96 | 0.75 | 0.85 | 1.00 | 0.40 |
| Test (11 parts) | 0.32 | 0.28 | 0.30 | 1.00 | 0.09 |

This illustrates an important limitation: strong performance on generated parts did not transfer to the additional test parts.

In a separate Qwen 2.5 7B real-part evaluation, the rule-based configuration achieved a type F1 of 0.87 on five samples. A later six-sample run reported the same type F1, with exact part match of 0.33. These small samples are exploratory and should not be treated as reliable estimates of real-world performance.

The complete experiment-level results are retained in the `cad_graphrag1/` directory.

## 4. Repository Structure

    RAG/
    ├── README.md
    ├── requirements.txt
    ├── cad_graphrag_benchmark.ipynb
    ├── cad_graphrag/
    │   ├── step/
    │   ├── results_*.csv
    │   └── ...
    ├── cad_graphrag1/
    │   ├── step/
    │   ├── test_parts/
    │   ├── extra_real_eval.py
    │   ├── real_eval_nist_rules.csv
    │   ├── recognition_all_runs_summary.csv
    │   ├── results_recognition_*.csv
    │   └── ...
    └── test cases/

`cad_graphrag1/` contains the December 14 experimental snapshot, including additional test geometry, cached LLM responses, and recognition and retrieval evaluation outputs.

## 5. Setup

Install Python dependencies:

```bash
pip install -r requirements.txt
```

The notebook was developed in Google Colab. Local Ollama installation and the required language models must be set up separately.

## 6. Limitations

- Synthetic dataset with only 30 generated parts.
- 82 questions generated from a limited number of templates.
- Multiple recognition experiments use small evaluation sets.
- Results vary across model configurations and runs.
- Vector retrieval was tested with Llama only in the initial question-answering benchmark.
- Topology reference answers were derived from SQL data and cross-checked with Cypher, not independently annotated from CAD geometry.
- The router falls back on empty results but does not verify incorrect non-empty answers.
- Recognition performance on generated parts does not necessarily generalize to unseen or real-world STEP models.
- Real-world evaluation samples are too small to establish robust generalization.
- The rule-based recognition baseline is dependent on the implemented geometric rules and feature definitions.

## 7. Research Status

**Research prototype — preliminary benchmark and exploratory CAD feature recognition experiments, December 2026.**

The project establishes an initial workflow for converting STEP-based CAD information into structured data, querying that data through multiple retrieval methods, and experimenting with LLM-assisted machining feature recognition.

Further work is required on independent ground-truth annotation, broader real-world STEP evaluation, reproducibility, and generalization to unseen CAD geometries.
