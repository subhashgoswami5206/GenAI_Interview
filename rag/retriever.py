from rag.vector_store import load_vector_store


def get_retriever():
    """
    Create retriever from vector store.
    """

    vector_store = load_vector_store()

    return vector_store.as_retriever(
        search_type="mmr",
        search_kwargs={"k": 3},
    )


def retrieve_context(query: str):
    """
    Retrieve relevant chunks.
    """

    retriever = get_retriever()

    documents = retriever.invoke(query)

    return documents
