from langchain_community.vectorstores import FAISS
from models.embedding_model import load_embedding_model
from utils.text_splitter import split_documents


def create_vector_store():

    chunks = split_documents()

    embeddings = load_embedding_model()

    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local("vectorstore")

    return vectorstore


if __name__ == "__main__":

    vector_db = create_vector_store()

    print("Vector Database Created Successfully!")

    print("Total Vectors:", vector_db.index.ntotal)