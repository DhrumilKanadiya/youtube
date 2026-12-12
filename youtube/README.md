# YouTube automation pipeline

Agents live in `.claude/agents/`, the orchestrator skill in `.claude/skills/yt-pipeline/`.
Run the whole pipeline with `/yt-pipeline [optional topic]`.

Each run writes to `youtube/episodes/<YYYY-MM-DD>-<slug>/`:

| File | Agent |
|---|---|
| research.md | yt-researcher |
| script.md | yt-scriptwriter |
| shot-plan.md + generated video links | yt-video-producer |
| thumbnail.md + generated image links | yt-thumbnail-designer |
| metadata.md (title, description, tags, chapters, Shorts captions) | yt-seo-writer |

Credit-spending steps (video and image generation) only run after explicit approval.
Uploading to YouTube is manual until a YouTube connector or API key is added.
