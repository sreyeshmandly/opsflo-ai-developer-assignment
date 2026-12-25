# Assumptions

## Task 1
- Complaints are submitted as natural-language text.
- Categories: Electrical, Mechanical, Sensor, Unknown.
- Priorities: Low, Medium, High.
- Ambiguous complaints must not receive unsupported classifications.
- SQLite stores complaint records.
- Gemini performs AI-based classification.

## Task 4
- The knowledge base contains maintenance-related documents.
- Answers must be grounded in retrieved document content.
- Unsupported questions must receive an insufficient-information response.
- ChromaDB stores document embeddings.
- Gemini generates embeddings and answers.

## General
- Python 3.12.10 is the verified development environment.
- API credentials are provided through environment variables.
- Both tasks must run independently.

