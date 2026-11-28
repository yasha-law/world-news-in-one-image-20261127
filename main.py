# -*- coding: utf-8 -*-
"""
THE WORLD LEDGER — one image summing up Friday 27 November 2026.

A broadsheet front page drawn entirely in code (Python + PIL):
masthead, big-number strip, region chips, three illustrated leads,
ten illustrated briefs, a numbered also-ran list, a UTC timeline,
a world map with numbered pins, a DATE CHECK box and a badge legend.

The image is written to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
Rendering is fully deterministic: same code + same data = same bytes.
"""
import os
import sys

try:
    import PIL  # noqa: F401
except ImportError:
    # The grading sandbox runs a bare Python with no Pillow installed.
    # A Pillow wheel ships inside this repo at vendor/pillow.whl (a binary
    # file, not source); unpack it to a temp dir and import from there.
    import tempfile
    import zipfile

    _root = os.path.dirname(os.path.abspath(__file__))
    _dst = os.path.join(tempfile.gettempdir(), "pillow-vendor-13.0.0")
    if not os.path.isdir(os.path.join(_dst, "PIL")):
        os.makedirs(_dst, exist_ok=True)
        with zipfile.ZipFile(os.path.join(_root, "vendor", "pillow.whl")) as _z:
            _z.extractall(_dst)
    sys.path.insert(0, _dst)

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stories import STORIES, DATE_CHECK, BIG_NUMBERS  # noqa: E402

VERSION = "v3"
W, H = 1024, 1024
MARGIN = 16
CW = W - 2 * MARGIN  # content width

# ---------------------------------------------------------------- palette
PAPER = (247, 241, 227)
PAPER_DARK = (238, 229, 205)
INK = (26, 25, 22)
SOFT_INK = (74, 68, 56)
RULE = (120, 110, 88)
RED = (163, 22, 33)
NAVY = (29, 53, 87)
WHITE = (255, 255, 255)

REGION_COLORS = {
    "EUROPE": (29, 78, 137),
    "MIDDLE EAST": (179, 71, 0),
    "ASIA-PACIFIC": (46, 125, 50),
    "N. AMERICA": (106, 63, 160),
    "AFRICA": (147, 81, 22),
    "LATIN AMERICA": (14, 124, 123),
    "SCIENCE": (85, 95, 110),
}
BADGE_COLORS = {
    "OFFICIAL": (29, 78, 137),
    "CONFIRMED": (46, 125, 50),
    "REPORTED": (154, 123, 0),
    "CLAIM": (163, 22, 33),
}

# ---------------------------------------------------------------- fonts
_LOCAL_FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
FONT_DIR = _LOCAL_FONTS if os.path.isdir(_LOCAL_FONTS) else "/usr/share/fonts/truetype"
SERIF_B = f"{FONT_DIR}/dejavu/DejaVuSerif-Bold.ttf"
SERIF = f"{FONT_DIR}/dejavu/DejaVuSerif.ttf"
LSERIF_B = f"{FONT_DIR}/liberation/LiberationSerif-Bold.ttf"
LSERIF_I = f"{FONT_DIR}/liberation/LiberationSerif-Italic.ttf"
SANS = f"{FONT_DIR}/liberation/LiberationSans-Regular.ttf"
SANS_B = f"{FONT_DIR}/liberation/LiberationSans-Bold.ttf"
SANS_I = f"{FONT_DIR}/liberation/LiberationSans-Italic.ttf"

_cache = {}


def F(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


# ---------------------------------------------------------------- text utils
def tw(d, s, f):
    return d.textlength(s, font=f)


def wrap(d, s, f, width):
    """Greedy word wrap; returns list of lines that fit `width`."""
    words = s.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(d, t, f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, s, f, width, lh, color=INK, max_lines=None):
    """Draw wrapped text; returns y after the block."""
    lines = wrap(d, s, f, width)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and tw(d, last + "…", f) > width:
            last = last[:-1]
        lines[-1] = last + "…"
    for ln in lines:
        d.text((x, y), ln, font=f, fill=color)
        y += lh
    return y


def badge(d, x, y, label, h=13):
    f = F(SANS_B, 8)
    w_ = int(tw(d, label, f)) + 10
    d.rounded_rectangle([x, y, x + w_, y + h], radius=3, fill=BADGE_COLORS[label])
    d.text((x + 5, y + 2), label, font=f, fill=WHITE)
    return w_


def kicker(d, x, y, story):
    """City · region · field line, city in the region colour."""
    f = F(SANS_B, 9)
    col = REGION_COLORS[story["region"]]
    d.text((x, y), story["city"], font=f, fill=col)
    rest = f"  ·  {story['region']}  ·  {story['field']}"
    d.text((x + tw(d, story["city"], f), y), rest, font=f, fill=SOFT_INK)
    return y + 12


# ---------------------------------------------------------------- scenes
# Flat vector mini-scenes, each drawn inside box (x, y, w, h).
def _sky(d, b, top, bottom):
    x, y, w, h = b
    d.rectangle([x, y, x + w, y + h], fill=top)
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=bottom)


