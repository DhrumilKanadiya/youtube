"""Turn rendered frames into 1080x1920 clips with a soft glow, the small labels and the day counter.

Usage: python3 make_clips.py <frames_dir> <clips_dir> [shot ...]
Big titles and captions are added later by tools/assemble.py; it has no small-label or counter option.
"""
import os
import subprocess
import sys
import tempfile

FR, OUT = sys.argv[1:3]
FPS = 30
# shot -> [(y, start s, text)], centred
LABELS = {
    "s1": [(372, 0.0, "Not to scale")],
    "s2": [(372, 0.3, "Source: USGS. Sizes to scale")],
    "s3": [(372, 0.3, "Sizes to scale. Our calculation")],
    "s4": [(372, 0.0, "Starts at a standstill. Our calculation. Not to scale")],
    "s5": [(372, 0.3, "Our calculation. Visual: illustration")],
    "s6": [(372, 0.3, "Impact energy: our calculation. Flash: illustration")],
    "s7": [(372, 0.3, "Source: NASA. Not to scale")],
    "s8": [(372, 0.3, "Illustration")],
}
HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment
Style: L,DejaVu Sans,33,&H00F0F0F0,&H00101010,&H80000000,-1,1,3,1,8
Style: Title,DejaVu Sans,73,&H0030B4FF,&H30140814,&H00000000,-1,3,14,0,8

[Events]
Format: Layer, Start, End, Style, Text
"""


def ts(t):
    return f"0:00:{t:05.2f}"


os.makedirs(OUT, exist_ok=True)
for s in sys.argv[3:] or [f"s{i}" for i in range(1, 9)]:
    n = len([f for f in os.listdir(f"{FR}/{s}") if f[:4].isdigit() and f.count(".") == 1])
    ev = [f"Dialogue: 0,{ts(t)},0:00:30.00,L,{{\\an8\\pos(540,{y})\\fad(200,0)}}{x}\n" for y, t, x in LABELS[s]]
    if s == "s4":  # 65 days pass evenly; the ball's position in the render follows the matching free-fall curve
        end = 0.95 * (n - 1) / FPS
        for d in range(66):
            a, b = end * d / 65, end * (d + 1) / 65 if d < 65 else 30
            ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Title,{{\\an8\\pos(540,230)}}DAY {d}\n")
    with tempfile.NamedTemporaryFile("w", suffix=".ass", delete=False) as f:
        f.write(HEAD + "".join(ev))
    cut = f",drawbox=c=black:t=fill:enable='gte(n,{n - 3})'" if s == "s5" else ""  # black at contact
    # the glow is blurred at quarter size
    vf = ("[0:v]format=gbrp,split[a][b];[b]scale=iw/4:ih/4,gblur=sigma=7,scale=720:1280[g];"
          "[a][g]blend=all_mode=screen:all_opacity=0.22,format=yuv420p,"
          f"scale=1080:1920:flags=lanczos,ass={f.name}{cut}[v]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/{s}/%04d.png",
                    "-filter_complex", vf, "-map", "[v]", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                    f"{OUT}/c0{s[1]}.mp4"], check=True)
    os.unlink(f.name)
    print(s, n, flush=True)
