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
EVENTS = {  # shot -> (start, end, style, y, text[, x]); 30 means "until the clip ends"
    "s1": [(0, 30, "L", 372, "On paper. Illustration, cord drawn thicker")],
    "s2": [(0, 30, "L", 372, "Widths to scale. Sources: PMC2098708, BioNumbers"), (0.5, 30, "B", 1060, "HAIR", 300), (1.0, 30, "B", 1060, "SILK", 900)],
    "s3": [(0, 30, "L", 372, "Sources: PMC2098708, U.S. Mint\\NIllustration, strand drawn thicker")],
    "s4": [(0, 30, "LB", 372, "Our estimate, average new US vehicle\\NIllustration, not a literal count")],
    "s5": [(0, 30, "LB", 372, "On paper, average new US vehicle\\NNo safety margin. Widths to scale")],
    "s6": [(0, 30, "L", 372, "On paper. Silk data: PMC2658765\\NCord drawn thicker")],
    "s7": [(0, 30, "LB", 372, "One cloth, 2009. Source: NPR\\NIllustration, not the real cloth")],
    "s8": [(0, 30, "L", 372, "On paper. Illustration")],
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
    n = len([f for f in os.listdir(f"{FR}/{s}") if f[:4].isdigit()])
    ev = [line(a, b, st, y, t, *x, fade="" if s == "s1" else "\\fad(200,0)") for a, b, st, y, t, *x in EVENTS[s]]
    with tempfile.NamedTemporaryFile("w", suffix=".ass", delete=False) as f:
        f.write(HEAD + "".join(ev))
    # the glow is blurred at quarter size
    vf = ("[0:v]scale=720:1280:flags=lanczos,format=gbrp,split[a][b];[b]scale=iw/4:ih/4,gblur=sigma=7,scale=720:1280[g];"
          "[a][g]blend=all_mode=screen:all_opacity=0.20,eq=contrast=1.07:saturation=1.12,format=yuv420p,"
          f"scale=1080:1920:flags=lanczos,ass={f.name}[v]")
    out = f"c0{s[1]}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/{s}/%04d.png",
                    "-filter_complex", vf, "-map", "[v]", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                    f"{OUT}/{out}"], check=True)
    os.unlink(f.name)
    print(s, n, flush=True)
