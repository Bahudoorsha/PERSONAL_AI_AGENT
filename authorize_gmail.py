


import os
import webbrowser
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

# Allow HTTP (localhost) for OAuth
os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

# Gmail + Calendar scopes
SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/calendar.readonly"
]

TOKEN_FILE = "token.json"
CREDENTIALS_FILE = "credentials.json"

def get_credentials():
    creds = None

    # Load existing token if it exists
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    # If no valid credentials, refresh or request new
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("🔄 Token expired, refreshing...")
            try:
                creds.refresh(Request())
                print("✅ Token refreshed successfully.")
            except Exception as e:
                print("❌ Refresh failed, need re-auth:", e)
                creds = None
        else:
            print("🌐 Starting OAuth flow...")
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE, SCOPES
            )
            creds = flow.run_local_server(
                port=8080,
                access_type="offline",  # ensures refresh_token
                prompt="consent"        # forces Google to ask again if needed
            )

        # Save the updated token
        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())
            print(f"💾 New token saved in {TOKEN_FILE}")

    return creds

def main():
    creds = get_credentials()

    print("\n✅ Authorization successful!")
    print("🔎 Granted scopes:")
    for s in creds.scopes:
        print("  -", s)

if __name__ == "__main__":
    main()
