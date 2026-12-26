"""Turn rendered frames into 1080x1920 clips with a soft glow and the small on-screen labels.

Usage: python3 make_clips.py <frames_dir> <clips_dir> [shot ...]
Big titles and captions are added later by tools/assemble.py; it has no small-label option, so they go in here.
"""
import os
import subprocess
import sys
import tempfile

FR, OUT = sys.argv[1:3]
# shot -> [(x, y, start s, text)], centred on x, top at y
LABELS = {
    "s2": [(540, 372, 0.3, "our calculation"), (872, 756, 1.0, "Moon, for scale")],
    "s3": [(540, 930, 0.3, "force, not wave height; our calculation")],
    "s5": [(540, 372, 0.3, "NASA data")],
    "s6": [(540, 372, 0.3, "Assumes Earth moves at about 18 km/s; our calculation")],
    "s7": [(540, 372, 0.3, "Io, not Earth. Motion exaggerated.\\NEuropa and Ganymede help cause it (NASA)")],
}
HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment
Style: L,DejaVu Sans,33,&H00F0F0F0,&H00101010,&H80000000,-1,1,3,1,8

[Events]
Format: Layer, Start, End, Style, Text
"""
os.makedirs(OUT, exist_ok=True)
for s in sys.argv[3:] or [f"s{i}" for i in range(1, 9)]:
    with tempfile.NamedTemporaryFile("w", suffix=".ass", delete=False) as f:
        f.write(HEAD + "".join(f"Dialogue: 0,0:00:{t:05.2f},0:00:30.00,L,{{\\an8\\pos({x},{y})\\fad(200,0)}}{txt}\n"
                               for x, y, t, txt in LABELS.get(s, [])))
    # glow is blurred at quarter size; motion interpolation turns 24 fps into the editor's 30 fps
    vf = ("[0:v]format=gbrp,split[a][b];[b]scale=iw/4:ih/4,gblur=sigma=7,scale=720:1280[g];"
          "[a][g]blend=all_mode=screen:all_opacity=0.22,format=yuv420p,"
          "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,"
          f"scale=1080:1920:flags=lanczos,ass={f.name}[v]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-i", f"{FR}/{s}/%04d.png",
                    "-filter_complex", vf, "-map", "[v]", "-c:v", "libx264", "-preset", "medium", "-crf", "16",
                    f"{OUT}/c0{s[1]}.mp4"], check=True)
    os.unlink(f.name)
    print(s, flush=True)
