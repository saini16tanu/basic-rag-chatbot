from langchain_community.document_loaders import PyPDFLoader

# path of the PDF inside the documents folder
PDF_PATH = "documents/notess.pdf"


# load the PDF, one document per page
def load_file():
    loader = PyPDFLoader(PDF_PATH)
    docs = loader.load()
    return docs


if __name__ == "__main__":
    docs = load_file()
    print("Total pages:", len(docs))
    print(docs[0].page_content[:200])
