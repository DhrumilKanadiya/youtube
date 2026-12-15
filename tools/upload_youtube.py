#!/usr/bin/env python3
"""Upload one finished episode to YouTube.

Reads <episode>/upload/upload.json:
{
  "video": "penny-short.mp4",          # file in <episode>/upload/
  "thumbnail": "cover-final.jpg",      # optional, file in <episode>/upload/
  "title": "...",
  "description": "...",
  "tags": ["...", "..."],
  "categoryId": "28",
  "privacyStatus": "private",          # private | unlisted | public
  "publishAt": "2026-12-16T17:00:00Z", # optional; needs privacyStatus private
  "madeForKids": false,
  "containsSyntheticMedia": true
}

Credentials come from environment variables (GitHub Actions secrets):
YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.
"""
import argparse
import json
import os
import sys
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube"]


def youtube_client():
    missing = [k for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")
               if not os.environ.get(k)]
    if missing:
        sys.exit(f"Missing secrets: {', '.join(missing)}")
    creds = Credentials(
        token=None,
        refresh_token=os.environ["YT_REFRESH_TOKEN"],
        client_id=os.environ["YT_CLIENT_ID"],
        client_secret=os.environ["YT_CLIENT_SECRET"],
        token_uri="https://oauth2.googleapis.com/token",
        scopes=SCOPES,
    )
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode", help="path like youtube/episodes/2026-12-16-slug")
    ap.add_argument("--dry-run", action="store_true", help="validate only, upload nothing")
    args = ap.parse_args()

    up = Path(args.episode) / "upload"
    meta = json.loads((up / "upload.json").read_text())
    video = up / meta["video"]
    if not video.is_file():
        sys.exit(f"Video not found: {video}")
    for key in ("title", "description"):
        if not meta.get(key):
            sys.exit(f"upload.json is missing {key}")
    if len(meta["title"]) > 100:
        sys.exit("Title is over 100 characters")

    status = {
        "privacyStatus": meta.get("privacyStatus", "private"),
        "selfDeclaredMadeForKids": bool(meta.get("madeForKids", False)),
        "containsSyntheticMedia": bool(meta.get("containsSyntheticMedia", True)),
    }
    if meta.get("publishAt"):
        status["privacyStatus"] = "private"
        status["publishAt"] = meta["publishAt"]

    body = {
        "snippet": {
            "title": meta["title"],
            "description": meta["description"],
            "tags": meta.get("tags", []),
            "categoryId": str(meta.get("categoryId", "28")),
            "defaultLanguage": "en",
            "defaultAudioLanguage": "en",
        },
        "status": status,
    }
    print(json.dumps(body, indent=2))
    if args.dry_run:
        print("Dry run: nothing uploaded.")
        return

    yt = youtube_client()
    req = yt.videos().insert(
        part="snippet,status",
        body=body,
        media_body=MediaFileUpload(str(video), chunksize=8 * 1024 * 1024, resumable=True),
    )
    resp = None
    while resp is None:
        prog, resp = req.next_chunk()
        if prog:
            print(f"Uploaded {int(prog.progress() * 100)}%")
    vid = resp["id"]
    print(f"Video id: {vid}  https://youtube.com/shorts/{vid}")

    thumb = meta.get("thumbnail")
    if thumb and (up / thumb).is_file():
        try:
            yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(up / thumb))).execute()
            print("Thumbnail set.")
        except Exception as e:  # custom thumbnails need a phone-verified channel
            print(f"Thumbnail not set: {e}")

    (up / "uploaded.json").write_text(json.dumps(
        {"videoId": vid, "url": f"https://youtube.com/shorts/{vid}",
         "privacyStatus": status["privacyStatus"], "publishAt": status.get("publishAt")}, indent=2) + "\n")


if __name__ == "__main__":
    main()
