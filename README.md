---
title: Persona Bot
emoji: 🤖
colorFrom: blue
colorTo: purple
sdk: streamlit
sdk_version: "1.56.0"
app_file: main.py
pinned: false
---

# PersonaBot 🤖

A conversational AI chatbot that acts as **you** on your personal website. Visitors can ask questions about your career, skills, and experience — and the bot answers on your behalf. If someone asks something the bot doesn't know, you get notified instantly via Pushover.

---

## How It Works (Simple Version)

1. You upload your resume (PDF) and configure your contact info
2. The AI reads your resume and "becomes" you
3. Visitors chat with the bot on a web page
4. The bot uses specialized agents to handle different types of questions
5. If someone asks something unrelated → you get notified via Pushover

---

## Tech Stack

| What | Tool |
|------|------|
| UI | Streamlit |
| AI Model | GPT-4o-mini via OpenAI |
| Agent Framework | OpenAI Agents |
| Notifications | Pushover |
| PDF Parsing | pdfplumber |
| Language | Python 3.13 |

---

## Project Structure

```
Persona-Bot/
├── app/
│   ├── agents/
│   │   ├── chat_agent.py           # Main chat agent
│   │   ├── routing_agent.py        # Routes to specialist agents
│   │   ├── resume_agent.py         # Handles resume questions
│   │   ├── contact_agent.py        # Handles contact info questions
│   │   ├── notification_agent.py   # Handles unknown questions
│   │   └── prompt_builder.py       # Legacy prompt builder
│   ├── core/
│   │   ├── config.py               # Settings and environment variables
│   │   ├── constants.py            # Application constants
│   │   └── logging.py              # Logging configuration
│   ├── prompts/
│   │   ├── system_prompt.txt       # Main agent instructions
│   │   └── resume_prompt.txt       # Resume agent instructions
│   ├── services/
│   │   ├── llm_service.py          # OpenAI API client
│   │   ├── resume_service.py       # Resume loading and processing
│   │   ├── contact_service.py      # Contact information provider
│   │   ├── pushover_service.py     # Push notifications
│   │   └── file_service.py         # File reading utilities
│   ├── tools/
│   │   ├── resume_tool.py          # Resume retrieval tools
│   │   ├── contact_tool.py         # Contact info tools
│   │   └── notification_tool.py    # Notification tools
│   ├── ui/
│   │   ├── streamlit_app.py        # The chat web page
│   │   ├── session_state.py        # Session management
│   │   └── components.py           # UI components
│   └── workflows/
│       └── conversation_workflow.py # Main conversation flow
├── data/
│   └── Sayan-Resume.pdf            # Your resume
├── logs/
│   └── persona_bot.log             # Application logs
├── tests/
│   └── test_app.py                 # Unit tests
├── main.py                         # Entry point
├── pyproject.toml                  # Project dependencies
├── requirements.txt                # Pip dependencies
├── Dockerfile                      # Docker configuration
├── .env                            # Your secret keys (never commit!)
└── .env.example                    # Template for environment variables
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
│              Conversation Workflow                   │
└───────────────────────┬─────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────┐
│                  Chat Agent                          │
│            (Main entry point)                        │
└───────────────────────┬─────────────────────────────┘
                        │ hands off to
                        ▼
┌─────────────────────────────────────────────────────┐
│                 Routing Agent                        │
│         (Decides which specialist to use)            │
└───────┬───────────────┬───────────────┬─────────────┘
        │               │               │
        ▼               ▼               ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────────┐
│Resume Agent  │ │Contact Agent │ │Notification Agent│
│(Resume Q's)  │ │(Contact info)│ │(Unknown Q's)     │
└──────┬───────┘ └──────┬───────┘ └────────┬─────────┘
       │                │                   │
       ▼                ▼                   ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────────┐
│Resume Tools  │ │Contact Tools │ │Notification Tool │
└──────┬───────┘ └──────┬───────┘ └────────┬─────────┘
       │                │                   │
       ▼                ▼                   ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────────┐
│Resume Service│ │Contact       │ │Pushover Service  │
│              │ │Service       │ │                  │
└──────────────┘ └──────────────┘ └──────────────────┘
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

Or with pip:
```bash
pip install -r requirements.txt
```

### 4. Set up your `.env` file

Create a `.env` file in the project root (use `.env.example` as template):

```env
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional - for notifications
PUSHOVER_USER=your_pushover_user_key
PUSHOVER_TOKEN=your_pushover_app_token

# Persona Configuration
OWNER_NAME=Your Full Name

