# step 4 
# goal of this step is to convert the text into embedding(vectors) so the system can search inside the pdf
# think of embeddings like 
#text-->vectors-->stored in vector db --->retrieved when user asks question

# starting of our code
# 1 Import embeddings
# This allows us to use pretrained embedding models
from langchain_huggingface import HuggingFaceEmbeddings
# 2 Function to load model
# We wrap the model inside a function so it can be reused anywhere.
def load_embedding_model():
    """
    Load the embedding model used to convert text into vector embeddings
    """

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embedding_model
# Test block
if __name__ == "__main__":
    model = load_embedding_model()
    print("Embedding model loaded successfully!")