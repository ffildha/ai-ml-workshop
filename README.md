# 📄 PDF Question Answering Application using RAG
### Epochs '26 – Assignment 11

**Participant Name:** Fathima Fildha  
**MUID:** fathimafildha@mulearn

---

## 📖 Project Overview

This project is a **PDF Question Answering Application** built using **Retrieval-Augmented Generation (RAG)**. It enables users to upload a PDF document and ask natural language questions about its contents. The application retrieves the most relevant sections of the document using semantic search and generates accurate, context-aware responses using a Large Language Model (LLM).

The application also supports **conversation memory**, allowing users to ask follow-up questions naturally without repeating previous context.

---

## ✨ Features

- 📄 Upload and process PDF documents
- 🔍 Semantic search using vector embeddings
- 🤖 Context-aware question answering with Groq LLM
- 💬 Conversation memory for follow-up questions
- 📚 Displays source page numbers used for generating answers
- 🎨 Interactive and user-friendly Gradio interface

---

## 🛠 Technologies Used

- **Python**
- **LangChain**
- **Gradio**
- **PyPDFLoader**
- **RecursiveCharacterTextSplitter**
- **Sentence Transformers (all-MiniLM-L6-v2)**
- **ChromaDB**
- **Groq API (Llama 3.1 8B Instant)**
- **Python Dotenv**

---

## 🧠 Memory Implementation

Conversation memory is implemented using LangChain's **ConversationBufferMemory**.

The memory stores previous user questions and assistant responses during the session. This allows the model to understand follow-up questions such as:

> "Can you explain that further?"

or

> "What about the second point?"

without requiring the user to repeat the earlier context.

The memory is automatically cleared whenever:
- A new PDF is uploaded
- The **Clear Conversation** button is clicked

---

## ⚙️ How It Works

1. Upload a PDF document.
2. The PDF is loaded using **PyPDFLoader**.
3. The text is divided into overlapping chunks using **RecursiveCharacterTextSplitter**.
4. Sentence Transformer generates embeddings for each chunk.
5. Embeddings are stored in **ChromaDB**.
6. User questions are converted into embeddings.
7. The most relevant chunks are retrieved from ChromaDB.
8. Retrieved context is passed to the **Groq Llama 3.1** model.
9. The generated answer is displayed along with the source page numbers.
10. Conversation history is maintained for follow-up questions.

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/ffildha/rag.git
cd rag
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project directory and add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Run the application:

```bash
python app.py
```

Open the Gradio URL shown in the terminal (usually):

```
http://127.0.0.1:7860
```

---

## 📂 Project Structure

```
rag/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── chroma_store/
```

---

## 🌐 Deployment

**Platform:** Render

**Live Demo:**  
https://rag-g8p8.onrender.com

**GitHub Repository:**  
https://github.com/ffildha/rag

---

## ⚠️ Challenges Faced

- Selecting an appropriate chunk size for better retrieval accuracy.
- Managing conversation memory for meaningful follow-up questions.
- Rebuilding the Chroma vector database whenever a new PDF is uploaded.
- Deploying the Gradio application with environment variables on Render.
- Ensuring only relevant document chunks are passed to the LLM.

---

## 🔮 Future Improvements

- Support multiple PDFs in a single session.
- Enable PDF summarization.
- Stream responses for a better user experience.
- Add citations with highlighted text from the PDF.
- Support additional document formats such as DOCX and TXT.
- Improve retrieval accuracy using reranking techniques.
- Add authentication for multiple users.

---

## 📸 Demo

Upload a PDF, process it, and ask questions such as:

- What is this document about?
- Summarize the first chapter.
- Explain the conclusion.
- What are the key findings?
- Can you elaborate on the previous answer?

The application retrieves relevant information from the uploaded document and generates accurate responses while remembering the conversation context.

---

## 📄 License

This project was developed for **Epochs '26 – Assignment 11** and is intended for educational purposes.