# Contact Information
CONTACT_EMAIL=your_email@example.com
CONTACT_LINKEDIN=https://linkedin.com/in/your-profile
CONTACT_GITHUB=https://github.com/your-username

# Logging (DEBUG, INFO, WARNING, ERROR, CRITICAL)
LOG_LEVEL=INFO
```

> **Where to get these keys?**
> - OpenAI API key → [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
> - Pushover keys → [pushover.net](https://pushover.net) (create an account + an app)

### 5. Add your resume

- Place your resume PDF at `data/Sayan-Resume.pdf` (or update `RESUME_PATH` in `app/services/resume_service.py`)

### 6. Run the app

```bash
uv run main.py
```

Or directly:

```bash
streamlit run main.py
```

The app will open at `http://localhost:8501`

---

## Running Tests

```bash
pytest tests/test_app.py -v
```

All 19 tests should pass.

---

## Environment Variables Reference

| Variable | Required | Description | Default |
|----------|----------|-------------|---------|
| `OPENAI_API_KEY` | ✅ | API key for OpenAI (runs the LLM) | - |
| `PUSHOVER_USER` | ❌ | Your Pushover user key | None |
| `PUSHOVER_TOKEN` | ❌ | Your Pushover app token | None |
| `OWNER_NAME` | ❌ | Your name | `Sayan Karmakar` |
| `CONTACT_EMAIL` | ❌ | Your email address | `your_email@example.com` |
| `CONTACT_LINKEDIN` | ❌ | Your LinkedIn URL | `https://linkedin.com/in/your-profile` |
| `CONTACT_GITHUB` | ❌ | Your GitHub URL | `https://github.com/your-profile` |
| `LOG_LEVEL` | ❌ | Logging level | `INFO` |

---

## Docker Deployment

Build the Docker image:

```bash
docker build -t persona-bot .
```

Run the container:

```bash
docker run -p 8501:8501 --env-file .env persona-bot
```

---

## Agent Architecture

The bot uses a multi-agent architecture:

1. **Chat Agent** - Main entry point, hands off to Routing Agent
2. **Routing Agent** - Analyzes the question and routes to the appropriate specialist:
   - **Resume Agent** - Answers questions about experience, skills, education, projects
   - **Contact Agent** - Provides contact information (email, LinkedIn, GitHub)
   - **Notification Agent** - Handles unrelated questions and notifies you via Pushover

Each agent has access to specific tools:
- Resume Agent → `get_resume_summary()`, `get_full_resume()`
- Contact Agent → `get_contact_information()`
- Notification Agent → `send_notification()`

---

## Features

✅ Multi-agent architecture for specialized responses
✅ Resume parsing from PDF
✅ Configurable via environment variables
✅ Push notifications for unknown questions
✅ Comprehensive error handling
✅ Logging to file and console
✅ Docker support
✅ Unit tests
✅ Type hints throughout

---

## Important Notes

- **Never commit your `.env` file** — it contains secret keys. It's already in `.gitignore`.
- The bot only knows what's in your resume — keep it up to date.
- Pushover is a paid app (~$5 one-time) but has a free trial. It sends notifications to your phone.
- The AI model runs on OpenAI's servers — you need an internet connection.
- Logs are stored in `logs/persona_bot.log` for debugging and monitoring.

---

## Customization

### Change the AI Model

Edit `.env`:
```env
model_name=gpt-4o  # or gpt-4-turbo, gpt-3.5-turbo
```

### Adjust Resume Summary Length

Edit `app/core/constants.py`:
```python
RESUME_SUMMARY_MAX_LENGTH = 3000  # Change from 2500
```

### Modify Agent Instructions

Edit the prompt files in `app/prompts/`:
- `system_prompt.txt` - Main chat agent
- `resume_prompt.txt` - Resume specialist

---

## Troubleshooting

### "OPENAI_API_KEY is required" error
- Make sure you've created a `.env` file with your API key
- Verify the key starts with `sk-`

### Resume not loading
- Check the file path in `app/services/resume_service.py`
- Ensure the PDF is readable (not password-protected)

### Pushover notifications not working
- Verify `PUSHOVER_USER` and `PUSHOVER_TOKEN` are set in `.env`
- Check logs in `logs/persona_bot.log` for error messages

### Tests failing
- Run `pytest tests/test_app.py -v` to see detailed errors
- Ensure all dependencies are installed: `uv sync`

---

## Contributing

Feel free to open issues or submit pull requests!

---

## License

MIT License - feel free to use this for your own persona bot!
