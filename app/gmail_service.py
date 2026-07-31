import os
import base64

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

creds = Credentials.from_authorized_user_file("token.json", SCOPES)

service = build("gmail", "v1", credentials=creds)

results = (
    service.users()
    .messages()
    .list(userId="me", maxResults=10)
    .execute()
)

messages = results.get("messages", [])

print(f"メール件数: {len(messages)}")

for message in messages:
    msg = (
        service.users()
        .messages()
        .get(userId="me", id=message["id"])
        .execute()
    )

    headers = msg["payload"].get("headers", [])

    subject = ""

    for h in headers:
        if h["name"] == "Subject":
            subject = h["value"]
            break

    print("=" * 50)
    print(subject)