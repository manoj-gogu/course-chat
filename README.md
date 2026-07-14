# Course Chat

> Query any course syllabus in natural language — instantly see what skills you'll gain and why they matter for your career.

![Demo](assets/demo.gif)

## Architecture

```
User Query
    │
    ▼
┌─────────────────────────┐       ┌──────────────────────────┐
│  Python FastAPI          │◄─────►│  Java Spring Boot         │
│  Retrieval Service       │       │  Indexing Service         │
│  :8000                   │       │  :8080                    │
│                          │       │                           │
│  • FAISS vector index    │       │  • Syllabi ingestion      │
│  • Bi-encoder retrieval  │       │  • Overlapping chunking   │
│  • Cross-encoder rerank  │       │  • In-memory chunk store  │
└──────────┬───────────────┘       └──────────────────────────┘
           │
    ┌──────▼──────┐
    │  C++ Module  │
    │  (pybind11)  │
    │  • clean_text│
    │  • chunk_text│
    └─────────────┘
```

## Performance

| Operation | Latency |
|---|---|
| Syllabus indexing (200 pages) | ~100ms |
| Natural language query | < 2s |
| C++ text preprocessing | ~10ms |

## Quick Start

```bash
docker compose up --build
```

### Index a syllabus

```bash
curl -X POST http://localhost:8000/index \
  -H "Content-Type: application/json" \
  -d '{
    "course_code": "CSE574",
    "syllabus_text": "Introduction to Machine Learning. Topics: supervised learning, neural networks, gradient descent, model evaluation..."
  }'
```

### Query it

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{
    "course_code": "CSE574",
    "question": "What skills will I learn that are relevant to data engineering jobs?",
    "top_k": 5
  }'
```

**Response:**

```json
{
  "course_code": "CSE574",
  "question": "What skills will I learn that are relevant to data engineering jobs?",
  "results": [
    {
      "chunk": "Topics include supervised learning, neural networks...",
      "retrieval_score": 0.82,
      "rerank_score": 4.91
    }
  ],
  "latency_ms": 187.4
}
```

## Services

| Service | Tech | Port | Responsibility |
|---|---|---|---|
| `retrieval-service` | Python, FastAPI, FAISS | 8000 | Embedding, retrieval, reranking |
| `indexing-service` | Java 21, Spring Boot | 8080 | Chunking, storage |
| `performance-module` | C++17, pybind11 | — | Fast text preprocessing |

## CI / CD

GitHub Actions runs on every push:
- Java unit tests (JUnit 5)
- Python retrieval tests (pytest)
- C++ build verification (cmake)

Coverage target: **80%**

## Building the C++ module locally

```bash
pip install pybind11
cmake -S performance-module -B performance-module/build
cmake --build performance-module/build
```

## Tech Stack

- **Python** · FastAPI · sentence-transformers · FAISS · cross-encoder
- **Java 21** · Spring Boot 3 · Maven
- **C++17** · pybind11
- **Docker** · GitHub Actions
