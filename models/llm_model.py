from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()


def load_llm():

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.2,
        api_key=os.getenv("groq_api")
    )

    return llm


if __name__ == "__main__":

    llm = load_llm()

    response = llm.invoke("What is Rag?")

    print(response.content)