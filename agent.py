import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI, ChatOllama

# Allow HTTP for local testing (OAuthlib)
os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'

# Load environment variables
load_dotenv()

LLM_BACKEND = os.getenv("LLM_BACKEND", "ollama")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

def get_llm():
    if LLM_BACKEND == "openai":
        return ChatOpenAI(model="gpt-4o-mini", temperature=0)
    elif LLM_BACKEND == "ollama":
        return ChatOllama(model=OLLAMA_MODEL, temperature=0)
    else:
        raise ValueError(f"Unknown backend: {LLM_BACKEND}")

def summarize_email(subject, body):
    llm = get_llm()
    prompt = f"Summarize this email briefly:\nSubject: {subject}\nBody: {body}"
    return llm.invoke(prompt).content

def suggest_reply(subject, body):
    llm = get_llm()
    prompt = f"Suggest a professional reply for this email:\nSubject: {subject}\nBody: {body}"
    return llm.invoke(prompt).content

def schedule_meeting_request(summary, calendar_slots):
    llm = get_llm()
    prompt = f"""Given this email summary: {summary}
And these available calendar slots: {calendar_slots}
Suggest the best meeting time."""
    return llm.invoke(prompt).content
