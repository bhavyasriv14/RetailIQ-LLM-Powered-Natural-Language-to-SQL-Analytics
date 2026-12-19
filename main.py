import streamlit as st
from langchain_helper import get_few_shot_db_chain

st.title("AtliQ T Shirts: Database Q&A 👕")

@st.cache_resource
def get_chain():
    return get_few_shot_db_chain()

question = st.text_input("Question: ")

if question:
    chain = get_chain()
    response = chain.invoke({"query": question})

    st.header("Answer")
    st.write(response["result"])