# 🔬 Autonomous Research Agent

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-Multi--Agent-6C3483?style=flat)
![Tavily](https://img.shields.io/badge/Tavily-Web%20Search-00B4D8?style=flat)
![OpenRouter](https://img.shields.io/badge/OpenRouter-LLM%20API-FF6B35?style=flat)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

An autonomous, multi-agent AI research pipeline built with **LangGraph**, **LangChain**, **Tavily**, and **OpenRouter**. Given a research query, it autonomously plans, searches the web, synthesizes findings, critiques its own output for gaps, re-researches those gaps, and produces a fully cited Markdown report.

---

## 🎬 Demo

![Research Agent UI](assets/demo.png)

> Run `streamlit run app.py` and open [http://localhost:8501](http://localhost:8501)

The Streamlit UI lets you enter any research query and watch the agent pipeline run step-by-step in real time, then download the final report as a Markdown file.

**Example queries to try:**
- *"What are the latest breakthroughs in large language models in 2024?"*
- *"Compare electric vehicle battery technologies and their market outlook"*
- *"What is the current state of quantum computing and its practical applications?"*

---

## 🏗️ Architecture

```
User Query
    │
    ▼
┌─────────┐     ┌────────────┐     ┌─────────────┐     ┌────────┐
│ Planner │────▶│ Researcher │────▶│ Synthesizer │────▶│ Critic │
└─────────┘     └────────────┘     └─────────────┘     └────┬───┘
                      ▲                                       │
                      │         gaps found?                   │
                      └──────────────────── Yes ─────────────┘
                                                              │
                                                           No / max iterations
                                                              │
                                                              ▼
                                                         ┌────────┐
                                                         │ Writer │
                                                         └────────┘
                                                              │
                                                              ▼
                                                       Final Report (MD)
```

### Agents

| Agent | Role |
|---|---|
| **Planner** | Decomposes the query into 3–4 focused sub-questions |
| **Researcher** | Searches the web for each sub-question via Tavily |
| **Synthesizer** | Synthesizes all findings into a coherent analysis |
| **Critic** | Evaluates quality, identifies gaps, generates follow-up questions |
| **Writer** | Produces a full cited Markdown research report |

---

## ⚡ Features

- **Self-critique loop** — The Critic agent reviews the synthesis and triggers another research iteration if gaps are found
- **Context-aware critique** — The critic knows which questions were already researched, preventing redundant searches
- **Accumulated sources** — Sources are accumulated across all iterations for a richer report
- **Dual interface** — Run via CLI (`main.py`) or a Streamlit web UI (`app.py`)
- **Structured outputs** — Pydantic-validated LLM outputs for reliability
- **Download report** — Export the final report as a `.md` file from the UI

---

## 🚀 Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd Research-Agent
```

### 2. Create a virtual environment
```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
source .venv/bin/activate  # macOS/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API keys
Create a `.env` file in the project root:
```env
OPENROUTER_API_KEY=your_openrouter_api_key
TAVILY_API_KEY=your_tavily_api_key
```

- Get an OpenRouter API key: https://openrouter.ai
- Get a Tavily API key: https://tavily.com

---

## 🖥️ Usage

### Web UI (recommended)
```bash
streamlit run app.py
```
Open http://localhost:8501 in your browser.

### CLI
```bash
python main.py
```
Enter your research query at the prompt. The report is saved to `report.md`.

---

## 🗂️ Project Structure

```
Research-Agent/
├── research_agent/          ← core package
│   ├── __init__.py
│   ├── agents.py            ← all 5 agent functions
│   ├── workflow.py          ← LangGraph graph + loop control
│   ├── state.py             ← Pydantic models & TypedDict state
│   ├── prompts.py           ← all LLM prompt templates
│   ├── tools.py             ← Tavily web search wrapper
│   └── config.py            ← API keys, models, tuning params
├── tests/                   ← test suite
│   └── __init__.py
├── outputs/                 ← generated reports (gitignored)
├── app.py                   ← Streamlit web UI entry point
├── main.py                  ← CLI entry point
├── requirements.txt
├── .env                     ← API keys (gitignored)
├── .env.example             ← committed key template
├── .gitignore
└── README.md
```

---

## ⚙️ Configuration

Edit `config.py` to tune the agent:

| Parameter | Default | Description |
|---|---|---|
| `MAX_SUB_QUESTIONS` | 4 | Max sub-questions the planner generates |
| `MAX_SEARCH_RESULTS_PER_QUERY` | 3 | Web results fetched per sub-question |
| `MAX_CRITIC_ITERATIONS` | 1 | Max rounds of gap-filling research |

---

## 🛠️ Tech Stack

- [LangGraph](https://github.com/langchain-ai/langgraph) — Stateful multi-agent orchestration
- [LangChain](https://python.langchain.com/) — LLM abstraction and output parsing
- [Tavily](https://tavily.com/) — Real-time web search API
- [OpenRouter](https://openrouter.ai/) — Access to multiple LLMs via a single API
- [Streamlit](https://streamlit.io/) — Web UI
- [Pydantic](https://docs.pydantic.dev/) — Structured output validation
