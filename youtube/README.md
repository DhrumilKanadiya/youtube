# YouTube automation pipeline

Run everything with `/yt-pipeline [optional topic]`. One-time editor setup: `bash tools/setup.sh`.

| Step | Agent | Writes |
|---|---|---|
| 1. Learn from results + competitor outliers | yt-analyst | youtube/insights.md |
| 2. Pick a viral topic and format | yt-researcher | research.md |
| 3. Script with hooks and retention beats | yt-scriptwriter | script.md |
| 4. Check every fact | yt-fact-checker | factcheck.md (PASS / BLOCKED) |
| 5. Shot plan + generate stills (OpenArt) | yt-video-producer | shot-plan.md |
| 6. Thumbnail / Short cover | yt-thumbnail-designer | thumbnail.md |
| 7. Title, description, tags, TikTok/Reels captions | yt-seo-writer | metadata.md |
| 8. Edit into a finished MP4 (motion, voiceover, captions, music) | yt-editor + tools/assemble.py | edit.json, render/*.mp4 |

Episodes live in `youtube/episodes/<YYYY-MM-DD>-<slug>/`. Formats are in `youtube/formats.md`.
Credits are only spent with approval (or a standing budget in channel.md). Uploading runs through the "Upload episode to YouTube" GitHub Action, only after the owner says yes for that video. Setup: youtube/UPLOAD_SETUP.md.
Ideas and caption code adapted from youtube-automation-agent (MIT): see tools/THIRD_PARTY.md.
