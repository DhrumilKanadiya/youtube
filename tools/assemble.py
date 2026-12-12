#!/usr/bin/env python3
"""Turn still images + narration text into a finished YouTube video (MP4).

Usage:
    python3 tools/assemble.py path/to/edit.json

Per scene: Ken Burns motion on the still, an AI voiceover (Kokoro, runs locally,
free), and burned-in captions. Then an optional music bed that ducks under the
voice, loudness normalised to -14 LUFS (YouTube's target).

edit.json format (paths are relative to the edit.json file):
{
  "output": "render/short.mp4",
  "aspect": "9:16",                    # or "16:9"
  "caption_style": "kinetic-pop",      # word-pop | kinetic-pop | karaoke-bold | clean-bottom | none
  "voice": "am_puck", "speed": 1.1,    # Kokoro voice + speed; "tts": false to skip voice
  "music": null, "music_volume": 0.12, # optional background track (mp3/wav)
  "scenes": [
    {"image": "stills/s01.jpg", "text": "Spoken line.", "duration": 4.0,   # or "clip": "clips/c01.mp4"
     "motion": "zoom_in", "caption": "optional on-screen text override",
     "voice": "optional per-scene voice", "speed": 1.2,
     "title": "BIG LABEL IN THE TOP THIRD (optional, use \\N for a line break)"}
  ]
}
motion: zoom_in | zoom_out | pan_left | pan_right | shake | still
A scene lasts max(duration, its voiceover length + pad). A "clip" scene uses the video instead of a
still (its own audio is dropped, it is cropped to fill, slowed down if it is shorter than the scene).

Caption timing, word weighting and the ASS styles are adapted from
youtube-automation-agent (MIT License, (c) 2025 YouTube Automation Agent
Contributors), utils/kinetic-captions-service.js. See tools/THIRD_PARTY.md.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request

FPS = 30
TTS_DIR = os.environ.get("XPLANE_TTS_DIR", os.path.expanduser("~/.cache/xplane-tts"))
TTS_MODEL = os.path.join(TTS_DIR, "kokoro-v1.0.int8.onnx")
TTS_VOICES = os.path.join(TTS_DIR, "voices-v1.0.bin")
SR = 24000
VOICE_PAD = 0.35  # seconds of air after each spoken line

CAPTION_STYLES = {
    "kinetic-pop": dict(words=3, upper=True, size9=72, size16=60, primary="&H00FFFFFF",
                        highlight="&H004DE1FF", outline_c="&H00000000", back="&H64000000",
                        border=1, outline=6, shadow=2, mv9=340, mv16=95, pop=True),
    "karaoke-bold": dict(words=4, upper=True, size9=74, size16=58, primary="&H00F2F5F8",
                         highlight="&H00E8FF52", outline_c="&H00000000", back="&H9610131A",
                         border=3, outline=8, shadow=0, mv9=320, mv16=90, pop=False),
    "word-pop": dict(words=2, upper=False, size9=86, size16=66, primary="&H00FFFFFF",
                     highlight="&H00FFFFFF", outline_c="&H00202020", back="&H96000000",
                     border=1, outline=2, shadow=5, mv9=560, mv16=150, pop=False),
    "clean-bottom": dict(words=7, upper=False, size9=54, size16=48, primary="&H00FFFFFF",
                         highlight="&H00FFFFFF", outline_c="&H00000000", back="&H80000000",
                         border=1, outline=3, shadow=1, mv9=220, mv16=64, pop=False),
}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"Command failed: {' '.join(cmd[:6])} ...\n{r.stderr[-2000:]}")
    return r


def fetch(src, base, tmp, i):
    if src.startswith(("http://", "https://")):
        dst = os.path.join(tmp, f"img{i:03d}{os.path.splitext(src.split('?')[0])[1] or '.jpg'}")
        try:
            req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0 (assemble.py)"})
            with urllib.request.urlopen(req, timeout=60) as r, open(dst, "wb") as f:
                shutil.copyfileobj(r, f)
        except Exception as e:  # network policy may block image hosts
            sys.exit(f"Could not download scene {i + 1} image ({src}): {e}\n"
                     "Download it yourself and point 'image' at the local file.")
        return dst
    path = src if os.path.isabs(src) else os.path.join(base, src)
    if not os.path.exists(path):
        sys.exit(f"Scene {i + 1}: image not found: {path}")
    return path


# ---------- voiceover ----------
_kokoro = None


def tts(text, voice, speed):
    global _kokoro
    if _kokoro is None:
        if not (os.path.exists(TTS_MODEL) and os.path.exists(TTS_VOICES)):
            sys.exit("Voice model missing. Run: bash tools/setup.sh  (or set \"tts\": false)")
        from kokoro_onnx import Kokoro
        _kokoro = Kokoro(TTS_MODEL, TTS_VOICES)
    samples, sr = _kokoro.create(text, voice=voice, speed=speed, lang="en-us")
    assert sr == SR
    return samples


# ---------- captions ----------
def ass_ts(t):
    cs = max(0, round(t * 100))
    return f"{cs // 360000}:{cs % 360000 // 6000:02d}:{cs % 6000 // 100:02d}.{cs % 100:02d}"


def esc(s):
    return str(s).replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}").replace("\n", " ").strip()


def timed_words(spans):
    """spans: list of (text, start, end). Spread words across each span, longer words get longer."""
    out = []
    for text, start, end in spans:
        words = text.split()
        if not words:
            continue
        weights = [max(2, len("".join(c for c in w if c.isalnum())) + 1) for w in words]
        total, cur = sum(weights), start
        for w, wt in zip(words, weights):
            nxt = cur + (end - start) * wt / total
            out.append((w, cur, max(cur + 0.08, nxt)))
            cur = nxt
    return out


def build_ass(spans, style_id, width, height, titles=()):
    st = CAPTION_STYLES[style_id]
    vertical = height >= width
    size, mv, mh = (st["size9"], st["mv9"], 64) if vertical else (st["size16"], st["mv16"], 110)
    lines = [
        "[Script Info]", "ScriptType: v4.00+", "WrapStyle: 0", "ScaledBorderAndShadow: yes",
        f"PlayResX: {width}", f"PlayResY: {height}", "", "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
        "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
        "MarginR, MarginV, Encoding",
        f"Style: Default,DejaVu Sans,{size},{st['primary']},{st['highlight']},{st['outline_c']},{st['back']},-1,0,0,0,"
        f"100,100,0,0,{st['border']},{st['outline']},{st['shadow']},2,{mh},{mh},{mv},1",
        f"Style: Title,DejaVu Sans,{int(size * 0.85)},&H0030B4FF,&H0030B4FF,&H00200A2E,&H00000000,-1,0,0,0,"
        f"100,100,0,0,1,{max(6, st['outline'])},3,8,{mh},{mh},{int(height * 0.12)},1",
        "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    for text, s, e in titles:
        t = esc(text).replace("\\\\N", "\\N")
        lines.append(f"Dialogue: 1,{ass_ts(s)},{ass_ts(e)},Title,,0,0,0,,{{\\fad(120,80)\\fscx80\\fscy80\\t(0,140,\\fscx100\\fscy100)}}{t}")
    n = st["words"]
    highlight = st["highlight"] != st["primary"]
    chunks = []
    for span in spans:  # chunk per scene so a caption never runs across a cut
        words = timed_words([span])
        chunks += [words[i:i + n] for i in range(0, len(words), n)]
    for chunk in chunks:
        tok = [esc(w.upper() if st["upper"] else w) for w, _, _ in chunk]
        if not highlight:
            lines.append(f"Dialogue: 0,{ass_ts(chunk[0][1])},{ass_ts(chunk[-1][2])},Default,,0,0,0,,{' '.join(tok)}")
            continue
        for a, (_, s, e) in enumerate(chunk):
            end = chunk[a + 1][1] if a + 1 < len(chunk) else max(s + 0.12, chunk[-1][2])
            pop = "{\\fscx96\\fscy96\\t(0,85,\\fscx104\\fscy104)\\t(85,150,\\fscx100\\fscy100)}" if st["pop"] else ""
            active = "\\fscx112\\fscy112" if st["pop"] else ""
            text = " ".join(f"{{\\c{st['highlight']}{active}}}{t}{{\\r}}" if k == a else t for k, t in enumerate(tok))
            lines.append(f"Dialogue: 0,{ass_ts(s)},{ass_ts(end)},Default,,0,0,0,,{pop}{text}")
    return "\n".join(lines) + "\n"


# ---------- video ----------
def motion_filter(motion, frames, w, h):
    zw, zh = w * 2, h * 2  # upscale first so the zoom doesn't jitter
    base = f"scale={zw}:{zh}:force_original_aspect_ratio=increase,crop={zw}:{zh},"
    cx, cy = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    z = {
        "zoom_in": (f"min(1+0.12*on/{frames},1.12)", cx, cy),
        "zoom_out": (f"1.12-0.12*on/{frames}", cx, cy),
        "pan_right": ("1.12", f"(iw-iw/zoom)*on/{frames}", cy),
        "pan_left": ("1.12", f"(iw-iw/zoom)*(1-on/{frames})", cy),
        "shake": ("1.08", f"{cx}+sin(on*1.9)*14", f"{cy}+cos(on*2.3)*12"),
        "still": ("1", cx, cy),
    }.get(motion, (f"min(1+0.12*on/{frames},1.12)", cx, cy))
    return base + f"zoompan=z='{z[0]}':x='{z[1]}':y='{z[2]}':d={frames}:s={w}x{h}:fps={FPS},setsar=1,format=yuv420p"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    cfg_path = os.path.abspath(sys.argv[1])
    base = os.path.dirname(cfg_path)
    cfg = json.load(open(cfg_path))
    w, h = (1080, 1920) if cfg.get("aspect", "9:16") == "9:16" else (1920, 1080)
    style = cfg.get("caption_style", "kinetic-pop")
    use_tts = cfg.get("tts", True)
    out = os.path.join(base, cfg.get("output", "render/video.mp4"))
    os.makedirs(os.path.dirname(out), exist_ok=True)

    import numpy as np
    import soundfile as sf

    tmp = tempfile.mkdtemp(prefix="assemble-")
    try:
        audio, spans, titles, segs, t = [], [], [], [], 0.0
        for i, sc in enumerate(cfg["scenes"]):
            img = fetch(sc["clip"] if sc.get("clip") else sc["image"], base, tmp, i)
            text = sc.get("text", "").strip()
            voice = None
            if use_tts and text:
                voice = tts(text, sc.get("voice", cfg.get("voice", "am_puck")), sc.get("speed", cfg.get("speed", 1.1)))
            spoken = len(voice) / SR if voice is not None else 0.0
            dur = max(float(sc.get("duration", 3.0)), spoken + VOICE_PAD if spoken else 0)
            frames = max(1, round(dur * FPS))
            dur = frames / FPS
            clip = np.zeros(frames * SR // FPS, dtype=np.float32)
            if voice is not None:
                clip[: min(len(voice), len(clip))] = voice[: len(clip)]
            audio.append(clip)
            cap = sc.get("caption", text)
            if cap:
                spans.append((cap, t, t + (spoken if spoken else dur * 0.95)))
            if sc.get("title"):
                titles.append((sc["title"], t, t + dur))
            seg = os.path.join(tmp, f"seg{i:03d}.mp4")
            if sc.get("clip"):
                src_len = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", img]).stdout)
                stretch = max(1.0, dur / max(0.1, src_len))
                vf = (f"setpts={stretch:.4f}*PTS,scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},"
                      f"fps={FPS},setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=2")
                run(["ffmpeg", "-y", "-i", img, "-an", "-vf", vf, "-frames:v", str(frames), "-c:v", "libx264",
                     "-preset", "veryfast", "-crf", "18", seg])
            else:
                run(["ffmpeg", "-y", "-loop", "1", "-i", img, "-vf", motion_filter(sc.get("motion", "zoom_in"), frames, w, h),
                     "-frames:v", str(frames), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", seg])
            segs.append(seg)
            t += dur
            print(f"scene {i + 1}/{len(cfg['scenes'])}: {dur:.2f}s", flush=True)

        lst = os.path.join(tmp, "list.txt")
        open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
        video = os.path.join(tmp, "video.mp4")
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video])
        narr = os.path.join(tmp, "voice.wav")
        sf.write(narr, np.concatenate(audio), SR)

        vf = "null"
        if (style != "none" and spans) or titles:
            ass = os.path.join(tmp, "captions.ass")
            open(ass, "w").write(build_ass(spans if style != "none" else [], style if style != "none" else "clean-bottom",
                                           w, h, titles))
            shutil.copy(ass, os.path.splitext(out)[0] + ".ass")
            vf = f"ass='{ass}'"

        cmd = ["ffmpeg", "-y", "-i", video, "-i", narr]
        if cfg.get("music"):
            music = cfg["music"] if os.path.isabs(cfg["music"]) else os.path.join(base, cfg["music"])
            cmd += ["-stream_loop", "-1", "-i", music]
            af = (f"[2:a]volume={cfg.get('music_volume', 0.12)},aresample=48000[m];[1:a]aresample=48000,asplit[v][sc];"
                  "[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[duck];"
                  "[v][duck]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        else:
            af = "[1:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
        cmd += ["-filter_complex", f"[0:v]{vf}[v];{af}", "-map", "[v]", "-map", "[a]", "-t", f"{t:.3f}",
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
        run(cmd)
        # loudnorm in one pass lands short of target on short videos; measure and correct the gain
        meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", out, "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                              capture_output=True, text=True).stderr
        lufs = float(json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])["input_i"])
        if abs(lufs + 14) > 0.5:
            fixed = out + ".tmp.mp4"
            run(["ffmpeg", "-y", "-i", out, "-c:v", "copy", "-af",
                 f"volume={-14 - lufs:.2f}dB,alimiter=limit=0.84:level=false", "-c:a", "aac", "-b:a", "192k",
                 "-movflags", "+faststart", fixed])
            os.replace(fixed, out)
        print(f"Done: {out} ({t:.1f}s, {w}x{h})")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
