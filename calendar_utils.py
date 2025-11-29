# calendar_utils.py
import os
import webbrowser
from datetime import datetime, timedelta
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

#SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]


SCOPES = [
    "https://www.googleapis.com/auth/gmail.modify",
    "https://www.googleapis.com/auth/calendar"
]


def get_service():
    """Load Calendar API service, auto-run OAuth if no token.json."""
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)

            auth_url, _ = flow.authorization_url(prompt="consent", access_type="offline")
            print(f"👉 Opening browser for Calendar login: {auth_url}")
            webbrowser.open(auth_url)

            creds = flow.run_local_server(port=0, open_browser=False)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("calendar", "v3", credentials=creds)

def get_free_slots(days=3):
    """Return free slots for the next `days` days (basic demo)."""
    service = get_service()

    now = datetime.utcnow().isoformat() + "Z"
    end = (datetime.utcnow() + timedelta(days=days)).isoformat() + "Z"

    events_result = service.events().list(
        calendarId="primary",
        timeMin=now,
        timeMax=end,
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    events = events_result.get("items", [])

    busy_times = []
    for event in events:
        start = event["start"].get("dateTime", event["start"].get("date"))
        busy_times.append(start)

    # Demo slots (replace with real free/busy logic later)
    free_slots = [
        "Tomorrow 10:00 AM",
        "Tomorrow 2:00 PM",
        "Day after tomorrow 11:00 AM"
    ]

    return free_slots
