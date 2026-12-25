# Architecture

## Task 1 - Intelligent Maintenance Agent

```mermaid
flowchart TD
    A[User Complaint] --> B[Python CLI]
    B --> C[Gemini Classification]
    C --> D[Priority Assignment]
    D --> E[Pydantic Validation]
    E --> F[Structured JSON]
    F --> G[SQLite Database]
    G --> H[Confirmation]
```

## Task 4 - Retrieval-Based AI Assistant

```mermaid
flowchart TD
    A[Maintenance Documents] --> B[Document Loader]
    B --> C[Text Chunking]
    C --> D[Gemini Embeddings]
    D --> E[ChromaDB]
    F[User Question] --> G[Query Embedding]
    G --> H[Similarity Retrieval]
    E --> H
    H --> I[Retrieved Chunks]
    I --> J[Gemini LLM]
    J --> K[Grounded Answer]
    I --> L[Retrieval Logs]
    K --> L
```
