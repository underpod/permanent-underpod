import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
ACC = (255, 210, 74, 255)
WHITE = (255, 255, 255, 255)
GREY = (205, 205, 210, 255)
DIM = (150, 150, 158, 255)
RED = (255, 96, 96, 255)
GREEN = (120, 220, 150, 255)
PANEL = (13, 13, 17, 228)
BLACK_F = "arialblack.ttf"
BOLD_F = "arialbold.ttf"
UNI_F = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
REG_F = "/System/Library/Fonts/Supplemental/Arial.ttf"
PX, PW = 28, 450
os.makedirs("cards", exist_ok=True)


def font(p, s):
    return ImageFont.truetype(p, s)


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textbbox((0, 0), t, font=f)[2] <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


class Card:
    def __init__(self, kicker, title, side="L"):
        self.px = PX if side == "L" else W - PX - PW
        self.img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)
        top = 64
        self.top = top
        self.x = self.px + 30
        self.y = top + 26
        self.d.text((self.x, self.y), kicker, font=font(BOLD_F, 20), fill=ACC)
        self.y += 30
        for ln in wrap(self.d, title, font(BLACK_F, 27), PW - 56):
            self.d.text((self.x, self.y), ln, font=font(BLACK_F, 27), fill=WHITE)
            self.y += 34
        self.y += 10

    def text(self, s, size=20, fill=GREY, f=REG_F, gap=6, maxw=None):
        ft = font(f, size)
        for ln in wrap(self.d, s, ft, maxw or PW - 56):
            self.d.text((self.x, self.y), ln, font=ft, fill=fill)
            self.y += size + gap
        self.y += 4

    def mono(self, s, size=24, fill=WHITE):
        self.d.text((self.x, self.y), s, font=font(UNI_F, size), fill=fill)
        self.y += size + 10

    def bullet(self, s, size=19, fill=GREY, dot=ACC):
        self.d.ellipse([(self.x + 2, self.y + 8), (self.x + 10, self.y + 16)], fill=dot)
        ft = font(REG_F, size)
        for i, ln in enumerate(wrap(self.d, s, ft, PW - 80)):
            self.d.text((self.x + 22, self.y), ln, font=ft, fill=fill)
            self.y += size + 5
        self.y += 5

    def big(self, num, label, fill=WHITE):
        self.d.text((self.x, self.y), num, font=font(BLACK_F, 38), fill=fill)
        nw = self.d.textbbox((0, 0), num, font=font(BLACK_F, 38))[2]
        self.d.text((self.x + nw + 12, self.y + 16), label, font=font(REG_F, 18), fill=GREY)
        self.y += 50

    def box(self, s, fill, text_fill=WHITE, w=None, h=40, size=18, f=BOLD_F):
        w = w or PW - 60
        self.d.rounded_rectangle([(self.x, self.y), (self.x + w, self.y + h)], radius=10, fill=fill)
        ft = font(f, size)
        bb = self.d.textbbox((0, 0), s, font=ft)
        self.d.text((self.x + (w - bb[2]) / 2, self.y + (h - bb[3] - bb[1]) / 2), s, font=ft, fill=text_fill)
        self.y += h

    def arrow(self, label="", h=34):
        cx = self.x + (PW - 60) / 2
        self.d.line([(cx, self.y + 4), (cx, self.y + h - 8)], fill=ACC, width=3)
        self.d.polygon([(cx - 7, self.y + h - 10), (cx + 7, self.y + h - 10), (cx, self.y + h - 2)], fill=ACC)
        if label:
            self.d.text((cx + 14, self.y + 6), label, font=font(REG_F, 16), fill=DIM)
        self.y += h

    def save(self, name):
        base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(base)
        bottom = self.y + 22
        bd.rounded_rectangle([(self.px, self.top), (self.px + PW, bottom)], radius=22, fill=PANEL)
        bd.rounded_rectangle([(self.px, self.top + 26), (self.px + 7, bottom - 26)], radius=4, fill=ACC)
        base.alpha_composite(self.img)
        base.save(f"cards/{name}.png")


