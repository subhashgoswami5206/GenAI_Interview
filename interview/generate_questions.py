from rag.qa_chain import run_rag

def generate_questions() -> str:
    prompt = """
    You are an experienced technical interviewer.

    Generate 10 interview questions based ONLY on the provided context.

    Rules:
        - 3 HR questions
        - 5 Technical questions
        - 2 Scenario-based questions

        Return only the numbered questions.
        """

    return run_rag(
        prompt,
        "Generate interview questions from the candidate resume and job description."
    )
