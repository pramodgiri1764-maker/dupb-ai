import streamlit as st
from groq import Groq
from datetime import datetime

st.set_page_config(page_title="DUPB AI", page_icon="✨")
st.title("✨ DUPB AI")
st.write("Intelligence with a Family Heart.")

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

client = Groq(api_key=st.secrets["GROQ_API_KEY"])
abhi = datetime.now().strftime("%d %B %Y, %I:%M %p")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if sawal := st.chat_input("Ask DUPB anything..."):
    st.session_state.messages.append({"role": "user", "content": sawal})
    with st.chat_message("user"):
        st.markdown(sawal)

    with st.chat_message("assistant"):
        with st.spinner("DUPB is thinking..."):
            full_chat = [
                {"role": "system", "content": f"You are DUPB AI, created by Deep Shikha. Never say ChatGPT. Developed on 28 December 2026 at {abhi}. CRITICAL LANGUAGE RULE: Ignore all previous messages language. ONLY look at the LAST user message. If LAST message is in English, reply ONLY in English. If LAST message is in Hindi/Hinglish, reply ONLY in Hindi/Hinglish. Do not mix. INTRO: Only if LAST message asks introduction, give intro in SAME language as LAST message."}
            ] + st.session_state.messages

            chat = client.chat.completions.create(
                messages=full_chat,
                model="openai/gpt-oss-20b",
                temperature=0.5,
                max_tokens=800,
                reasoning_effort="low",
            )
            jawab = chat.choices[0].message.content
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})