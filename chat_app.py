#pip install streamlit
# streamlit run chat_app.py
import streamlit as st
import random
import time

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="MockChat",
    page_icon="💬",
    layout="centered",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=DM+Mono&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    /* ── Background ── */
    .stApp {
        background: linear-gradient(160deg, #ffffff 0%, #f5f0ff 60%, #ede9fe 100%);
        min-height: 100vh;
    }

    /* ── Transparent containers ── */
    .stMainBlockContainer, .block-container,
    section.main, .stApp > div {
        background: transparent !important;
    }

    /* ── Header ── */
    .chat-header {
        text-align: center;
        padding: 2rem 1rem 1rem;
    }
    .chat-header .badge {
        display: inline-block;
        background: #ede9fe;
        color: #7c3aed;
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        padding: 0.3rem 0.9rem;
        border-radius: 999px;
        margin-bottom: 0.8rem;
    }
    .chat-header h1 {
        font-size: 2.1rem;
        font-weight: 700;
        color: #1e1b4b;
        margin: 0 0 0.4rem;
        letter-spacing: -0.02em;
    }
    .chat-header p {
        color: #6b7280;
        font-size: 0.9rem;
        margin: 0;
    }

    /* ── Divider ── */
    hr { border-color: #e5e7eb !important; }

    /* ── Typing indicator ── */
    .typing {
        color: #9ca3af;
        font-style: italic;
        font-size: 0.85rem;
    }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: #ffffff !important;
        border-right: 1px solid #e5e7eb;
    }

    /* ── Avatar circles ── */
    [data-testid="stChatMessageAvatarUser"],
    [data-testid="stChatMessageAvatarAssistant"] {
        background: #ede9fe !important;
        border: 2px solid #c4b5fd !important;
        box-shadow: none !important;
        border-radius: 50% !important;
    }

    /* ── Chat message row ── */
    [data-testid="stChatMessage"] {
        background: transparent !important;
        box-shadow: none !important;
        border: none !important;
        padding: 0.4rem 0 !important;
        gap: 0.8rem !important;
    }

    /* ── All message bubbles ── */
    [data-testid="stChatMessageContent"] {
        background: linear-gradient(135deg, #f5f0ff 0%, #ede9fe 100%) !important;
        border-radius: 0px 18px 18px 18px !important;
        border: 1px solid #d8b4fe !important;
        padding: 1rem 1.2rem !important;
        box-shadow: 0 2px 8px rgba(124,58,237,0.10) !important;
        margin-left: 0.2rem !important;
    }

    /* ── Message text ── */
    [data-testid="stChatMessageContent"] p {
        color: #1e1b4b !important;
        margin: 0 !important;
        line-height: 1.7 !important;
        font-size: 0.95rem !important;
    }

    /* ── Input box ── */
    [data-testid="stChatInput"] textarea {
        border-radius: 999px !important;
        border: 1.5px solid #d8b4fe !important;
        background: rgba(255,255,255,0.7) !important;
        font-family: 'DM Sans', sans-serif !important;
        box-shadow: none !important;
        outline: none !important;
        color: #1e1b4b !important;
        padding-left: 1.2rem !important;
    }
    [data-testid="stChatInput"] textarea:focus {
        border: 1.5px solid #7c3aed !important;
        box-shadow: 0 0 0 3px rgba(124,58,237,0.12) !important;
        outline: none !important;
        background: rgba(255,255,255,0.9) !important;
    }
    [data-testid="stChatInput"] > div {
        border: none !important;
        box-shadow: none !important;
        background: transparent !important;
        border-radius: 999px !important;
        padding: 0 !important;
    }
    [data-testid="stChatInput"] {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        padding: 0 !important;
    }

    /* ── Scrollbar ── */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb {
        background: #c4b5fd;
        border-radius: 999px;
    }
    ::-webkit-scrollbar-thumb:hover { background: #7c3aed; }
  
</style>
""", unsafe_allow_html=True)

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="chat-header">
    <h1>💬 MockChat</h1>
    <p>Your friendly offline assistant — powered by pure Python</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ── Mock response engine ───────────────────────────────────────────────────────
# All responses are generated locally by pure Python — no API calls whatsoever.

KEYWORD_RESPONSES = {
    # Greetings
    ("hello", "hi", "hey", "greetings", "howdy"): [
        "Hey there! 👋 How can I help you today?",
        "Hello! What's on your mind?",
        "Hi! Great to see you. What would you like to talk about?",
    ],
    # Farewells
    ("bye", "goodbye", "see you", "farewell", "cya"): [
        "Goodbye! Come back anytime. 👋",
        "See you later! Take care. 😊",
        "Bye! It was nice chatting with you.",
    ],
    # Thanks
    ("thanks", "thank you", "thx", "appreciate"): [
        "You're welcome! 😊",
        "Happy to help! Let me know if you need anything else.",
        "Anytime! That's what I'm here for.",
    ],
    # RAG / AI topics
    ("rag", "retrieval", "augmented", "generation"): [
        "RAG stands for Retrieval-Augmented Generation — it combines a vector search step with an LLM to give more accurate, grounded answers. 📚",
        "Great topic! RAG lets you inject relevant documents into an LLM's context so it doesn't just rely on its training data.",
        "RAG pipelines have 4 key steps: ingest → chunk → embed → retrieve. Want me to explain any of them?",
    ],
    # Embeddings
    ("embedding", "vector", "semantic"): [
        "Embeddings are numerical representations of text that capture semantic meaning. Similar texts end up close together in vector space! 🔢",
        "A vector database stores embeddings and lets you search by similarity — much faster than scanning all your documents.",
        "Semantic search uses embeddings to find results by meaning, not just exact keyword matches.",
    ],
    # Python
    ("python", "code", "programming", "script"): [
        "Python is the go-to language for AI and ML work — clean syntax and an amazing ecosystem (NumPy, LangChain, FastAPI…). 🐍",
        "Need help with Python? I can explain concepts, though remember I'm running locally with no real AI! 😄",
        "Python tip: use virtual environments (`venv`) to keep your project dependencies isolated.",
    ],
    # Streamlit
    ("streamlit", "app", "dashboard", "ui"): [
        "Streamlit makes it super easy to turn Python scripts into interactive web apps — no frontend experience needed! ⚡",
        "st.chat_message and st.chat_input are the key components for building chat UIs in Streamlit.",
        "Streamlit reruns your script top-to-bottom on every interaction, so st.session_state is essential for keeping data around.",
    ],
    # How are you
    ("how are you", "how r u", "how do you do", "you okay"): [
        "I'm just a Python function, but I'm doing great! 😄 How about you?",
        "Running smoothly — no API calls needed! What can I do for you?",
        "I'm a mock assistant, so technically I'm always fine. 🤖 How are YOU doing?",
    ],
    # Name / identity
    ("your name", "who are you", "what are you"): [
        "I'm MockChat — a locally-powered chatbot built with Streamlit and pure Python. No LLMs, no APIs! 🤖",
        "Call me MockChat! I simulate responses using keyword matching, entirely offline.",
        "I'm a simple rule-based assistant living inside a Python function. Nothing fancy — but I work! 😄",
    ],
    # Help
    ("help", "what can you do", "features"): [
        "I can chat with you about RAG, embeddings, Python, Streamlit, and more — all locally! Try asking me anything. 💡",
        "Topics I know about: RAG pipelines, vector databases, Python, Streamlit, AI basics. What interests you?",
        "Just type a message! I'll do my best to respond helpfully using keyword-based logic.",
    ],
}

FALLBACK_RESPONSES = [
    "Interesting! Tell me more. 🤔",
    "I'm not sure I fully understand — could you rephrase that?",
    "That's a great point! I'm a simple mock assistant, so my knowledge is limited.",
    "Hmm, I don't have a specific answer for that. Try asking about RAG, Python, or Streamlit!",
    "Good question! Unfortunately, I'm running on pure Python logic — no real AI here. 😄",
    "Could you elaborate? I'll do my best to respond.",
    "I hear you! Let me think... (just kidding, I'm keyword-based 🤖)",
]


def generate_mock_response(user_message: str) -> str:
    """
    Pure-Python mock response engine.
    Steps:
      1. Lowercase the input for case-insensitive matching.
      2. Check if any keyword from KEYWORD_RESPONSES appears in the message.
      3. If matched, return a random response from that group.
      4. If no keyword matched, return a random fallback response.
    No external API, LLM, or network call is made at any point.
    """
    msg_lower = user_message.lower()

    for keywords, responses in KEYWORD_RESPONSES.items():
        if any(kw in msg_lower for kw in keywords):
            return random.choice(responses)

    return random.choice(FALLBACK_RESPONSES)


# ── Session state initialisation ───────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "👋 Hi! I'm **MockChat** — a locally-simulated assistant. No API or LLM is used. Ask me about RAG, Streamlit, Python, or anything else!",
        }
    ]

# ── Render chat history ────────────────────────────────────────────────────────
for message in st.session_state.messages:
    avatar = "🤖" if message["role"] == "assistant" else "🧑"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# ── Handle new user input ──────────────────────────────────────────────────────
if prompt := st.chat_input("Type a message…"):

    # 1. Store & display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt)

    # 2. Simulate assistant "thinking" with a short delay + typing indicator
    with st.chat_message("assistant", avatar="🤖"):
        placeholder = st.empty()
        placeholder.markdown('<span class="typing">MockChat is typing…</span>', unsafe_allow_html=True)
        time.sleep(0.6)                          # simulated latency (local only)

        # 3. Generate response locally
        response = generate_mock_response(prompt)

        # 4. Stream-style character reveal for a realistic feel
        displayed = ""
        for char in response:
            displayed += char
            placeholder.markdown(displayed + "▌")
            time.sleep(0.012)
        placeholder.markdown(displayed)         # final render without cursor

    # 5. Persist assistant message in session state
    st.session_state.messages.append({"role": "assistant", "content": response})

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 💬 MockChat")
    st.markdown("Ask me about **RAG**, **embeddings**, **Python**, **Streamlit**, or just say hello!")
    st.divider()
    st.markdown(f"🗂 **Messages this session:** {len(st.session_state.messages)}")
    st.markdown(" ")

    if st.button("🗑️ Clear chat", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "👋 Hi! I'm **MockChat** — a locally-simulated assistant. No API or LLM is used. Ask me about RAG, Streamlit, Python, or anything else!",
            }
        ]
        st.rerun()