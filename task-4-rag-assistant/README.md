# Task 4 - Retrieval-Based AI Assistant

## Overview

This project implements a Retrieval-Augmented Generation (RAG) assistant for industrial maintenance information.

It loads maintenance documents, splits their contents into smaller chunks, generates embeddings, stores them in ChromaDB, retrieves relevant information for user questions, and generates answers grounded in the retrieved context.

## Features

- Load maintenance knowledge from text documents.
- Split documents using RecursiveCharacterTextSplitter.
- Generate embeddings using Google Gemini.
- Store embeddings in persistent ChromaDB storage.
- Retrieve the three most relevant chunks.
- Generate context-grounded answers using Gemini.
- Display retrieved text, source documents, and similarity scores.
- Reject unsupported questions.
- Log questions, retrieved chunks, source information, scores, and generated answers.

## Technology Stack

- Python 3.12
- Google Gemini API
- LangChain
- ChromaDB
- Google Generative AI embeddings
- Pytest

## Project Structure

    task-4-rag-assistant/
    ├── documents/
    │   ├── machine_safety.txt
    │   ├── maintenance_manual.txt
    │   ├── preventive_maintenance.txt
    │   └── troubleshooting.txt
    ├── logs/
    ├── sample_inputs/
    │   └── questions.json
    ├── sample_outputs/
    │   └── retrieval_examples.json
    ├── tests/
    │   └── test_rag.py
    ├── .env.example
    ├── chunking.py
    ├── document_loader.py
    ├── embeddings.py
    ├── llm_handler.py
    ├── logger.py
    ├── main.py
    ├── requirements.txt
    ├── retriever.py
    └── vector_store.py

## Requirements

- Python 3.12
- Google Gemini API key
- Internet connection

## Installation

Open PowerShell in the project directory:

    cd D:\opsflo-ai-developer-assignment\task-4-rag-assistant

Create a virtual environment:

    python -m venv .venv

Activate it:

    .\.venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

## Environment Configuration

Create a `.env` file in this directory with:

    GOOGLE_API_KEY=your_google_api_key
    GEMINI_CHAT_MODEL=gemini-3.5-flash-lite
    GEMINI_EMBEDDING_MODEL=models/gemini-embedding-001

Never commit `.env` or expose API keys.

## Running the Assistant

Start the application:

    python main.py

On the first run, the application loads the maintenance documents, generates chunks and embeddings, and indexes them in ChromaDB.

Available terminal commands:

- `reindex` - rebuild the knowledge base.
- `exit` - stop the application.

## Retrieval Configuration

- Chunk size: 500 characters
- Chunk overlap: 50 characters
- Vector database: ChromaDB
- Collection: maintenance_documents
- Retrieval strategy: similarity search
- Retrieved chunks: 3
- Embedding model: models/gemini-embedding-001

## Grounded Answer Generation

The assistant supplies retrieved document content to Gemini as context.

Its instructions require it to:

- Answer using only retrieved context.
- Avoid unsupported maintenance procedures and measurements.
- Identify missing information.
- Return an insufficient-information response when the context cannot answer a question.

## Logging

Interactions are appended to:

    logs/retrieval_logs.jsonl

Each record includes:

- Timestamp
- User question
- Retrieved chunk text
- Source document
- Similarity score
- Generated answer

## Sample Inputs and Outputs

Test questions:

    sample_inputs/questions.json

Actual recorded application outputs:

    sample_outputs/retrieval_examples.json

The sample outputs are generated from recorded application interactions.

## Running Tests

    python -m pytest tests -v

The offline test suite covers document loading, chunking, invalid parameters, query validation, retrieval validation, and empty-context handling.

## Limitations

- The knowledge base contains illustrative sample maintenance documents, not manufacturer-approved operating manuals.
- Answer quality depends on the content and relevance of indexed documents.
- Gemini API access requires internet connectivity and a valid API key.
- Similarity scores are not guaranteed measures of factual correctness.
- This implementation is an assessment project, not a certified industrial safety system.
