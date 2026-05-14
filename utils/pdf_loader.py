from langchain_community.document_loaders import PyPDFLoader


def load_pdf(file_path):
    """
    Load PDF file and return documents
    """

    loader = PyPDFLoader(file_path)

    documents = loader.load()

    return documents


if __name__ == "__main__":

    docs = load_pdf("data/rag.pdf")

    print("Total Pages:", len(docs))

    print("\nFirst Page Content:\n")

    print(docs[0].page_content)