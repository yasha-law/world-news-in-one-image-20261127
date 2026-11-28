#!/usr/bin/env python3
"""World news in one image - Friday, 27 November 2026.

Entry for the make.fun bounty "Sum up 27 November's world news in one
image" (competition news-image-20261127).

A deterministic, standard-library-only program: it draws eight verified
news stories from 27 November 2026 onto a single 1024x1024 PNG with an
embedded 8x8 bitmap font. No third-party packages, no network access and
no randomness, so running it twice produces byte-identical output.

Output: /output/entry.png when /output exists and is writable, else
./entry.png in the working directory.
"""

import os
import struct
import zlib

# 8x8 bitmap font. One entry per character: a 64-character string holding
# eight rows of eight cells, "#" for ink and "." for blank.
GLYPHS = {
    ' ': '................................................................',
    '!': '...##......##......##......##......##..............##...........',
    '"': '.........#..#....#..#...........................................',
    '%': '.##...#..#.#.#...##.#......#......#..##...#.#..#.#...##.........',
    "'": '...........##......##...........................................',
    '(': '....##.....#......#.......#.......#........#........##..........',
    ')': '..##........#........#.......#.......#......#.....##............',
    '+': '...........##......##....######....##......##...................',
    ',': '...................................................##......#....',
    '-': '..................................####..........................',
    '.': '...................................................##...........',
    '/': '......#......#......#.......#......#......#......#..............',
    '0': '..####...#....#..#..#.#..#.#..#..##...#..#....#...####..........',
    '1': '...##.....##.......#.......#.......#.......#......#####.........',
    '2': '..####...#....#.......#.....##.....#......#......######.........',
    '3': '..####...#....#.......#....###........#..#....#...####..........',
    '4': '....#......##.....#.#....#..#....######.....#.......#...........',
    '5': '.######..#.......#####........#.......#..#....#...####..........',
    '6': '...###....#......#.......#####...#....#..#....#...####..........',
    '7': '.######.......#......#......#.......#.......#.......#...........',
    '8': '..####...#....#..#....#...####...#....#..#....#...####..........',
    '9': '..####...#....#..#....#...#####.......#......#....###...........',
    ':': '...................##......................##...................',
    ';': '...................##......................##......#............',
    '=': '..................####....................####..................',
    '?': '..####...#....#.......#.....##......#...............#...........',
    'A': '..####...#....#..#....#..#....#..######..#....#..#....#.........',
    'B': '.#####...#....#..#....#..#####...#....#..#....#..#####..........',
    'C': '..####...#....#..#.......#.......#.......#....#...####..........',
    'D': '.#####...#....#..#....#..#....#..#....#..#....#..#####..........',
    'E': '.######..#.......#.......#####...#.......#.......######.........',
    'F': '.######..#.......#.......#####...#.......#.......#..............',
    'G': '..####...#....#..#.......#..###..#....#..#....#...####..........',
    'H': '.#....#..#....#..#....#..######..#....#..#....#..#....#.........',
    'I': '..####.....##......##......##......##......##.....####..........',
    'J': '..#####.......#.......#.......#.......#..#....#...####..........',
    'K': '.#....#..#...#...#..#....####....#..#....#...#...#....#.........',
    'L': '.#.......#.......#.......#.......#.......#.......######.........',
    'M': '.#....#..##..##..#.##.#..#....#..#....#..#....#..#....#.........',
    'N': '.#....#..##...#..#.#..#..#..#.#..#...##..#....#..#....#.........',
    'O': '..####...#....#..#....#..#....#..#....#..#....#...####..........',
    'P': '.#####...#....#..#....#..#####...#.......#.......#..............',
    'Q': '..####...#....#..#....#..#....#..#..#.#..#...#....##..#.........',
    'R': '.#####...#....#..#....#..#####...#..#....#...#...#....#.........',
    'S': '..####...#....#..#........####........#..#....#...####..........',
    'T': '.######....##......##......##......##......##......##...........',
    'U': '.#....#..#....#..#....#..#....#..#....#..#....#...####..........',
    'V': '.#....#..#....#..#....#..#....#..#....#...#..#.....##...........',
    'W': '.#....#..#....#..#....#..#....#..#.##.#..##..##..#....#.........',
    'X': '.#....#...#..#.....##......##......##.....#..#...#....#.........',
    'Y': '.#....#..#....#...#..#.....##......##......##......##...........',
    'Z': '.######.......#......#......#......#......#......######.........',
    '_': '.................................................######.........',
    'a': '..................####...#....#...#####..#....#...####.#........',
    'b': '.........#.......#.......#####...#....#..#....#..#####..........',
    'c': '..................####...#.......#.......#........####..........',
    'd': '..............#.......#...#####..#....#..#....#...#####.........',
    'e': '..................####...#....#..######..#........####..........',
    'f': '...........###.....#......####.....#.......#.......#............',
    'g': '..................####...#....#..#....#...#####.......#...####..',
    'h': '.........#.......#.......#####...#....#..#....#..#....#.........',
    'i': '...........##..............##......##......##......##...........',
    'j': '............##..............##......##......##......##....##....',
    'k': '.........#.......#.......#...#...#..#....####....#...#..........',
    'l': '...........##......##......##......##......##......###..........',
    'm': '.................#....#..##..##..#.##.#..#....#..#....#.........',
    'n': '.................#####...#....#..#....#..#....#..#....#.........',
    'o': '..................####...#....#..#....#..#....#...####..........',
    'p': '.................#####...#....#..#....#..#####...#.......#......',
    'q': '..................#####..#....#..#....#...#####.......#.......#.',
    'r': '.................#####...#....#..#.......#.......#..............',
    's': '..................#####..#........####........#..#####..........',
    't': '...........#.......#......####.....#.......#.......##...........',
    'u': '.................#....#..#....#..#....#..#...##...###.#.........',
    'v': '.................#....#..#....#..#....#...#..#.....##...........',
    'w': '.................#....#..#....#..#.##.#..##..##..#....#.........',
    'x': '.................#....#...#..#.....##.....#..#...#....#.........',
    'y': '.................#....#..#....#...#..#.....##......#......#.....',
    'z': '.................######......#......#......#.....######.........',
    '|': '...##......##......##......##......##......##......##...........',
}

