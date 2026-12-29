"""Turn rendered frames into 1080x1920 clips with a soft glow, the small labels and the counters.

Usage: python3 make_clips.py <frames_dir> <clips_dir> [shot ...]
Big titles and captions are added later by tools/assemble.py; it has no small-label or counter option.
"""
import os
import subprocess
import sys
import tempfile

FR, OUT = sys.argv[1:3]
FPS = 30
T = "Title"
EVENTS = {  # shot -> (start, end, style, y, text); 30 means "until the clip ends"
    "s1": [(0, 30, "L", 372, "Thought experiment. Paper about 0.1 mm thick\\NNot to scale")],
    "s2": [(3.5, 30, "L", 372, "128 layers, about 1.3 cm. A4 sheet, 0.1 mm paper")],
    "s3": [(0, 30, "L", 372, "1,024 layers, 10.2 cm. Width not to scale")],
    "s4": [(0, 30, "L", 372, "13.4 km vs Everest 8.85 km. Width not to scale")],
    "s5": [(0, 30, "L", 372, "107 km. Space line: 100 km (FAI). Not to scale")],
    "s6": [(0, 30, "L", 372, "219,902 km, 57% of the average distance\\NNot to scale. Orange mark: halfway")],
    "s7": [(0.3, 30, "L", 372, "439,805 km vs 384,400 km average (NASA)\\NNot to scale")],
    "s8": [(0, 1.1, "L", 372, "Real A4 stack at 42 folds: narrower than\\Na typical bacterium"),
           (1.1, 5.45, T, 230, "REAL RECORD: 12"),
           (1.1, 5.45, "L", 372, "Britney Gallivan, 2002 (Guinness World Records)\\NIllustration: only 5 folds shown"),
           (5.45, 30, T, 230, "YOUR TURN?")],
}
FOLDS = [0.85, 1.50, 2.05, 2.52, 2.92, 3.28, 3.64]  # when each fold of shot 2 closes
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


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def ts(t):
    return f"0:00:{t:05.2f}"


def line(a, b, style, y, text, x=540, fade=""):
    return f"Dialogue: 0,{ts(a)},{ts(b)},{style},{{\\an8\\pos({x},{y}){fade}}}{text}\n"


def counter(n, fn):
    """Title-style number that follows the animation; equal neighbours are merged."""
    ev, start = [], 0
    for f in range(1, n + 1):
        if f == n or fn(f / FPS) != fn(start / FPS):
            ev.append(line(start / FPS, f / FPS if f < n else 30, "Title", 230, fn(start / FPS)))
            start = f
    return ev


os.makedirs(OUT, exist_ok=True)
for s in sys.argv[3:] or list(EVENTS):
    n = len([f for f in os.listdir(f"{FR}/{s}") if f[:4].isdigit()])
    ev = [line(a, b, st, y, t, fade="" if s in ("s1", "s8") else "\\fad(200,0)") for a, b, st, y, t in EVENTS[s]]
    if s == "s2":
        def folds(t):
            k = sum(t >= x for x in FOLDS)
            return "1 SHEET" if k == 0 else f"{k} FOLD{'S' * (k > 1)}"
        ev += counter(n, folds)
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
