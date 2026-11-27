from load_document import load_file


# remove extra new lines and spaces from every page
def clean_file(docs):
    for i in range(len(docs)):
        text = docs[i].page_content
        text = text.replace("\n", " ")
        text = " ".join(text.split())
        docs[i].page_content = text
    return docs


if __name__ == "__main__":
    docs = load_file()
    docs = clean_file(docs)
    print("Cleaned pages:", len(docs))
    print(docs[0].page_content[:200])
