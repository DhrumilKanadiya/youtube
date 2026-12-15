#!/usr/bin/env python3
"""One-time, run on your own computer: get a YouTube refresh token.

  pip install google-auth-oauthlib
  python tools/youtube_auth.py path/to/client_secret.json

A browser opens; sign in with the Google account that owns @XplaneTV and allow access.
The refresh token is printed. Put it in the GitHub secret YT_REFRESH_TOKEN. Never commit it.
"""
import sys
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube"]

flow = InstalledAppFlow.from_client_secrets_file(sys.argv[1], SCOPES)
creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")
print("\nYT_REFRESH_TOKEN =", creds.refresh_token)
