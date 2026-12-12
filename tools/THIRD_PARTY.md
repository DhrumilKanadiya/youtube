# Third-party code and ideas

## youtube-automation-agent
https://github.com/darkzOGx/youtube-automation-agent — MIT License

Copyright (c) 2025 YouTube Automation Agent Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

What was taken:
- tools/assemble.py: caption timing, word weighting, chunking and the kinetic-pop / karaoke-bold / clean-bottom ASS styles (ported from utils/kinetic-captions-service.js to Python); Ken Burns zoompan approach (utils/ai-video-generator.js).
- youtube/formats.md: adapted from the channel recipes (utils/channel-recipes.js).
- Agent rules: competitor-outlier method (2.5x channel median, utils/opportunity-radar-service.js), YouTube metadata limits (utils/youtube-metadata-validator.js), 60-character mobile title check (utils/feed-simulator-service.js), cross-platform export pack (utils/export-pack-service.js), evidence/fact gate and safety invariants (skills/youtube-automation-agent/SKILL.md).

## Kokoro TTS
Voice model from https://github.com/thewh1teagle/kokoro-onnx (MIT); Kokoro-82M weights are Apache-2.0.
