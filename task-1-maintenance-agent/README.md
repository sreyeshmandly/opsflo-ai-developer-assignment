# OpsFlo Intelligent Maintenance Agent

## Overview

An AI-powered maintenance complaint classification application developed for the OpsFlo AI Developer Intern Technical Assessment.

The application accepts natural-language maintenance complaints, uses Google's Gemini model to identify the issue category and priority, validates the structured response using Pydantic, and stores the result in SQLite.

## Features

- Natural-language complaint input through the terminal.
- Gemini-based complaint classification.
- Four supported categories: Electrical, Mechanical, Sensor, Unknown.
- Three priority levels: Low, Medium, High.
- Structured JSON output.
- Pydantic schema validation.
- SQLite database persistence.
- Complaint history retrieval.
- Error handling.
- Automated tests using pytest.

## Technology Stack

- Python 3.12
- Google Gen AI SDK
- Gemini 3.5 Flash-Lite
- Pydantic
- SQLite
- python-dotenv
- pytest

## Project Structure

    task-1-maintenance-agent/
    |
    |-- main.py
    |-- classifier.py
    |-- database.py
    |-- models.py
    |-- prompt.py
    |-- requirements.txt
    |-- .env.example
    |
    |-- database/
    |   |-- maintenance.db
    |
    |-- sample_inputs/
    |   |-- complaints.json
    |
    |-- sample_outputs/
    |   |-- classification_examples.json
    |   |-- database_history.json
    |
    |-- tests/
        |-- test_classifier.py
        |-- test_database.py
        |-- test_models.py

## Setup Instructions

### 1. Open the project directory

    cd task-1-maintenance-agent

### 2. Create a virtual environment

    python -m venv .venv

### 3. Activate the virtual environment

    .venv\Scripts\Activate.ps1

### 4. Install dependencies

    pip install -r requirements.txt

### 5. Configure the API key

Copy the example environment file:

    Copy-Item .env.example .env

Open .env and configure:

    GOOGLE_API_KEY=your_actual_google_api_key
    GEMINI_MODEL=gemini-3.5-flash-lite

Never commit the .env file or expose your API key.

## Run the Application

    python main.py

Enter a maintenance complaint when prompted.

Available commands:

- history: Display previously stored complaints.
- exit: Stop the application.

## Example Classification

Input:

    Motor wiring is damaged

Output:

    {
      "complaint": "Motor wiring is damaged",
      "category": "Electrical",
      "priority": "High"
    }

The classification is also stored in the SQLite database.

## Database

Database location:

    database/maintenance.db

Table:

    maintenance_complaints

Columns:

- id
- complaint
- category
- priority
- created_at

The application creates the table automatically when it starts.

## Run Tests

    python -m pytest tests -v

### Verified Test Results

The current implementation passed all 12 automated tests.

Live Gemini integration was also tested with five independent maintenance complaints. All five classifications were successfully stored and retrieved through SQLite.

See sample_outputs for the observed classification results and database history.

## Classification Approach

The application uses an LLM-based classification approach.

The prompt instructs Gemini to select only the supported categories and priority levels. Pydantic validates the returned data before database insertion.

Ambiguous complaints are classified as Unknown when the available information does not support a specific category.

## Limitations

- Classification depends on Gemini API availability.
- Internet access is required for live Gemini requests.
- Classification quality depends on complaint descriptions and model responses.
- Priority assignments should be reviewed by qualified maintenance personnel before operational decisions.
- SQLite is suitable for this demonstration but may not support a large concurrent production workload.

## Assessment Scope

This implementation addresses Task 1 – Intelligent Maintenance Agent (Agentic AI + SQL) of the OpsFlo AI Developer Intern Technical Assessment.