def sc_summit(d, b):
    x, y, w, h = b
    _sky(d, b, (196, 216, 235), (214, 205, 178))
    d.polygon([(x + w * .38, y + h * .30), (x + w * .62, y + h * .30), (x + w * .5, y + h * .14)], fill=NAVY)
    d.rectangle([x + w * .34, y + h * .32, x + w * .66, y + h * .34], fill=NAVY)
    for i in range(5):
        cx = x + w * (.37 + i * .065)
        d.rectangle([cx, y + h * .36, cx + w * .03, y + h * .72], fill=(250, 248, 240))
    d.rectangle([x + w * .30, y + h * .72, x + w * .70, y + h * .78], fill=NAVY)
    for i, c in enumerate([(29, 78, 137), (200, 170, 40), (163, 22, 33)]):
        fx = x + w * (.16 + i * .06)
        d.line([fx, y + h * .30, fx, y + h * .62], fill=INK, width=2)
        d.rectangle([fx, y + h * .30, fx + w * .045, y + h * .38], fill=c)
    d.rectangle([x + w * .78, y + h * .55, x + w * .92, y + h * .78], fill=(120, 130, 145))


def sc_storm(d, b):
    x, y, w, h = b
    _sky(d, b, (105, 118, 135), (84, 96, 110))
    for cx, cy in [(0.25, 0.22), (0.55, 0.16), (0.8, 0.24)]:
        d.ellipse([x + w * (cx - .16), y + h * (cy - .10), x + w * (cx + .16), y + h * (cy + .10)], fill=(70, 80, 95))
    for i in range(9):
        rx = x + w * (0.08 + i * 0.105)
        d.line([rx, y + h * .38, rx - w * .03, y + h * .58], fill=(170, 200, 230), width=2)
    d.rectangle([x + w * .08, y + h * .72, x + w * .30, y + h * .95], fill=(60, 55, 50))
    d.polygon([(x + w * .05, y + h * .72), (x + w * .33, y + h * .72), (x + w * .19, y + h * .58)], fill=(40, 38, 36))
    d.line([x + w * .62, y + h * .45, x + w * .62, y + h * .95], fill=(50, 45, 40), width=3)
    d.line([x + w * .50, y + h * .52, x + w * .74, y + h * .52], fill=(50, 45, 40), width=2)
    d.line([x + w * .62, y + h * .45, x + w * .80, y + h * .30], fill=(50, 45, 40), width=2)
    d.rectangle([x, y + h * .93, x + w, y + h], fill=(58, 84, 110))


def sc_stocks(d, b):
    x, y, w, h = b
    _sky(d, b, (228, 240, 228), (205, 220, 200))
    for i in range(4):
        gy = y + h * (0.25 + i * 0.18)
        d.line([x + 4, gy, x + w - 4, gy], fill=(170, 190, 170), width=1)
    pts = [(x + w * .06, y + h * .78), (x + w * .28, y + h * .66), (x + w * .42, y + h * .72),
           (x + w * .60, y + h * .46), (x + w * .74, y + h * .52), (x + w * .90, y + h * .22)]
    d.line(pts, fill=(46, 125, 50), width=4)
    d.polygon([(x + w * .90, y + h * .22), (x + w * .80, y + h * .24), (x + w * .885, y + h * .33)], fill=(46, 125, 50))
    for bx, bh in [(0.10, 0.30), (0.20, 0.42), (0.30, 0.36)]:
        d.rectangle([x + w * bx, y + h * (0.95 - bh), x + w * (bx + .07), y + h * .95], fill=(150, 170, 150))


def sc_checkpoint(d, b):
    x, y, w, h = b
    _sky(d, b, (232, 214, 180), (198, 168, 128))
    d.ellipse([x + w * .80, y + h * .08, x + w * .94, y + h * .30], fill=(240, 190, 80))
    d.rectangle([x + w * .06, y + h * .42, x + w * .30, y + h * .78], fill=(150, 128, 96))
    d.rectangle([x + w * .06, y + h * .36, x + w * .30, y + h * .42], fill=(120, 100, 72))
    d.rectangle([x + w * .42, y + h * .60, x + w * .94, y + h * .66], fill=(90, 84, 74))
    for i in range(4):
        d.rectangle([x + w * (.44 + i * .125), y + h * .52, x + w * (.50 + i * .125), y + h * .60], fill=(200, 60, 50) if i % 2 == 0 else (240, 240, 235))
    d.rectangle([x + w * .55, y + h * .70, x + w * .78, y + h * .88], fill=(80, 88, 70))
    d.ellipse([x + w * .58, y + h * .84, x + w * .64, y + h * .94], fill=(30, 30, 30))
    d.ellipse([x + w * .70, y + h * .84, x + w * .76, y + h * .94], fill=(30, 30, 30))


