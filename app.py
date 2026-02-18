import streamlit as st
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.title("AI Business Analyst Assistant")

notes = st.text_area("Paste Meeting Notes")

if st.button("Generate Requirements"):
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=f"Extract requirements from:\n{notes}"
    )
    st.write(response.output_text)
