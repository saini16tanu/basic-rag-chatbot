import re
from langchain_core.documents import Document
from load_document import load_file
from clean_document import clean_file


# split text into sentences (after . ! or ?)
def make_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text)
    sentences = []
    for i in range(len(parts)):
        if parts[i].strip() != "":
            sentences.append(parts[i].strip())
    return sentences


# sentence-window chunks: 3 sentences per chunk, 1 sentence overlap
def chunk_file(docs):
    chunks = []
    for i in range(len(docs)):
        sentences = make_sentences(docs[i].page_content)
        for j in range(0, len(sentences), 2):
            text = " ".join(sentences[j:j + 3])
            chunks.append(Document(page_content=text, metadata=docs[i].metadata))
            if j + 3 >= len(sentences):
                break
    return chunks


if __name__ == "__main__":
    docs = load_file()
    docs = clean_file(docs)
    chunks = chunk_file(docs)
    print("Total chunks:", len(chunks))
    print(chunks[0].page_content)
