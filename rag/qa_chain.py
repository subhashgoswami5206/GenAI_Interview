from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI

from rag.retriever import retrieve_context

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

def run_rag(prompt: str, query: str) -> str:
    """
    Generic RAG function.
    Retrieves relevant context and sends it to the LLM.
    """

    docs = retrieve_context(query)

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    final_prompt = f"""
    {prompt}

    CONTEXT:
        {context}
        """

    response = llm.invoke(final_prompt)

    if isinstance(response.content, str):
        return response.content

    return str(response.content)
