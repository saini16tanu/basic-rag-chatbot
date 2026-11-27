import chromadb
from load_document import load_file
from clean_document import clean_file
from chunk_document import chunk_file
from embeddings import get_embedding_function

# open the Chroma database (saved in the chroma_data folder)
client = chromadb.PersistentClient(path="./chroma_data")
collection = client.get_or_create_collection(
    name="my_pdf",
    embedding_function=get_embedding_function()
)


# save all chunks in Chroma with ids like "chunk0" and their page number
def save_chunks(chunks):
    ids = []
    texts = []
    pages = []
    for i in range(len(chunks)):
        ids.append("chunk" + str(i))
        texts.append(chunks[i].page_content)
        pages.append({"page": chunks[i].metadata["page"]})

    collection.upsert(ids=ids, documents=texts, metadatas=pages)
    print("Saved chunks:", collection.count())


# search the top k chunks for a question
def search_chunks(question, k=3):
    results = collection.query(query_texts=[question], n_results=k)

    found = []
    for i in range(len(results["documents"][0])):
        text = results["documents"][0][i]
        page = results["metadatas"][0][i]["page"]
        found.append({"text": text, "page": page})
    return found


# running this file builds the database
if __name__ == "__main__":
    docs = load_file()
    docs = clean_file(docs)
    chunks = chunk_file(docs)
    save_chunks(chunks)

    question = "What are the office working hours?"
    print("Test question:", question)
    results = search_chunks(question, 3)
    for i in range(len(results)):
        print("Page:", results[i]["page"])
        print(results[i]["text"])
        print("-----")
