# learn-langchain

A small LangChain learning project that uses a prompt template and Groq to summarize a person and return two interesting facts.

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

```bash
uv run python main.py
```

## What it does

1. Loads biography text as input
2. Builds a LangChain `PromptTemplate` asking for a short summary and two facts
3. Sends the prompt to Groq (`llama-3.3-70b-versatile`) via `ChatGroq`
4. Prints the model response

## Project layout

```
learn-langchain/
├── main.py           # Prompt + chain entrypoint
├── pyproject.toml    # Dependencies
├── .env              # API keys (not committed)
└── README.md
```
