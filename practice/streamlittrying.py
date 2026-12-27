import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()

@st.cache_resource
def get_model():
    return ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


st.header("Research tool")
user_input = st.text_input("Enter your prompt")
if st.button("Summarize") and user_input:
    result = get_model().invoke(user_input)
    st.markdown(result.text)