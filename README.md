
# 🧑‍💻 Personal AI Agent (Digital Twin)

This AI-powered productivity assistant integrates with Gmail and Google Calendar.  
It can:
- Summarize emails
- Suggest replies
- Propose meeting times based on availability
- Run inside a Streamlit dashboard

## Features
- Gmail API + Google Calendar API integration
- Summarization and reply generation using LLM (OpenAI or Ollama)
- Simple UI in Streamlit

## Project Structure
```
personal_ai_agent/
├─ app.py              # Streamlit UI
├─ agent.py            # Core LLM logic
├─ gmail_utils.py      # Gmail API helpers
├─ calendar_utils.py   # Google Calendar API helpers
├─ requirements.txt
├─ .env.example        # Copy → .env with your keys
├─ credentials.json    # From Google Cloud Console
└─ token.json          # Auto-created after OAuth login
```

## Setup

### 1. Google API Setup
- Go to [Google Cloud Console](https://console.cloud.google.com/)
- Enable **Gmail API** + **Google Calendar API**
- Create OAuth client ID (Desktop app)
- Download `credentials.json` and place in project root

### 2. Environment
```bash
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
.venv\Scripts\activate    # Windows

pip install -r requirements.txt
```

### 3. Configure .env
Copy `.env.example` → `.env` and fill values:
```ini
LLM_BACKEND=openai
OPENAI_API_KEY=sk-xxxx
```

### 4. Run App
```bash
streamlit run app.py
```

On first run, login with Google → saves `token.json` automatically.
