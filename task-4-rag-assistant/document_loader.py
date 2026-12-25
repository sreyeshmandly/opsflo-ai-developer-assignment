from pathlib import Path
from langchain_core.documents import Document


def load_documents(directory: str | Path) -> list[Document]:
    directory = Path(directory)

    if not directory.exists():
        raise FileNotFoundError(f"Document directory not found: {directory}")

    documents = []

    for file_path in sorted(directory.glob("*.txt")):
        text = file_path.read_text(encoding="utf-8").strip()

        if not text:
            continue

        documents.append(
            Document(
                page_content=text,
                metadata={"source": file_path.name}
            )
        )

    if not documents:
        raise ValueError(f"No non-empty .txt documents found in {directory}")

    return documents
