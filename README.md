# Assignment 10: AI Study Assistant - Generative AI Application

**Participant Name:** FATHIMA FILDHA
**MUID:** fathimafildha@mulearn

## 🌐 Deployment Link
[PASTE YOUR STREAMLIT APP URL HERE ONCE DEPLOYED]

## 📋 Project Overview
The **AI Study Assistant** is a web app that helps students get more value out of their study material. Paste in notes, an article, or a textbook excerpt, and the assistant can:
1. **Summarize** it into concise, organized bullet points
2. **Generate a 5-question quiz** (with answers) to test understanding
3. **Answer a specific question** about the material, grounded only in what was provided

## 🎯 Chosen Use Case
**AI Study Assistant** — chosen because it solves a genuinely common real-world problem (students spending hours re-reading dense material) and demonstrates three distinct LLM capabilities (summarization, generation, and grounded Q&A) within one simple interface.

## 🤖 AI Platform / Model Used
**Groq API** (free tier) — chosen for its very fast inference speed and generous free rate limits, requiring only a free account and no credit card.
**Model:** `openai/gpt-oss-120b` (default) — OpenAI's open-weight model hosted on Groq's infrastructure, with `openai/gpt-oss-20b` (faster, lighter) and `qwen/qwen3.6-27b` offered as alternatives in the app's sidebar.

## ✍️ Prompt Design
Each mode uses a distinct **system prompt** to keep the model tightly scoped to the task rather than producing an open-ended, unpredictable response:
- **Summarize:** Explicitly caps output at 10-12 bullet points and asks for plain, student-friendly language.
- **Generate a Quiz:** Requests an exact count (5 questions), a mix of question types, and requires the answer to be labeled clearly under each question — making the output parseable and consistent.
- **Answer a Question:** Explicitly instructs the model to answer *only* using the provided material, and to say so if it can't answer confidently — this reduces hallucination risk, which matters a lot for a study tool a student might trust.

## 🔍 Key Observations
- *(Fill in with your own experience once you test it — e.g. which mode gave the most useful output, how the model handled very long vs very short study material, whether it ever answered outside the provided material despite the instruction not to.)*
- Constraining prompt output format (e.g. "exactly 5 questions", "no more than 12 bullet points") noticeably improves consistency across different runs and different input material.
- Grounding the Q&A mode explicitly in the provided text (rather than the model's general knowledge) is important for trustworthiness — a study assistant that quietly answers from outside knowledge could reinforce incorrect material.

## 🧩 Challenges Faced
- *(Fill in with your own real experience — common ones for this kind of app include: managing the API key securely (using Streamlit secrets rather than hardcoding it), keeping the free-tier rate limits in mind for testing, and choosing appropriate `max_tokens` so quiz/summary output doesn't get cut off mid-response for longer study material.)*

## 🚀 Future Improvements
1. Add PDF/document upload support (extract text automatically) instead of requiring copy-paste.
2. Add a "flashcard" generation mode as a fourth option, formatted as term/definition pairs.
3. Let users adjust quiz difficulty or number of questions instead of a fixed 5.
4. Add conversation memory so users can ask follow-up questions without re-pasting the material each time.
5. Add streaming output (token-by-token display) for a more responsive feel on longer generations.

## 📁 Repository Contents
- `app.py` — The Streamlit web application
- `requirements.txt` — Python dependencies
- `README.md` — This file

## ⚙️ How to Run Locally
1. Get a free Groq API key at https://console.groq.com/keys
2. `pip install -r requirements.txt`
3. `streamlit run app.py`
4. Paste your API key into the sidebar (or set it as a `GROQ_API_KEY` environment variable / Streamlit secret)
5. Paste study material, choose a mode, and click Generate
