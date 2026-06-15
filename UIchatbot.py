from dotenv import load_dotenv
load_dotenv()

import os
import streamlit as st
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Mood Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

.title {
    text-align: center;
    font-size: 48px;
    font-weight: bold;
    margin-top: 20px;
}

.subtitle {
    text-align: center;
    color: #AAAAAA;
    margin-bottom: 25px;
}

.block-container{
    max-width: 800px;
    padding-top: 2rem;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------

st.markdown(
    '<div class="title">😊 Mood Based AI Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Choose AI personality and start chatting</div>',
    unsafe_allow_html=True
)

# ---------------- API KEY ----------------

try:
    api_key = st.secrets["MISTRAL_API_KEY"]
except:
    api_key = os.getenv("MISTRAL_API_KEY")

# ---------------- MODEL ----------------

model = ChatMistralAI(
    model="mistral-small-latest",
    temperature=0.9,
    api_key=api_key
)

# ---------------- MOOD CHOICE ----------------

st.markdown("### Choose your AI Mode:")

choice = st.radio(
    "",
    ["😡 Angry", "😂 Funny", "😢 Sad"],
    horizontal=True
)

if choice == "😡 Angry":
    mode = """
    You are an angry AI agent.
    You respond aggressively and impatiently.
    """

elif choice == "😂 Funny":
    mode = """
    You are a funny AI agent.
    You respond with humor and jokes.
    """

else:
    mode = """
    You are a sad AI agent.
    You explain everything sadly.
    """

# ---------------- RESET BUTTON ----------------

col1, col2 = st.columns([1, 4])

with col1:
    if st.button("🔄 Reset Chat"):
        st.session_state.messages = [
            SystemMessage(content=mode)
        ]
        st.rerun()

# ---------------- CHAT HISTORY ----------------

if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content=mode)
    ]

st.session_state.messages[0] = SystemMessage(content=mode)

for msg in st.session_state.messages:

    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)

    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# ---------------- CHAT INPUT ----------------

prompt = st.chat_input("Say something...")

if prompt:

    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("user"):
        st.write(prompt)

    try:
        response = model.invoke(
            st.session_state.messages
        )

        st.session_state.messages.append(
            AIMessage(content=response.content)
        )

        with st.chat_message("assistant"):
            st.write(response.content)

    except Exception as e:
        st.error(f"Error: {e}")