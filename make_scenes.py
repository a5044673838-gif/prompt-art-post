#!/usr/bin/env python3
"""Render 5 still scenes for the 1 Prompt Art short video.

Creative: one shared canvas repainted by three prompts in turn
(whale over a rice field -> lighthouse in a storm -> cat astronaut),
then an invite to add your own prompt. Vertical 720x1280.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 720, 1280
OUT = os.path.dirname(os.path.abspath(__file__))
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def gradient(top, bottom):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(
            int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img


def center(d, text, y, f, fill=(255, 255, 255)):
    box = d.textbbox((0, 0), text, font=f)
    d.text(((W - (box[2] - box[0])) / 2, y), text, font=f, fill=fill)


def prompt_bar(d, text, y=150):
    d.rounded_rectangle([60, y, W - 60, y + 84], 42, fill=(18, 18, 28))
    d.text((95, y + 24), text, font=font(MONO, 30), fill=(140, 255, 190))


def caption(d, lines, y=1010):
    for i, line in enumerate(lines):
        center(d, line, y + i * 58, font(BOLD, 40))


# Scene 1: hook
img = gradient((24, 16, 64), (88, 28, 110))
d = ImageDraw.Draw(img)
d.rounded_rectangle([110, 330, W - 110, 830], 18, fill=(245, 240, 230),
                    outline=(255, 210, 90), width=10)
random.seed(7)
for _ in range(60):
    x, y = random.randint(140, W - 140), random.randint(360, 800)
    r = random.randint(4, 14)
    d.ellipse([x - r, y - r, x + r, y + r],
              fill=random.choice([(230, 90, 90), (70, 140, 230),
                                 (90, 200, 120), (250, 190, 60),
                                 (170, 100, 220)]))
center(d, "One painting.", 120, font(BOLD, 72))
center(d, "Everyone paints it.", 210, font(BOLD, 56), (255, 220, 130))
caption(d, ["1 Prompt Art is one shared", "artwork anyone can add to."])
img.save(f"{OUT}/scene1.png")

# Scene 2: whale over a rice field
img = gradient((90, 170, 235), (210, 240, 250))
d = ImageDraw.Draw(img)
d.rectangle([0, 880, W, H], fill=(86, 170, 80))
for i in range(9):
    d.line([(0, 900 + i * 44), (W, 880 + i * 44)], fill=(60, 140, 60), width=6)
d.ellipse([560, 300, 660, 400], fill=(255, 220, 90))  # sun
# whale body
d.ellipse([130, 480, 560, 700], fill=(52, 96, 168))
d.polygon([(545, 540), (660, 460), (650, 620)], fill=(52, 96, 168))
d.ellipse([210, 640, 470, 720], fill=(190, 220, 245))  # belly
d.ellipse([205, 555, 232, 582], fill=(10, 10, 20))     # eye
for dx in (-40, 0, 40):  # spout
    d.arc([300 + dx, 380, 380 + dx, 500], 180, 360, fill=(255, 255, 255), width=7)
prompt_bar(d, "> a whale over a rice field")
caption(d, ["You add one prompt.", "An image AI paints it in."])
img.save(f"{OUT}/scene2.png")

# Scene 3: lighthouse in a storm
img = gradient((22, 30, 58), (52, 72, 110))
d = ImageDraw.Draw(img)
random.seed(3)
for _ in range(90):  # rain
    x, y = random.randint(0, W), random.randint(0, 900)
    d.line([(x, y), (x - 14, y + 44)], fill=(160, 190, 230), width=3)
for i in range(5):  # waves
    pts = [(x, 980 + i * 60 + 26 * math.sin(x / 55 + i)) for x in range(0, W + 20, 20)]
    d.line(pts, fill=(70, 140, 200), width=16)
d.polygon([(300, 980), (345, 430), (415, 430), (460, 980)], fill=(240, 240, 240))
for i, yy in enumerate(range(500, 940, 110)):
    d.polygon([(322 - i * 4, yy + 55), (438 + i * 4, yy + 55),
               (446 + i * 4, yy + 110), (314 - i * 4, yy + 110)],
              fill=(215, 60, 60))
d.rectangle([330, 370, 430, 435], fill=(30, 30, 40))
d.ellipse([355, 382, 405, 425], fill=(255, 230, 120))
d.polygon([(405, 400), (W, 300), (W, 520)], fill=(255, 240, 170))
prompt_bar(d, "> now a lighthouse in a storm")
caption(d, ["Each prompt repaints", "the whole picture."])
img.save(f"{OUT}/scene3.png")

# Scene 4: cat astronaut
img = gradient((8, 8, 30), (40, 20, 80))
d = ImageDraw.Draw(img)
random.seed(11)
for _ in range(140):
    x, y = random.randint(0, W), random.randint(0, H)
    r = random.randint(2, 5)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
d.ellipse([470, 760, 800, 1090], fill=(90, 150, 230))  # planet edge
d.ellipse([190, 430, 530, 770], outline=(230, 240, 255), width=14)  # helmet
d.ellipse([265, 520, 455, 710], fill=(245, 170, 90))   # cat head
d.polygon([(285, 545), (300, 460), (355, 520)], fill=(245, 170, 90))
d.polygon([(435, 545), (420, 460), (365, 520)], fill=(245, 170, 90))
d.ellipse([310, 590, 340, 625], fill=(20, 20, 20))
d.ellipse([385, 590, 415, 625], fill=(20, 20, 20))
d.polygon([(352, 640), (372, 640), (362, 656)], fill=(220, 90, 110))
for s in (-1, 1):
    for k in range(3):
        d.line([(362 + s * 30, 650 + k * 12), (362 + s * 120, 640 + k * 16)],
               fill=(255, 255, 255), width=4)
d.rounded_rectangle([285, 760, 440, 900], 40, fill=(235, 240, 250))  # suit
d.ellipse([330, 800, 395, 865], fill=(215, 60, 60))
prompt_bar(d, "> a cat astronaut joins in")
caption(d, ["Every stage stays saved", "as its own moment."])
img.save(f"{OUT}/scene4.png")

# Scene 5: invite
img = gradient((88, 28, 110), (24, 16, 64))
d = ImageDraw.Draw(img)
center(d, "Your turn.", 300, font(BOLD, 84))
center(d, "Add one prompt a day", 450, font(REG, 40), (230, 225, 255))
center(d, "and watch it change.", 510, font(REG, 40), (230, 225, 255))
d.rounded_rectangle([110, 660, W - 110, 780], 60, fill=(255, 210, 90))
center(d, "1prompt.art", 688, font(BOLD, 58), (40, 24, 60))
center(d, "#1PromptArt", 860, font(BOLD, 52), (140, 255, 190))
caption(d, ["What would you paint?"], y=1010)
img.save(f"{OUT}/scene5.png")

print("scenes written")
