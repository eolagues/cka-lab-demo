"""VPN details screenshot for the guide: replaces the user and the password and numbers the steps.
Usage: python tools/vpn_image.py <session view screenshot with the Info panel open>"""
import sys
from PIL import Image, ImageDraw, ImageFont
im = Image.open(sys.argv[1]).convert("RGB"); assert im.size == (1302, 1122), im.size
d = ImageDraw.Draw(im); F = lambda n: ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", n, index=1)
bg = im.getpixel((800, 1030)); RED = "#e11d48"
for y0, y1, t in ((884, 962, "<user of your session>"), (970, 1047, "<password of your session>")):
    d.rectangle((274, y0, 854, y1), fill=bg); d.text((291, y0 + 25), t, font=F(26), fill="#fbbf24")
d.rounded_rectangle((700, 118, 820, 182), 12, outline=RED, width=5)
d.rounded_rectangle((84, 660, 864, 766), 10, outline=RED, width=5)
d.rounded_rectangle((82, 788, 866, 1058), 10, outline=RED, width=5)
for n, x, y in ((1, 700, 118), (2, 864, 664), (3, 866, 800)):
    d.ellipse((x-24, y-24, x+24, y+24), fill=RED, outline="white", width=3); d.text((x, y), str(n), font=F(28), fill="white", anchor="mm")
im.crop((26, 0, 1302, 1122)).save("docs/images/vpn-details.png")
