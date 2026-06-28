from rag.qa_chain import ask_question

question = "What is your annual salary ?"

answer = ask_question(question)

print("\nAnswer:\n")
print(answer)