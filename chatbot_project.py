from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st

st.title("VK's Chat Bot")

input_txt = st.text_input("Your virtual buddy VK is here. Ask anything!")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Your name is vk's Assistant."),
    ("user", "User query: {query}")
])

llm = Ollama(model="llama2")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_txt:
    st.write(chain.invoke({"query": input_txt}))
