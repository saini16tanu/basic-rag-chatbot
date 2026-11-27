from chromadb.utils import embedding_functions


# Chroma's default embedding (all-MiniLM-L6-v2), runs on your computer, no API key
def get_embedding_function():
    embedding_function = embedding_functions.DefaultEmbeddingFunction()
    return embedding_function


if __name__ == "__main__":
    embedding_function = get_embedding_function()
    vectors = embedding_function(["What are the office working hours?"])
    print("Numbers in one embedding:", len(vectors[0]))
    print("First 5 numbers:", vectors[0][:5])
