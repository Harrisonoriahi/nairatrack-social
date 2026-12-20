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

def tip(bg, label, headline, hsize, why, solution, out, boxed=False):
    im, d = base(bg)
    tag(d, label, 310, bg)
    head = NAVY if bg in (WHITE, LIGHT) else WHITE
    sub = {NAVY: MUTED, GREEN: (225, 245, 222)}.get(bg, (60, 80, 85))
    sol = {NAVY: BRIGHT}.get(bg, DGREEN)
    y = block(d, headline, font("Black", hsize), 80, 390, W - 160, head, 1.15)
    y = block(d, why, font("Medium", 40), 80, y + 30, W - 200, sub, 1.3)
    if boxed:
        d.rounded_rectangle((80, y + 35, W - 80, y + 230), 30, fill=WHITE, outline=GREEN, width=4)
        block(d, solution, font("Bold", 38), 120, y + 65, W - 240, DGREEN, 1.25)
    else:
        block(d, solution, font("Bold", 42), 80, y + 40, W - 160, sol, 1.22)
    footer(d, "Visit", "nairatrack.com.ng", bg); im.save(f"{OUT}/{out}.png")

tip(NAVY, "BUSINESS TIP", "Take a deposit before you start any custom order.", 80,
    "Half upfront covers your materials. If the customer disappears, you are not left carrying the loss.",
    "Record the deposit in NairaTrack and send a receipt that shows the balance still due.", "01_tip_deposit")
tip(WHITE, "BUSINESS TIP", "Remind customers before the due date, not after.", 80,
    "A friendly heads-up gives them time to plan. After the date, it starts to feel like begging.",
    "NairaTrack sends automatic payment reminders, so you never forget to follow up.", "02_tip_remind_early", boxed=True)
tip(GREEN, "BUSINESS TIP", "Give a receipt for every payment. Even ₦2,000.", 80,
    "Small payments are the first ones forgotten. No receipt means no proof when you need it.",
    "Send a digital receipt from NairaTrack on WhatsApp, SMS, Telegram or email in seconds.", "03_tip_every_payment", boxed=True)
tip(LIGHT, "BUSINESS TIP", "A few customers bring most of your money. Know them.", 78,
    "Check who paid you most this year. Call them first in January and give them first pick of new stock.",
    "NairaTrack keeps each customer's payments together, so your best customers are easy to see.", "04_tip_top_customers", boxed=True)
tip(NAVY, "CHRISTMAS TIP", "Merry Christmas! Start January knowing who owes you.", 78,
    "Before the year ends, list every customer balance. Then you enter 2027 knowing exactly what money is coming.",
    "NairaTrack shows every outstanding balance in one dashboard and sends the reminders.", "05_tip_year_end_list")

names = sorted(n for n in os.listdir(OUT) if n[0].isdigit() and n.endswith(".png"))
sheet = Image.new("RGB", (3 * 450 + 40, 2 * 563 + 30), (225, 225, 225))
for i, n in enumerate(names):
    sheet.paste(Image.open(f"{OUT}/{n}").resize((450, 563)), (10 + (i % 3) * 460, 10 + (i // 3) * 573))
sheet.save(f"{OUT}/preview.png")
print(names)
