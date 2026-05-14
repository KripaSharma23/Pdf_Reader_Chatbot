from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.pdf_loader import load_pdf


def split_documents():

    docs = load_pdf("data/rag.pdf")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = text_splitter.split_documents(docs)

    return chunks


if __name__ == "__main__":

    chunks = split_documents()

    print("Total Chunks:", len(chunks))

    print("\nFirst Chunk:\n")

    print(chunks[0].page_content)