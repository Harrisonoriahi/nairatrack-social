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

# 1 — unknown transfer: which customer paid?
bg = NAVY; im, d = base(bg)
tag(d, "ALERT DON ENTER", 310, bg)
y = block(d, "₦45,000 just entered. Who sent it?", font("Black", 82), 80, 390, W - 160, WHITE, 1.15)
y = block(d, "Five customers said “I don pay”. The bank alert shows only a strange name. Which balance do you clear?", font("Medium", 42), 80, y + 30, W - 220, MUTED, 1.3)
block(d, "NairaTrack records each payment against the right customer and sends them a receipt.", font("Bold", 44), 80, y + 40, W - 160, BRIGHT, 1.22)
footer(d, "Visit", "nairatrack.com.ng", bg); im.save(f"{OUT}/01_who_sent_it.png")

# 2 — festive credit
bg = WHITE; im, d = base(bg)
tag(d, "FESTIVE SEASON", 310, bg)
y = block(d, "Christmas credit today. January wahala tomorrow.", font("Black", 78), 80, 390, W - 160, NAVY, 1.15)
items = ["“Give me now, I go pay after Christmas”", "“Na January salary I dey wait”"]
y += 35
for t in items:
    d.rounded_rectangle((80, y, W - 80, y + 90), 24, fill=(245, 240, 228))
    block(d, t, font("SemiBold", 38), 115, y + 22, W - 230, (150, 100, 20))
    y += 104
block(d, "Sell on credit with a record. NairaTrack tracks the balance and sends reminders.", font("Bold", 40), 80, y + 25, W - 160, DGREEN, 1.22)
footer(d, "Go to", "nairatrack.com.ng", bg); im.save(f"{OUT}/02_christmas_credit.png")

# 3 — resend old receipt
bg = GREEN; im, d = base(bg)
tag(d, "CUSTOMER DEY ASK", 310, bg)
y = block(d, "“Abeg, resend that receipt from March.”", font("Black", 86), 80, 390, W - 160, WHITE, 1.15)
y = block(d, "And you start scrolling WhatsApp for 30 minutes, or digging through old receipt books.", font("Medium", 42), 80, y + 30, W - 200, (225, 245, 222), 1.3)
d.rounded_rectangle((80, y + 40, W - 80, y + 235), 30, fill=WHITE)
block(d, "With NairaTrack, every receipt is saved under the customer. Find it and send it again in seconds.", font("Bold", 38), 120, y + 70, W - 240, DGREEN, 1.25)
footer(d, "Try it at", "nairatrack.com.ng", bg); im.save(f"{OUT}/03_resend_receipt.png")

# 4 — shop money vs your money
bg = LIGHT; im, d = base(bg)
tag(d, "MONEY MIX-UP", 310, bg)
y = block(d, "Shop money or your money? You can't tell again.", font("Black", 78), 80, 390, W - 160, NAVY, 1.15)
y = block(d, "Sales land in the same account as school fees and family support. Month end, nobody knows what the business made.", font("Medium", 40), 80, y + 30, W - 200, (60, 80, 85), 1.3)
d.rounded_rectangle((80, y + 35, W - 80, y + 230), 30, fill=WHITE, outline=GREEN, width=4)
block(d, "Record every sale and customer payment in NairaTrack. Your business numbers stay separate.", font("Bold", 38), 120, y + 65, W - 240, DGREEN, 1.25)
footer(d, "Visit", "nairatrack.com", bg); im.save(f"{OUT}/04_shop_money.png")

# 5 — receipt for office refund
bg = NAVY; im, d = base(bg)
tag(d, "CORPORATE CUSTOMERS", 310, bg)
y = block(d, "“My office needs a proper receipt to refund me.”", font("Black", 82), 80, 390, W - 160, WHITE, 1.15)
y = block(d, "A torn page with biro writing won't pass. No proper receipt, they may not buy from you again.", font("Medium", 42), 80, y + 30, W - 220, MUTED, 1.3)
block(d, "Send a clean digital receipt by email or WhatsApp straight from NairaTrack.", font("Bold", 44), 80, y + 40, W - 160, BRIGHT, 1.22)
footer(d, "Switch at", "nairatrack.com.ng", bg); im.save(f"{OUT}/05_office_receipt.png")

names = sorted(n for n in os.listdir(OUT) if n[0].isdigit() and n.endswith(".png"))
sheet = Image.new("RGB", (3 * 450 + 40, 2 * 563 + 30), (225, 225, 225))
for i, n in enumerate(names):
    sheet.paste(Image.open(f"{OUT}/{n}").resize((450, 563)), (10 + (i % 3) * 460, 10 + (i // 3) * 573))
sheet.save(f"{OUT}/preview.png")
print(names)
