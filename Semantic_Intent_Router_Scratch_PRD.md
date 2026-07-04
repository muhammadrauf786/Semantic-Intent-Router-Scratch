# Product Requirements Document (PRD)

**Project Title:** Python Custom Semantic Router (Semantic Intent Router Scratch)
**Category:** Python & Go - Advanced AI & Custom Engines
**Target Audience:** AI Architects, Backend Engineers.

## 1. Executive Summary & Objective
Before sending a query to a complex LLM pipeline, it's often more efficient to classify the query's intent and route it to a specialized smaller model or logic branch. This project builds a lightweight Semantic Intent Router from scratch in Python. It uses a mock embedding strategy and cosine similarity to route incoming user queries to predefined intent routes (e.g., `billing`, `technical_support`, `general_chat`).

## 2. Core Features & Capabilities
- **Route Definitions:** Define routes using a set of canonical utterance examples.
- **Mock Embedder:** Simulates TF-IDF/Vector embeddings for demonstration without external API dependencies.
- **Cosine Similarity Routing:** Calculates cosine similarity between the query and route examples to determine the best match.
- **Fallback Logic:** Falls back to a default route if similarity scores do not exceed a strict threshold.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `math`, `collections`, `typing`

### 3.1 Required Directory Structure
```text
Semantic_Intent_Router_Scratch/
├── Semantic_Intent_Router_Scratch_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── router.py
└── tests/
    └── test_router.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** AI Architecture / Orchestration.
- **Commit Strategy:** 
  - `init semantic intent router project`
  - `implement TF-IDF mock embedder and cosine similarity`
  - `add routing thresholds and unit tests`

## 5. Security & Edge Cases
- **Out of Domain Queries:** Handled via a configurable confidence threshold. If no route matches closely enough, it returns a safe `None` or default fallback route.
- **Empty Queries:** Handled cleanly returning the fallback route immediately.
