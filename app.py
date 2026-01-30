import streamlit as st
from crawler import extract_text_from_url
from chunker import chunk_text
from embeddings import generate_embeddings
from vector_store import save_vector_store, load_vector_store
from qa import answer_question
from memory import update_memory



st.set_page_config(page_title="Website Chatbot")

st.title("🌐 Website-Based AI Chatbot")

url = st.text_input("Enter Website URL")

if st.button("Index Website"):
    with st.spinner("Crawling and indexing..."):
        data = extract_text_from_url(url)
        chunks = chunk_text(data["text"])

        embeddings = generate_embeddings(chunks)

        metadata = [
            {"text": chunk, "url": url, "title": data["title"]}
            for chunk in chunks
        ]

        save_vector_store(embeddings, metadata)
        st.success("Website indexed successfully!")

index, metadata = load_vector_store()

if "memory" not in st.session_state:
    st.session_state.memory = []

question = st.chat_input("Ask a question")

if question and index:
    answer = answer_question(
        question,
        index,
        metadata,
        "\n".join(st.session_state.memory)
    )

    st.session_state.memory = update_memory(
        st.session_state.memory,
        question,
        answer
    )

    st.chat_message("user").write(question)
    st.chat_message("assistant").write(answer)
