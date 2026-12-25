import json
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from models import MaintenanceClassification
from prompt import CLASSIFICATION_PROMPT


ENV_FILE = Path(__file__).resolve().parent / ".env"


def create_gemini_client():
    load_dotenv(ENV_FILE)

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GOOGLE_API_KEY is missing. Configure it in the Task 1 .env file."
        )

    return genai.Client(api_key=api_key)


def classify_complaint(complaint: str, client=None):
    complaint = complaint.strip()

    if not complaint:
        raise ValueError("Complaint cannot be empty.")

    if client is None:
        client = create_gemini_client()

    load_dotenv(ENV_FILE)
    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    prompt = CLASSIFICATION_PROMPT.replace("{complaint}", complaint)

    response = client.models.generate_content(
        model=model_name,
        contents=prompt,
        config={
            "temperature": 0.1,
            "response_mime_type": "application/json",
        },
    )

    response_text = response.text

    if not response_text:
        raise ValueError("Gemini returned an empty response.")

    response_text = response_text.strip()
    response_text = re.sub(r"^```(?:json)?\s*", "", response_text)
    response_text = re.sub(r"\s*```$", "", response_text)

    try:
        result = json.loads(response_text)
    except json.JSONDecodeError as exc:
        raise ValueError("Gemini returned invalid JSON.") from exc

    if not isinstance(result, dict):
        raise ValueError("Gemini response must be a JSON object.")

    result["complaint"] = complaint

    return MaintenanceClassification.model_validate(result)
