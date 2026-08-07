"""
PDF Question Answering App using RAG (Retrieval-Augmented Generation)
Epochs '26 - Assignment 11

Stack:
- PyPDFLoader        -> load PDF
- RecursiveCharacterTextSplitter -> chunk text
- HuggingFace Sentence-Transformers -> embeddings
- ChromaDB           -> vector store
- Groq API (Llama 3) -> free LLM for generation
- LangChain ConversationalRetrievalChain -> RAG + memory
- Gradio             -> UI
"""

import os
import shutil
import gradio as gr
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
CHROMA_DIR = "chroma_store"
EMBED_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL_NAME = "llama-3.1-8b-instant"  # free/fast Groq model

# ---------------------------------------------------------------------------
# Core RAG pipeline
# ---------------------------------------------------------------------------

def build_qa_chain(pdf_path: str):
    """Load a PDF, chunk it, embed it, store it in Chroma, and wrap it in a
    ConversationalRetrievalChain with memory."""

    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is not set. Add it to a .env file or your "
            "deployment platform's secrets."
        )

    # 1. Load PDF
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    # 2. Split into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
    )
    chunks = splitter.split_documents(documents)

    # 3. Embeddings
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL_NAME)

    # 4. Vector store (fresh store per uploaded PDF)
    if os.path.exists(CHROMA_DIR):
        shutil.rmtree(CHROMA_DIR)

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DIR,
    )
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    # 5. LLM (Groq free tier)
    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model_name=LLM_MODEL_NAME,
        temperature=0.2,
    )

    # 6. Conversation memory so follow-up questions work
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer",
    )

    # 7. RAG chain: retriever + LLM + memory
    qa_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
        memory=memory,
        return_source_documents=True,
    )

    return qa_chain


# ---------------------------------------------------------------------------
# Gradio callbacks
# ---------------------------------------------------------------------------

state = {"qa_chain": None, "filename": None}


def upload_pdf(file):
    if file is None:
        return "⚠️ Please upload a PDF first.", None

    try:
        state["qa_chain"] = build_qa_chain(file.name)
        state["filename"] = os.path.basename(file.name)
        return f"✅ '{state['filename']}' processed. Ask me anything about it!", []
    except Exception as e:  # surfaces missing API key / bad PDF etc.
        return f"❌ Error while processing PDF: {e}", None


def chat(message, history):
    if state["qa_chain"] is None:
        history = history + [
            {"role": "user", "content": message},
            {"role": "assistant", "content": "⚠️ Please upload and process a PDF first."},
        ]
        return history, ""

    result = state["qa_chain"]({"question": message})
    answer = result["answer"]

    # Optionally show which pages were used
    sources = result.get("source_documents", [])
    if sources:
        pages = sorted({str(doc.metadata.get("page", "?")) for doc in sources})
        answer += f"\n\n*Source page(s): {', '.join(pages)}*"

    history = history + [
        {"role": "user", "content": message},
        {"role": "assistant", "content": answer},
    ]
    return history, ""


def clear_chat():
    if state["qa_chain"] is not None:
        state["qa_chain"].memory.clear()
    return []


# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------

with gr.Blocks(title="PDF Q&A with RAG") as demo:
    gr.Markdown(
        """
        # 📄 PDF Question Answering (RAG)
        Upload a PDF, click **Process PDF**, then ask questions about it.
        Follow-up questions work too — the assistant remembers the conversation.
        """
    )

    with gr.Row():
        with gr.Column(scale=1):
            pdf_input = gr.File(label="Upload PDF", file_types=[".pdf"])
            process_btn = gr.Button("Process PDF", variant="primary")
            status_box = gr.Textbox(label="Status", interactive=False)

        with gr.Column(scale=2):
            chatbot = gr.Chatbot(label="Chat", height=450, type="messages")
            msg_box = gr.Textbox(
                label="Your question",
                placeholder="e.g. What is this document about?",
            )
            with gr.Row():
                send_btn = gr.Button("Send", variant="primary")
                clear_btn = gr.Button("Clear conversation")

    process_btn.click(upload_pdf, inputs=pdf_input, outputs=[status_box, chatbot])
    send_btn.click(chat, inputs=[msg_box, chatbot], outputs=[chatbot, msg_box])
    msg_box.submit(chat, inputs=[msg_box, chatbot], outputs=[chatbot, msg_box])
    clear_btn.click(clear_chat, outputs=chatbot)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))