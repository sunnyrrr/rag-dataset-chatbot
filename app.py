import streamlit as st
from src.chatbot import DatasetChatbot

st.set_page_config(page_title="RAG Dataset Chatbot", page_icon="💬", layout="centered")
st.title("💬 RAG-Based Dataset Chatbot")
st.caption("Ask questions and receive answers grounded only in the selected FAQ dataset.")

@st.cache_resource
def build_chatbot():
    return DatasetChatbot(
        dataset_path="data/college_faq.csv",
        threshold=0.30,
        top_k=3
    )

try:
    chatbot = build_chatbot()
except Exception as exc:
    st.error(f"Could not initialize the chatbot: {exc}")
    st.info("Check that the dataset and dependencies are installed correctly.")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("About")
    st.write("This application uses Sentence Transformers, FAISS, Groq, and Streamlit.")
    st.write("Answers are restricted to retrieved dataset records.")
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander("Retrieved source records"):
                for source in message["sources"]:
                    st.write(f"**Question:** {source['question']}")
                    st.write(f"**Answer:** {source['answer']}")
                    st.caption(f"Similarity score: {source['score']:.3f}")

prompt = st.chat_input("Ask a question about the dataset...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching the dataset and preparing an answer..."):
            try:
                result = chatbot.ask(prompt)
                st.markdown(result["answer"])
                if result["sources"]:
                    with st.expander("Retrieved source records"):
                        for source in result["sources"]:
                            st.write(f"**Question:** {source['question']}")
                            st.write(f"**Answer:** {source['answer']}")
                            st.caption(f"Similarity score: {source['score']:.3f}")
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "sources": result["sources"]
                })
            except Exception as exc:
                error_text = f"An error occurred: {exc}"
                st.error(error_text)
                st.session_state.messages.append({
                    "role": "assistant", "content": error_text, "sources": []
                })
