# OpsFlo AI Developer Intern Assignment

## Overview
Two independent Python projects developed for the OpsFlo AI Developer Intern Technical Assessment.

## Selected Tasks
1. Task 1 - Intelligent Maintenance Agent (Agentic AI + SQL)
2. Task 4 - Retrieval-Based AI Assistant (RAG Basics)

## Technologies
- Python 3.12.10
- Google Gemini API
- SQLite
- Pydantic
- LangChain
- ChromaDB
- Pytest

## Project Structure
- task-1-maintenance-agent/
- task-4-rag-assistant/
- documentation/
- README.md
- requirements.txt
- .gitignore

## Prerequisites
- Windows 10 or later
- Python 3.12
- pip
- Google Gemini API key
- Internet connection

## Task 1 - Installation and Execution

Open PowerShell in the repository root:

    Set-Location "D:\opsflo-ai-developer-assignment\task-1-maintenance-agent"

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    Copy-Item .env.example .env

Add your Google Gemini API key to the .env file.

Run:

    python main.py

Commands:
- history: Display stored complaints.
- exit: Stop the application.

Run tests:

    python -m pytest tests -v

Sample files:
- sample_inputs/complaints.json
- sample_outputs/classification_examples.json
- sample_outputs/database_history.json

## Task 4 - Installation and Execution

Open a separate PowerShell terminal:

    Set-Location "D:\opsflo-ai-developer-assignment\task-4-rag-assistant"

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    Copy-Item .env.example .env

Add your Google Gemini API key to the .env file.

Run:

    python main.py

Commands:
- reindex: Rebuild the document knowledge base.
- exit: Stop the application.

Run tests:

    python -m pytest tests -v

Sample files:
- sample_inputs/questions.json
- sample_outputs/retrieval_examples.json

## Environment Variables

Task 1:
- GOOGLE_API_KEY
- GEMINI_MODEL

Task 4:
- GOOGLE_API_KEY
- GEMINI_CHAT_MODEL
- GEMINI_EMBEDDING_MODEL

Never commit .env files or expose API keys.

## Shared Documentation

The documentation folder contains:

- architecture.md
- assumptions.md
- tradeoffs.md
- production_improvements.md

## Testing

Each task has an independent pytest test suite. Run tests from its respective project directory.

## Limitations

Task 4 uses illustrative maintenance documents, not manufacturer-approved operating manuals.

These implementations are assessment projects and are not certified industrial safety systems.

## Security

API keys are stored in local .env files. Virtual environments, local databases, vector stores, and runtime logs are excluded from version control.