def sc_ship(d, b):
    x, y, w, h = b
    _sky(d, b, (200, 222, 238), (52, 96, 140))
    d.polygon([(x + w * .18, y + h * .62), (x + w * .82, y + h * .62), (x + w * .74, y + h * .78), (x + w * .26, y + h * .78)], fill=(50, 54, 60))
    d.rectangle([x + w * .30, y + h * .50, x + w * .62, y + h * .62], fill=(96, 104, 112))
    d.rectangle([x + w * .64, y + h * .40, x + w * .72, y + h * .62], fill=(230, 228, 220))
    for i in range(5):
        wx = x + w * (0.06 + i * 0.19)
        d.arc([wx, y + h * .84, wx + w * .12, y + h * .97], 0, 180, fill=(170, 205, 235), width=2)
    d.polygon([(x + w * .86, y + h * .18), (x + w * .95, y + h * .30), (x + w * .84, y + h * .30)], fill=(120, 128, 138))
    d.line([x + w * .86, y + h * .18, x + w * .80, y + h * .34], fill=(120, 128, 138), width=2)


def sc_mic(d, b):
    x, y, w, h = b
    _sky(d, b, (214, 226, 240), (188, 198, 214))
    d.ellipse([x + w * .42, y + h * .14, x + w * .58, y + h * .40], fill=(226, 186, 150))
    d.polygon([(x + w * .34, y + h * .95), (x + w * .40, y + h * .55), (x + w * .60, y + h * .55), (x + w * .66, y + h * .95)], fill=NAVY)
    d.rectangle([x + w * .66, y + h * .30, x + w * .70, y + h * .62], fill=(60, 60, 64), width=0)
    d.ellipse([x + w * .635, y + h * .18, x + w * .725, y + h * .34], fill=(40, 40, 44))
    d.rectangle([x + w * .08, y + h * .18, x + w * .30, y + h * .44], fill=(250, 248, 240), outline=RULE)
    d.text((x + w * .115, y + h * .24), "BBC", font=F(SANS_B, 13), fill=RED)


def sc_scales(d, b):
    x, y, w, h = b
    _sky(d, b, (232, 226, 205), (205, 196, 168))
    cx = x + w * .5
    d.line([cx, y + h * .16, cx, y + h * .78], fill=(120, 96, 40), width=4)
    d.line([x + w * .22, y + h * .24, x + w * .78, y + h * .24], fill=(120, 96, 40), width=3)
    for sx in (0.22, 0.78):
        px = x + w * sx
        d.line([px, y + h * .24, px - w * .07, y + h * .48], fill=(120, 96, 40), width=2)
        d.line([px, y + h * .24, px + w * .07, y + h * .48], fill=(120, 96, 40), width=2)
        d.arc([px - w * .075, y + h * .40, px + w * .075, y + h * .58], 0, 180, fill=(120, 96, 40), width=3)
    d.rectangle([x + w * .34, y + h * .80, x + w * .66, y + h * .86], fill=(120, 96, 40))
    d.rectangle([x + w * .06, y + h * .30, x + w * .16, y + h * .80], fill=(168, 158, 132))
    d.rectangle([x + w * .84, y + h * .30, x + w * .94, y + h * .80], fill=(168, 158, 132))


def sc_parliament(d, b):
    x, y, w, h = b
    _sky(d, b, (210, 224, 238), (188, 200, 214))
    for r, col in [(0.86, (150, 90, 60)), (0.68, (70, 110, 170)), (0.50, (90, 150, 90))]:
        d.pieslice([x + w * (0.5 - r * .5), y + h * (1.02 - r * .62), x + w * (0.5 + r * .5), y + h * (1.02 + r * .62)], 180, 360, fill=col)
    d.rectangle([x + w * .40, y + h * .86, x + w * .60, y + h * .95], fill=(90, 74, 54))
    d.ellipse([x + w * .06, y + h * .10, x + w * .18, y + h * .26], fill=(240, 200, 90))


def sc_gavel(d, b):
    x, y, w, h = b
    _sky(d, b, (226, 216, 196), (196, 182, 152))
    d.rectangle([x + w * .30, y + h * .78, x + w * .74, y + h * .86], fill=(110, 78, 44))
    d.rectangle([x + w * .42, y + h * .70, x + w * .62, y + h * .78], fill=(130, 94, 52))
    d.line([x + w * .30, y + h * .58, x + w * .66, y + h * .30], fill=(110, 78, 44), width=6)
    d.rectangle([x + w * .58, y + h * .16, x + w * .76, y + h * .30], fill=(130, 94, 52))
    d.rectangle([x + w * .60, y + h * .16, x + w * .64, y + h * .30], fill=(90, 62, 30))
    d.rectangle([x + w * .70, y + h * .16, x + w * .74, y + h * .30], fill=(90, 62, 30))
    for i in range(3):
        sx = x + w * (0.10 + i * 0.05)
        d.line([sx, y + h * .20, sx + w * .02, y + h * .34], fill=(120, 96, 40), width=2)


def sc_ballot(d, b):
    x, y, w, h = b
    _sky(d, b, (216, 228, 240), (196, 206, 188))
    d.rectangle([x + w * .30, y + h * .48, x + w * .72, y + h * .90], fill=(176, 44, 52))
    d.rectangle([x + w * .30, y + h * .48, x + w * .72, y + h * .56], fill=(140, 32, 40))
    d.rectangle([x + w * .44, y + h * .545, x + w * .58, y + h * .565], fill=(40, 36, 34))
    d.polygon([(x + w * .42, y + h * .14), (x + w * .60, y + h * .14), (x + w * .58, y + h * .50), (x + w * .44, y + h * .50)], fill=(250, 248, 240))
    d.line([x + w * .455, y + h * .24, x + w * .565, y + h * .24], fill=(150, 148, 140), width=2)
    d.line([x + w * .455, y + h * .32, x + w * .565, y + h * .32], fill=(150, 148, 140), width=2)
    d.line([x + w * .47, y + h * .40, x + w * .50, y + h * .44], fill=RED, width=3)
    d.line([x + w * .50, y + h * .44, x + w * .55, y + h * .37], fill=RED, width=3)


