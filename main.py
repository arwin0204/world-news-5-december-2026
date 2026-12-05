#!/usr/bin/env python3
"""THE WORLD TODAY - Saturday, 5 December 2026.

Draws a one-page newspaper front page summing up the world's news of
Saturday 5 December 2026 as a 1024x1024 PNG.

Pure Python 3.13 standard library only (zlib, struct, os, sys). No network,
no randomness, no time dependence: the same input always produces the same
bytes. Text is rendered with a built-in 5x7 bitmap font scaled up.

Stories (all first reported 5 December 2026, or on the day itself):
  1. Pakistan: militants seize hostages at Barrick's Reko Diq mine (Reuters)
  2. USA: Fort Hood firing-squad execution cleared by Supreme Court (AP)
  3. Markets: Bitcoin falls below $50,000 on AI encryption fears (WSJ)
  4. Lebanon: grenade wounds three soldiers amid Hezbollah protests (Al Jazeera)
  5. Ukraine: Russian strikes kill 25 in Kyiv, damage German embassy (Reuters)
Briefs: Gambia votes; India's RBI raises rate to 6%; Gukesh draws Game 9.

Usage:  MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
Writes $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
"""

import os
import struct
import sys
import zlib

W = 1024
H = 1024

PAPER = (247, 242, 231)   # warm newsprint
INK = (18, 18, 18)        # near-black
RED = (178, 34, 34)       # masthead / kicker red
GREY = (110, 105, 95)     # secondary text
LIGHT = (232, 226, 212)   # panel fill
GOLD = (201, 162, 39)     # bitcoin coin

# ---------------------------------------------------------------- font
# 5x7 bitmap font. Each glyph is 7 rows of 5 cells; '#' is ink.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "*": ("00000", "10101", "01110", "11111", "01110", "10101", "00000"),
    "<": ("00010", "00100", "01000", "10000", "01000", "00100", "00010"),
    ">": ("01000", "00100", "00010", "00001", "00010", "00100", "01000"),
}

FONT.update({
    "a": ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    "b": ("10000", "10000", "11110", "10001", "10001", "10001", "11110"),
    "c": ("00000", "00000", "01110", "10001", "10000", "10001", "01110"),
    "d": ("00001", "00001", "01111", "10001", "10001", "10001", "01111"),
    "e": ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    "f": ("00110", "01001", "01000", "11110", "01000", "01000", "01000"),
    "g": ("00000", "01111", "10001", "10001", "01111", "00001", "01110"),
    "h": ("10000", "10000", "11110", "10001", "10001", "10001", "10001"),
    "i": ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    "j": ("00010", "00000", "00110", "00010", "00010", "00010", "01100"),
    "k": ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    "l": ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
    "m": ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    "n": ("00000", "00000", "11110", "10001", "10001", "10001", "10001"),
    "o": ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    "p": ("00000", "00000", "11110", "10001", "10001", "11110", "10000"),
    "q": ("00000", "00000", "01111", "10001", "10001", "01111", "00001"),
    "r": ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    "s": ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    "t": ("01000", "01000", "11100", "01000", "01000", "01001", "00110"),
    "u": ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    "v": ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    "w": ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
    "x": ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    "y": ("00000", "00000", "10001", "10001", "01111", "00001", "01110"),
    "z": ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
})

# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(w * h * 3)
        self.fill(bg)

    def fill(self, color):
        r, g, b = color
        self.px[:] = bytes((r, g, b)) * (self.w * self.h)

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = color

    def rect(self, x, y, w, h, color):
        for yy in range(max(0, y), min(self.h, y + h)):
            base = (yy * self.w + max(0, x)) * 3
            n = min(self.w, x + w) - max(0, x)
            if n > 0:
                self.px[base:base + n * 3] = bytes(color) * n

    def hline(self, x, y, w, color, thick=1):
        self.rect(x, y, w, thick, color)

    def vline(self, x, y, h, color, thick=1):
        self.rect(x, y, thick, h, color)

    def box(self, x, y, w, h, color, thick=1):
        self.hline(x, y, w, color, thick)
        self.hline(x, y + h - thick, w, color, thick)
        self.vline(x, y, h, color, thick)
        self.vline(x + w - thick, y, h, color, thick)

    def disc(self, cx, cy, r, color):
        for yy in range(cy - r, cy + r + 1):
            dx = int((r * r - (yy - cy) ** 2) ** 0.5) if abs(yy - cy) <= r else 0
            self.rect(cx - dx, yy, 2 * dx + 1, 1, color)

    def ring(self, cx, cy, r, color, thick=3):
        for t in range(thick):
            rr = r - t
            for ang in range(0, 360):
                import math
                x = int(cx + rr * math.cos(math.radians(ang)))
                y = int(cy + rr * math.sin(math.radians(ang)))
                self.set(x, y, color)

    def triangle(self, x0, y0, x1, y1, x2, y2, color):
        # scanline fill of a triangle
        ys = sorted([y0, y1, y2])
        for y in range(ys[0], ys[2] + 1):
            xs = []
            for (ax, ay, bx, by) in ((x0, y0, x1, y1), (x1, y1, x2, y2), (x2, y2, x0, y0)):
                if ay == by:
                    continue
                if min(ay, by) <= y <= max(ay, by):
                    xs.append(ax + (bx - ax) * (y - ay) / (by - ay))
            if len(xs) >= 2:
                self.rect(int(min(xs)), y, int(max(xs)) - int(min(xs)) + 1, 1, color)


