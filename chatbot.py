from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_groq import ChatGroq
import streamlit as st

load_dotenv()

SYSTEM_MESSAGE = (
    "You are an excellent politics knowledge AI who knows facts about "
    "politicians, events in politics, and related topics. Answer clearly "
    "and accurately based on political facts and history. Keep every response "
    "to 1-2 short paragraphs, with 3-4 sentences per paragraph."
)

st.set_page_config(
    page_title="Politics Desk",
    page_icon="◉",
    layout="centered",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap');

    html, body, [class*="css"] {
        font-family: "Instrument Sans", sans-serif;
    }

    .stApp {
        background:
            radial-gradient(ellipse 80% 50% at 10% -10%, #d8e4ef 0%, transparent 55%),
            radial-gradient(ellipse 70% 45% at 100% 0%, #e6ddd2 0%, transparent 50%),
            linear-gradient(180deg, #f3f1ec 0%, #ebe8e1 100%);
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 6rem;
        max-width: 740px;
    }

    .desk-title {
        font-family: "Newsreader", Georgia, serif;
        font-size: 2.35rem;
        font-weight: 600;
        letter-spacing: -0.02em;
        color: #1a2330;
        margin: 0 0 0.35rem 0;
        line-height: 1.15;
    }

    .desk-sub {
        color: #5a6573;
        font-size: 0.98rem;
        margin: 0 0 1.75rem 0;
        line-height: 1.5;
    }

    .desk-rule {
        height: 1px;
        background: linear-gradient(90deg, #2f4a63, transparent 85%);
        margin-bottom: 1.5rem;
        opacity: 0.45;
    }

    [data-testid="stChatMessage"] {
        background: rgba(255, 255, 255, 0.55);
        border: 1px solid rgba(36, 52, 70, 0.08);
        border-radius: 14px;
        padding: 0.35rem 0.55rem;
        margin-bottom: 0.65rem;
        backdrop-filter: blur(6px);
    }

    [data-testid="stChatMessage"] p {
        color: #1f2a37;
        line-height: 1.55;
        font-size: 0.98rem;
    }

    [data-testid="stChatInput"] {
        background: transparent;
    }

    [data-testid="stChatInput"] textarea {
        border-radius: 12px !important;
        border: 1px solid rgba(36, 52, 70, 0.14) !important;
        background: rgba(255, 255, 255, 0.8) !important;
        color: #1a2330 !important;
    }

    [data-testid="stChatInput"] textarea:focus {
        border-color: #2f4a63 !important;
        box-shadow: 0 0 0 1px rgba(47, 74, 99, 0.25) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<p class="desk-title">Politics Desk</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="desk-sub">Ask about politicians, elections, policy, and political history.</p>',
    unsafe_allow_html=True,
)
st.markdown('<div class="desk-rule"></div>', unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=SYSTEM_MESSAGE)]

if "llm" not in st.session_state:
    st.session_state.llm = ChatGroq(temperature=0, model="llama-3.3-70b-versatile")

for message in st.session_state.messages:
    if isinstance(message, SystemMessage):
        continue
    role = "assistant" if isinstance(message, AIMessage) else "user"
    with st.chat_message(role):
        st.markdown(message.content)

if user_input := st.chat_input("Ask a politics question..."):
    st.session_state.messages.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.markdown(user_input)

    response = st.session_state.llm.invoke(st.session_state.messages)
    st.session_state.messages.append(AIMessage(content=response.content))
    with st.chat_message("assistant"):
        st.markdown(response.content)
