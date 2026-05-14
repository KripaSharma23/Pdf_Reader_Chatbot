import streamlit as st
from utils.rag_chain import ask_question

st.title("📄 PDF Chatbot")

query = st.text_input("Ask a question from the PDF:")

if st.button("Ask"):

    if query:

        answer = ask_question(query)

        st.write("### Answer")
        st.write(answer)