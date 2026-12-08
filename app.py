import os
from dotenv import load_dotenv

import streamlit as st
from google import genai
from google.genai import types

load_dotenv()

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 My First Gemini AI Chatbot")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("Please set your GEMINI_API_KEY in the .env file!")
    st.stop()

client = genai.Client(api_key=API_KEY)

if "chat" not in st.session_state:
    config = types.GenerateContentConfig(
        system_instruction="You are a helpful and friendly AI assistant.",
        temperature=0.7,
    )

    st.session_state.chat = client.chats.create(
        model="gemini-3.5-flash-lite", config=config
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

