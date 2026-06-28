from rag.document_loader import load_document
from rag.text_splitter import split_documents
from rag.vector_store import create_vector_store


def ingest_document(file_path: str):

    print("Loading document...")
    docs = load_document(file_path)

    print("Splitting document...")
    chunks = split_documents(docs)

    print(f"Created {len(chunks)} chunks")

    print("Creating vector store...")
    create_vector_store(chunks)

    print("Document indexed successfully")
    return len(chunks)

if __name__ == "__main__":
    ingest_document("D:/FSDS_AI_Projects/Gen AI Project/NexusAI/documents/PaloAltoSoft.pdf")