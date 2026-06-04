import streamlit as st
from ingestor import run_ingestion
from retriever import retrieve_chunks
from llm_client import get_answer
import os
from config import CHROMA_DB_PATH

st.set_page_config(page_title="Upwork API Support Bot", page_icon="🤖")

st.title("🤖 Upwork API Support Bot")
st.caption("Ask any question about the Upwork API documentation.")

if not os.path.exists(CHROMA_DB_PATH):
    with st.spinner("Building knowledge base for the first time..."):
        run_ingestion()
    st.success("Knowledge base ready!")

query = st.text_input("Ask your question:", placeholder="e.g. How long is an OAuth access token valid for?")

if st.button("Ask") and query.strip():
    with st.spinner("Thinking..."):
        chunks = retrieve_chunks(query)
        answer, latency = get_answer(query, chunks)

    st.subheader("Answer")
    st.write(answer)

    st.subheader("Sources")
    for i, chunk in enumerate(chunks):
        with st.expander(f"Source {i+1}"):
            st.write(chunk.page_content)

    st.subheader("Latency")
    st.info(f"Response time: {latency} seconds")