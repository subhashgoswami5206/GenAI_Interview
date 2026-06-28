from rag.retriever import retrieve_context


def test_rag():

    query = "What is the Annual Total Compensation?"

    print(f"\nQuery: {query}\n")

    documents = retrieve_context(query)

    print(f"Retrieved {len(documents)} documents\n")

    for idx, doc in enumerate(documents, start=1):

        print("=" * 80)
        print(f"Chunk {idx}")
        print("=" * 80)

        print(doc.page_content[:1000])

        print("\n")


if __name__ == "__main__":
    test_rag()