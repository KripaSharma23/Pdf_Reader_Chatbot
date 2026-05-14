from models.llm_model import load_llm
from utils.retriever import load_retriever
from prompts.qa_prompts import get_prompt

def ask_question(query):

    llm = load_llm()

    retriever = load_retriever()

    docs = retriever.invoke(query)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = get_prompt(context,query)
    response = llm.invoke(prompt)

    return response.content


if __name__ == "__main__":

    query = "What is RAG"

    answer = ask_question(query)

    print("\nAnswer:\n")

    print(answer)