import os
from langchain_google_genai import ChatGoogleGenerativeAI

# Gemini model name (change it here if your account does not have it)
MODEL_NAME = "gemini-3.7-flash"

# the reply when the answer is not in the chunks
NOT_FOUND = "I don't know. The answer is not in the rulebook."


# give the question and the chunks to Gemini and get a short answer
def generate_answer(question, chunks):
    # the API key is read from the environment, never written in a file
    api_key = os.environ.get("GOOGLE_API_KEY")
    if api_key is None or api_key == "":
        return "GOOGLE_API_KEY is not set. Run: export GOOGLE_API_KEY=your_key"

    # put all chunks together, each with its page number
    context = ""
    for i in range(len(chunks)):
        context = context + "[page " + str(chunks[i]["page"]) + "] " + chunks[i]["text"] + "\n\n"

    prompt = (
        "You are a helpful assistant for the CedarWave Employee Rulebook.\n"
        "Rules:\n"
        "1. Answer ONLY using the chunks below. Do not use outside knowledge.\n"
        "2. Keep the answer short and in simple words.\n"
        "3. At the end, add the page number(s) you used, like [page 5].\n"
        "4. If the chunks do not have the answer, reply exactly: " + NOT_FOUND + "\n\n"
        "Chunks:\n" + context +
        "Question: " + question + "\n"
        "Answer:"
    )

    llm = ChatGoogleGenerativeAI(model=MODEL_NAME, google_api_key=api_key)
    response = llm.invoke(prompt)
    return response.text


if __name__ == "__main__":
    from cross_encoder import rerank_chunks

    question = "What are the standard office working hours?"
    chunks = rerank_chunks(question)
    print("Question:", question)
    print("Answer:", generate_answer(question, chunks))
