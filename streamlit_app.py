import os

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load local .env file if present
load_dotenv()

st.set_page_config(
    page_title="AI Personal Assistant",
    page_icon="🤖",
    layout="centered",
)

# Custom CSS matching the original Flask app palette
st.markdown(
    """
    <style>
        .main-heading {
            text-align: center;
            font-size: 2.4rem;
            color: #4a90e2;
            font-weight: 700;
            margin-bottom: 0.25rem;
        }
        .sub-heading {
            text-align: center;
            color: #5c6b7a;
            font-size: 1rem;
            margin-bottom: 1.75rem;
        }
        div.stButton > button[kind="primary"] {
            background-color: #4a90e2;
            border-color: #4a90e2;
            border-radius: 8px;
        }
        div.stButton > button[kind="primary"]:hover {
            background-color: #357abd;
            border-color: #357abd;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def get_api_key() -> str | None:
    """Read GROQ_API_KEY from Streamlit secrets (cloud) or environment / .env (local)."""
    try:
        secret_key = st.secrets.get("GROQ_API_KEY")
        if secret_key:
            return secret_key
    except Exception:
        pass
    return os.getenv("GROQ_API_KEY")


def get_groq_client() -> Groq | None:
    api_key = get_api_key()
    if not api_key:
        return None
    return Groq(api_key=api_key)


st.markdown('<h1 class="main-heading">AI Personal Assistant</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-heading">Ask anything or summarize emails instantly using Groq LLMs</p>',
    unsafe_allow_html=True,
)

client = get_groq_client()
if client is None:
    st.warning(
        "**GROQ_API_KEY** is not configured. "
        "Add it to your local `.env` file, or to **App Settings → Secrets** on Streamlit Community Cloud."
    )

tab_ask, tab_email = st.tabs(["💬 Ask Anything", "📧 Summarize Email"])

with tab_ask:
    st.subheader("Ask Anything")
    with st.form("ask_form"):
        question = st.text_input(
            "Your Question",
            placeholder="Ask anything...",
            label_visibility="collapsed",
        )
        ask_submitted = st.form_submit_button("Ask", type="primary")

    if ask_submitted:
        if not question.strip():
            st.warning("Please enter a question.")
        elif client is None:
            st.error("Missing GROQ_API_KEY. Please configure it first.")
        else:
            with st.spinner("Processing..."):
                try:
                    response = client.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        messages=[
                            {
                                "role": "system",
                                "content": "Act like a helpful personal assistant",
                            },
                            {
                                "role": "user",
                                "content": question.strip(),
                            },
                        ],
                        temperature=0.7,
                        max_tokens=512,
                    )
                    answer = response.choices[0].message.content.strip()
                    st.success("Response")
                    st.info(answer)
                except Exception as e:
                    st.error(f"Error: {e}")

with tab_email:
    st.subheader("Summarize Email")
    with st.form("email_form"):
        email_text = st.text_area(
            "Email Text",
            placeholder="Paste your email here..",
            height=200,
            label_visibility="collapsed",
        )
        summarize_submitted = st.form_submit_button("Summarize", type="primary")

    if summarize_submitted:
        if not email_text.strip():
            st.warning("Please enter email text.")
        elif client is None:
            st.error("Missing GROQ_API_KEY. Please configure it first.")
        else:
            prompt = f"Summarize the following email in 2-3 sentences:\n\n{email_text.strip()}"
            with st.spinner("Processing..."):
                try:
                    response = client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=[
                            {
                                "role": "system",
                                "content": "Act like an expert email assistant",
                            },
                            {
                                "role": "user",
                                "content": prompt,
                            },
                        ],
                        temperature=0.3,
                        max_tokens=512,
                    )
                    summary = response.choices[0].message.content.strip()
                    st.success("Summary")
                    st.info(summary)
                except Exception as e:
                    st.error(f"Error: {e}")

st.divider()
st.caption("Powered by Groq API (`openai/gpt-oss-120b` & `llama-3.3-70b-versatile`) · Built with Streamlit")
