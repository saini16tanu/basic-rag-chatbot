from cross_encoder import rerank_chunks
from generate_answer import generate_answer

print("===== CedarWave Rulebook Chatbot =====")
print("Type 'exit' to stop.")

while True:
    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("Bye!")
        break
    if question == "":
        continue

    # step 1: find the best chunks (retrieve + re-rank)
    results = rerank_chunks(question)

    # step 2: Gemini writes a short answer from those chunks
    try:
        answer = generate_answer(question, results)
        print("\nBot:", answer)
    except Exception as error:
        # for example: wrong API key, no internet, or free limit reached
        print("\nBot: Sorry, Gemini gave an error:", error)
