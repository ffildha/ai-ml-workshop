# 📄 PDF Question Answering App (RAG) — Epochs '26, Assignment 11

**Participant Name:** _<your name>_
**MUID:** _<your MUID>_

## Project Overview
A conversational PDF Question-Answering application built with Retrieval-Augmented
Generation (RAG). The user uploads a PDF, the app splits it into chunks, embeds
the chunks, stores them in a vector database, and answers natural-language
questions about the document — including follow-up questions, thanks to
conversation memory.

## Technologies Used
- **LangChain** – orchestrates the RAG pipeline
- **PyPDFLoader** – loads and parses the PDF
- **RecursiveCharacterTextSplitter** – splits the document into overlapping chunks
- **Sentence-Transformers (`all-MiniLM-L6-v2`)** – generates embeddings
- **ChromaDB** – vector database for similarity search
- **Groq API (Llama 3.1 8B Instant)** – free, fast LLM for answer generation
- **Gradio** – interactive web UI

## Memory Implementation
Conversation memory is implemented with LangChain's `ConversationBufferMemory`,
plugged into a `ConversationalRetrievalChain`. Each new question is combined
with the chat history to form a standalone query, so follow-ups like
"what about the second one?" resolve correctly against the prior turn. Memory
resets whenever a new PDF is processed or the user clicks "Clear conversation."

## How to Run Locally
```bash
git clone <your-repo-url>
cd pdf-rag-qa
pip install -r requirements.txt
cp .env.example .env        # then add your GROQ_API_KEY
python app.py
```
Open the local URL Gradio prints (usually http://127.0.0.1:7860).

## Deployment
Deployed on **Hugging Face Spaces** (Gradio SDK).
🔗 Live demo: _<paste your Space URL here>_
🔗 GitHub repo: _<paste your repo URL here>_

## Challenges Faced
- _<e.g. handling large PDFs / chunk size tuning / API rate limits>_
- _<e.g. keeping conversation memory consistent across follow-up questions>_
- _<e.g. Chroma persistence between re-uploads>_

## Future Improvements
- Support multiple PDFs in one session with source-document tagging
- Add streaming responses for a faster perceived reply time
- Swap in a re-ranking step to improve retrieval precision
- Add authentication / per-user sessions for multi-user deployments
