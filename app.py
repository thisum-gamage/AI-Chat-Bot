import os
import time
import streamlit as st

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError

MODEL_OPTIONS = {
    "⚡ Gemini 3.5 Flash-Lite": "gemini-3.5-flash-lite",
    "🎈 Gemini Helium": "gemini-helium",
    "💧 Gemini 4 Hydrogen": "gemini-4-hydrogen",
    "🚀 Gemini 3.8 Flash": "gemini-3.8-flash",
    "✨ Gemini 3.6 Flash": "gemini-3.6-flash",
    "🍃 Gemini 3.1 Flash-Lite": "gemini-3.1-flash-lite",
    "🧪 Gemini 3 Flash Preview": "gemini-3-flash-preview",
    "🔹 Gemini 2.5 Flash-Lite": "gemini-2.5-flash-lite",
    "🧠 Gemini Decision 2": "gemini-decision-2",
}


def get_stream_text(response_stream):
    for chunk in response_stream:
        if chunk.text:
            yield chunk.text


def format_chat_as_markdown(messages):
    lines = ["# Gemini AI Chat Export\n"]
    for msg in messages:
        role = "**You**" if msg["role"] == "user" else "**Gemini**"
        lines.append(f"### {role}\n{msg['content']}\n")
    return "\n---\n\n".join(lines)


load_dotenv()

MAX_MESSAGES_PER_SESSION = 15
COOLDOWN_SECONDS = 3

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")

st.markdown(
    """
    <style>
    .st-key-bottom_toolbar {
        position: fixed !important;
        bottom: 0.5rem !important;
        left: 53% !important;
        transform: translateX(-50%) !important;
        width: 100% !important;
        max-width: 736px !important;
        padding: 0 8.5rem !important;
        z-index: 99999 !important;
    }

    .block-container {
        padding-bottom: 12rem !important;
    }

    @media (max-width: 768px) {
        .st-key-bottom_toolbar {
            bottom: 0.5rem !important;
            left: 53.2% !important;
            padding: 0 2rem !important;
        }

        .st-key-bottom_toolbar [data-testid="stHorizontalBlock"] {
            flex-direction: row !important;
            flex-wrap: nowrap !important;
            gap: 0.5rem !important;
            align-items: center !important;
        }

        .st-key-bottom_toolbar [data-testid="stColumn"]:first-child {
            flex: 3 !important;
            min-width: 0 !important;
        }

        .st-key-bottom_toolbar [data-testid="stColumn"]:last-child {
            flex: 1 !important;
            min-width: fit-content !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "messages" not in st.session_state:
    st.session_state.messages = []

header_col1, header_col2, header_col3 = st.columns(
    [3.5, 1.2, 1.1], vertical_alignment="center"
)

with header_col1:
    st.title("Gemini AI Chatbot")

with header_col2:
    chat_md = format_chat_as_markdown(st.session_state.messages)
    st.download_button(
        label="⬇️ Save",
        data=chat_md,
        file_name="gemini_chat.md",
        mime="text/markdown",
        disabled=len(st.session_state.messages) == 0,
        use_container_width=True,
    )

with header_col3:
    if st.button("🗑️ Clear", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pop("chat", None)
        st.session_state.pop("chat_settings", None)
        st.rerun()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("Please set your GEMINI_API_KEY in the .env file or Streamlit Secrets!")
    st.stop()

if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=API_KEY)

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

with st.container(key="bottom_toolbar"):
    col1, col2 = st.columns([3, 1], vertical_alignment="bottom")

    with col1:
        selected_model_name = st.selectbox(
            label="Choose Model:",
            options=list(MODEL_OPTIONS.keys()),
            index=0,
            label_visibility="collapsed",
        )

    selected_model = MODEL_OPTIONS[selected_model_name]

    with col2:
        with st.popover("Temp"):
            selected_temp = st.slider(
                label="Temperature",
                min_value=0.0,
                max_value=2.0,
                value=0.7,
                step=0.1,
            )
            st.caption(f"Current: **{selected_temp}**")

current_settings = (selected_model, selected_temp)

if (
    "chat" not in st.session_state
    or st.session_state.get("chat_settings") != current_settings
):

    settings_changed = "chat_settings" in st.session_state

    config = types.GenerateContentConfig(
        system_instruction="You are a helpful and friendly AI assistant.",
        temperature=selected_temp,
    )

    st.session_state.chat = st.session_state.client.chats.create(
        model=selected_model, config=config
    )

    st.session_state.chat_settings = current_settings

    if settings_changed:
        st.session_state.messages = []
        st.toast("Model or temperature updated — started a new chat session.")

if "user_msg_count" not in st.session_state:
    st.session_state.user_msg_count = 0
if "last_msg_time" not in st.session_state:
    st.session_state.last_msg_time = 0.0

user_input = st.chat_input("Type your message...", max_chars=1000)

if user_input:
    now = time.time()

    if st.session_state.user_msg_count >= MAX_MESSAGES_PER_SESSION:
        st.warning(
            f"Message limit reached ({MAX_MESSAGES_PER_SESSION} messages). "
            "Please refresh the page later to start a new session."
        )
        st.stop()

    elapsed = now - st.session_state.last_msg_time
    if elapsed < COOLDOWN_SECONDS:
        wait_time = int(COOLDOWN_SECONDS - elapsed) + 1
        st.warning(f"Please wait {wait_time}s before sending another message.")
        st.stop()

    st.session_state.user_msg_count += 1
    st.session_state.last_msg_time = now

    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        try:
            response_stream = st.session_state.chat.send_message_stream(user_input)
            full_response = st.write_stream(get_stream_text(response_stream))

            if full_response:
                st.session_state.messages.append(
                    {"role": "user", "content": user_input}
                )
                st.session_state.messages.append(
                    {"role": "assistant", "content": full_response}
                )
                st.rerun()
            else:
                st.warning("No response text was returned. Please try again.")

        except APIError as e:
            st.error(
                "API Error Occurred !!! Please check your quota or try another model."
            )
            st.caption(f"API Error Code: {e.code} | Description: {e.message}")

        except Exception as e:
            st.warning("Connection Failed !!! Check your internet connection")
            st.caption(f"Technical Details: {e}")
