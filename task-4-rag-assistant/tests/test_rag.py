from langchain_core.documents import Document
import pytest

from chunking import split_documents
from document_loader import load_documents
from llm_handler import generate_answer
from retriever import retrieve_documents


def test_document_loading():
    documents = load_documents("documents")

    assert len(documents) >= 3
    assert all(document.page_content for document in documents)
    assert all("source" in document.metadata for document in documents)


def test_chunking():
    source = Document(
        page_content="Maintenance instruction. " * 100,
        metadata={"source": "test.txt"}
    )

    chunks = split_documents([source], chunk_size=100, chunk_overlap=20)

    assert len(chunks) > 1
    assert all(len(chunk.page_content) <= 100 for chunk in chunks)
    assert all(chunk.metadata["source"] == "test.txt" for chunk in chunks)


def test_chunking_invalid_parameters():
    with pytest.raises(ValueError):
        split_documents([], chunk_size=0)

    with pytest.raises(ValueError):
        split_documents([], chunk_size=100, chunk_overlap=100)


def test_empty_query_rejected():
    with pytest.raises(ValueError):
        retrieve_documents(None, "   ")


def test_invalid_top_k_rejected():
    with pytest.raises(ValueError):
        retrieve_documents(None, "conveyor vibration", top_k=0)


def test_no_context_returns_insufficient_information():
    answer = generate_answer(None, "Who invented the telephone?", [])

    assert "do not provide sufficient information" in answer
