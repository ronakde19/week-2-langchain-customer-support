#installation
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
from dotenv import load_dotenv
load_dotenv()

#chatbot creation

prompt = ChatPromptTemplate.from_messages(
  [
      ("system","You are a helpful assistant, help user with their queries"),
      ("user","Question:{question}")   
  ]  
)

# streamlit

st.title("Chatbot creation with langchain")
input_text = st.text_input("Search the topic you want")

#llm call

llm = ChatGoogleGenerativeAI(model='gemini-3.5-flash')
output_parser =StrOutputParser()

# chain formation
chain=prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({'question':input_text})) 

