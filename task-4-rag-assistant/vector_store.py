from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document

from embeddings import create_embedding_model

BASE_DIR = Path(__file__).resolve().parent
VECTOR_DIRECTORY = BASE_DIR / "vector_db"
COLLECTION_NAME = "maintenance_documents"


def create_vector_store() -> Chroma:
    embeddings = create_embedding_model()

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(VECTOR_DIRECTORY)
    )


def index_documents(
    vector_store: Chroma,
    chunks: list[Document]
) -> int:
    if not chunks:
        raise ValueError("No document chunks were provided.")

    existing_count = vector_store._collection.count()

    if existing_count > 0:
        return existing_count

    ids = [
        f"{chunk.metadata.get('source', 'document')}_{index}"
        for index, chunk in enumerate(chunks)
    ]

    vector_store.add_documents(documents=chunks, ids=ids)

    return vector_store._collection.count()
