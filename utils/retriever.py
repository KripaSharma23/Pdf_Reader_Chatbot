from langchain_community.vectorstores import FAISS
from models.embedding_model import load_embedding_model


def load_retriever():

    embeddings = load_embedding_model()

    vector_db = FAISS.load_local(
        "vectorstore",
        embeddings,
        allow_dangerous_deserialization=True
    )

    retriever = vector_db.as_retriever(search_kwargs={"k": 3})

    return retriever


if __name__ == "__main__":

    retriever = load_retriever()

    query = "What is rag?"

    docs = retriever.invoke(query)

    print("Top Retrieved Chunks:\n")

    for i, doc in enumerate(docs):
        print(f"\nChunk {i+1}:\n")
        print(doc.page_content)