def c_umber():
    c = Card("UMBER FINCH  ·  DEC 15–27", "WHAT THE HIDDEN CHECK LOOKED AT")
    c.bullet("Hardware serials, machine IDs, security-chip keys", 19, WHITE)
    c.bullet("VPN or proxy use, disk encryption, antivirus", 19, WHITE)
    c.bullet("Open local ports, remote access, debugging tools", 19, WHITE)
    c.bullet("Key and mouse counts over 5 seconds. How many, not which keys", 19, ACC)
    c.text("Fewer than 10% of personal desktop accounts. Anthropic calls it a fraud test and has pulled it.", 17, DIM)
    c.save("c_umber")


def c_nsa():
    c = Card("FIVE AGENCIES  ·  DEC 30", "THE LIST AND THE DATES")
    c.box("FIX IMMEDIATELY", (90, 30, 34, 255), RED, h=34, size=17)
    c.y += 8
    c.bullet("Old DSA, old Diffie-Hellman groups, pairing curves", 18, WHITE)
    c.box("OUT AFTER 2027", (70, 56, 20, 255), ACC, h=34, size=17)
    c.y += 8
    c.bullet("Curves under 384 bits: P-256, Ed25519", 18, WHITE)
    c.box("OUT AFTER 2032", (40, 40, 48, 255), WHITE, h=34, size=17)
    c.y += 8
    c.bullet("Everything quantum-vulnerable (was 2035)", 18, WHITE)
    c.text("P-384 and P-521 are interim. The dates bind federal users. Nobody has shown a break.", 17, DIM)
    c.save("c_nsa")


def c_coinbase():
    c = Card("COINBASE  ·  DEC 25", "THE WALLET TRICK, IN FOUR STEPS")
    c.box("1   Hand over an empty token account", (40, 40, 48, 255), WHITE, h=38, size=16)
    c.arrow("", 28)
    c.box("2   Close it. Reopen it as yours", (40, 40, 48, 255), WHITE, h=38, size=16)
    c.arrow("", 28)
    c.box("3   Deposit to yourself. Coinbase credits you", (40, 40, 48, 255), WHITE, h=38, size=16)
    c.arrow("", 28)
    c.box("4   Withdraw. Repeat 298 times", (90, 30, 34, 255), RED, h=38, size=16)
    c.y += 14
    c.text("$87.5M of company money. No customer funds.", 17, DIM)
    c.save("c_coinbase")


def c_eth():
    c = Card("CHRIS'S CASE", "A SLOW COMPUTER NOBODY OWNS")
    c.bullet("Credibly neutral: no one party runs it", 19, WHITE)
    c.bullet("Parties who don't trust each other can still settle", 19, WHITE)
    c.bullet("Programmable: loans and tokenized assets, not just transfers", 19, WHITE)
    c.big("47%", "of stablecoin supply sits on Ethereum", ACC)
    c.text("His catch: value doesn't accrue to the token. Not investment advice.", 17, DIM)
    c.save("c_eth")


def c_note():
    c = Card("READERS ADDED CONTEXT", "TINFOIL: DOES IT WORK?")
    c.bullet("Foil only blocks radio as a fully sealed enclosure. A suit with gaps leaks", 19, WHITE)
    c.bullet("It does nothing about cameras", 19, WHITE)
    c.bullet("Wi-Fi sensing can detect presence and movement. It can't listen to you", 19, WHITE)
    c.text("Rated: fashionable, not protective.", 17, ACC)
    c.save("c_note")


ALL = [c_umber, c_nsa, c_coinbase, c_eth, c_note]

if __name__ == "__main__":
    if len(sys.argv) == 1:
        for fn in ALL:
            fn()
        print("wrote", len(ALL), "cards")
    else:
        name, dur = sys.argv[1], float(sys.argv[2])
        out = f"cards/{name}_{dur:g}.mov"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", f"{dur}",
                        "-i", f"cards/{name}.png",
                        "-vf", f"format=rgba,fade=t=in:st=0:d=0.35:alpha=1,fade=t=out:st={dur - 0.35}:d=0.35:alpha=1",
                        "-frames:v", str(round(dur * 30)), "-c:v", "qtrle", "-pix_fmt", "argb", out], check=True)
        print(out)