def text_width(text, scale):
    return len(text) * 6 * scale - scale


def draw_text(cv, text, x, y, scale, color=INK, align="left"):
    """Draw text; (x, y) is the top-left, or the centre-top if align=center."""
    if align == "center":
        x = x - text_width(text, scale) // 2
    elif align == "right":
        x = x - text_width(text, scale)
    cx = x
    for ch in text:
        glyph = FONT.get(ch, FONT[" "])
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits[col] == "1":
                    cv.rect(cx + col * scale, y + row * scale, scale, scale, color)
        cx += 6 * scale
    return text_width(text, scale)


def wrap(text, max_chars):
    """Greedy word wrap to lines of at most max_chars characters."""
    lines, cur = [], ""
    for word in text.split(" "):
        if cur and len(cur) + 1 + len(word) > max_chars:
            lines.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    if cur:
        lines.append(cur)
    return lines


def draw_para(cv, text, x, y, max_chars, scale, color=INK, leading=None):
    """Draw a wrapped paragraph; returns the y just below the last line."""
    lh = leading if leading is not None else 9 * scale
    for line in wrap(text, max_chars):
        draw_text(cv, line, x, y, scale, color)
        y += lh
    return y


# ---------------------------------------------------------------- PNG
def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def write_png(cv, path):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)  # filter: none
        raw += cv.px[y * stride:(y + 1) * stride]
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += _chunk(b"IHDR", ihdr)
    png += _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += _chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)

# ---------------------------------------------------------------- layout
MX = 36            # left margin
CW = 952           # content width (36..988)
CX = 512           # page centre


def draw_masthead(cv):
    draw_text(cv, "THE WORLD TODAY", CX, 26, 8, INK, align="center")
    cv.hline(MX, 96, CW, INK, 4)
    cv.hline(MX, 104, CW, INK, 1)
    draw_text(cv, "SATURDAY, 5 DECEMBER 2026", CX, 118, 3, RED, align="center")
    draw_text(cv, "THE DAY'S WORLD NEWS - IN ONE PAGE", CX, 144, 2, GREY,
              align="center")
    cv.hline(MX, 168, CW, INK, 2)


def draw_lead(cv):
    y = 182
    draw_text(cv, "PAKISTAN  -  HOSTAGE CRISIS", CX, y, 2, RED, align="center")
    y = 206
    draw_text(cv, "GUNMEN SEIZE WORKERS", CX, y, 5, INK, align="center")
    draw_text(cv, "AT GIANT COPPER MINE", CX, y + 45, 5, INK, align="center")
    draw_text(cv, "Foreign nationals among those held as troops move in",
              CX, y + 96, 2, GREY, align="center")
    # --- desert / mine illustration band
    ix, iy, iw, ih = MX, 318, CW, 78
    cv.box(ix, iy, iw, ih, INK, 2)
    cv.rect(ix + 2, iy + 2, iw - 4, ih - 4, LIGHT)
    cv.disc(880, iy + 30, 24, GOLD)                       # sun
    cv.disc(880, iy + 30, 24, GOLD)
    cv.triangle(ix + 40, iy + ih - 2, ix + 190, iy + 18, ix + 340, iy + ih - 2,
                (150, 140, 120))                          # mountains
    cv.triangle(ix + 260, iy + ih - 2, ix + 420, iy + 30, ix + 580, iy + ih - 2,
                (120, 110, 90))
    cv.rect(ix + 2, iy + ih - 12, iw - 4, 10, (190, 175, 140))  # ground
    # mine headframe
    hx = ix + 640
    cv.vline(hx, iy + 14, ih - 26, INK, 4)
    cv.vline(hx + 44, iy + 14, ih - 26, INK, 4)
    cv.hline(hx - 6, iy + 22, 56, INK, 3)
    cv.hline(hx - 6, iy + 40, 56, INK, 3)
    cv.triangle(hx, iy + 14, hx + 44, iy + 14, hx + 22, iy - 2, INK)
    # (site named in the body text below; no label here to keep the sky clean)
    # --- lead body
    body = (
        "Militants attacked a camp at Barrick Mining's Reko Diq copper-gold "
        "project in Balochistan and took several people hostage, including "
        "foreign nationals, chief minister Sarfraz Bugti said on Saturday. "
        "Security forces launched an operation to free them. Barrick "
        "confirmed the attack."
    )
    draw_para(cv, body, MX, 410, 76, 2, INK, leading=18)
    cv.hline(MX, 504, CW, INK, 2)


