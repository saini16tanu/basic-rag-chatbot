import chromadb

# 1. OPEN THE VECTOR DATABASE
# ----------------------------------------
client = chromadb.PersistentClient(path="./chroma_data")
collection = client.get_collection(name="my_pdf")


# 2. RETRIEVAL METRICS
# ----------------------------------------

def hit_rate_at_k(retrieved_ids, relevant_ids, k=5):
    """
    Checks whether at least one relevant document
    appears in the top K retrieved documents.
    """
    top_k = retrieved_ids[:k]

    return int(any(doc_id in relevant_ids for doc_id in top_k))


def reciprocal_rank(retrieved_ids, relevant_ids):
    """
    Finds the rank of the first relevant document.
    """
    for rank, doc_id in enumerate(retrieved_ids, start=1):
        if doc_id in relevant_ids:
            return 1 / rank

    return 0.0


# 3. FIND THE CORRECT CHUNK (keyword search, like Ctrl+F)
# ----------------------------------------

skip_words = ["what", "is", "the", "a", "an", "of", "to", "in", "for", "and",
              "how", "do", "i", "can", "my", "are", "does", "with", "on", "who",
              "when", "where", "which", "should", "be", "it", "if", "at", "from",
              "you", "your", "we", "our", "there", "any"]

def get_keywords(question):
    words = question.lower().replace("?", "").split()
    keywords = []
    for i in range(len(words)):
        if words[i] not in skip_words:
            keywords.append(words[i])
    return keywords

def find_relevant_ids(question):
    keywords = get_keywords(question)
    all_data = collection.get()
    ids = all_data["ids"]
    texts = all_data["documents"]

    best_score = 0
    relevant_ids = []
    for i in range(len(ids)):
        text = texts[i].lower()
        score = 0
        for j in range(len(keywords)):
            if keywords[j] in text:
                score = score + 1
        if score > best_score:
            best_score = score
            relevant_ids = [ids[i]]
        elif score == best_score and score > 0:
            relevant_ids.append(ids[i])
    return relevant_ids


# 4. ASK QUESTIONS AND TEST
# ----------------------------------------

while True:
    question = input("\nAsk a question (or type exit): ")
    if question == "exit":
        break

    # Vector search: top 5 chunks
    results = collection.query(query_texts=[question], n_results=5)
    retrieved_ids = results["ids"][0]

    # Correct chunk(s) from keyword search
    relevant_ids = find_relevant_ids(question)

    if len(relevant_ids) == 0:
        print("No matching words found in the PDF. Try another question.")
        continue

    print("Answer:", results["documents"][0][0][:200], "...")
    print("Retrieved:", retrieved_ids)
    print("Correct:", relevant_ids)
    print("Hit@1:", hit_rate_at_k(retrieved_ids, relevant_ids, k=1))
    print("Hit@3:", hit_rate_at_k(retrieved_ids, relevant_ids, k=3))
    print("Hit@5:", hit_rate_at_k(retrieved_ids, relevant_ids, k=5))
    print("RR:", round(reciprocal_rank(retrieved_ids, relevant_ids), 2))