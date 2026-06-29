# Autonomous Multi-Agent Researcher System

An autonomous multi-agent research pipeline built with [LangGraph](https://github.com/langchain-ai/langgraph) and [LangChain](https://github.com/langchain-ai/langchain). Given a question, a team of AI agents — supervised by a central coordinator — collaboratively research, write, review, and refine an answer until it meets a quality threshold.

---

## How It Works

The system uses a **Supervisor → Specialist → Supervisor** loop. A Supervisor agent decides which specialist to call next based on the current state of the work. The loop continues until the Supervisor is satisfied with the output and routes to `finish`.

```
User Question
     │
     ▼
 Supervisor ──────────────────────────┐
     │                                │
     ├──► Researcher (gathers facts)  │
     │         └──────────────────► Supervisor
     │                                │
     ├──► Writer (drafts the answer)  │
     │         └──────────────────► Supervisor
     │                                │
     └──► Reviewer (scores the draft) │
               └──────────────────► Supervisor
                                       │
                                    finish ──► Final Answer
```

---

## Agents

| Agent | Role | Responsibility |
|-------|------|----------------|
| **Supervisor** | Coordinator | Decides which agent works next based on the current state |
| **Researcher** | Research Specialist | Collects facts, concepts, and technical details |
| **Writer** | Technical Writer | Drafts and rewrites a clear, complete answer |
| **Reviewer** | Quality Reviewer | Scores the draft (0–10) and provides improvement feedback |

---

## Project Structure

```
├── main.py        # Entry point — takes user question and streams the graph
├── graph.py       # LangGraph StateGraph definition and wiring
├── agents.py      # Agent functions (supervisor, researcher, writer, reviewer)
├── state.py       # Shared TeamState TypedDict
├── models.py      # Pydantic models for structured LLM outputs
├── prompt.py      # All ChatPromptTemplates for each agent
├── registry.py    # AgentCard dataclass and agent registry
├── config.py      # LLM setup (Groq / Llama 3.3 70B)
└── .env           # API keys (not committed)
```

---

## Tech Stack

- **[LangGraph](https://github.com/langchain-ai/langgraph)** — stateful multi-agent graph orchestration
- **[LangChain](https://github.com/langchain-ai/langchain)** — prompt templates and LLM interface
- **[Groq](https://groq.com/)** — fast LLM inference (`llama-3.3-70b-versatile`)
- **[Pydantic](https://docs.pydantic.dev/)** — structured output validation

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Mohangattu/autonomous_multi_researcher_system.git
cd autonomous_multi_researcher_system
```

### 2. Install dependencies

```bash
pip install langgraph langchain langchain-groq python-dotenv pydantic
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your free API key at [console.groq.com](https://console.groq.com).

### 4. Run

```bash
python main.py
```

You'll be prompted to enter a question. The system will stream each iteration showing which agent is active, the current quality score, and whether the answer is approved.

---

## Example Output

```
Enter your question: Explain how transformers work in deep learning

========== EXECUTING GRAPH ==========

--------------------------------
Iteration : 1
Next Agent: researcher
Approved  : False
Score     : 0
--------------------------------
...
========== FINAL ANSWER ==========

Transformers are a type of deep learning architecture ...

========== REVIEW ==========

Score: 9, Approved: True
Feedback: Well-structured and technically accurate ...
```

---

## State Schema

The shared `TeamState` passed between all agents:

| Field | Type | Description |
|-------|------|-------------|
| `question` | `str` | The original user question |
| `research` | `str` | Accumulated research notes |
| `draft` | `str` | Current answer draft |
| `review` | `str` | Latest reviewer feedback |
| `quality_score` | `int` | Score out of 10 from the reviewer |
| `approved` | `bool` | Whether the draft is approved |
| `next_agent` | `str` | Next agent chosen by supervisor |
| `iterations` | `int` | Total number of iterations |
| `history` | `List` | Log of all agent actions taken |

---

## License

MIT
