
import streamlit as st
from gmail_utils import get_recent_emails
from calendar_utils import get_free_slots
from agent import summarize_email, suggest_reply, schedule_meeting_request

# Streamlit page config
st.set_page_config(page_title="🧑‍💻 Personal AI Agent", page_icon="🤖", layout="wide")
st.title("🧑‍💻 Personal AI Agent (Digital Twin)")

# Fetch recent emails & calendar slots
emails = get_recent_emails(5)
slots = get_free_slots()

# Display emails in expandable sections
for idx, email in enumerate(emails):
    with st.expander(email["subject"]):
        st.write(email["body"][:1000] + "...")

        if st.button("Summarize", key=f"{idx}_sum"):
            summary = summarize_email(email["subject"], email["body"])
            st.write("📌 Summary:", summary)

        if st.button("Suggest Reply", key=f"{idx}_reply"):
            reply = suggest_reply(email["subject"], email["body"])
            st.write("✉️ Suggested Reply:", reply)

        if st.button("Schedule Meeting", key=f"{idx}_meet"):
            summary = summarize_email(email["subject"], email["body"])
            meeting = schedule_meeting_request(summary, slots)
            st.write("📅 Suggested Meeting:", meeting)
