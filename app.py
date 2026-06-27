

import streamlit as st
import anthropic
import os

api_key = st.secrets.get("ANTHROPIC_API_KEY", "")
client = anthropic.Anthropic(api_key=api_key)

st.title("Achieve Your Dream")
st.subheader("Your Personal AI Coach")

if "messages" not in st.session_state:
    st.session_state.messages = []

goal = st.text_input("What is your dream goal?")
user_input = st.text_input("Ask me anything...")

if st.button("Send"):
    if goal and user_input:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1000,
            system="""You are Achieve Your Dream - a personal AI coach.
            You speak Arabic and English based on user preference.
            You give step by step plans to achieve goals.
            You motivate and hold users accountable.
            Be strict but supportive.""",
            messages=[
                {"role": "user", "content": f"My goal: {goal}\nMy message: {user_input}"}
            ]
        )
        answer = response.content[0].text
        st.session_state.messages.append({"user": user_input, "coach": answer})

for msg in st.session_state.messages:
    st.write("You: " + msg["user"])
    st.write("Coach: " + msg["coach"])
    st.write("---")
