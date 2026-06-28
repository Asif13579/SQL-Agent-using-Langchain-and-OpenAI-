import os
from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_community.agent_toolkits.sql.base import create_sql_agent
from dotenv import load_dotenv

load_dotenv()

os.environ["OPENAI_API_KEY"] =os.getenv("OPENROUTER_API_KEY")

llm=ChatOpenAI(model="gpt-4o-mini",temperature=0,base_url="https://openrouter.ai/api/v1",)

db=SQLDatabase.from_uri("sqlite:///company.db")

toolkit=SQLDatabaseToolkit(db=db,llm=llm)

agent=create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True,
    handle_parsing_errors=True,
    agent_type="tool-calling"
 )
 

response = agent.invoke(
    {"input": "How many employees are there?"}
)

print(response["output"])
 