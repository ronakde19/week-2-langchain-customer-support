#installation
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

#chatbot creation

prompt = ChatPromptTemplate.from_messages(
  [
      ("system","You are a helpful customer support assistant, help user with their queries"),
      ("user","Question:{question}")   
  ]  
)

#llm call

llm = ChatGoogleGenerativeAI(model='gemini-3.5-flash')
output_parser =StrOutputParser()

# chain formation
chain=prompt|llm|output_parser

while (True):
    input_text = input("You :")

    if input_text.lower() == "exit":
        print("Bot: Goodbye!")
        break
    
    response = (chain.invoke({'question':input_text}))
    print(f"Bot: {response}")