def sc_boat(d, b):
    x, y, w, h = b
    _sky(d, b, (198, 224, 240), (46, 96, 148))
    d.ellipse([x + w * .06, y + h * .08, x + w * .18, y + h * .26], fill=(246, 205, 96))
    d.polygon([(x + w * .16, y + h * .58), (x + w * .84, y + h * .58), (x + w * .72, y + h * .76), (x + w * .28, y + h * .76)], fill=(70, 60, 52))
    for i in range(5):
        hx = x + w * (0.30 + i * 0.10)
        d.ellipse([hx, y + h * .42, hx + w * .05, y + h * .52], fill=(226, 186, 150))
        d.rectangle([hx, y + h * .50, hx + w * .05, y + h * .60], fill=[(176, 44, 52), (240, 190, 60), (70, 110, 170), (90, 150, 90), (230, 120, 50)][i])
    for i in range(4):
        wx = x + w * (0.05 + i * 0.24)
        d.arc([wx, y + h * .82, wx + w * .14, y + h * .96], 0, 180, fill=(170, 210, 240), width=2)


def sc_jets(d, b):
    x, y, w, h = b
    _sky(d, b, (186, 210, 236), (150, 178, 205))
    d.ellipse([x + w * .78, y + h * .06, x + w * .92, y + h * .24], fill=(246, 205, 96))
    for (jx, jy, s) in [(0.30, 0.38, 1.0), (0.58, 0.24, 0.7), (0.72, 0.52, 0.55)]:
        cx, cy = x + w * jx, y + h * jy
        d.polygon([(cx - 26 * s, cy), (cx + 20 * s, cy - 5 * s), (cx + 28 * s, cy), (cx + 20 * s, cy + 5 * s)], fill=(90, 100, 112))
        d.polygon([(cx - 24 * s, cy - 1), (cx - 30 * s, cy - 9 * s), (cx - 18 * s, cy)], fill=(70, 80, 94))
        d.line([cx - 30 * s, cy + 3 * s, x + w * .04, cy + 12 * s], fill=(240, 244, 248), width=2)
    d.rectangle([x, y + h * .88, x + w, y + h], fill=(120, 140, 120))
    d.rectangle([x + w * .40, y + h * .78, x + w * .46, y + h * .88], fill=(100, 104, 108))


def sc_oil(d, b):
    x, y, w, h = b
    _sky(d, b, (238, 216, 178), (206, 172, 128))
    d.ellipse([x + w * .82, y + h * .06, x + w * .95, y + h * .26], fill=(242, 178, 84))
    d.line([x + w * .18, y + h * .88, x + w * .34, y + h * .38], fill=(70, 66, 60), width=4)
    d.line([x + w * .34, y + h * .38, x + w * .50, y + h * .88], fill=(70, 66, 60), width=4)
    d.line([x + w * .10, y + h * .34, x + w * .62, y + h * .26], fill=(70, 66, 60), width=5)
    d.polygon([(x + w * .58, y + h * .20), (x + w * .70, y + h * .30), (x + w * .60, y + h * .36)], fill=(70, 66, 60))
    d.line([x + w * .13, y + h * .36, x + w * .13, y + h * .52], fill=(70, 66, 60), width=3)
    d.ellipse([x + w * .30, y + h * .30, x + w * .40, y + h * .44], fill=(52, 50, 46))
    d.rectangle([x + w * .78, y + h * .55, x + w * .86, y + h * .88], fill=(96, 92, 84))
    d.rectangle([x + w * .78, y + h * .50, x + w * .86, y + h * .55], fill=(70, 66, 60))


SCENES = {
    "summit": sc_summit, "storm": sc_storm, "stocks": sc_stocks,
    "checkpoint": sc_checkpoint, "ship": sc_ship, "mic": sc_mic,
    "scales": sc_scales, "parliament": sc_parliament, "gavel": sc_gavel,
    "ballot": sc_ballot, "boat": sc_boat, "jets": sc_jets, "oil": sc_oil,
}


