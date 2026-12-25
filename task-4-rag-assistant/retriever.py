from langchain_chroma import Chroma


def retrieve_documents(
    vector_store: Chroma,
    query: str,
    top_k: int = 3
):
    query = query.strip()

    if not query:
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    return vector_store.similarity_search_with_relevance_scores(
        query,
        k=top_k
    )
