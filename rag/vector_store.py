from pathlib import Path

from langchain_chroma import Chroma

from rag.embeddings import get_embeddings


CHROMA_PATH = Path(__file__).resolve().parents[1] / "vector_db"


def create_vector_store(chunks):
    """
    Create and persist vector database.
    """

    embeddings = get_embeddings()

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(CHROMA_PATH),
    )

    return vector_store


def load_vector_store():
    """
    Load existing vector database.
    """

    embeddings = get_embeddings()

    return Chroma(
        persist_directory=str(CHROMA_PATH),
        embedding_function=embeddings,
    )