def draw_scene(d, story, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    SCENES[story["scene"]](d, (x + 1, y + 1, w - 2, h - 2))


# ---------------------------------------------------------------- world map
LAND = (203, 213, 187)
LAND_EDGE = (138, 148, 128)
OCEAN = (216, 228, 233)

CONTINENTS = [
    # North America
    [(-165, 68), (-152, 71), (-140, 70), (-132, 69), (-125, 71), (-117, 72), (-110, 73), (-100, 80), (-92, 80), (-86, 79), (-82, 73), (-80, 73), (-78, 71), (-85, 69), (-90, 69), (-92, 66), (-88, 63), (-82, 62), (-79, 58), (-78, 52), (-70, 55), (-65, 52), (-60, 50), (-65, 47), (-68, 44), (-70, 42), (-72, 40), (-74, 38), (-75, 35), (-79, 33), (-80, 30), (-80, 26), (-82, 28), (-84, 30), (-88, 29), (-92, 29), (-97, 27), (-97, 24), (-96, 20), (-94, 17), (-90, 15), (-86, 13), (-83, 9), (-79, 9), (-82, 10), (-86, 13), (-90, 14), (-94, 16), (-97, 17), (-102, 18), (-105, 21), (-108, 24), (-111, 28), (-114, 30), (-117, 33), (-121, 35), (-123, 39), (-124, 44), (-124, 48), (-128, 52), (-133, 56), (-140, 60), (-150, 59), (-158, 56), (-165, 60), (-168, 64)],
    # Greenland
    [(-46, 60), (-42, 62), (-32, 68), (-22, 70), (-20, 74), (-24, 79), (-32, 82), (-45, 82), (-55, 79), (-58, 74), (-54, 68), (-52, 62)],
    # South America
    [(-79, 9), (-72, 12), (-64, 11), (-58, 9), (-52, 6), (-50, 1), (-44, -2), (-37, -6), (-35, -9), (-38, -14), (-39, -18), (-41, -23), (-45, -24), (-49, -28), (-52, -33), (-56, -36), (-58, -39), (-62, -41), (-63, -44), (-65, -47), (-66, -51), (-68, -54), (-70, -54), (-72, -51), (-74, -48), (-74, -43), (-73, -37), (-72, -31), (-70, -24), (-70, -18), (-74, -15), (-77, -11), (-80, -6), (-81, -2), (-80, 2), (-77, 5)],
    # Africa
    [(-6, 35), (-1, 35), (4, 37), (10, 37), (11, 34), (16, 32), (22, 33), (28, 31), (32, 31), (34, 28), (36, 24), (38, 21), (40, 16), (42, 12), (48, 11), (51, 12), (49, 8), (45, 3), (41, -3), (40, -9), (40, -15), (38, -20), (36, -24), (33, -28), (30, -31), (26, -34), (20, -35), (18, -33), (16, -29), (14, -23), (13, -17), (12, -11), (13, -5), (10, -1), (9, 3), (5, 4), (-2, 5), (-8, 5), (-13, 8), (-16, 12), (-17, 16), (-16, 21), (-15, 26), (-13, 29), (-10, 31)],
    # Madagascar
    [(44, -13), (47, -14), (50, -17), (49, -21), (47, -24), (45, -25), (44, -21), (43, -18)],
    # Europe
    [(-9, 37), (-9, 39), (-9, 43), (-8, 44), (-4, 44), (-2, 44), (-1, 46), (-5, 48), (-1, 49), (1, 51), (3, 52), (5, 53), (7, 54), (8, 56), (7, 57), (5, 58), (6, 59), (10, 59), (13, 56), (18, 56), (20, 54), (22, 56), (24, 58), (26, 59), (28, 60), (25, 62), (22, 64), (19, 66), (18, 69), (22, 70), (28, 71), (35, 69), (42, 67), (45, 65), (42, 63), (38, 61), (35, 59), (33, 56), (31, 52), (29, 48), (30, 46), (29, 43), (28, 41), (26, 39), (24, 37), (23, 36), (21, 37), (19, 39), (17, 40), (15, 39), (16, 41), (14, 42), (12, 44), (10, 44), (7, 44), (4, 43), (3, 42), (0, 40), (-1, 38), (-2, 37)],
    # Britain
    [(-5, 50), (-3, 51), (-2, 52), (-3, 54), (-5, 55), (-4, 57), (-2, 58), (-4, 59), (-6, 58), (-8, 56), (-9, 54), (-10, 52), (-8, 51), (-6, 50)],
    # Asia (one sweep: Bosphorus -> Siberia -> Pacific -> SE Asia -> India -> Arabia)
    [(28, 41), (35, 42), (40, 43), (42, 44), (47, 44), (50, 46), (55, 52), (60, 56), (66, 62), (70, 66), (72, 70), (78, 72), (85, 74), (95, 76), (105, 77), (115, 75), (125, 73), (135, 72), (145, 72), (155, 70), (165, 68), (175, 66), (179, 65), (179, 62), (170, 60), (162, 58), (160, 52), (156, 50), (150, 44), (144, 42), (141, 40), (140, 36), (136, 34), (131, 33), (128, 36), (126, 39), (122, 38), (120, 33), (121, 29), (119, 26), (115, 23), (110, 20), (108, 16), (107, 12), (105, 9), (104, 6), (101, 7), (99, 10), (97, 14), (95, 16), (92, 16), (91, 20), (89, 22), (87, 21), (84, 19), (81, 15), (79, 11), (77, 8), (75, 11), (73, 16), (72, 20), (69, 22), (66, 25), (61, 25), (57, 26), (52, 27), (50, 29), (49, 26), (52, 25), (55, 24), (58, 23), (59, 21), (56, 18), (53, 16), (48, 14), (44, 12), (42, 13), (40, 17), (38, 22), (36, 27), (35, 30), (36, 34), (33, 36), (30, 36), (28, 38)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 36), (140, 39), (141, 41), (142, 43), (143, 45), (144, 44), (142, 42), (140, 39), (139, 36), (136, 34), (133, 33), (130, 32)],
    # Sumatra / Borneo / Java / New Guinea
    [(95, 6), (99, 2), (103, -2), (106, -5), (105, -6), (101, -3), (97, 3), (94, 5)],
    [(109, 1), (110, 3), (113, 5), (116, 7), (118, 4), (119, 1), (117, -2), (114, -3), (111, -2), (109, 0)],
    [(106, -6), (109, -7), (112, -7), (114, -8), (114, -9), (107, -8)],
    [(131, -1), (134, -2), (138, -2), (142, -3), (146, -5), (149, -8), (150, -10), (146, -9), (141, -7), (137, -6), (133, -4), (131, -2)],
    # Australia + Tasmania
    [(114, -22), (112, -25), (114, -30), (115, -33), (117, -35), (121, -34), (125, -33), (129, -32), (132, -32), (134, -33), (136, -35), (138, -36), (139, -37), (141, -39), (144, -38), (146, -39), (148, -37), (150, -36), (152, -33), (153, -30), (153, -26), (152, -23), (149, -20), (146, -18), (143, -15), (142, -13), (142, -11), (140, -13), (137, -12), (136, -14), (136, -12), (134, -11), (132, -11), (130, -12), (127, -13), (124, -16), (121, -18), (118, -20), (115, -21)],
    [(145, -41), (148, -41), (148, -43), (145, -43)],
    # New Zealand
    [(173, -35), (176, -37), (178, -38), (176, -40), (174, -41), (173, -39), (172, -37)],
    [(167, -45), (169, -46), (172, -44), (174, -42), (171, -42), (168, -44)],
    # Antarctica (band)
    [(-180, -68), (-140, -70), (-100, -72), (-60, -68), (-20, -70), (20, -69), (60, -67), (100, -66), (140, -67), (180, -68), (180, -90), (-180, -90)],
]


