import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

BASE_DIR = Path(__file__).resolve().parent


def create_embedding_model():
    load_dotenv(BASE_DIR / ".env")

    if not os.getenv("GOOGLE_API_KEY"):
        raise RuntimeError(
            "GOOGLE_API_KEY is missing. Configure it in the Task 4 .env file."
        )

    model_name = os.getenv(
        "GEMINI_EMBEDDING_MODEL",
        "models/gemini-embedding-001"
    )

    return GoogleGenerativeAIEmbeddings(model=model_name)
