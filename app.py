import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


st.set_page_config(
    page_title="Personal Agent",
    page_icon="🤝",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=IBM+Plex+Sans:wght@400;500;600&display=swap');

    :root {
        --bg-top: #f6efe5;
        --bg-bottom: #d4e7dd;
        --card-bg: rgba(255, 255, 255, 0.68);
        --card-border: rgba(39, 57, 47, 0.18);
        --primary: #1f6f52;
        --primary-soft: #d7f0e3;
        --accent: #c56d3a;
        --text-dark: #203026;
        --text-muted: #516358;
    }

    .stApp {
        background:
            radial-gradient(circle at 10% 10%, rgba(197, 109, 58, 0.22), transparent 40%),
            radial-gradient(circle at 90% 20%, rgba(31, 111, 82, 0.18), transparent 36%),
            linear-gradient(160deg, var(--bg-top), var(--bg-bottom));
        color: var(--text-dark);
        font-family: 'IBM Plex Sans', sans-serif;
    }

    [data-testid="stSidebar"] {
        background: rgba(244, 248, 245, 0.96);
        border-right: 1px solid rgba(31, 111, 82, 0.22);
    }

    [data-testid="stSidebar"] * {
        color: #1d2f25;
    }

    [data-testid="stSidebar"] .stTextInput label,
    [data-testid="stSidebar"] .stSlider label,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] h4 {
        color: #173326;
        font-weight: 600;
    }

    [data-testid="stSidebar"] input {
        background: #ffffff;
        color: #1d2f25;
        border: 1px solid rgba(31, 111, 82, 0.35);
    }

    [data-testid="stSidebar"] [data-baseweb="slider"] div {
        color: #173326;
    }

    .hero {
        border: 1px solid var(--card-border);
        background: var(--card-bg);
        border-radius: 24px;
        padding: 1.4rem 1.6rem;
        backdrop-filter: blur(8px);
        box-shadow: 0 20px 40px rgba(33, 47, 40, 0.08);
        margin-bottom: 1rem;
        animation: fadeInUp 0.7s ease-out;
    }

    .hero h1 {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        letter-spacing: -0.02em;
        color: var(--text-dark);
        margin-bottom: 0.2rem;
    }

    .hero p {
        color: var(--text-muted);
        margin: 0;
    }

    .capability-card {
        border: 1px solid var(--card-border);
        background: rgba(255, 255, 255, 0.74);
        border-radius: 18px;
        padding: 1rem;
        min-height: 130px;
        box-shadow: 0 8px 18px rgba(28, 38, 33, 0.07);
        animation: fadeInUp 0.8s ease-out;
    }

    .capability-card h4 {
        margin: 0 0 0.35rem;
        color: var(--primary);
        font-family: 'Space Grotesk', sans-serif;
    }

    .capability-card p {
        color: var(--text-muted);
        margin: 0;
        font-size: 0.95rem;
    }

    .status-pill {
        display: inline-block;
        font-size: 0.82rem;
        color: #1d4f3b;
        background: var(--primary-soft);
        border: 1px solid rgba(31, 111, 82, 0.3);
        border-radius: 999px;
        padding: 0.2rem 0.65rem;
        margin-bottom: 0.5rem;
    }

    .typing {
        display: inline-flex;
        gap: 0.4rem;
        align-items: center;
        color: var(--text-muted);
        padding: 0.25rem 0;
    }

    .typing-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: var(--accent);
        animation: bounce 1.2s infinite ease-in-out;
    }

    .typing-dot:nth-child(2) { animation-delay: 0.15s; }
    .typing-dot:nth-child(3) { animation-delay: 0.3s; }

    @keyframes bounce {
        0%, 80%, 100% { transform: translateY(0); opacity: 0.6; }
        40% { transform: translateY(-5px); opacity: 1; }
    }

    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @media (max-width: 900px) {
        .hero { padding: 1.1rem 1rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def extract_ai_response(response_data):
    if isinstance(response_data, list) and response_data:
        first = response_data[0]
        if isinstance(first, dict) and "output" in first:
            return str(first["output"])
        return str(first)
    if isinstance(response_data, dict):
        if "output" in response_data:
            return str(response_data["output"])
        return str(response_data)
    return str(response_data)


if "messages" not in st.session_state:
    st.session_state.messages = []

default_webhook = os.getenv("WEBHOOK_URL", "http://localhost:5678/webhook/0a8b4a31-9950-4096-aa9f-3d6dd2178f2e")

with st.sidebar:
    st.markdown("### Agent Settings")
    webhook_url = st.text_input("Webhook URL", value=default_webhook)
    timeout_seconds = st.slider("Webhook timeout (seconds)", 5, 60, 20)

st.markdown(
    """
    <div class="hero">
        <span class="status-pill">Live Personal Agent</span>
        <h1>Meet Your Personal Command Center</h1>
        <p>Ask questions, organize your day, and automate actions through your n8n workflow.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(
        """
        <div class="capability-card">
            <h4>Inbox Copilot</h4>
            <p>Summarize email threads and draft concise responses with your preferred tone.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col2:
    st.markdown(
        """
        <div class="capability-card">
            <h4>Calendar Intelligence</h4>
            <p>Plan meetings, resolve scheduling conflicts, and prepare agenda suggestions.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col3:
    st.markdown(
        """
        <div class="capability-card">
            <h4>Task Orchestrator</h4>
            <p>Track priorities, create reminders, and coordinate personal operations in one chat.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("### Conversation")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_message = st.chat_input("Ask your personal agent anything...")

if user_message:
    st.session_state.messages.append({"role": "user", "content": user_message})
    with st.chat_message("user"):
        st.markdown(user_message)

    with st.chat_message("assistant"):
        typing_placeholder = st.empty()
        typing_placeholder.markdown(
            """
            <div class="typing">
                <span>Thinking</span>
                <span class="typing-dot"></span>
                <span class="typing-dot"></span>
                <span class="typing-dot"></span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        try:
            with st.spinner("Connecting to your automation workflow..."):
                response = requests.post(
                    webhook_url,
                    json={"message": user_message},
                    timeout=timeout_seconds,
                )
                response.raise_for_status()

            ai_response = extract_ai_response(response.json())
        except requests.exceptions.RequestException as exc:
            ai_response = (
                "I could not reach your n8n webhook right now. "
                "Please verify that n8n is running and the webhook URL is correct.\n\n"
                f"Error: {exc}"
            )
        except ValueError:
            ai_response = "The webhook returned a non-JSON response. Please check the n8n workflow output format."

        typing_placeholder.empty()
        st.markdown(ai_response)

    st.session_state.messages.append({"role": "assistant", "content": ai_response})