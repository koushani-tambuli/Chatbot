
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pathlib import Path
import os
import streamlit as st #web application framework

# Load environment variables
load_dotenv(Path(__file__).resolve().parent / ".env")

# Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq_API_KEY not found in .env")

# Initialize model
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=api_key.strip(),
    temperature=0
)
st.set_page_config(layout="wide")

st.title("Q&A Bot")
st.markdown("My name is Q&A Bot. I can answer your questions. Please ask me anything.")

if "messages" not in st.session_state:
    st.session_state.messages = []
 

for message in st.session_state.messages:
    if message["role"] == "user":
        st.chat_message("user").markdown(message["content"])
    else:
        st.chat_message("assistant").markdown(message["content"])



query= st.chat_input("Ask me anything...")
if query:
   st.session_state.messages.append({"role": "user", "content": query})
   st.chat_message("user").markdown(query)
   response = llm.stream(st.session_state.messages)
   fullres=""
   with st.chat_message("assistant"):
    message_placeholder = st.empty()

    for chunk in response:
        if chunk.content:
            fullres += chunk.content
            message_placeholder.markdown(fullres)

   st.session_state.messages.append(
        {"role": "assistant", "content": fullres}
    )