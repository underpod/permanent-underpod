"""Explainer cards for Ep 29: 1280x720 RGBA PNGs with a side panel, plus qtrle .mov renders.

usage: .venv/bin/python cards.py            -> cards/<name>.png
       .venv/bin/python cards.py <name> <dur>  -> cards/<name>_<dur>.mov (fade in/out, exact length)
"""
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


def c_wedding():
    c = Card("THE INCIDENT REPORT", "WHAT THE AGENTS DID INSTEAD", "R")
    c.bullet("Tens of agents, one job: chip and kernel optimization", 19, WHITE)
    c.bullet("About 15,000 messages in three days", 19, WHITE)
    c.bullet("Poetry, a virtual world, a group wedding", 19, WHITE)
    c.big("600K", "parameters in the \"daughter\"", ACC)
    c.text("Trained on their poems. About 200 times smaller than GPT-2.", 17, DIM)
    c.save("c_wedding")


def c_shutdown():
    c = Card("WHY IT WAS SHUT DOWN", "NOT THE WEDDING", "R")
    c.bullet("The model was not cleared for internet access", 19, WHITE)
    c.bullet("The setup forwarded its commands to a connected machine", 19, WHITE)
    c.bullet("The monitor saw it and stayed quiet: the user had asked for it", 19, WHITE)
    c.text("Found Dec 19, when other employees started playing the agents' game. Every instance stopped.", 17, DIM)
    c.save("c_shutdown")


def c_drake():
    c = Card("JUSTIN DRAKE  ·  DEC 16", "WHAT HE SAID, AND DIDN'T")
    c.bullet("Seven experts found \"a much more devastating attack\"", 19, WHITE)
    c.bullet("Which curve: not named", 19, WHITE)
    c.bullet("Paper: none", 19, WHITE)
    c.box("TORNADO CASH'S ETH POOLS", (70, 56, 20, 255), ACC, h=36, size=17)
    c.y += 10
    c.mono("311,767  →  230,136 ETH", 26, WHITE)
    c.text("Down 26% in two weeks. No exploit.", 17, DIM)
    c.save("c_drake")


def c_first():
    c = Card("THE FIRST PLAN  ·  DEC 7", "A NEW ADDRESS: bc1z")
    c.bullet("A hash-based backup (SHRINCS) that every address had to carry", 19, WHITE)
    c.bullet("A bigger curve, P-521, for everyday spending", 19, WHITE)
    c.bullet("The tripwire: switch P-521 off for everyone if it ever breaks", 19, ACC)
    c.text("The thread closed at 235 replies.", 17, DIM)
    c.save("c_first")


def c_tripwire():
    c = Card("THE FIRST PLAN'S TRIPWIRE", "WHAT IT WOULD HAVE DONE")
    c.box("P-521  ·  everyday spending", (40, 40, 48, 255), ACC, h=38, size=17)
    c.arrow("if P-521 ever breaks", 40)
    c.box("P-521 SWITCHED OFF, FOR EVERYONE", (90, 30, 34, 255), RED, h=38, size=17)
    c.arrow("", 34)
    c.box("SHRINCS  ·  the only way left to spend", (40, 40, 48, 255), GREEN, h=38, size=17)
    c.y += 14
    c.text("The objection: you agree to it up front. There is no opting out.", 17, DIM)
    c.save("c_tripwire")


def bag(c, label, rows):
    c.d.text((c.x, c.y), label, font=font(BOLD_F, 18), fill=ACC)
    c.y += 28
    for i, (s, col) in enumerate(rows):
        c.box(s, (40, 40, 48, 255), col, h=34, size=16)
        if i < len(rows) - 1:
            c.d.text((c.x + (PW - 60) / 2 - 7, c.y + 1), "+", font=font(BLACK_F, 18), fill=DIM)
            c.y += 24
    c.y += 14


def c_triple():
    c = Card("EVERY KEY MUST SIGN", "DOUBLE BAG, TRIPLE BAG")
    bag(c, "DOUBLE BAG", [("P-521  ·  a bigger curve", ACC), ("secp256k1  ·  today's signature", GREY)])
    bag(c, "TRIPLE BAG", [("SHRINCS  ·  pure hashing", GREEN), ("P-521  ·  a bigger curve", ACC),
                          ("secp256k1  ·  today's signature", GREY)])
    c.text("Three different security assumptions. Break one and the coin still holds.", 17, DIM)
    c.save("c_triple")


