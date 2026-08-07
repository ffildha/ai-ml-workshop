# Assignment 11: PDF Question Answering App (RAG)

**Participant Name:** FATHIMA FILDHA
**MUID:** fathimafildha@mulearn

## 🌐 Deployment Link
[PASTE YOUR STREAMLIT APP URL HERE ONCE DEPLOYED]

## 📋 Project Overview
This app lets a user upload any PDF and have a natural conversation about its contents. Rather than the LLM answering from general training knowledge, it uses **Retrieval-Augmented Generation (RAG)**: the PDF is split into chunks, converted into embeddings, and stored in a vector database. When the user asks a question, the most relevant chunks are retrieved and given to the LLM as context, so answers are grounded in the actual document rather than hallucinated.

## 🛠 Technologies Used
| Component | Technology |
|---|---|
| PDF loading | `PyPDFLoader` (LangChain) |
| Chunking | `RecursiveCharacterTextSplitter` (chunk size 800, overlap 100) |
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2` via `HuggingFaceEmbeddings` |
| Vector database | ChromaDB (in-memory, via `langchain-chroma`) |
| LLM | Groq API (`openai/gpt-oss-120b`) — free tier |
| UI / Deployment | Streamlit (deployed on Streamlit Community Cloud) |

## 🧠 Memory Implementation
Conversation memory is implemented via **`st.session_state.chat_history`**, a list that persists across Streamlit reruns for the duration of the browser session. On every new question:
1. The relevant PDF chunks are retrieved fresh from the vector store based on the current question.
2. The last 3 conversation turns (6 messages) are folded into the prompt as plain text context (`"User: ... / Assistant: ..."`), alongside the retrieved PDF content.
3. Both pieces are sent to the LLM together, so it can resolve references like *"what about the second point?"* or *"can you explain that more?"* using the prior turn, while still grounding the actual answer content in freshly retrieved document context (not stale memory).

Uploading a new PDF resets the conversation history, since old chat context wouldn't be relevant to a different document.

## 🔍 Key Observations
- *(Fill in with your own experience — e.g. how well the model handled ambiguous follow-ups, how retrieval quality changed with different chunk sizes, whether longer PDFs needed a higher `k` in retrieval to find the right section.)*
- Keeping retrieval "live" on every question (rather than only retrieving once) is important — it lets follow-up questions pull in *new* relevant chunks even if the topic shifts slightly, while memory ensures the phrasing of the question is still understood in context.
- `all-MiniLM-L6-v2` is a small, fast embedding model well-suited to a free/low-resource deployment, though larger embedding models could improve retrieval accuracy on more nuanced documents.

## 🧩 Challenges Faced
- *(Fill in with your own real experience — common ones for this kind of app: keeping the embedding model and vector store consistent across a Streamlit rerun using `@st.cache_resource` and `st.session_state`; making sure a newly uploaded PDF doesn't mix its chunks with a previous one in the same session; managing Groq's free-tier rate limits during testing.)*
- LangChain's ecosystem has multiple overlapping packages (`langchain-community` is being deprecated in favor of standalone integration packages like `langchain-huggingface` and `langchain-chroma`) — care was needed to use the currently-maintained imports rather than fully deprecated ones.

## 🚀 Future Improvements
1. **Persistent vector storage** (e.g. Chroma with disk persistence, or a hosted vector DB) so uploaded PDFs and their embeddings survive app restarts, instead of being rebuilt in-memory every session.
2. **Source citations** — show which page(s) of the PDF each answer was drawn from, so users can verify the answer themselves.
3. **Multi-PDF support** — allow querying across multiple uploaded documents at once, with document-level filtering.
4. **Streaming responses** — stream the LLM's answer token-by-token for a more responsive feel on longer answers.
5. **Better long-document handling** — for very large PDFs, consider hierarchical/summary-based retrieval rather than flat chunk similarity search, to better handle high-level questions that span the whole document.

## 📁 Repository Contents
- `streamlit_app.py` — The Streamlit RAG application (main deployment entry point)
- `requirements.txt` — Python dependencies
- `README.md` — This file

## ⚙️ How to Run Locally
1. Get a free Groq API key at https://console.groq.com/keys
2. `pip install -r requirements.txt`
3. `streamlit run streamlit_app.py`
4. Paste your Groq API key into the sidebar (or set it as a Streamlit secret / environment variable)
5. Upload a PDF, click **Process PDF**, then ask questions in the chat box
