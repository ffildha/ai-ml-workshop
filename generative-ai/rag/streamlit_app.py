"""
PDF Question Answering App using Retrieval-Augmented Generation (RAG).
Built with Streamlit for deployment on Streamlit Community Cloud.

Pipeline:
  1. Load PDF (PyPDFLoader)
  2. Split into chunks (RecursiveCharacterTextSplitter)
  3. Embed chunks (sentence-transformers, via HuggingFaceEmbeddings)
  4. Store embeddings in a vector database (ChromaDB, in-memory)
  5. On each question: retrieve the most relevant chunks, then ask a
     free LLM (Groq) to answer using ONLY that retrieved context.
  6. Conversation memory: st.session_state stores the full chat history,
     which is folded into each prompt so follow-up questions like
     "what about the second point?" are understood in context.
"""

import os
import tempfile
import streamlit as st

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

st.set_page_config(page_title="PDF Q&A Assistant (RAG)", page_icon="📄", layout="centered")

EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100
TOP_K = 4


@st.cache_resource
def get_embeddings():
    """Loaded once and cached across the whole app session/deployment."""
    return HuggingFaceEmbeddings(model_name=EMBED_MODEL)


def process_pdf(uploaded_file):
    """Saves the uploaded PDF to a temp file, loads + chunks + embeds it,
    and returns a fresh in-memory Chroma vector store."""
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    loader = PyPDFLoader(tmp_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    chunks = splitter.split_documents(docs)

    embeddings = get_embeddings()
    # A unique collection name per upload avoids mixing content from a
    # previous PDF into the same in-memory vector store.
    vectorstore = Chroma.from_documents(
        chunks, embeddings, collection_name=f"pdf_{uploaded_file.name}_{len(chunks)}"
    )

    os.unlink(tmp_path)
    return vectorstore, len(docs), len(chunks)


def answer_question(question, vectorstore, chat_history, api_key):
    """Retrieves relevant chunks, folds prior conversation turns into the
    prompt (memory), and calls Groq to generate a grounded answer."""
    relevant_docs = vectorstore.similarity_search(question, k=TOP_K)
    context = "\n\n".join(d.page_content for d in relevant_docs)

    # Fold the last few turns of conversation into the prompt so follow-up
    # questions ("what about the second one?") are understood in context.
    memory_text = ""
    for turn in chat_history[-6:]:
        role = "User" if turn["role"] == "user" else "Assistant"
        memory_text += f"{role}: {turn['content']}\n"

    system_prompt = (
        "You are a helpful assistant answering questions about a PDF document. "
        "Use ONLY the provided context to answer. If the context doesn't contain "
        "the answer, say so honestly rather than guessing. Consider the conversation "
        "history to understand follow-up questions."
    )
    user_prompt = (
        f"Conversation so far:\n{memory_text}\n"
        f"Context from the PDF:\n{context}\n\n"
        f"Question: {question}"
    )

    llm = ChatGroq(api_key=api_key, model="openai/gpt-oss-120b", temperature=0.3)
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt),
    ])
    return response.content


# ---- Session state (conversation memory + vector store persist across reruns) ----
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None
if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = None

st.title("📄 PDF Question Answering Assistant (RAG)")
st.write(
    "Upload a PDF, then ask questions about its content. The assistant retrieves "
    "the most relevant sections and uses a free LLM (Groq) to answer, remembering "
    "the conversation so you can ask natural follow-up questions."
)

try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError, st.errors.StreamlitSecretNotFoundError):
    api_key = None

with st.sidebar:
    st.header("Settings")
    if not api_key:
        api_key = st.text_input("Groq API Key", type="password",
                                 help="Get a free key at https://console.groq.com/keys")
    st.divider()
    uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])
    if uploaded_file and st.button("Process PDF", type="primary"):
        if not api_key:
            st.error("Please enter your Groq API key first.")
        else:
            with st.spinner("Reading, chunking, and embedding the PDF..."):
                vectorstore, n_pages, n_chunks = process_pdf(uploaded_file)
                st.session_state.vectorstore = vectorstore
                st.session_state.pdf_name = uploaded_file.name
                st.session_state.chat_history = []  # reset memory on new PDF
            st.success(f"Processed {n_pages} page(s) into {n_chunks} chunks!")

    if st.session_state.pdf_name:
        st.info(f"📄 Active document: **{st.session_state.pdf_name}**")
        if st.button("Clear conversation"):
            st.session_state.chat_history = []
            st.rerun()

st.divider()

# ---- Chat history display ----
for turn in st.session_state.chat_history:
    with st.chat_message(turn["role"]):
        st.markdown(turn["content"])

# ---- Chat input ----
question = st.chat_input("Ask a question about the PDF...")
if question:
    if st.session_state.vectorstore is None:
        st.warning("Please upload and process a PDF first.")
    elif not api_key:
        st.warning("Please enter your Groq API key in the sidebar first.")
    else:
        st.session_state.chat_history.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    answer = answer_question(
                        question, st.session_state.vectorstore,
                        st.session_state.chat_history, api_key
                    )
                except Exception as e:
                    answer = f"Error calling the LLM: {e}"
                st.markdown(answer)

        st.session_state.chat_history.append({"role": "assistant", "content": answer})

st.divider()
st.caption("Pipeline: PyPDFLoader -> RecursiveCharacterTextSplitter -> HuggingFace embeddings -> ChromaDB -> Groq LLM")
