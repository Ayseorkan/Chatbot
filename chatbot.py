from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st  

model = OllamaLLM(model="gemma3")


template = "Question: {question}\nAnswer:"

prompt= ChatPromptTemplate.from_template(template)

chain=prompt | model

st.title("Chatbot with OllamaLLM")

user_input = st.text_input("Ask a question:", key="input")
if st.button("Send"):
    response = chain.invoke({"question": user_input})
    st.write("Answer:", response)

