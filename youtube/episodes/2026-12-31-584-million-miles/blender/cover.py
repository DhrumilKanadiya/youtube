"""Add the cover words to the rendered still. Usage: python3 cover.py <still.png> <out.jpg>"""
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

im = Image.open(sys.argv[1]).convert("RGB").resize((1080, 1920), Image.LANCZOS)
im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.10)).enhance(1.15)
big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 140)
words = [(540, 190, "584M MILES"), (540, 340, "AT HOME?")]
shade = Image.new("L", im.size, 0)
d = ImageDraw.Draw(shade)
for x, y, s in words:
    d.text((x, y + 6), s, 255, big, "mm", stroke_width=8)
im = Image.composite(Image.new("RGB", im.size), im, shade.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * 0.8))
d = ImageDraw.Draw(im)
for x, y, s in words:
    d.text((x, y), s, "white", big, "mm")
im.save(sys.argv[2], quality=92)
