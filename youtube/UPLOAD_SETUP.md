# YouTube upload setup (one time, done by the channel owner)

The repo has `tools/upload_youtube.py` and the GitHub Action **Upload episode to YouTube**
(`.github/workflows/youtube-upload.yml`). They need three GitHub secrets that only you can create.

## 1. Google Cloud project and API
1. Go to https://console.cloud.google.com/ and create a project (e.g. "Xplane uploader").
2. APIs & Services > Library > enable **YouTube Data API v3**.

## 2. OAuth consent screen
1. APIs & Services > OAuth consent screen (Google Auth Platform). User type **External**.
2. App name "Xplane uploader", your email as support and developer contact.
3. Scopes: `.../auth/youtube.upload` and `.../auth/youtube`.
4. Audience: add the Google account that owns @XplaneTV as a **test user**.
5. Then click **Publish app** (move to "In production"). In "Testing" mode refresh tokens expire after 7 days,
   which would break the daily upload. You can stay unverified (only you use it); Google shows an
   "unverified app" warning once when you sign in. Click Advanced > continue.

## 3. OAuth client
1. APIs & Services > Credentials > Create credentials > OAuth client ID > **Desktop app**.
2. Download the JSON (client_secret_....json). Keep it private; never commit it.

## 4. Get the refresh token (on your computer)
```
pip install google-auth-oauthlib
python tools/youtube_auth.py ~/Downloads/client_secret_XXXX.json
```
Sign in with the account that owns @XplaneTV, pick the Xplane channel, allow access. Copy the printed token.

## 5. GitHub secrets
Repo > Settings > Secrets and variables > Actions > New repository secret:
- `YT_CLIENT_ID` (from the JSON, "client_id")
- `YT_CLIENT_SECRET` ("client_secret")
- `YT_REFRESH_TOKEN` (from step 4)

## 6. API audit (so videos can be public)
Videos uploaded by an **unverified API project are locked to private** until the project passes
YouTube's API compliance audit. Until then, uploads land as private and you flip them to public in Studio.
Apply with the YouTube API Services audit and quota extension form:
https://support.google.com/youtube/contact/yt_api_form
Describe it as: "Personal uploader for my own channel @XplaneTV; uploads one Short a day from my GitHub
repo; no other users." Default quota (10,000 units/day) is enough: an upload costs about 1,600 units.

## 7. Test
Actions > Upload episode to YouTube > Run workflow, with an episode path and **dry_run** ticked.
Then run it once for real. Custom thumbnails need a phone-verified channel (youtube.com/verify).

## How daily uploads work
The daily run builds the video and `upload/upload.json`, then asks you "Upload today's Short now?".
When you say yes, Claude starts this Action for that episode (CLAUDE.md requires your yes per video).