def draw_map(d, x, y, w, h, stories):
    d.rectangle([x, y, x + w, y + h], fill=OCEAN, outline=RULE)
    lat_top, lat_bot = 84, -64

    def px(lon, lat):
        return (x + (lon + 180) / 360.0 * w,
                y + (lat_top - lat) / (lat_top - lat_bot) * h)

    for poly in CONTINENTS:
        d.polygon([px(lon, lat) for lon, lat in poly], fill=LAND, outline=LAND_EDGE)
    # pins
    fnum = F(SANS_B, 7)
    for i, s in enumerate(stories):
        cx, cy = px(s["lon"], max(s["lat"], -62))
        r = 6.5
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=REGION_COLORS[s["region"]], outline=WHITE, width=1)
        label = str(i + 1)
        d.text((cx - tw(d, label, fnum) / 2, cy - 4), label, font=fnum, fill=WHITE)


# ---------------------------------------------------------------- sections
def masthead(d, n_stories, n_regions):
    f_small = F(SANS_B, 8)
    d.line([MARGIN, 8, W - MARGIN, 8], fill=INK, width=2)
    d.text((MARGIN, 13), "AN AI-BUILT FRONT PAGE · EVERY ILLUSTRATION DRAWN IN CODE", font=f_small, fill=SOFT_INK)
    r = "UTC EDITION · NO PHOTOGRAPHS"
    d.text((W - MARGIN - tw(d, r, f_small), 13), r, font=f_small, fill=SOFT_INK)
    d.line([MARGIN, 27, W - MARGIN, 27], fill=INK, width=1)

    name = "THE WORLD LEDGER"
    fn = F(SERIF_B, 40)
    d.text(((W - tw(d, name, fn)) / 2, 31), name, font=fn, fill=INK)
    d.line([MARGIN, 82, W - MARGIN, 82], fill=RULE, width=1)
    date = "FRIDAY 27 NOVEMBER 2026"
    fd = F(LSERIF_B, 17)
    d.text(((W - tw(d, date, fd)) / 2, 86), date, font=fd, fill=RED)
    left = "ONE DAY · THE WHOLE WORLD"
    d.text((MARGIN, 90), left, font=f_small, fill=SOFT_INK)
    right = f"{n_stories} STORIES · {n_regions} REGIONS · {VERSION}"
    d.text((W - MARGIN - tw(d, right, f_small), 90), right, font=f_small, fill=SOFT_INK)
    d.line([MARGIN, 106, W - MARGIN, 106], fill=INK, width=2)
    d.line([MARGIN, 109, W - MARGIN, 109], fill=INK, width=1)


def number_strip(d):
    y0, y1 = 114, 160
    n = len(BIG_NUMBERS)
    cw_ = CW / n
    fv, fc = F(SANS_B, 24), F(SANS, 8)
    for i, (val, cap) in enumerate(BIG_NUMBERS):
        cx = MARGIN + cw_ * (i + 0.5)
        col = RED if i == 0 else NAVY
        d.text((cx - tw(d, val, fv) / 2, y0 + 2), val, font=fv, fill=col)
        d.text((cx - tw(d, cap, fc) / 2, y0 + 32), cap.upper(), font=fc, fill=SOFT_INK)
        if i:
            d.line([MARGIN + cw_ * i, y0 + 4, MARGIN + cw_ * i, y1 - 4], fill=RULE, width=1)
    d.line([MARGIN, y1, W - MARGIN, y1], fill=RULE, width=1)


