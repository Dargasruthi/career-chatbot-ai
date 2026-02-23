import streamlit as st
from backend.llm_client import generate_response

st.set_page_config(page_title="Career Advisor Chatbot", page_icon="🎓")

st.title("🎓 Career Advisor Chatbot")

# 🔹 Career Role Selection
role = st.selectbox(
    "Select Career Path",
    ["Data Analyst", "Data Scientist", "ML Engineer", "Web Developer"]
)

# 🔹 Initialize chat memory
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": f"You are a professional {role} career advisor. Provide structured guidance."
        }
    ]

# 🔹 If role changes, reset system message
if st.session_state.messages[0]["content"] != f"You are a professional {role} career advisor. Provide structured guidance.":
    st.session_state.messages = [
        {
            "role": "system",
            "content": f"You are a professional {role} career advisor. Provide structured guidance."
        }
    ]

# 🔹 Chat input
user_input = st.chat_input("Ask your career question")

if user_input:
    # Add user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    # Generate response
    response = generate_response(st.session_state.messages)

    # Add assistant message
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

# 🔹 Display chat messages
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.write(message["content"])