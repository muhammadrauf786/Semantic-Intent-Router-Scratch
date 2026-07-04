# Custom Semantic Intent Router

![License](https://img.shields.io/badge/license-MIT-blue.svg)

This repository implements a lightweight **Semantic Intent Router** in Python from scratch. Sending every user query directly to a massive LLM is computationally expensive and slow. Semantic routers act as a fast, heuristic-based orchestration layer that classifies the intent of a query and routes it to a specialized system (e.g., standard RAG, SQL-Agent, or simple fallback).

> **White-Hat Educational Disclaimer:** This tool simulates embedding and vector-search behavior using token frequency and cosine similarity for educational orchestration design. It complies fully with GitHub's Terms of Service and Community Guidelines. 

## Features
- **Route Definitions:** Easily configure declarative routes via sets of canonical utterances.
- **Cosine Similarity Engine:** Calculates semantic overlap between the incoming query and route examples without needing external embedding APIs.
- **Threshold Gating:** Prevents out-of-domain queries from matching by enforcing a strict similarity threshold.

## Setup
1. Clone the repository.
2. (Optional) Install `pytest`:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the module to test the router:
```bash
python src/router.py
```

Run tests using:
```bash
pytest tests/
```

## License
MIT License. See the `LICENSE` file for details.
