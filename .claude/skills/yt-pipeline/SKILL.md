---
name: yt-pipeline
description: Run the full YouTube channel pipeline - research, script, video, thumbnail, SEO - using the yt-* agents. Use when asked to make the next YouTube video or run the channel pipeline.
---
Run the YouTube pipeline. Argument (optional): a topic.

1. Check `youtube/channel.md`. If niche or audience is blank, stop and ask the user to fill it in.
2. Create `youtube/episodes/<today YYYY-MM-DD>-<short-slug>/` (pick the slug after research if no topic was given).
3. Run these agents in order with the Agent tool, passing the episode folder path and the topic (if any). Wait for each to finish before the next:
   1. yt-researcher
   2. yt-scriptwriter
   3. yt-video-producer and yt-thumbnail-designer (these two can run in parallel), told that generation is NOT approved yet
   4. yt-seo-writer
4. Show the user: chosen topic, best hook, recommended thumbnail, chosen title, and the total credits needed for video + images.
5. Ask for approval to spend those credits. Only on a clear yes, re-run yt-video-producer and yt-thumbnail-designer with "generation approved, budget N credits".
6. Finish with the upload checklist from metadata.md. Uploading is manual.
