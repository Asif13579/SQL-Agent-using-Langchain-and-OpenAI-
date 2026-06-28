import os
import streamlit as st
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_community.agent_toolkits.sql.base import create_sql_agent

# ----------------------------
# LOAD ENV
# ----------------------------
load_dotenv(dotenv_path=".env")
api_key=os.getenv("OPENROUTER_API_KEY")

# ----------------------------
# UI CONFIG
# ----------------------------
st.set_page_config(page_title="SQL Agent Chat",page_icon="📊")
st.title("📊 SQL Agent Chatbot")

# ----------------------------
# DEBUG (remove later if you want)
# ----------------------------
st.write("API Key Loaded:",api_key is not None)

# ----------------------------
# STOP IF NO KEY
# ----------------------------
if not api_key:
    st.error("OPENAI_API_KEY not found. Check your .env file")
    st.stop()
 
# ----------------------------
# LLM
# ----------------------------
llm=ChatOpenAI(model="openai/gpt-4o-mini",api_key=api_key,base_url="https://openrouter.ai/api/v1",temperature=0)

# ----------------------------
# DATABASE
# ----------------------------
db=SQLDatabase.from_uri("sqlite:///company.db")

# ----------------------------
# TOOLKIT + AGENT
# ----------------------------
toolkit=SQLDatabaseToolkit(db=db,llm=llm)

agent=create_sql_agent(llm=llm,toolkit=toolkit,verbose=True,handle_parsing_errors=True)

# ----------------------------
# CHAT MEMORY
# ----------------------------
if "messages" not in st.session_state:
    st.session_state.messages=[]

# show history
for msg in st.session_state.messages:
    with st.chat_message(msg['role']):
        st.markdown(msg['content'])
        
# ---------------------------
# USER INPUT
# ----------------------------
user_input=st.chat_input("Ask or modify database...")

if user_input:

    # Display user's message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    prompt = f"""
You are a SQL assistant.

If the user request involves INSERT, UPDATE or DELETE:
- Generate the SQL query.
- Execute it on the SQLite database.

User request:
{user_input}
"""

    try:
        with st.spinner("Thinking..."):
            result = agent.invoke({"input": prompt})

        answer = result["output"]

        with st.chat_message("assistant"):
            st.markdown(answer)

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

    except Exception as e:
        st.error(f"Error: {e}")


#if user_input:
#    user_input=f"""
#You are a SQL assistant.
#if user request involves insert, update, or delete:
#- generate correct SQL query
#- execute it on SQLite database

#User request: {user_input}
#"""

    # save assistant message
#    st.session_state.messages.append(
#        {'role':'assistant','content':result}
#    )
    