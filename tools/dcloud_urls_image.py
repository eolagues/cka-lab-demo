"""Numbers the steps to open the lab from dCloud. Usage: python tools/dcloud_urls_image.py <screenshot of Lab Access Web with Remote Access open>"""
import sys
from PIL import Image, ImageDraw, ImageFont
im = Image.open(sys.argv[1]).convert("RGB"); assert im.size == (1820, 992), im.size
d = ImageDraw.Draw(im); f = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 28, index=1); RED = "#e11d48"
for n, (x0, y0, x1, y1), (x, y) in ((1, (926, 474, 1140, 672), (1140, 474)), (2, (50, 446, 834, 556), (834, 450)), (3, (50, 670, 834, 846), (834, 684))):
    d.rounded_rectangle((x0, y0, x1, y1), 12, outline=RED, width=5)
    d.ellipse((x-24, y-24, x+24, y+24), fill=RED, outline="white", width=3); d.text((x, y), str(n), font=f, fill="white", anchor="mm")
im.crop((0, 0, 1700, 992)).save("docs/images/dcloud-urls.png")
