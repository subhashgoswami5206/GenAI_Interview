from rag.qa_chain import run_rag

def evaluate_answer(question, answer) -> str:

    prompt = f"""
    You are a senior technical interviewer.

    Question:
        {question}

        Candidate Answer:
            {answer}

            Using the provided context, evaluate the answer.

            Give:

                - Technical Accuracy (/10)
                - Communication (/10)
                - Completeness (/10)

                Overall Score

                Strengths

                Weaknesses

                Suggestions
                """

    feedback = run_rag(prompt, question)

    return feedback


def evaluate_interview(questions, answers) -> str:
    qa_pairs = "\n\n".join(
        f"Question {index + 1}: {question}\nCandidate Answer: {answer}"
        for index, (question, answer) in enumerate(zip(questions, answers))
    )

    prompt = f"""
    You are a senior technical interviewer.

    Review the full interview below using the provided resume and job description
    context.

    {qa_pairs}

    Give:
        - Overall Score (/100)
        - Technical Accuracy (/10)
        - Communication (/10)
        - Completeness (/10)
        - Strengths
        - Weaknesses
        - Hiring Recommendation
        - Suggestions to improve
    """

    return run_rag(prompt, "Evaluate the full candidate interview.")
