import argparse
from pathlib import Path

from chunking import split_documents
from document_loader import load_documents
from embeddings import create_embedding_model
from llm_handler import create_chat_model, generate_answer
from logger import log_interaction
from retriever import retrieve_documents
from vector_store import create_vector_store, index_documents

BASE_DIR = Path(__file__).resolve().parent
DOCUMENT_DIRECTORY = BASE_DIR / "documents"


def build_knowledge_base(vector_store, force_reindex=False):
    if force_reindex:
        vector_store.delete_collection()

        # Recreate the collection after deletion.
        vector_store = create_vector_store()

    current_count = vector_store._collection.count()

    if current_count == 0:
        documents = load_documents(DOCUMENT_DIRECTORY)
        chunks = split_documents(documents)
        count = index_documents(vector_store, chunks)

        print(f"Indexed {count} document chunks.")
    else:
        print(f"Loaded existing knowledge base with {current_count} chunks.")

    return vector_store


def main():
    parser = argparse.ArgumentParser(
        description="OpsFlo Retrieval-Based Maintenance Assistant"
    )
    parser.add_argument(
        "--reindex",
        action="store_true",
        help="Rebuild the ChromaDB collection from source documents."
    )
    args = parser.parse_args()

    print("=" * 58)
    print("       OPSFLO RETRIEVAL-BASED AI ASSISTANT")
    print("=" * 58)

    vector_store = create_vector_store()
    vector_store = build_knowledge_base(vector_store, args.reindex)
    llm = create_chat_model()

    print("\nKnowledge base ready.")
    print("Commands: exit | reindex")
    print("-" * 58)

    while True:
        question = input("\nQuestion: ").strip()

        if question.lower() in {"exit", "quit"}:
            print("Assistant stopped.")
            break

        if question.lower() == "reindex":
            vector_store = build_knowledge_base(
                vector_store,
                force_reindex=True
            )
            continue

        if not question:
            print("Please enter a question.")
            continue

        try:
            retrieved = retrieve_documents(
                vector_store,
                question,
                top_k=3
            )

            print("\nRetrieved chunks:")

            for index, (document, score) in enumerate(retrieved, start=1):
                print(f"\nChunk {index} - {document.metadata.get('source')}")
                print(f"Similarity score: {score:.4f}")
                print(document.page_content)

            answer = generate_answer(llm, question, retrieved)

            print("\nGenerated answer:")
            print(answer)

            log_interaction(question, retrieved, answer)
            print("\nInteraction logged successfully.")

        except Exception as exc:
            print(f"\nProcessing failed: {exc}")


if __name__ == "__main__":
    main()
