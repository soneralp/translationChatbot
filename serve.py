from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from fastapi import FastAPI
from langserve import add_routes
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

app = FastAPI(
    title="Translate API",
    description="Translate text into different languages",
    version="0.1.0"
)

add_routes(app, chain, path="/translate")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)