import os  # Module
import streamlit as st  # streamlit - pack/lib | as = alias

from dotenv import load_dotenv  # dotenv - pack/lib | load_dotenv - func
from google import genai  # google - pack | genai - sub pack
from google.genai import types  # types - module

load_dotenv()  # function

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("Gemini AI Chatbot")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("Please set your GEMINI_API_KEY in the .env file!")
    st.stop()

if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=API_KEY)

if "chat" not in st.session_state:

    config = types.GenerateContentConfig(
        system_instruction="You are a helpful and friendly AI assistant.",
        temperature=0.7,
    )

    st.session_state.chat = st.session_state.client.chats.create(
        model="gemini-3.5-flash-lite", config=config
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Type your message...")

if user_input:

    st.session_state.messages.append({"role": "user", "content": user_input})

    response = st.session_state.chat.send_message(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response.text})

    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        st.write(response.text)
