import os
import streamlit as st
from google import genai

st.title("The Empathy Mirror")
key = os.environ.get("GEMINI_API_KEY", "")
if key == "":
    key = st.sidebar.text_input("Gemini API Key:", type="password")
chat = st.text_area("Paste the chat here:")

if st.button("Check Empathy"):
    if key == "" or chat == "":
        st.warning("Please enter your API key and a chat!")
    else:
        danger = ["kill", "hurt myself", "address", "password"]
        unsafe = False
        for word in danger:
            if word in chat.lower():
                unsafe = True

        if unsafe == True:
            st.error("Safety Alert: Tell a parent or teacher right away.")
        else:
            client = genai.Client(api_key=key)
            prompt = "Explain both sides' feelings kindly and give 2 peaceful replies for this chat: " + chat
            res = client.models.generate_content(model="gemini-3.1-flash-lite", contents=prompt)
            st.write(res.text)
