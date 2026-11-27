from sentence_transformers import CrossEncoder
from vector_database import search_chunks

# small re-ranking model (downloaded the first time)
model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


# used for sorting: returns the score of one chunk
def get_score(chunk):
    return chunk["score"]


# search top 10 chunks, give each a new score, keep the best 3
def rerank_chunks(question, top_k=3):
    chunks = search_chunks(question, 10)

    # make pairs of (question, chunk text)
    pairs = []
    for i in range(len(chunks)):
        pairs.append([question, chunks[i]["text"]])

    # the cross-encoder scores how well each chunk answers the question
    scores = model.predict(pairs)
    for i in range(len(chunks)):
        chunks[i]["score"] = float(scores[i])

    # highest score first
    chunks.sort(key=get_score, reverse=True)
    return chunks[:top_k]


if __name__ == "__main__":
    question = "Can I accept gifts from suppliers?"
    print("Test question:", question)
    results = rerank_chunks(question)
    for i in range(len(results)):
        print("Page:", results[i]["page"], "| Score:", round(results[i]["score"], 2))
        print(results[i]["text"])
        print("-----")
