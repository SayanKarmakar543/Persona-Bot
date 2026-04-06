---
title: Persona Bot
emoji: 🤖
colorFrom: blue
colorTo: purple
sdk: streamlit
sdk_version: "1.56.0"
app_file: app/ui/streamlit_app.py
pinned: false
---

# PersonaBot 🤖

A conversational AI chatbot that acts as **you** on your personal website. Visitors can ask questions about your career, skills, and experience — and the bot answers on your behalf. If someone wants to get in touch, the bot collects their email and sends you a notification instantly via Pushover.

---

## How It Works (Simple Version)

1. You upload your resume (PDF) and a short summary
2. The AI reads them and "becomes" you
3. Visitors chat with the bot on a web page
4. If someone asks something the bot doesn't know → you get notified
5. If someone wants to connect → their email is sent to you via Pushover

---

## Tech Stack

| What | Tool |
|------|------|
| UI | Streamlit |
| AI Model | Llama 3.3 70B via Groq |
| Notifications | Pushover |
| PDF Parsing | pypdf |
| Language | Python 3.13 |

---

## Project Structure

```
Persona-Bot/
├── app/
│   ├── agents/
│   │   ├── chat_agent.py       # Runs the conversation loop with the LLM
│   │   ├── prompt_builder.py   # Builds the system prompt from resume + summary
│   │   └── models.py           # Pydantic response models
│   ├── services/
│   │   ├── llm_service.py      # Talks to Groq API
│   │   ├── resume_service.py   # Reads PDF and summary file
│   │   ├── contact_service.py  # Records user details and unknown questions
│   │   └── pushover_service.py # Sends push notifications
│   ├── tools/
│   │   ├── definitions.py      # Tool schemas sent to the LLM
│   │   └── handlers.py         # Executes tool calls from the LLM
│   ├── ui/
│   │   └── streamlit_app.py    # The chat web page
│   └── config.py               # All settings and environment variables
├── data/
│   ├── Sayan-Resume.pdf        # Your resume
│   └── summary.txt             # Short bio / LinkedIn summary
├── tests/
│   └── test_app.py             # Unit tests
├── main.py                     # Entry point
├── pyproject.toml
└── .env                        # Your secret keys (never commit this!)
```

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────┐
│                   Streamlit UI                       │
│              (Browser Chat Interface)                │
└───────────────────────┬─────────────────────────────┘
                        │ user message
                        ▼
┌─────────────────────────────────────────────────────┐
│                   ChatAgent                          │
│         (manages conversation loop)                  │
└───────┬───────────────────────────┬─────────────────┘
        │ sends messages            │ executes tool calls
        ▼                           ▼
┌───────────────┐         ┌─────────────────────────┐
│  LLMService   │         │      Tool Handlers       │
│  (Groq API)   │         │  record_user_details     │
│  Llama 3.3    │         │  record_unknown_question │
└───────────────┘         └────────────┬────────────┘
                                       │
                          ┌────────────▼────────────┐
                          │    ContactService        │
                          └────────────┬────────────┘
                                       │
                          ┌────────────▼────────────┐
                          │    PushoverService       │
                          │  (Push Notification)     │
                          └─────────────────────────┘
```

---

## Sequence Diagram

```
Visitor          Streamlit UI       ChatAgent        Groq LLM         Pushover
   │                  │                 │                │                │
   │── types msg ────▶│                 │                │                │
   │                  │── reply() ─────▶│                │                │
   │                  │                 │── chat() ─────▶│                │
   │                  │                 │◀── response ───│                │
   │                  │                 │                │                │
   │                  │         [if tool_call]           │                │
   │                  │                 │── handle_tool_calls()           │
   │                  │                 │                │                │
   │                  │         [record_user_details]    │                │
   │                  │                 │────────────────────── notify ──▶│
   │                  │                 │                │                │
   │                  │         [record_unknown_question]│                │
   │                  │                 │────────────────────── notify ──▶│
   │                  │                 │                │                │
   │                  │         [after tool call, loop back to LLM]       │
   │                  │                 │── chat() ─────▶│                │
   │                  │                 │◀── final reply─│                │
   │                  │◀── response ────│                │                │
   │◀── shows reply ──│                 │                │                │
```

---

## Installation

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd Persona-Bot
```

### 2. Create a virtual environment

```bash
uv venv
```

Activate it:
- Windows: `.venv\Scripts\activate`
- Mac/Linux: `source .venv/bin/activate`

### 3. Install dependencies

```bash
uv sync
```

### 4. Set up your `.env` file

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
PUSHOVER_USER=your_pushover_user_key
PUSHOVER_TOKEN=your_pushover_app_token
OWNER_NAME=Your Full Name
```

> **Where to get these keys?**
> - Groq API key → [console.groq.com](https://console.groq.com)
> - Pushover keys → [pushover.net](https://pushover.net) (create an account + an app)

### 5. Add your resume and summary

- Place your resume PDF at `data/Sayan-Resume.pdf` (or update `RESUME_PATH` in `config.py`)
- Place a short text bio at `data/summary.txt`

### 6. Run the app

```bash
uv run main.py
```

Or directly:

```bash
streamlit run app/ui/streamlit_app.py
```

The app will open at `http://localhost:8501`

---

## Running Tests

```bash
pytest tests/test_app.py -v
```

All 14 tests should pass.

---

## Environment Variables Reference

| Variable | Required | Description |
|----------|----------|-------------|
| `GROQ_API_KEY` | ✅ | API key for Groq (runs the LLM) |
| `PUSHOVER_USER` | ✅ | Your Pushover user key |
| `PUSHOVER_TOKEN` | ✅ | Your Pushover app token |
| `OWNER_NAME` | ❌ | Your name (defaults to `Sayan Karmakar`) |

---

## Important Notes for Beginners

- **Never commit your `.env` file** — it contains secret keys. It's already in `.gitignore`.
- The bot only knows what's in your resume and summary — keep them up to date.
- Pushover is a paid app (~$5 one-time) but has a free trial. It sends notifications to your phone.
- The AI model runs on Groq's servers — you need an internet connection.
