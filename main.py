from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
import os

load_dotenv()

model = ChatOpenAI(model="gpt-4.1-nano", temperature=0.1)

system_prompt = "Translate the following text into {language}"
prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{text}")
])

parser = StrOutputParser()
chain = prompt_template | model | parser

response = chain.invoke({"language": "Turkish", "text": "Hello, how are you?"})

print(response)