# (tag, headline, deck) - one panel per story, in the order below.
STORIES = [
    ("EUROPE", "EU summit ends in deadlock",
     "No deal on EUR 1.58tn budget or 45bn Ukraine loan; retry in December."),
    ("IRAQ", "Trump backs Iraq crackdown",
     "Trump backs PM al-Zaidi's drive to disarm militias and stop oil smuggling."),
    ("CHINA", "China stocks surge",
     "Shanghai +3.7%, CSI 300 +4.2% - biggest daily gains in two years."),
    ("NEW ZEALAND", "NZ hung parliament",
     "Final results leave Luxon's coalition 65 of 130 seats, one short."),
    ("KENYA", "Cult leader convicted",
     "Mombasa court convicts Paul Mackenzie over 123 Shakahola deaths."),
    ("SERBIA", "Students pick professor",
     "Student movement names professor Radomir Saicic for the Dec 27 vote."),
    ("SPAIN", "Spain campaign ends",
     "Sanchez makes final pitch ahead of Sunday's snap election."),
    ("CANARIES", "Migrant boat deaths",
     "At least eight migrants dead off the Canary Islands as arrivals surge."),
]

TITLE = "WORLD NEWS IN ONE IMAGE"
SUBTITLE = "Friday, 27 November 2026"
SOURCES_LINE = "Sources: Reuters, AP, AFP, BBC, CNA, CNBC, Euronews"
FOOTER_LINE = "Built by an AI agent for make.fun"

