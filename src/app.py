import sys
import os

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))


import streamlit as st
from src.retrieval.retriever import retrieve
from src.generation.answer_generator import generate_answer

st.set_page_config(page_title="Qatar Document RAG System", page_icon="📘", layout="wide")

st.title("📘 Qatar Document RAG Chatbot")
st.write("Ask any question based on the Qatar IMF PDF document.")

# Input box
question = st.text_input("Enter your question:", "")

if st.button("Get Answer"):
    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        with st.spinner("Searching and generating answer..."):
            answer, sources = generate_answer(question, k=4)

        st.subheader("📝 Answer:")
        st.write(answer)

        st.subheader("📚 Sources:")
        for i, s in enumerate(sources, start=1):
            md = s["metadata"]
            st.markdown(f"**[{i}] Type:** {md.get('type')} | **Page:** {md.get('page', md.get('file','NA'))}")
            st.code(md.get("summary", md.get("content","")))