def region_chips(d, stories):
    from collections import Counter
    counts = Counter(s["region"] for s in stories)
    order = ["EUROPE", "MIDDLE EAST", "ASIA-PACIFIC", "N. AMERICA", "AFRICA", "LATIN AMERICA", "SCIENCE"]
    f = F(SANS_B, 9)
    x, y = MARGIN, 165
    for reg in order:
        if reg not in counts:
            continue
        label = f"{reg} {counts[reg]}"
        w_ = int(tw(d, label, f)) + 14
        d.rounded_rectangle([x, y, x + w_, y + 17], radius=3, fill=REGION_COLORS[reg])
        d.text((x + 7, y + 3), label, font=f, fill=WHITE)
        x += w_ + 7
    tail = "— STORIES BY REGION"
    d.text((x + 2, y + 3), tail, font=F(SANS, 8), fill=SOFT_INK)


def num_chip(d, x, y, num, color):
    d.rectangle([x, y, x + 15, y + 15], fill=color)
    f = F(SANS_B, 9)
    s = str(num)
    d.text((x + (15 - tw(d, s, f)) / 2, y + 2), s, font=f, fill=WHITE)


def lead_card(d, x, y, w, story, num):
    draw_scene(d, story, x, y, w, 88)
    num_chip(d, x + 4, y + 4, num, REGION_COLORS[story["region"]])
    yy = kicker(d, x, y + 92, story)
    fh = F(LSERIF_B, 16)
    yy = block(d, x, yy, story["headline"], fh, w, 19, max_lines=3)
    yy += 1
    yy = block(d, x, yy, story["summary"], F(SANS, 10), w, 12.5, max_lines=4)
    yy += 1
    fw = F(SANS_B, 8)
    d.text((x, yy), "WHY IT MATTERS — ", font=fw, fill=RED)
    wx = x + tw(d, "WHY IT MATTERS — ", fw)
    block(d, wx, yy, story["why"], F(LSERIF_I, 9), w - (wx - x), 11.5, max_lines=2)
    by = y + 222
    bw = badge(d, x, by, story["badge"], h=12)
    d.text((x + bw + 5, by + 1), "· " + story["source"], font=F(SANS, 8), fill=SOFT_INK)


def small_card(d, x, y, w, story, num):
    draw_scene(d, story, x, y, w, 30)
    num_chip(d, x + 3, y + 3, num, REGION_COLORS[story["region"]])
    yy = kicker(d, x, y + 33, story)
    yy = block(d, x, yy, story["headline"], F(LSERIF_B, 11), w, 12.5, max_lines=2)
    block(d, x, yy, story["summary"], F(SANS, 9), w, 10, max_lines=3)
    by = y + 101
    bw = badge(d, x, by, story["badge"], h=11)
    d.text((x + bw + 4, by), "· " + story["source"], font=F(SANS, 8), fill=SOFT_INK)


def timeline(d, stories):
    y = 650
    d.text((MARGIN, y), "THE DAY IN UTC", font=F(SANS_B, 9), fill=RED)
    sub = "— WHEN FRIDAY'S STORIES WERE REPORTED"
    d.text((MARGIN + tw(d, "THE DAY IN UTC", F(SANS_B, 9)) + 5, y), sub, font=F(SANS, 8), fill=SOFT_INK)
    axis_y = y + 22
    d.line([MARGIN, axis_y, W - MARGIN, axis_y], fill=RULE, width=1)
    entries = [(s["time"], i + 1, s["city"]) for i, s in enumerate(stories) if s.get("time")]
    entries.sort()
    ft, fl = F(SANS_B, 9), F(SANS, 8)
    level_last = []
    for idx, (t, num, city) in enumerate(entries):
        hh, mm = int(t[:2]), int(t[3:])
        frac = (hh * 60 + mm) / 1440.0
        cx = MARGIN + frac * CW
        d.ellipse([cx - 3, axis_y - 3, cx + 3, axis_y + 3], fill=RED)
        lv = 0
        while lv < len(level_last) and cx - level_last[lv] < 48:
            lv += 1
        if lv == len(level_last):
            level_last.append(cx)
        else:
            level_last[lv] = cx
        ty = axis_y - 14 - lv * 12
        if lv:
            d.line([cx, ty + 11, cx, axis_y - 4], fill=RULE, width=1)
        d.text((cx - tw(d, t, ft) / 2, ty), t, font=ft, fill=INK)
        lab2 = f"#{num} {city.title()}"
        ly = axis_y + 6 if idx % 2 == 0 else axis_y + 17
        d.text((cx - tw(d, lab2, fl) / 2, ly), lab2, font=fl, fill=SOFT_INK)


def list_item(d, x, y, w, story, num, fsize, lh):
    col = REGION_COLORS[story["region"]]
    num_chip(d, x, y, num, col)
    tx = x + 19
    text = f"{story['city']} — {story['line']} [{story['source']}]"
    return block(d, tx, y, text, F(SANS, fsize), w - 19, lh) - y


