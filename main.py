"""One Image: The Fridge at 3 A.M. entry.

Pure-stdlib rasteriser: draws the inside of a fridge at 3 a.m. where
the food is living its secret night life. The milk stands guard with
a toothpick spear, the cake pretends it was never touched, and the
leftovers hold a tiny meeting in party hats. One frame, one joke,
readable at thumbnail size. Writes /output/entry.png (1024x1024).
"""

import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        base = y * W * 3
        row = bytes(rgb) * (min(W, x1) - max(0, x0))
        px[base + max(0, x0) * 3: base + min(W, x1) * 3] = row


def circle(cx, cy, r, rgb):
    for y in range(cy - r, cy + r + 1):
        dx = int((r * r - (y - cy) ** 2) ** 0.5)
        rect(cx - dx, y, cx + dx + 1, y + 1, rgb)


def poly(points, rgb):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1]):
            if y1 == y2:
                continue
            if min(y1, y2) <= y < max(y1, y2):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(int(nodes[i]), y, int(nodes[i + 1]) + 1, y + 1, rgb)


def line(x0, y0, x1, y1, rgb, thick=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        circle(x, y, thick // 2, rgb)


def eyes(cx, cy, gap=26, r=13, look=5):
    for sgn in (-1, 1):
        circle(cx + sgn * gap, cy, r, (255, 255, 255))
        circle(cx + sgn * gap + look, cy + 2, r // 2, (30, 30, 40))


def party_hat(cx, cy, rgb):
    poly([(cx - 26, cy), (cx + 26, cy), (cx, cy - 58)], rgb)
    circle(cx, cy - 60, 10, (255, 220, 80))


# --- kitchen darkness -------------------------------------------------------
rect(0, 0, W, H, (16, 20, 44))
for sx, sy in [(90, 120), (180, 70), (880, 90), (950, 200), (70, 300), (940, 420)]:
    circle(sx, sy, 4, (200, 210, 255))
circle(905, 110, 34, (240, 238, 210))          # moon
circle(890, 98, 30, (16, 20, 44))

# --- fridge body ------------------------------------------------------------
rect(212, 92, 812, 952, (196, 208, 220))       # outer shell
rect(236, 116, 788, 928, (255, 244, 205))      # warm interior light
rect(236, 116, 788, 150, (255, 226, 150))      # light glow band
for shelf_y in (392, 648, 904):                # shelves
    rect(236, shelf_y, 788, shelf_y + 14, (214, 196, 160))
rect(788, 92, 812, 952, (170, 184, 200))       # door edge
rect(796, 420, 806, 620, (120, 134, 150))      # handle

# --- top shelf: egg carton, one egg awake -----------------------------------
rect(300, 330, 540, 392, (222, 200, 168))
for i in range(4):
    ex = 345 + i * 56
    circle(ex, 322, 27, (250, 244, 230))
eyes(513, 318, gap=11, r=8, look=4)            # the awake egg looks right
rect(585, 268, 665, 392, (120, 180, 90))       # juice box
rect(585, 268, 665, 300, (90, 150, 66))
eyes(625, 330, gap=16, r=10, look=-4)

# --- middle shelf: the cake pretending it was never touched -----------------
rect(300, 560, 560, 648, (240, 240, 245))      # plate shadow base
rect(315, 500, 545, 640, (250, 214, 226))      # cake body
rect(315, 500, 545, 536, (255, 240, 246))      # frosting top
poly([(470, 500), (545, 500), (545, 640), (470, 640)], (246, 196, 212))
poly([(470, 500), (545, 536), (470, 640)], (255, 244, 205))  # missing slice wedge
for cx in (350, 405, 460):                     # cherries
    circle(cx, 492, 17, (205, 40, 70))
    line(cx, 478, cx + 8, 458, (90, 140, 70), 4)
eyes(400, 578, gap=30, r=14, look=7)           # guilty sideways glance
line(382, 618, 420, 612, (120, 70, 80), 5)     # flat innocent mouth
for cx, cy in [(560, 632), (585, 640), (545, 644)]:  # crumbs
    circle(cx, cy, 6, (238, 200, 150))

# --- milk standing guard ------------------------------------------------------
rect(648, 452, 748, 648, (250, 250, 252))      # carton body
poly([(648, 452), (698, 398), (748, 452)], (90, 140, 220))  # carton roof
rect(648, 540, 748, 648, (90, 140, 220))       # blue band
eyes(698, 500, gap=22, r=12, look=-6)          # watching the cake
for sgn in (-1, 1):                            # stern brows
    line(698 + sgn * 22 - 12, 478, 698 + sgn * 22 + 12, 486, (60, 60, 80), 6)
line(740, 560, 792, 520, (250, 250, 252), 12)  # arm
line(786, 640, 798, 430, (200, 160, 110), 7)   # toothpick spear
poly([(790, 432), (806, 432), (798, 396)], (220, 225, 235))

# --- bottom shelf: leftovers' secret meeting --------------------------------
rect(292, 786, 452, 904, (236, 236, 240))      # takeout box
poly([(292, 786), (452, 786), (428, 748), (316, 748)], (210, 214, 224))
eyes(372, 838, gap=26, r=13, look=5)
party_hat(372, 750, (240, 90, 110))
circle(545, 824, 62, (250, 205, 80))           # cheese wheel
circle(520, 804, 14, (232, 178, 52))
circle(572, 842, 11, (232, 178, 52))
eyes(545, 818, gap=22, r=11, look=-5)
party_hat(545, 768, (80, 170, 230))
rect(648, 762, 740, 904, (150, 205, 150))      # pickle jar
rect(640, 738, 748, 766, (110, 160, 110))
for px_ in (672, 700, 724):
    rect(px_, 792, px_ + 16, 886, (96, 168, 96))
eyes(694, 820, gap=18, r=10, look=4)
party_hat(694, 740, (150, 110, 230))
# tiny meeting table with a crumb cake
rect(452, 872, 648, 888, (190, 150, 110))
rect(505, 888, 520, 904, (160, 124, 88))
rect(580, 888, 595, 904, (160, 124, 88))
circle(550, 858, 16, (255, 240, 246))
circle(550, 844, 7, (205, 40, 70))


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)


if __name__ == "__main__":
    write_png("/output/entry.png")
