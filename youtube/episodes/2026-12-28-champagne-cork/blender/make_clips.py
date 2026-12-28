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
LABELS = {  # shot -> text under the title
    "s1": "Slow motion. Illustration",
    "s2": "Calculated pressures. Liger-Belair et al.",
    "s3": "Measured: ~25 mph at 4 °C, ~34 mph at 18 °C\\NLiger-Belair 2013",
    "s4": "Simulated: gas up to 400 m/s, cork ~20 m/s\\NTU Wien. Illustration",
    "s5": "Filmed at 12,000 fps, 2019 study\\NVisual: illustration",
    "s6": "Gas only. Calculated for a 20 °C bottle, 2019 study\\NIllustration",
    "s7": "Approximate. Rare, but can cost sight\\NSource: BMJ, 2023",
    "s8": "Chill to 7 °C. Hold the cork down\\NAim 45° away from everyone. Source: AAO",
    "loop": "Slow motion. Illustration",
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
for s in sys.argv[3:] or list(LABELS):
    n = len([f for f in os.listdir(f"{FR}/{s}") if f[:4].isdigit()])
    ev = [line(0, 30, "LB" if s == "s5" else "L", 372, LABELS[s], fade="" if s in ("s1", "loop") else "\\fad(200,0)")]
    if s == "s2":  # only the two sourced values are shown, never the ones in between
        ev += [line(0, 1.0, "B", 452, "6 °C\\N4.7 bar", 745, "\\fad(150,150)"), line(2.6, 30, "B", 432, "30 °C\\N10.2 bar", 750, "\\fad(150,0)")]
    if s == "s3":
        ev += counter(n, lambda t: f"~{round(30 * ease(t / 1.6))} MPH")
    if s == "s6":
        ev += counter(n, lambda t: f"{round(20 - 110 * ease((t - 0.3) / 2.3))} °C".replace("-", "\u2212"))
    if s == "s7":
        ev += counter(n, lambda t: f"{min(5, int(5 * t / 0.42 + 0.01)) / 100:.2f} SECONDS")
    with tempfile.NamedTemporaryFile("w", suffix=".ass", delete=False) as f:
        f.write(HEAD + "".join(ev))
    # the glow is blurred at quarter size; the loop clip starts with a short whip blur
    whip = ",gblur=sigma=60:sigmaV=2:enable='lt(n,3)',gblur=sigma=25:sigmaV=1:enable='between(n,3,4)'" if s == "loop" else ""
    vf = ("[0:v]format=gbrp,split[a][b];[b]scale=iw/4:ih/4,gblur=sigma=7,scale=720:1280[g];"
          "[a][g]blend=all_mode=screen:all_opacity=0.20,eq=contrast=1.07:saturation=1.12,format=yuv420p,"
          f"scale=1080:1920:flags=lanczos{whip},ass={f.name}[v]")
    out = "c09-loop.mp4" if s == "loop" else f"c0{s[1]}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/{s}/%04d.png",
                    "-filter_complex", vf, "-map", "[v]", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                    f"{OUT}/{out}"], check=True)
    os.unlink(f.name)
    print(s, n, flush=True)
