import streamlit as st
from chatbot import get_answer          #streamlit run app.py

st.set_page_config(page_title="Smart FAQ Chatbot")

st.title("🎓 Smart FAQ Chatbot")
st.write("Ask questions about your course or anything!")

user_input = st.text_input("Enter your question:")

if st.button("Ask"):
    if user_input:
        answer = get_answer(user_input)
        st.success(answer)