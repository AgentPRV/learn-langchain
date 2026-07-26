# learn-langchain

A small LangChain learning project with two scripts:

- `main.py` — uses a prompt template and Groq to summarize a person and return two interesting facts
- `chatbot.py` — a politics-focused chatbot with a Streamlit UI

## Requirements

- Python 3.9+
- [uv](https://docs.astral.sh/uv/)
- A [Groq API key](https://console.groq.com)

## Setup

```bash
uv sync
```

Create a `.env` file in the project root:

```env
GROQ_API_KEY=gsk_your_key_here
```

## Run

### Summarizer (`main.py`)

```bash
uv run python main.py
```

1. Loads biography text as input
2. Builds a LangChain `PromptTemplate` asking for a short summary and two facts
3. Sends the prompt to Groq (`llama-3.3-70b-versatile`) via `ChatGroq`
4. Prints the model response

### Chatbot (`chatbot.py`)

```bash
uv run streamlit run chatbot.py
```

This starts a local server and opens the chat UI in your browser (usually at `http://localhost:8501`).

- Ask questions about politicians, elections, policy, and political history
- Responses are kept short (1–2 paragraphs) and the full conversation history is remembered within a session
- Refresh the page to start a new conversation; press `Ctrl+C` in the terminal to stop the server

> **Note:** Run the chatbot with `streamlit run`, not `python chatbot.py` — running it with plain Python produces `missing ScriptRunContext` warnings and no UI.

## Project layout

```
learn-langchain/
├── main.py           # Prompt + chain entrypoint
├── chatbot.py        # Streamlit politics chatbot
├── pyproject.toml    # Dependencies
├── .env              # API keys (not committed)
└── README.md
```
