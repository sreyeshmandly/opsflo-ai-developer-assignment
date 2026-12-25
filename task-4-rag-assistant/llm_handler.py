import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

BASE_DIR = Path(__file__).resolve().parent

SYSTEM_INSTRUCTIONS = """
You are an industrial maintenance assistant.

Answer the user's question using ONLY the supplied retrieved context.

Rules:
1. Do not use outside knowledge.
2. Do not invent maintenance instructions, measurements, or procedures.
3. If the context does not contain sufficient information, clearly state:
   "The available maintenance documents do not provide sufficient information
   to answer this question."
4. If only part of the question is supported, explain which part is supported
   and identify what information is missing.
5. For safety-related questions, repeat only safety instructions present
   in the supplied context.
6. Keep the response clear and practical.

Retrieved context:
{context}

User question:
{question}
"""


def create_chat_model():
    load_dotenv(BASE_DIR / ".env")

    if not os.getenv("GOOGLE_API_KEY"):
        raise RuntimeError(
            "GOOGLE_API_KEY is missing. Configure it in the Task 4 .env file."
        )

    model_name = os.getenv(
        "GEMINI_CHAT_MODEL",
        "gemini-3.5-flash-lite"
    )

    return ChatGoogleGenerativeAI(
        model=model_name,
    )


def generate_answer(llm, question: str, retrieved_chunks: list) -> str:
    if not retrieved_chunks:
        return (
            "The available maintenance documents do not provide "
            "sufficient information to answer this question."
        )

    context_parts = []

    for document, score in retrieved_chunks:
        source = document.metadata.get("source", "Unknown source")
        context_parts.append(
            f"Source: {source}\n"
            f"Content: {document.page_content}\n"
            f"Relevance score: {score:.4f}"
        )

    context = "\n\n".join(context_parts)

    prompt = SYSTEM_INSTRUCTIONS.format(
        context=context,
        question=question
    )

    response = llm.invoke(prompt)

    answer = response.content

    if isinstance(answer, list):
        answer = "\n".join(
            item.get("text", "") if isinstance(item, dict) else str(item)
            for item in answer
        )

    answer = str(answer).strip()

    if not answer:
        raise ValueError("Gemini returned an empty answer.")

    return answer


