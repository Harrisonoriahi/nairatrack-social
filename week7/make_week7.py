from PIL import Image, ImageDraw, ImageFont
import os

import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
W, H = 1080, 1350
GREEN = (38, 150, 33)
DGREEN = (24, 110, 22)
NAVY = (12, 35, 41)
LIGHT = (236, 247, 234)
WHITE = (255, 255, 255)
MUTED = (190, 210, 205)
F = "/usr/share/fonts/opentype/inter/"
def font(w, s): return ImageFont.truetype(F + f"Inter-{w}.otf", s)
BADGE = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "logo_circle.png"))

def wrap(d, text, f, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= maxw: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
    return lines

def block(d, text, f, x, y, maxw, fill, gap=1.18, center=False):
    for ln in wrap(d, text, f, maxw):
        xx = (W - d.textlength(ln, font=f)) / 2 if center else x
        d.text((xx, y), ln, font=f, fill=fill)
        y += int(f.size * gap)
    return y

def base(bg):
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    # subtle growth bars motif bottom-right
    bar = DGREEN if bg == GREEN else ((24, 52, 60) if bg == NAVY else (220, 240, 216))
    # badge
    b = BADGE.resize((180, 180))
    ring = Image.new("RGBA", (192, 192), (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse((0, 0, 191, 191), fill=WHITE)
    im.paste(ring, (74, 74), ring)
    im.paste(b, (80, 80), b)
    return im, d

def footer(d, line, url, bg):
    pill = GREEN if bg != GREEN else NAVY
    d.rounded_rectangle((80, H - 230, W - 80, H - 110), 60, fill=pill)
    f = font("Bold", 46)
    t = f"{line}  {url}"
    d.text(((W - d.textlength(t, font=f)) / 2, H - 200), t, font=f, fill=WHITE)
    f2 = font("Medium", 30)
    t2 = "Digital receipts & payment tracking for Nigerian businesses"
    col = NAVY if bg in (WHITE, LIGHT) else MUTED
    d.text(((W - d.textlength(t2, font=f2)) / 2, H - 80), t2, font=f2, fill=col)

def tag(d, text, y, bg):
    f = font("Bold", 30)
    tw = d.textlength(text, font=f)
    fill = GREEN if bg != GREEN else NAVY
    d.rounded_rectangle((80, y, 80 + tw + 50, y + 56), 28, fill=fill)
    d.text((105, y + 11), text, font=f, fill=WHITE)

CHECK = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)
BRIGHT = (120, 220, 110)

# 1 — travelling for Christmas
bg = NAVY; im, d = base(bg)
tag(d, "CHRISTMAS TRAVEL", 310, bg)
y = block(d, "Going to the village? Your shop records can follow you.", font("Black", 80), 80, 390, W - 160, WHITE, 1.15)
y = block(d, "The receipt book stays in the shop. Customers still pay and ask “how much I remain?” while you're on the road.", font("Medium", 40), 80, y + 30, W - 220, MUTED, 1.3)
block(d, "NairaTrack keeps payments, balances and receipts on your phone, wherever you travel.", font("Bold", 42), 80, y + 40, W - 160, BRIGHT, 1.22)
footer(d, "Visit", "nairatrack.com.ng", bg); im.save(f"{OUT}/01_village_travel.png")

# 2 — recurring monthly payers
bg = WHITE; im, d = base(bg)
tag(d, "EVERY MONTH", 310, bg)
y = block(d, "Same customers. Every month. Same chase.", font("Black", 84), 80, 390, W - 160, NAVY, 1.15)
items = ["School fees, rent, monthly supplies", "“Abeg remind me, I forget”"]
y += 35
for t in items:
    d.rounded_rectangle((80, y, W - 80, y + 90), 24, fill=(245, 240, 228))
    block(d, t, font("SemiBold", 36), 115, y + 24, W - 230, (150, 100, 20))
    y += 104
block(d, "NairaTrack tracks who has paid this month and sends payment reminders for you.", font("Bold", 40), 80, y + 25, W - 160, DGREEN, 1.22)
footer(d, "Go to", "nairatrack.com.ng", bg); im.save(f"{OUT}/02_monthly_payers.png")

# 3 — handwritten maths errors
bg = GREEN; im, d = base(bg)
tag(d, "BIRO MATHS", 310, bg)
y = block(d, "One wrong total. One angry customer.", font("Black", 80), 80, 390, W - 160, WHITE, 1.15)
y = block(d, "₦18,500 + ₦7,000, written in a hurry as ₦24,500. Now the customer thinks you're cheating.", font("Medium", 42), 80, y + 30, W - 200, (225, 245, 222), 1.3)
d.rounded_rectangle((80, y + 40, W - 80, y + 235), 30, fill=WHITE)
block(d, "NairaTrack keeps every payment and balance in clear digital receipts. No more biro maths.", font("Bold", 38), 120, y + 70, W - 240, DGREEN, 1.25)
footer(d, "Try it at", "nairatrack.com.ng", bg); im.save(f"{OUT}/03_wrong_total.png")

# 4 — know your best customers
bg = LIGHT; im, d = base(bg)
tag(d, "KNOW YOUR CUSTOMERS", 310, bg)
y = block(d, "Who are your best customers? Can you name them?", font("Black", 76), 80, 390, W - 160, NAVY, 1.15)
y = block(d, "Some buy every week. Some bought once in March. Without records, they all look the same.", font("Medium", 40), 80, y + 30, W - 200, (60, 80, 85), 1.3)
d.rounded_rectangle((80, y + 35, W - 80, y + 230), 30, fill=WHITE, outline=GREEN, width=4)
block(d, "NairaTrack keeps each customer's payments and receipts together, so you see who buys most.", font("Bold", 38), 120, y + 65, W - 240, DGREEN, 1.25)
footer(d, "Visit", "nairatrack.com", bg); im.save(f"{OUT}/04_best_customers.png")

# 5 — Christmas Day
bg = NAVY; im, d = base(bg)
tag(d, "MERRY CHRISTMAS", 310, bg)
y = block(d, "Merry Christmas! Rest today. Let the reminders work.", font("Black", 82), 80, 390, W - 160, WHITE, 1.15)
y = block(d, "Enjoy the rice and the family. You no need to call any customer about money today.", font("Medium", 42), 80, y + 30, W - 220, MUTED, 1.3)
block(d, "NairaTrack sends payment reminders and tracks every balance while you celebrate.", font("Bold", 44), 80, y + 40, W - 160, BRIGHT, 1.22)
footer(d, "Switch at", "nairatrack.com.ng", bg); im.save(f"{OUT}/05_christmas_day.png")

names = sorted(n for n in os.listdir(OUT) if n[0].isdigit() and n.endswith(".png"))
sheet = Image.new("RGB", (3 * 450 + 40, 2 * 563 + 30), (225, 225, 225))
for i, n in enumerate(names):
    sheet.paste(Image.open(f"{OUT}/{n}").resize((450, 563)), (10 + (i % 3) * 460, 10 + (i // 3) * 573))
sheet.save(f"{OUT}/preview.png")
print(names)
