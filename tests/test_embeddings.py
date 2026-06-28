from rag.embeddings import get_embeddings


def test_embeddings():

    print("Loading embedding model...")

    embeddings = get_embeddings()

    text = "Artificial Intelligence is transforming businesses."

    vector = embeddings.embed_query(text)

    print(f"Text: {text}")
    print(f"Vector Length: {len(vector)}")
    print(f"First 10 Values: {vector[:10]}")

    print("\nEmbedding test passed successfully!")


if __name__ == "__main__":
    test_embeddings()