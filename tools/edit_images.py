"""Edits the raw screenshots for the public guide: blurs the questions and marks the parts to look at.
Usage: python tools/edit_images.py <dir with the raw screenshots> <topology screenshot> <session view screenshot>   (writes to docs/images)"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R, TOPO, VIEW, O = sys.argv[1], sys.argv[2], sys.argv[3], "docs/images/"
RED, GREEN, GREY = "#e11d48", "#22c55e", "#f59e0b"
def font(n): return ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", n, index=1)
def raw(n): return Image.open(f"{R}/{n}.png").convert("RGB")
def blur(im, box, badge=None, r=7):
    keep = [(b, im.crop((b[0]-15, b[1]-15, b[0]+15, b[1]+15))) for b in (badge or [])]
    im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(r)), box[:2])
    for (x, y), c in keep:
        m = Image.new("L", c.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 29, 29), fill=255); im.paste(c, (x-15, y-15), m)
    return im
Q4, Q1 = (14, 206, 508, 350), (14, 226, 508, 566)       # text of the question, below the blue box
for n in ("terminal", "docs", "notes", "solution-hidden", "check-question"):
    im = blur(raw(n), Q4)
    if n == "notes": blur(im, (546, 120, 960, 168))
    im.save(O + n + ".png")
im = blur(raw("solution-shown"), Q4); blur(im, (530, 150, 1430, 816)).save(O + "solution-shown.png")
blur(raw("simulator-numbered"), Q1, [(24, 384)]).save(O + "simulator-numbered.png")
blur(raw("question-panel"), (14, 172, 508, 514), [(16, 187)]).save(O + "question-panel.png")
# the Answer sheet button
im = blur(raw("terminal"), Q4).crop((0, 0, 1000, 330)); d = ImageDraw.Draw(im)
d.rounded_rectangle((241, 5, 363, 49), 9, outline=RED, width=4); d.line((420, 27, 372, 27), fill=RED, width=5); d.polygon([(366, 27), (382, 18), (382, 36)], fill=RED)
d.text((430, 15), "Click here", font=font(22), fill="#ffffff"); im.save(O + "answer-sheet-button.png")
# the Environment Nodes Health link
im = Image.open(f"{R}/check-one.png").convert("RGB").crop((100, 20, 1300, 420)); d = ImageDraw.Draw(im)
d.rounded_rectangle((248, 146, 598, 208), 12, outline=RED, width=6); d.line((690, 177, 616, 177), fill=RED, width=8); d.polygon([(604, 177), (632, 161), (632, 193)], fill=RED)
d.text((705, 158), "Click here", font=font(34), fill=RED); im.save(O + "health-link.png")
# dCloud diagram: which servers are hidden
im = Image.open(TOPO).convert("RGB"); k = im.width / 1150
im = im.crop(tuple(int(v * k) for v in (105, 215, 1045, 672))).resize((1880, 914), Image.LANCZOS); d = ImageDraw.Draw(im)
def box(x0, y0, x1, y1, t, c):
    b = [2*(x0-105), 2*(y0-215), 2*(x1-105), 2*(y1-215)]; d.rounded_rectangle(b, 16, outline=c, width=5)
    w = d.textlength(t, font=font(28)); d.rounded_rectangle((b[0], b[1]-42, b[0]+w+24, b[1]-4), 8, fill=c); d.text((b[0]+12, b[1]-39), t, font=font(28), fill="#111")
box(168, 256, 440, 334, "HIDDEN", GREY); box(762, 256, 1032, 334, "HIDDEN", GREY); box(168, 576, 440, 652, "HIDDEN", GREY); box(728, 576, 1012, 652, "HIDDEN", GREY)
box(530, 324, 614, 396, "VISIBLE", GREEN); im.save(O + "topology.png")
# what the user sees in the running session
im = Image.open(VIEW).convert("RGB"); k = im.width / 1512
im.crop((0, 0, im.width, int(440 * k))).save(O + "session-view.png")