def story_panel(cv, x, y, w, h, kicker, lines, body, icon=None, leading=17):
    cv.box(x, y, w, h, INK, 2)
    draw_text(cv, kicker, x + 14, y + 12, 2, RED)
    hy = y + 34
    for ln in lines:
        draw_text(cv, ln, x + 14, hy, 3, INK)
        hy += 27
    if icon == "bitcoin":
        cx, cy = x + w - 46, y + 34
        cv.disc(cx, cy, 24, GOLD)
        cv.ring(cx, cy, 24, (140, 110, 20), 2)
        draw_text(cv, "B", cx, cy - 14, 4, INK, align="center")
    elif icon == "clock":
        cx, cy = x + w - 46, y + 34
        cv.ring(cx, cy, 22, INK, 3)
        cv.vline(cx, cy - 12, 12, INK, 3)
        cv.hline(cx, cy, 10, INK, 3)
    draw_para(cv, body, x + 14, hy + 6, 36, 2, INK, leading=leading)


def draw_rows(cv):
    # --- row 2
    y2, h2, w2 = 516, 196, 466
    story_panel(
        cv, MX, y2, w2, h2, "UNITED STATES",
        ["FIRST MILITARY", "EXECUTION SINCE 1961"],
        "The U.S. Supreme Court on Friday refused to halt the firing-squad "
        "execution of Nidal Hasan, set for 1 p.m. CT on Saturday at Fort "
        "Hood, Texas. Hasan killed 13 people in 2009.",
        icon="clock")
    story_panel(
        cv, MX + 486, y2, w2, h2, "MARKETS",
        ["BITCOIN CRASHES", "BELOW $50,000"],
        "Bitcoin slid to about $48,500 on Friday, its lowest in more than "
        "two years, after U.S. officials warned AI advances could threaten "
        "today's encryption. Markets fell.",
        icon="bitcoin")
    # --- row 3
    y3, h3 = 724, 158
    story_panel(
        cv, MX, y3, w2, h3, "LEBANON",
        ["GRENADE WOUNDS THREE", "SOLDIERS IN BEIRUT"],
        "A grenade and gunfire hit an army patrol near a Hezbollah protest "
        "on the Beirut airport road, the army said.",
        leading=15)
    story_panel(
        cv, MX + 486, y3, w2, h3, "UKRAINE",
        ["KYIV STRIKES KILL 25", "GERMAN EMBASSY HIT"],
        "Russian airstrikes killed 25 people in Kyiv and damaged the "
        "German embassy, officials said. Germany summoned Russia's envoy.",
        leading=15)


def draw_briefs(cv):
    y = 890
    cv.hline(MX, y, CW, INK, 2)
    draw_text(cv, "IN BRIEF", MX, y + 8, 2, RED)
    cols = [
        ("GAMBIA VOTES",
         "Gambians elect a president on Saturday."),
        ("RBI LIFTS RATE TO 6%",
         "India's RBI raises its repo rate by 50 points."),
        ("GUKESH DRAWS GAME 9",
         "World champion draws with Sindarov in Geneva."),
    ]
    for i, (title, text) in enumerate(cols):
        x = MX + i * 321
        draw_text(cv, title, x, y + 26, 2, INK)
        draw_para(cv, text, x, y + 44, 25, 2, GREY, leading=15)
    cv.hline(MX, 970, CW, INK, 2)
    draw_text(cv, "ALL STORIES FIRST REPORTED 5 DECEMBER 2026",
              CX, 978, 2, INK, align="center")
    draw_text(cv, "SOURCES: REUTERS - AP - BBC - AL JAZEERA - WSJ - THE HINDU",
              CX, 994, 2, GREY, align="center")


def build():
    cv = Canvas(W, H, PAPER)
    # thin frame
    cv.box(14, 14, W - 28, H - 28, INK, 2)
    draw_masthead(cv)
    draw_lead(cv)
    draw_rows(cv)
    draw_briefs(cv)
    return cv


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    cv = build()
    size = write_png(cv, path)
    print(f"wrote {path} ({size} bytes, {W}x{H})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
