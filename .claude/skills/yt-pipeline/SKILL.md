---
name: yt-pipeline
description: Run the full YouTube channel pipeline - research, script, video, thumbnail, SEO - using the yt-* agents. Use when asked to make the next YouTube video or run the channel pipeline.
---
Run the YouTube pipeline. Argument (optional): a topic.

1. Check `youtube/channel.md`. If niche or audience is blank, stop and ask the user to fill it in.
2. Create `youtube/episodes/<today YYYY-MM-DD>-<short-slug>/` (pick the slug after research if no topic was given).
3. Run these agents in order with the Agent tool, passing the episode folder path and the topic (if any). Wait for each to finish before the next:
   1. yt-analyst (only if `youtube/insights.md` is missing or older than 7 days)
   2. yt-researcher
   3. yt-scriptwriter
   4. yt-fact-checker. If its verdict is BLOCKED, stop and show the owner why.
   5. yt-video-producer and yt-thumbnail-designer (in parallel), told whether generation is approved
   6. yt-seo-writer
4. Show the owner: topic, format, best hook, recommended thumbnail, chosen title, fact-check verdict, and the credits needed.
5. Spending credits: if `youtube/channel.md` has a standing daily budget and the cost fits it, go ahead; otherwise ask. Then run yt-video-producer and yt-thumbnail-designer with "generation approved, budget N credits", saving to the OpenArt project/folder in channel.md.
6. Run yt-editor to build the finished MP4.
7. Finish with the upload checklist from metadata.md and the path of the finished video. Uploading is manual until YouTube upload is connected.