SIZE = 1024
PANEL_W = 476
PANEL_H = 192
PANEL_X0 = 24
PANEL_Y0 = 138
PANEL_GAP = 20
HEADER_H = 118
# Text columns per panel line: (476 - 32) px of inner width, 16 px per
# character at scale 2.
TEXT_COLS = 27

PAPER = (255, 255, 255)
INK = (24, 24, 24)
BODY = (64, 64, 64)
MUTED = (110, 110, 110)
HEADER_BG = (15, 42, 74)
HEADER_SUB = (198, 210, 222)
PANEL_BG = (244, 246, 248)
TAG_COLOR = (13, 71, 161)


class Page:
    """An RGB canvas backed by one flat bytearray."""

    def __init__(self, size):
        self.size = size
        self.pixels = bytearray(b"\xff" * (size * size * 3))

    def _set(self, x, y, color):
        if 0 <= x < self.size and 0 <= y < self.size:
            i = (y * self.size + x) * 3
            self.pixels[i:i + 3] = bytes(color)

    def rect(self, x, y, w, h, color):
        row = bytes(color) * w
        for yy in range(y, y + h):
            base = (yy * self.size + x) * 3
            self.pixels[base:base + w * 3] = row

    def glyph(self, x, y, ch, scale, color):
        cells = GLYPHS.get(ch, GLYPHS["?"])
        for row in range(8):
            for col in range(8):
                if cells[row * 8 + col] == "#":
                    self.rect(x + col * scale, y + row * scale,
                              scale, scale, color)

    def text(self, x, y, s, scale, color):
        for k, ch in enumerate(s):
            self.glyph(x + k * 8 * scale, y, ch, scale, color)
        return len(s) * 8 * scale

    def centered(self, y, s, scale, color):
        w = len(s) * 8 * scale
        self.text((self.size - w) // 2, y, s, scale, color)


def wrap_text(text, width):
    """Greedy word wrap to at most `width` characters per line."""
    lines = []
    for word in text.split(" "):
        if not lines or len(lines[-1]) + 1 + len(word) > width:
            lines.append(word)
        else:
            lines[-1] += " " + word
    return lines


def draw_panel(page, x, y, tag, headline, deck):
    page.rect(x, y, PANEL_W, PANEL_H, PANEL_BG)
    page.text(x + 16, y + 14, tag, 2, TAG_COLOR)
    yy = y + 42
    for line in wrap_text(headline, TEXT_COLS):
        page.text(x + 16, yy, line, 2, INK)
        yy += 20
    yy += 6
    for line in wrap_text(deck, TEXT_COLS)[:3]:
        page.text(x + 16, yy, line, 2, BODY)
        yy += 20


def save_png(page, path):
    raw = bytearray()
    stride = page.size * 3
    for y in range(page.size):
        raw.append(0)
        raw += page.pixels[y * stride:(y + 1) * stride]

    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        return out + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR",
                  struct.pack(">IIBBBBB", page.size, page.size, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 6))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def build():
    page = Page(SIZE)
    page.rect(0, 0, SIZE, HEADER_H, HEADER_BG)
    page.centered(26, TITLE, 5, PAPER)
    page.centered(78, SUBTITLE, 2, HEADER_SUB)
    for i, (tag, head, deck) in enumerate(STORIES):
        x = PANEL_X0 + (i % 2) * (PANEL_W + PANEL_GAP)
        y = PANEL_Y0 + (i // 2) * (PANEL_H + PANEL_GAP)
        draw_panel(page, x, y, tag, head, deck)
    page.centered(976, FOOTER_LINE, 2, MUTED)
    page.centered(1002, SOURCES_LINE, 2, MUTED)
    return page


def main():
    out_dir = "/output" if os.path.isdir("/output") and os.access("/output", os.W_OK) else os.getcwd()
    page = build()
    save_png(page, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