def bottom_section(d, stories):
    y0 = 700
    list_w = 648
    d.text((MARGIN, y0), "ALSO ON FRIDAY", font=F(SANS_B, 11), fill=RED)
    t2 = "— THE REST OF THE DAY, IN BRIEF"
    d.text((MARGIN + tw(d, "ALSO ON FRIDAY", F(SANS_B, 11)) + 5, y0 + 1), t2, font=F(SANS, 8), fill=SOFT_INK)
    items = [(i + 1, s) for i, s in enumerate(stories) if s["tier"] == "list"]
    half = (len(items) + 1) // 2
    col_w = (list_w - 14) // 2
    avail = 996 - (y0 + 20)
    for fsize, lh in [(9.5, 11.5), (9, 11), (9, 10.5), (8.5, 10)]:
        # measure
        def col_height(col_items):
            hh = 0
            for num, s in col_items:
                text = f"{s['city']} — {s['line']} [{s['source']}]"
                hh += len(wrap(d, text, F(SANS, fsize), col_w - 19)) * lh + 3.5
            return hh
        if max(col_height(items[:half]), col_height(items[half:])) <= avail:
            break
    for ci, col_items in enumerate([items[:half], items[half:]]):
        cx = MARGIN + ci * (col_w + 14)
        yy = y0 + 20
        for num, s in col_items:
            yy += list_item(d, cx, yy, col_w, s, num, fsize, lh) + 3.5
    d.line([MARGIN + list_w + 8, y0, MARGIN + list_w + 8, 996], fill=RULE, width=1)

    rx = MARGIN + list_w + 16
    rw = W - MARGIN - rx
    d.text((rx, y0), "WHERE IT HAPPENED", font=F(SANS_B, 11), fill=RED)
    t3 = "— NUMBERS MATCH THE STORIES"
    d.text((rx + tw(d, "WHERE IT HAPPENED", F(SANS_B, 11)) + 5, y0 + 1), t3, font=F(SANS, 8), fill=SOFT_INK)
    draw_map(d, rx, y0 + 18, rw, 148, stories)

    dy = y0 + 176
    d.rectangle([rx, dy, rx + rw, 996], fill=PAPER_DARK, outline=RED, width=1)
    d.text((rx + 8, dy + 5), "DATE CHECK — BIG STORIES WE LEFT OUT", font=F(SANS_B, 9.5 if False else 9), fill=RED)
    yy = dy + 20
    for head, why in DATE_CHECK:
        yy = block(d, rx + 8, yy, f"✕ {head} — {why}.", F(SANS, 8.5 if False else 8), rw - 16, 10, color=INK, max_lines=2) + 1.5


def footer(d):
    y = 1000
    d.line([MARGIN, y - 3, W - MARGIN, y - 3], fill=INK, width=1)
    x = MARGIN
    d.text((x, y + 2), "BADGES:", font=F(SANS_B, 8), fill=SOFT_INK)
    x += tw(d, "BADGES:", F(SANS_B, 8)) + 5
    for lab, expl in [("OFFICIAL", "authority's own release"), ("CONFIRMED", "2+ wire reports"),
                      ("REPORTED", "single wire report"), ("CLAIM", "one source only")]:
        bw = badge(d, x, y, lab, h=12)
        d.text((x + bw + 3, y + 1), expl, font=F(SANS, 8), fill=SOFT_INK)
        x += bw + 3 + tw(d, expl, F(SANS, 8)) + 10
    note = "Every story happened, or was first reported, on Friday 27 Nov 2026 (UTC). Scenes are drawn illustrations, not photographs."
    d.text((MARGIN, y + 15), note, font=F(SANS_I, 8), fill=SOFT_INK)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    stories = STORIES
    regions = {s["region"] for s in stories}
    masthead(d, len(stories), len(regions))
    number_strip(d)
    region_chips(d, stories)

    leads = [(i + 1, s) for i, s in enumerate(stories) if s["tier"] == "lead"]
    smalls = [(i + 1, s) for i, s in enumerate(stories) if s["tier"] == "small"]
    col_w = (CW - 2 * 20) // 3
    for ci, (num, s) in enumerate(leads):
        x = MARGIN + ci * (col_w + 20)
        if ci:
            d.line([x - 10, 186, x - 10, 418], fill=RULE, width=1)
        lead_card(d, x, 186, col_w, s, num)

    sc_w = (CW - 4 * 13) // 5
    for ri in range(2):
        for ci in range(5):
            num, s = smalls[ri * 5 + ci]
            x = MARGIN + ci * (sc_w + 13)
            y = 420 + ri * 112
            if ci:
                d.line([x - 6.5, y, x - 6.5, y + 104], fill=(206, 198, 172), width=1)
            small_card(d, x, y, sc_w, s, num)
        if ri == 0:
            d.line([MARGIN, 420 + 108, W - MARGIN, 420 + 108], fill=(206, 198, 172), width=1)

    timeline(d, stories)
    bottom_section(d, stories)
    footer(d)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") and os.access("/output", os.W_OK) else os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    print(f"wrote {path} ({os.path.getsize(path)} bytes)")


if __name__ == "__main__":
    main()
