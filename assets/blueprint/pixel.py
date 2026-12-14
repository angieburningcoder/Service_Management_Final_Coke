"""Pixel-art storyboard panels for Coke ON dual-loop slide (p19).

Drawn on a 60x50 grid, outlined in ink, then scaled x5 (nearest) to 300x250
transparent PNGs: px_1.png ... px_6.png. Palette matches the deck.
"""
from PIL import Image

W, H, S = 60, 50, 5
INK = (58, 51, 52, 255)
RED = (176, 74, 79, 255)
BRICK = (126, 52, 56, 255)
ROSE = (217, 163, 163, 255)
PINK = (230, 207, 203, 255)
SILV = (214, 215, 220, 255)
GREY = (156, 158, 168, 255)
WHITE = (255, 255, 255, 255)
SKIN = (242, 211, 184, 255)
PANTS = (90, 80, 80, 255)
GOLD = (232, 190, 110, 255)

FONT = {  # 3x5
    "A": ["010", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "P": ["110", "101", "110", "100", "100"],
    "S": ["011", "100", "010", "001", "110"],
    "+": ["000", "010", "111", "010", "000"],
    "1": ["010", "110", "010", "010", "111"],
    "5": ["111", "100", "110", "001", "110"],
}


class C:
    def __init__(self):
        self.g = [[None] * W for _ in range(H)]
        self.noline = set()  # pixels that should not get an outline around them

    def px(self, x, y, c, outline=True):
        if 0 <= x < W and 0 <= y < H:
            self.g[y][x] = c
            if not outline:
                self.noline.add((x, y))

    def rect(self, x, y, w, h, c, outline=True):
        for j in range(y, y + h):
            for i in range(x, x + w):
                self.px(i, j, c, outline)

    def text(self, s, x, y, c):
        for ch in s:
            for j, row in enumerate(FONT[ch]):
                for i, b in enumerate(row):
                    if b == "1":
                        self.px(x + i, y + j, c)
            x += 4

    def save(self, path):
        g = self.g
        out = [row[:] for row in g]
        for y in range(H):
            for x in range(W):
                if g[y][x] is not None:
                    continue
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < W and 0 <= ny < H and g[ny][nx] is not None \
                            and (nx, ny) not in self.noline:
                        out[y][x] = INK
                        break
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for y in range(H):
            for x in range(W):
                if out[y][x] is not None:
                    im.putpixel((x, y), out[y][x])
        im.resize((W * S, H * S), Image.NEAREST).save(path)


def person(c, x, y, shirt=RED, walk=False, arm="down", cap=False):
    """~11 wide x 22 tall, top-left at (x, y)."""
    # hair / cap
    if cap:
        c.rect(x + 3, y, 6, 2, BRICK)
        c.rect(x + 8, y + 1, 2, 1, BRICK)
    else:
        c.rect(x + 3, y, 5, 2, INK)
    c.rect(x + 3, y + 2, 5, 4, SKIN)
    c.px(x + 4, y + 3, INK)
    c.px(x + 6, y + 3, INK)
    c.rect(x + 2, y + 6, 7, 8, shirt)
    # arms
    if arm == "down":
        c.rect(x + 1, y + 7, 1, 6, shirt)
        c.px(x + 1, y + 13, SKIN)
        c.rect(x + 9, y + 7, 1, 6, shirt)
        c.px(x + 9, y + 13, SKIN)
    elif arm == "phone":  # right arm up in front holding phone
        c.rect(x + 1, y + 7, 1, 6, shirt)
        c.px(x + 1, y + 13, SKIN)
        c.rect(x + 9, y + 7, 2, 2, shirt)
        c.rect(x + 10, y + 5, 1, 2, SKIN)
        c.rect(x + 10, y + 1, 3, 5, INK)
        c.rect(x + 11, y + 2, 1, 3, ROSE, outline=False)
    elif arm == "push":  # both arms forward
        c.rect(x + 9, y + 8, 3, 2, shirt)
        c.px(x + 12, y + 9, SKIN)
        c.rect(x + 1, y + 7, 1, 5, shirt)
    # legs
    if walk:
        c.rect(x + 2, y + 14, 2, 5, PANTS)
        c.rect(x + 1, y + 19, 3, 1, INK)
        c.rect(x + 7, y + 14, 2, 5, PANTS)
        c.rect(x + 7, y + 19, 3, 1, INK)
    else:
        c.rect(x + 3, y + 14, 2, 5, PANTS)
        c.rect(x + 6, y + 14, 2, 5, PANTS)
        c.rect(x + 3, y + 19, 2, 1, INK)
        c.rect(x + 6, y + 19, 2, 1, INK)


def bottle(c, x, y):
    """7 wide x 14 tall Coke-style bottle."""
    c.rect(x + 2, y, 3, 1, BRICK)
    c.rect(x + 2, y + 1, 3, 3, RED)
    c.rect(x + 1, y + 4, 5, 10, RED)
    c.rect(x + 1, y + 7, 5, 2, WHITE)
    c.px(x + 2, y + 5, ROSE, outline=False)
    c.px(x + 2, y + 10, ROSE, outline=False)


def machine(c, x, y, w=16, h=28):
    c.rect(x, y, w, h, RED)
    c.rect(x + 2, y + 2, w - 7, h - 12, WHITE)
    for r in range(3):
        for k in range((w - 9) // 3 + 1):
            bx = x + 3 + k * 3
            by = y + 4 + r * 5
            if bx + 1 < x + w - 5:
                c.rect(bx, by, 1, 3, BRICK, outline=False)
                c.px(bx, by - 1, ROSE, outline=False)
    c.rect(x + w - 4, y + 3, 2, 2, SILV)
    c.rect(x + w - 4, y + 7, 2, 1, INK)
    c.rect(x + w - 4, y + 9, 2, 2, GOLD)
    c.rect(x + 2, y + h - 7, w - 7, 3, INK)
    c.rect(x + 1, y + h, w - 2, 1, INK)


def ground(c, y=46, x0=2, x1=58):
    for x in range(x0, x1, 2):
        c.rect(x, y, 1, 1, GREY, outline=False)


def sparkle(c, x, y, col=GOLD):
    c.px(x, y, col, outline=False)
    c.px(x - 1, y, col, outline=False)
    c.px(x + 1, y, col, outline=False)
    c.px(x, y - 1, col, outline=False)
    c.px(x, y + 1, col, outline=False)


def stamp(c, x, y, filled=True):
    c.rect(x, y, 3, 3, RED if filled else PINK)


# ① walking collects stamps
def p1():
    c = C()
    ground(c)
    person(c, 10, 24, walk=True, arm="phone")
    for i, fx in enumerate((4, 1)):
        c.rect(fx, 44 - i, 2, 1, ROSE, outline=False)
    # floating stamp bubble
    c.rect(30, 10, 20, 13, WHITE)
    c.text("+1", 33, 14, RED)
    stamp(c, 42, 14)
    c.rect(32, 23, 2, 2, WHITE)
    c.rect(30, 25, 2, 1, WHITE)
    sparkle(c, 54, 8)
    sparkle(c, 27, 6, ROSE)
    return c


# ② 15 stamps -> 1 bottle
def p2():
    c = C()
    ground(c)
    c.rect(6, 6, 22, 38, INK)
    c.rect(8, 9, 18, 31, WHITE)
    c.text("15", 13, 11, BRICK)
    for r in range(5):
        for k in range(3):
            stamp(c, 10 + k * 5, 18 + r * 4)
    c.rect(15, 41, 4, 1, GREY, outline=False)
    # arrow
    c.rect(31, 24, 7, 2, BRICK)
    c.rect(37, 22, 1, 6, BRICK)
    c.rect(38, 23, 1, 4, BRICK)
    c.rect(39, 24, 1, 2, BRICK)
    bottle(c, 44, 18)
    sparkle(c, 54, 14)
    sparkle(c, 42, 12, ROSE)
    return c


# ③ campaigns / Pass pull back to the machine
def p3():
    c = C()
    ground(c)
    person(c, 6, 25, arm="phone")
    machine(c, 36, 17, w=17, h=29)
    # PASS ticket
    c.rect(4, 6, 21, 9, GOLD)
    c.text("PASS", 6, 8, INK)
    c.px(4, 10, (0, 0, 0, 0))
    # dotted path phone -> machine
    for x in range(21, 34, 3):
        c.px(x, 23 - (x - 21) // 4, ROSE, outline=False)
    # heart
    for (hx, hy) in ((44, 6), (45, 5), (46, 6), (47, 5), (48, 6),
                     (44, 7), (45, 7), (46, 7), (47, 7), (48, 7),
                     (45, 8), (46, 8), (47, 8), (46, 9)):
        c.px(hx, hy, RED)
    return c


# ④ machine sends sales data
def p4():
    c = C()
    ground(c)
    machine(c, 4, 17, w=17, h=29)
    # signal arcs
    for i, r in enumerate((3, 6, 9)):
        for t in range(r + 1):
            c.px(24 + t, 15 - r + t // 2 - i, GREY, outline=False)
    # cloud
    c.rect(34, 8, 20, 12, WHITE)
    c.rect(37, 5, 8, 3, WHITE)
    c.rect(45, 6, 6, 2, WHITE)
    c.rect(32, 12, 2, 7, WHITE)
    c.rect(54, 11, 2, 8, WHITE)
    for k, hgt in enumerate((3, 5, 4, 8)):
        c.rect(37 + k * 4, 18 - hgt, 2, hgt, RED if k == 3 else ROSE, outline=False)
    # data packets
    c.rect(28, 28, 3, 3, GOLD)
    c.rect(34, 23, 3, 3, GOLD)
    return c


# ⑤ AI allocates stock and plans the route
def p5():
    c = C()
    c.rect(3, 12, 54, 34, PINK)
    for x in range(3, 57, 9):
        c.rect(x, 12, 1, 34, WHITE, outline=False)
    for y in range(12, 46, 8):
        c.rect(3, y, 54, 1, WHITE, outline=False)
    pins = [(9, 38), (22, 24), (36, 34), (50, 20)]
    for (a, b) in zip(pins, pins[1:]):
        (x0, y0), (x1, y1) = a, b
        n = max(abs(x1 - x0), abs(y1 - y0))
        for t in range(0, n, 2):
            c.px(x0 + (x1 - x0) * t // n, y0 + (y1 - y0) * t // n, BRICK, outline=False)
    for i, (x, y) in enumerate(pins):
        col = RED if i == len(pins) - 1 else INK
        c.rect(x - 1, y - 4, 3, 3, col)
        c.px(x, y - 1, col)
    # AI chip
    c.rect(40, 2, 15, 11, INK)
    c.rect(42, 4, 11, 7, RED, outline=False)
    c.text("AI", 44, 5, WHITE)
    for k in range(3):
        c.px(39, 4 + k * 3, GREY, outline=False)
        c.px(55, 4 + k * 3, GREY, outline=False)
    return c


# ⑥ bottler staff restock
def p6():
    c = C()
    ground(c)
    person(c, 4, 26, shirt=GREY, arm="push", cap=True)
    # hand truck with boxes
    c.rect(17, 24, 1, 22, INK)
    c.rect(17, 45, 10, 1, INK)
    c.rect(18, 46, 2, 2, INK)
    for k, col in enumerate((GOLD, PINK, GOLD)):
        c.rect(19, 37 - k * 7, 9, 7, col)
        c.rect(23, 37 - k * 7, 1, 2, BRICK, outline=False)
    machine(c, 38, 17, w=17, h=29)
    sparkle(c, 33, 10)
    return c


if __name__ == "__main__":
    import os
    d = os.path.dirname(os.path.abspath(__file__))
    for i, f in enumerate((p1, p2, p3, p4, p5, p6), 1):
        f().save(os.path.join(d, f"px_{i}.png"))
