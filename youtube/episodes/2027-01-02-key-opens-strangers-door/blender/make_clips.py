"""Turn rendered frames into 1080x1920 clips with a soft glow, the small labels.

Usage: python3 make_clips.py <frames_dir> <clips_dir> [shot ...]
Big titles and captions are added later by tools/assemble.py; it has no small-label option.
"""
import os
import subprocess
import sys
import tempfile

FR, OUT = sys.argv[1:3]
FPS = 30
PARTS = {"s1": ["s1"], "s2": ["s2"], "s3": ["s3"], "s4": ["s4a", "s4b"], "s5": ["s5"], "s6": ["s6"], "s7": ["s7"], "s8": ["s8a", "s8b"]}
EVENTS = {  # shot -> (start, end, style, y, text[, x]); 30 means "until the clip ends"
    "s1": [(0, 30, "L", 372, "Common US keys: probably, somewhere")],
    "s2": [(0, 30, "L", 372, "Simplified model")],
    "s3": [(0, 30, "L", 372, "Simplified model. Source: Kwikset manual")],
    "s4": [(0, 30, "L", 372, "Simplified model")],
    "s5": [(0, 30, "LB", 372, "Source: lock maker's manager, Marketplace 2024\\NIllustration, not a literal count")],
    "s6": [(0, 30, "LB", 372, "Housing units incl. vacant, US Census, Q3 2026\\NIllustration, not a literal count")],
    "s7": [(0, 30, "LB", 372, "Probably, not certain. Illustration")],
    "s8": [],
}
HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment
Style: L,DejaVu Sans,33,&H00F0F0F0,&H00101010,&H80000000,-1,1,3,1,8
Style: LB,DejaVu Sans,33,&H00F0F0F0,&H38140814,&H00000000,-1,3,8,0,8
Style: B,DejaVu Sans,40,&H00FFFFFF,&H00101010,&H80000000,-1,1,3,1,8
Style: Title,DejaVu Sans,73,&H0030B4FF,&H30140814,&H00000000,-1,3,14,0,8

[Events]
Format: Layer, Start, End, Style, Text
"""


def ts(t):
    return f"0:00:{t:05.2f}"


def line(a, b, style, y, text, x=540, fade=""):
    return f"Dialogue: 0,{ts(a)},{ts(b)},{style},{{\\an8\\pos({x},{y}){fade}}}{text}\n"


os.makedirs(OUT, exist_ok=True)
for s in sys.argv[3:] or list(EVENTS):
    files = [f"{FR}/{p}/{f}" for p in PARTS[s] for f in sorted(os.listdir(f"{FR}/{p}")) if f[:4].isdigit()]
    n = len(files)
    ev = [line(a, b, st, y, t, *x, fade="" if s == "s1" else "\\fad(200,0)") for a, b, st, y, t, *x in EVENTS[s]]
    with tempfile.NamedTemporaryFile("w", suffix=".ass", delete=False) as f:
        f.write(HEAD + "".join(ev))
        ass = f.name
    seq = tempfile.mkdtemp()
    for i, f in enumerate(files):
        os.symlink(os.path.abspath(f), f"{seq}/{i:04d}.png")
    # the glow is blurred at quarter size
    vf = ("[0:v]scale=720:1280:flags=lanczos,format=gbrp,split[a][b];[b]scale=iw/4:ih/4,gblur=sigma=7,scale=720:1280[g];"
          "[a][g]blend=all_mode=screen:all_opacity=0.20,eq=contrast=1.07:saturation=1.12,format=yuv420p,"
          f"scale=1080:1920:flags=lanczos,ass={ass}[v]")
    out = f"c0{s[1]}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{seq}/%04d.png",
                    "-filter_complex", vf, "-map", "[v]", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                    f"{OUT}/{out}"], check=True)
    os.unlink(ass)
    print(s, n, flush=True)
