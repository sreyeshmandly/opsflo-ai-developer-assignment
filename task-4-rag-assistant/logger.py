import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "logs" / "retrieval_logs.jsonl"


def log_interaction(
    query: str,
    retrieved_chunks: list,
    answer: str
) -> None:
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "query": query,
        "retrieved_chunks": [
            {
                "source": document.metadata.get("source", "Unknown source"),
                "text": document.page_content,
                "similarity_score": float(score)
            }
            for document, score in retrieved_chunks
        ],
        "generated_response": answer
    }

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(entry, ensure_ascii=False) + "\n")
