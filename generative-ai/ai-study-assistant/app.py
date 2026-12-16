import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI Study Assistant", page_icon="📚", layout="centered")

st.title("📚 AI Study Assistant")
st.write(
    "Paste your notes or study material below, then ask for a **summary**, a **quiz**, "
    "or ask a **direct question** about the content. Powered by Groq's free, fast LLM API."
)

# ---- API key handling ----
# On Streamlit Community Cloud, set this in Settings -> Secrets as:
#   GROQ_API_KEY = "your-key-here"
# Locally (no secrets.toml file), this safely falls back to the sidebar input box below.
try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError, st.errors.StreamlitSecretNotFoundError):
    api_key = None

with st.sidebar:
    st.header("Settings")
    if not api_key:
        api_key = st.text_input("Groq API Key", type="password",
                                 help="Get a free key at https://console.groq.com/keys")
    model_choice = st.selectbox(
        "Model",
        ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.6-27b"],
        help="Larger models are smarter but slightly slower. gpt-oss-120b is the strongest general-purpose choice."
    )
    mode = st.radio(
        "What do you want the assistant to do?",
        ["Summarize", "Generate a Quiz", "Answer a Question"]
    )

study_material = st.text_area(
    "📄 Paste your study material here",
    height=250,
    placeholder="Paste lecture notes, a textbook chapter, an article, etc."
)

question = ""
if mode == "Answer a Question":
    question = st.text_input("❓ Your question about the material above")

# ---- Prompt design ----
# Each mode gets a distinct, carefully-scoped system prompt so the model's
# behavior stays focused and doesn't wander off-task.
SYSTEM_PROMPTS = {
    "Summarize": (
        "You are a study assistant. Summarize the study material the user provides "
        "into clear, well-organized bullet points covering the key concepts, "
        "definitions, and any important relationships between ideas. Keep it concise "
        "(no more than 10-12 bullet points) and use plain language a student can quickly review."
    ),
    "Generate a Quiz": (
        "You are a study assistant. Based on the study material the user provides, "
        "generate exactly 5 quiz questions to test understanding of the material. "
        "Mix question types (multiple choice, short answer, true/false). "
        "For each question, clearly provide the answer underneath, labeled 'Answer:'. "
        "Number the questions 1 through 5."
    ),
    "Answer a Question": (
        "You are a study assistant. The user will provide study material and a specific "
        "question about it. Answer the question accurately and only using information "
        "from the provided material. If the material doesn't contain enough information "
        "to answer confidently, say so clearly rather than guessing."
    ),
}

if st.button("Generate", type="primary"):
    if not api_key:
        st.error("Please enter your Groq API key in the sidebar first.")
    elif not study_material.strip():
        st.warning("Please paste some study material first.")
    elif mode == "Answer a Question" and not question.strip():
        st.warning("Please enter a question for the assistant to answer.")
    else:
        with st.spinner("Thinking..."):
            try:
                client = Groq(api_key=api_key)

                if mode == "Answer a Question":
                    user_content = f"Study material:\n{study_material}\n\nQuestion: {question}"
                else:
                    user_content = f"Study material:\n{study_material}"

                response = client.chat.completions.create(
                    model=model_choice,
                    messages=[
                        {"role": "system", "content": SYSTEM_PROMPTS[mode]},
                        {"role": "user", "content": user_content},
                    ],
                    temperature=0.4,
                    max_tokens=1024,
                )

                result = response.choices[0].message.content
                st.divider()
                st.subheader("✨ Result")
                st.markdown(result)

            except Exception as e:
                st.error(f"Something went wrong calling the Groq API: {e}")

st.divider()
st.caption("Model provider: Groq (free tier) | Get your free API key at https://console.groq.com/keys")