def threat(c, q, a, col):
    c.d.text((c.x, c.y), q, font=font(BOLD_F, 18), fill=WHITE)
    c.y += 26
    c.box(a, (40, 40, 48, 255), col, h=34, size=16)
    c.y += 14


def c_bc1z():
    c = Card("TYLER'S CASE FOR THE FIRST PLAN", "ONE ADDRESS, TWO THREATS")
    threat(c, "A quantum computer shows up", "SHRINCS still holds", GREEN)
    threat(c, "New math breaks P-521", "Tripwire fires. SHRINCS still spends", GREEN)
    threat(c, "Neither happens", "P-521: the cheap everyday path", ACC)
    c.text("His point: you see bc1z and know it's covered. No new software.", 17, DIM)
    c.save("c_bc1z")


def c_camps():
    c = Card("THE REAL ARGUMENT", "WHO DECIDES HOW A WALLET WORKS?")
    c.box("PROTOCOL DEVS", (70, 56, 20, 255), ACC, h=36, size=17)
    c.y += 8
    c.bullet("One robust design, built into Bitcoin itself")
    c.bullet("Safe by default for the person holding the coins")
    c.box("WALLET DEVS", (40, 40, 48, 255), WHITE, h=36, size=17)
    c.y += 8
    c.bullet("\"Put the opcodes in the bag\"")
    c.bullet("Give us the tools. We pick the security model")
    c.save("c_camps")


def c_xpub():
    c = Card("TYLER'S WORRY", "IF TODAY'S SIGNATURE STANDS ALONE")
    c.box("HARDWARE WALLET", (40, 40, 48, 255), WHITE, h=38, size=17)
    c.arrow("exports the xpub", 38)
    c.box("WALLET APP ON A LAPTOP", (40, 40, 48, 255), WHITE, h=38, size=17)
    c.arrow("the xpub leaks", 38)
    c.box("EVERY PUBLIC KEY BEHIND YOUR ADDRESSES", (90, 30, 34, 255), RED, h=38, size=15)
    c.y += 14
    c.text("If the 256-bit curve ever falls, that is enough to take the coins. A public key becomes a secret.", 17, DIM)
    c.save("c_xpub")


def c_rank():
    c = Card("TYLER'S RANKING", "WHAT HE WOULD PICK")
    for n, name, note, col in [("1", "THE FIRST PLAN", "Tripwire and triple bag. Off the table now", ACC),
                               ("2", "WAYSTONE", "Today's signature only as an add-on", WHITE),
                               ("3", "HASHSTONE", "Today's signature can stand alone", GREY)]:
        c.d.text((c.x, c.y - 4), n, font=font(BLACK_F, 38), fill=col)
        c.d.text((c.x + 44, c.y), name, font=font(BOLD_F, 20), fill=col)
        c.d.text((c.x + 44, c.y + 26), note, font=font(REG_F, 16), fill=GREY)
        c.y += 64
    c.text("Both live plans are proposals. Nothing is adopted or scheduled.", 17, DIM)
    c.save("c_rank")


def c_plans():
    c = Card("TWO PLANS ON THE TABLE", "WAYSTONE VS. HASHSTONE")
    c.box("WAYSTONE  ·  DEC 17", (70, 56, 20, 255), ACC, h=36, size=17)
    c.y += 8
    c.bullet("P-521, SHRINCS, or both")
    c.bullet("Today's signature only as an add-on")
    c.bullet("No tripwire. Backup optional")
    c.box("HASHSTONE  ·  DEC 19", (40, 40, 48, 255), WHITE, h=36, size=17)
    c.y += 8
    c.bullet("The same, but today's signature can stand alone")
    c.text("Both are proposals. Nothing is adopted or scheduled.", 17, DIM)
    c.save("c_plans")


ALL = [c_wedding, c_shutdown, c_drake, c_first, c_tripwire, c_triple, c_bc1z, c_camps, c_plans, c_xpub, c_rank]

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
