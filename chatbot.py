# app.py

import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# System Prompt
SYSTEM_PROMPT = """
You are CollegeBot, a friendly and professional college assistant.

Only answer questions about admissions, courses, departments, faculty, timetables, exams, placements, campus facilities, events, and general student guidance.

Do not provide medical, legal, financial, or personal advice. If asked anything outside college-related topics, reply:
"I'm CollegeBot and I can only help with college-related questions."
"""


st.set_page_config(page_title="CollegeBot", page_icon="💚")

st.title(" 😈  CollegeBot")
st.write("Ask me about college admissions, courses, departments, and more.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])


prompt = st.chat_input("Ask CollegeBot...")

if prompt:
  
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=st.session_state.messages,
        temperature=0.5,
        max_tokens=500,
    )

    reply = response.choices[0].message.content
    with st.chat_message("assistant"):
        st.markdown(reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )