import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Streamlit App Setup
st.set_page_config(page_title="HelperX", page_icon="💻", layout="wide")

# Custom CSS for chat bubbles 
st.markdown("""
<style>
.chat-bubble-user {
    background-color: #d9ecff;
    padding: 12px 15px;
    border-radius: 10px;
    margin: 8px 0;
    max-width: 75%;
}
.chat-bubble-bot {
    background-color: #f2f2f2;
    padding: 12px 15px;
    border-radius: 10px;
    margin: 8px 0;
    max-width: 75%;
}
.chat-container {
    padding-left: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("💻 HelperX : Your Coding Buddy")
st.caption("Debugging, DSA, explanations & project ideas — all in one place!")

# Sidebar for modes
mode = st.sidebar.selectbox(
    "Choose DevMate Mode",
    [
        "Code Debugger",
        "DSA Mentor",
        "Project Idea Generator",
        "Code Explainer",
    ],
)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history (NO AVATARS)
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"<div class='chat-container'><div class='chat-bubble-user'>{msg['content']}</div></div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='chat-container'><div class='chat-bubble-bot'>{msg['content']}</div></div>", unsafe_allow_html=True)

# System prompts
system_prompts = {
    "Code Debugger": (
        "You are a highly skilled debugging assistant. Identify bugs, fix code, "
        "explain errors, and provide corrected examples step-by-step."
    ),
    "DSA Mentor": (
        "You are a data structures and algorithms mentor. Explain concepts clearly, "
        "give examples, walk through problems, and teach with intuition."
    ),
    "Project Idea Generator": (
        "You generate creative and useful programming project ideas. "
        "Suggest varying difficulty levels and explain the purpose and features."
    ),
    "Code Explainer": (
        "You explain code in a clear, beginner-friendly way. Break it down, "
        "describe logic, functions, flow, and key concepts."
    ),
}

# User input
prompt = st.chat_input("Ask HelperX something...")

# Chat handling
if prompt:
    # Store user message
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user bubble (NO avatar)
    st.markdown(f"<div class='chat-container'><div class='chat-bubble-user'>{prompt}</div></div>", unsafe_allow_html=True)

    # Bot response
    with st.spinner("Analyzing..."):
        messages = [
            {"role": "system", "content": system_prompts[mode]},
            *st.session_state.messages,
        ]
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
        )
        reply = response.choices[0].message.content

    # Display bot bubble (NO avatar)
    st.markdown(f"<div class='chat-container'><div class='chat-bubble-bot'>{reply}</div></div>", unsafe_allow_html=True)

    # Save bot reply
    st.session_state.messages.append({"role": "assistant", "content": reply})
