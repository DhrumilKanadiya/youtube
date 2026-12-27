"""Add the cover words to the rendered still. Usage: python3 cover.py <still.png> <out.jpg>"""
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

im = Image.open(sys.argv[1]).convert("RGB").resize((1080, 1920), Image.LANCZOS)
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
big, small = ImageFont.truetype(F, 190), ImageFont.truetype(F, 33)
shade = Image.new("L", im.size, 0)
words = [(540, 505, "LIGHTS", big), (540, 710, "OUT?", big), (540, 1620, "Not to scale", small)]
d = ImageDraw.Draw(shade)
for x, y, s, f in words:
    d.text((x, y + 6), s, 255, f, "mm", stroke_width=8)
im = Image.composite(Image.new("RGB", im.size), im, shade.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * 0.8))
d = ImageDraw.Draw(im)
for x, y, s, f in words:
    d.text((x, y), s, "white", f, "mm")
im.save(sys.argv[2], quality=92)
