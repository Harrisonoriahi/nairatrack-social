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

# 1 — pending / failed transfer
bg = NAVY; im, d = base(bg)
tag(d, "TRANSFER WAHALA", 310, bg)
y = block(d, "“I don send am. E dey pending.”", font("Black", 88), 80, 390, W - 160, WHITE, 1.15)
y = block(d, "The customer leaves with the goods. Two days later, the money never landed.", font("Medium", 42), 80, y + 30, W - 220, MUTED, 1.3)
block(d, "With NairaTrack, the balance stays open until the payment is recorded. Nothing slips.", font("Bold", 44), 80, y + 40, W - 160, BRIGHT, 1.22)
footer(d, "Visit", "nairatrack.com.ng", bg); im.save(f"{OUT}/01_transfer_pending.png")

# 2 — invoice vs receipt
bg = WHITE; im, d = base(bg)
tag(d, "QUICK LESSON", 310, bg)
y = block(d, "Invoice or receipt? Know the difference.", font("Black", 84), 80, 390, W - 160, NAVY, 1.15)
cols = [("Invoice", ["Sent before payment", "Says “please pay”"], (245, 240, 228), (150, 100, 20)),
        ("Receipt", ["Sent after payment", "Proof they paid"], LIGHT, DGREEN)]
cw = (W - 200) // 2
y += 20
for i, (title, its, fill, col) in enumerate(cols):
    x = 80 + i * (cw + 40)
    d.rounded_rectangle((x, y, x + cw, y + 250), 28, fill=fill)
    d.text((x + 30, y + 25), title, font=font("Bold", 46), fill=col)
    iy = y + 105
    for t in its:
        block(d, "• " + t, font("Medium", 33), x + 30, iy, cw - 50, NAVY)
        iy += 62
block(d, "NairaTrack sends receipts in seconds and tracks what is still owed.", font("Bold", 40), 80, y + 285, W - 160, DGREEN, 1.22)
footer(d, "Go to", "nairatrack.com.ng", bg); im.save(f"{OUT}/02_invoice_vs_receipt.png")

# 3 — where did the money go
bg = GREEN; im, d = base(bg)
tag(d, "END OF THE MONTH", 310, bg)
y = block(d, "You sold plenty. Where the money go?", font("Black", 86), 80, 390, W - 160, WHITE, 1.15)
items = ["How much came in this month?", "Who paid in full?", "Who paid only half?"]
y += 35
for t in items:
    d.ellipse((80, y + 4, 130, y + 54), fill=WHITE)
    d.text((93, y + 6), "?", font=CHECK(38), fill=GREEN)
    block(d, t, font("SemiBold", 42), 160, y + 4, W - 240, WHITE)
    y += 72
block(d, "NairaTrack's dashboard shows every payment and balance in one place.", font("Bold", 42), 80, y + 10, W - 160, NAVY, 1.2)
footer(d, "Try it at", "nairatrack.com.ng", bg); im.save(f"{OUT}/03_where_money_go.png")

# 4 — phone lost / records gone
bg = LIGHT; im, d = base(bg)
tag(d, "IT CAN HAPPEN TODAY", 310, bg)
y = block(d, "Your phone fell inside water. Your records?", font("Black", 84), 80, 390, W - 160, NAVY, 1.15)
y = block(d, "Receipts in the gallery, debts in WhatsApp chats, notes in the notebook. One accident and everything is gone.", font("Medium", 40), 80, y + 30, W - 200, (60, 80, 85), 1.3)
d.rounded_rectangle((80, y + 45, W - 80, y + 225), 30, fill=WHITE, outline=GREEN, width=4)
block(d, "Keep receipts, payments and customers in your NairaTrack account, not in one phone.", font("Bold", 40), 120, y + 77, W - 240, DGREEN, 1.25)
footer(d, "Visit", "nairatrack.com", bg); im.save(f"{OUT}/04_phone_records.png")

# 5 — year-end review
bg = NAVY; im, d = base(bg)
tag(d, "2026 DON DEY END", 310, bg)
y = block(d, "How much did your business really make this year?", font("Black", 82), 80, 390, W - 160, WHITE, 1.15)
y = block(d, "If you can't answer, 2027 planning is guesswork. Start the new year with clean records.", font("Medium", 42), 80, y + 30, W - 220, MUTED, 1.3)
block(d, "NairaTrack records every receipt and payment, so next December you'll know.", font("Bold", 44), 80, y + 40, W - 160, BRIGHT, 1.22)
footer(d, "Switch at", "nairatrack.com.ng", bg); im.save(f"{OUT}/05_year_end.png")

names = sorted(n for n in os.listdir(OUT) if n[0].isdigit() and n.endswith(".png"))
sheet = Image.new("RGB", (3 * 450 + 40, 2 * 563 + 30), (225, 225, 225))
for i, n in enumerate(names):
    sheet.paste(Image.open(f"{OUT}/{n}").resize((450, 563)), (10 + (i % 3) * 460, 10 + (i // 3) * 573))
sheet.save(f"{OUT}/preview.png")
print(names)
