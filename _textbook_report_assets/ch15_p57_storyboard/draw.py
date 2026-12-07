"""p57 storyboard: Coca-Cola hug machine (Singapore). 4 transparent PNG panels.
Style matches the deck: navy stick figures, white machine with navy outline, red accents.
Usage: python3 draw.py OUTDIR"""
import math
import sys
from PIL import Image, ImageDraw, ImageFont

S = 4                       # supersample
W, H = 800, 600
N = (30, 35, 80, 255)       # navy   #1e2350
P = (61, 79, 165, 255)      # accent #3d4fa5
L = (230, 231, 244, 255)    # lavender #e6e7f4
G = (200, 203, 225, 255)    # ground
R = (217, 83, 79, 255)      # red    #d9534f
WH = (255, 255, 255, 255)
LW = 9
CJK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
GROUND = 560


def font(size):
    return ImageFont.truetype(CJK, int(size * S), index=3)   # Noto Sans CJK TC Bold


def sc(*v):
    return [x * S for x in v]


def line(d, pts, c=N, w=LW):
    pts = [(x * S, y * S) for x, y in pts]
    d.line(pts, fill=c, width=int(w * S), joint="curve")
    r = w * S / 2
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - r, y - r, x + r, y + r], fill=c)


def dot(d, x, y, r, c=N):
    d.ellipse(sc(x - r, y - r, x + r, y + r), fill=c)


def circle(d, cx, cy, r, fill=WH, c=N, w=LW):
    d.ellipse(sc(cx - r, cy - r, cx + r, cy + r), fill=fill, outline=c, width=int(w * S))


def heart(d, cx, cy, size, c=R):
    pts = []
    for i in range(160):
        t = 2 * math.pi * i / 160
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append(((cx + x * size / 32) * S, (cy + y * size / 32 + size * 0.05) * S))
    d.polygon(pts, fill=c)


def text(d, x, y, t, size, c=N, anchor="mm"):
    d.text((x * S, y * S), t, font=font(size), fill=c, anchor=anchor)


def bubble(d, x, y, t, size=34, tail=(0, 1), c=N):
    """Speech bubble centred at (x,y); tail direction (dx,dy) unit-ish."""
    f = font(size)
    l, tp, r, b = d.textbbox((0, 0), t, font=f)
    tw, th = (r - l) / S, (b - tp) / S
    pw, ph = tw / 2 + 26, th / 2 + 18
    tx, ty = tail
    base = (x + tx * pw * 0.35, y + ty * ph * 0.6)
    tip = (x + tx * (pw + 22) - 10, y + ty * (ph + 30))
    d.polygon([((base[0] - 16) * S, base[1] * S), ((base[0] + 16) * S, base[1] * S), (tip[0] * S, tip[1] * S)],
              fill=WH, outline=c, width=int(6 * S))
    d.rounded_rectangle(sc(x - pw, y - ph, x + pw, y + ph), radius=int(ph * S), fill=WH, outline=c, width=int(6 * S))
    # re-cover the tail seam
    d.polygon([((base[0] - 12) * S, (base[1] - 8) * S), ((base[0] + 12) * S, (base[1] - 8) * S),
               ((tip[0]) * S, (tip[1] - 6) * S)], fill=WH)
    text(d, x, y - 2, t, size, c)


def ground(d):
    line(d, [(30, GROUND), (770, GROUND)], G, 8)


def mini_bottle(d, cx, cy, k=1.0):
    d.rounded_rectangle(sc(cx - 9 * k, cy - 8 * k, cx + 9 * k, cy + 26 * k), radius=int(5 * k * S), fill=R)
    d.polygon([((cx - 9 * k) * S, (cy - 4 * k) * S), ((cx - 4 * k) * S, (cy - 18 * k) * S),
               ((cx + 4 * k) * S, (cy - 18 * k) * S), ((cx + 9 * k) * S, (cy - 4 * k) * S)], fill=R)
    d.rectangle(sc(cx - 4 * k, cy - 26 * k, cx + 4 * k, cy - 16 * k), fill=R)
    d.rectangle(sc(cx - 9 * k, cy + 4 * k, cx + 9 * k, cy + 11 * k), fill=WH)


def machine(d, x, w=250, h=400, nocoin=True):
    """Vending machine standing on ground, left edge x. Returns (x, y, w, h)."""
    y = GROUND - h
    d.rounded_rectangle(sc(x, y, x + w, y + h), radius=22 * S, fill=WH, outline=N, width=LW * S)
    d.rounded_rectangle(sc(x + 16, y + 16, x + w - 16, y + 72), radius=12 * S, fill=R)
    text(d, x + w / 2, y + 43, "Free Hug", 30, WH)
    # display window with bottles
    wx0, wy0, wx1, wy1 = x + 26, y + 90, x + w - 26, y + 240
    d.rounded_rectangle(sc(wx0, wy0, wx1, wy1), radius=10 * S, fill=L, outline=N, width=6 * S)
    cols = 4
    for row in range(2):
        for i in range(cols):
            cx = wx0 + (wx1 - wx0) * (i + 0.5) / cols
            cy = wy0 + 42 + row * 66
            mini_bottle(d, cx, cy, 1.0)
        line(d, [(wx0 + 8, wy0 + 72 + row * 66), (wx1 - 8, wy0 + 72 + row * 66)], N, 4)
    # heart sticker "抱我"
    if h >= 380:
        heart(d, x + w / 2, y + h - 122, 54)
        text(d, x + w / 2, y + h - 124, "抱我", 17, WH)
    # coin slot crossed out (no money needed)
    if nocoin:
        cx, cy = x + w - 34, y + h - 120
        d.rounded_rectangle(sc(cx - 14, cy - 22, cx + 14, cy + 22), radius=5 * S, fill=WH, outline=N, width=4 * S)
        line(d, [(cx, cy - 12), (cx, cy + 12)], N, 4)
        line(d, [(cx - 18, cy - 24), (cx + 18, cy + 24)], R, 5)
    # dispenser
    d.rounded_rectangle(sc(x + 36, y + h - 82, x + w - 36, y + h - 28), radius=10 * S, fill=N)
    return x, y, w, h


def bottle_img(k=1.0, angle=0):
    sk = S * k
    b = Image.new("RGBA", (int(80 * sk), int(200 * sk)), (0, 0, 0, 0))
    bd = ImageDraw.Draw(b)
    bd.rounded_rectangle([12 * sk, 70 * sk, 68 * sk, 196 * sk], radius=int(18 * sk), fill=R, outline=N, width=int(6 * sk))
    bd.polygon([(14 * sk, 80 * sk), (28 * sk, 30 * sk), (52 * sk, 30 * sk), (66 * sk, 80 * sk)], fill=R)
    bd.rectangle([27 * sk, 8 * sk, 53 * sk, 32 * sk], fill=R)
    bd.rectangle([25 * sk, 2 * sk, 55 * sk, 12 * sk], fill=N)
    bd.rectangle([14 * sk, 112 * sk, 66 * sk, 140 * sk], fill=WH)
    if angle:
        b = b.rotate(angle, expand=True, resample=Image.BICUBIC)
    return b


def paste_bottle(im, cx, cy, k=1.0, angle=0):
    b = bottle_img(k, angle)
    im.alpha_composite(b, (int(cx * S - b.width / 2), int(cy * S - b.height / 2)))


def sparkle(d, cx, cy, r, c=P):
    pts=[]
    for i in range(8):
        rr = r if i % 2 == 0 else r * 0.3
        a = math.pi / 4 * i - math.pi / 2
        pts.append(((cx + rr * math.cos(a)) * S, (cy + rr * math.sin(a)) * S))
    d.polygon(pts, fill=c)


def head(d, x, y, face, r=34, look=0):
    circle(d, x, y, r)
    ex = 12
    if face == "curious":
        for dx in (-ex, ex):
            dot(d, x + dx + look, y - 6, 4.5)
        d.ellipse(sc(x - 6 + look, y + 9, x + 6 + look, y + 21), outline=N, width=4 * S)
    elif face == "happy":
        for dx in (-ex, ex):
            d.arc(sc(x + dx - 8 + look, y - 14, x + dx + 8 + look, y + 2), 200, 340, fill=N, width=5 * S)
        d.chord(sc(x - 14 + look, y + 2, x + 14 + look, y + 24), 0, 180, fill=N)
    elif face == "content":   # eyes closed, soft smile
        for dx in (-ex, ex):
            d.arc(sc(x + dx - 8 + look, y - 10, x + dx + 8 + look, y + 4), 20, 160, fill=N, width=5 * S)
        d.arc(sc(x - 12 + look, y + 2, x + 12 + look, y + 20), 20, 160, fill=N, width=5 * S)
        # blush
        d.ellipse(sc(x + 14 + look, y + 4, x + 26 + look, y + 12), fill=(217, 83, 79, 120))


# ---------- 1. 場景：路人看到免費販賣機 ----------
def panel1():
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ground(d)
    machine(d, 480)
    # walking figure, pointing at machine
    x, y = 220, 260
    neck, hip = y + 34, y + 160
    line(d, [(x, neck), (x, hip)])
    line(d, [(x, hip), (x - 55, GROUND - 4)])
    line(d, [(x, hip), (x + 28, hip + 52), (x + 44, GROUND - 4)])
    line(d, [(x, neck + 28), (x - 40, neck + 95)])
    line(d, [(x, neck + 28), (x + 60, neck + 20), (x + 112, neck + 2)])   # pointing arm
    head(d, x, y, "curious", look=6)
    bubble(d, 250, 120, "免費的？", 34, tail=(0, 1))
    return im


# ---------- 2. 互動：張開雙手抱住機器 ----------
def panel2():
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ground(d)
    mx, my, mw, mh = machine(d, 360)
    # figure leaning into machine's left side
    hx, hy = 345, 250
    neck = (hx - 6, hy + 34)
    hip = (hx - 34, hy + 165)
    line(d, [neck, hip])
    line(d, [hip, (hip[0] - 40, GROUND - 4)])
    line(d, [hip, (hip[0] + 10, GROUND - 4)])
    sh = (neck[0] - 4, neck[1] + 26)
    # both arms wrap across the machine front
    line(d, [sh, (mx + 60, sh[1] - 18), (mx + 150, sh[1] - 4), (mx + 170, sh[1] + 16)])
    line(d, [(sh[0] - 6, sh[1] + 30), (mx + 50, sh[1] + 52), (mx + 140, sh[1] + 70), (mx + 158, sh[1] + 92)])
    dot(d, mx + 172, sh[1] + 20, 9)
    dot(d, mx + 160, sh[1] + 96, 9)
    head(d, hx, hy, "content", look=4)
    # squeeze marks on far side
    for i, dy in enumerate((-30, 0, 30)):
        line(d, [(mx + mw + 18, my + 200 + dy), (mx + mw + 42 + (i == 1) * 10, my + 200 + dy)], P, 6)
    heart(d, 270, 190, 36); heart(d, 225, 235, 24); heart(d, 300, 140, 20)
    bubble(d, 190, 95, "抱一下～", 32, tail=(0, 1))
    return im


# ---------- 3. 結果：咚！掉出一瓶可樂 ----------
def panel3():
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ground(d)
    mx, my, mw, mh = machine(d, 420)
    # bottle sliding out of the dispenser
    slot_y = my + mh - 55
    for i, dy in enumerate((-18, 0, 18)):
        line(d, [(mx + 6 - 26, slot_y + dy), (mx + 6 - 60 + i * 8, slot_y + dy)], P, 6)
    # figure crouching, reaching for the bottle, happy
    x, y = 215, 300
    neck, hip = (x + 8, y + 34), (x - 10, y + 140)
    line(d, [neck, hip])
    line(d, [hip, (hip[0] + 55, hip[1] + 40), (hip[0] + 45, GROUND - 4)])   # bent knee
    line(d, [hip, (hip[0] - 40, hip[1] + 50), (hip[0] - 50, GROUND - 4)])
    sh = (neck[0] + 2, neck[1] + 26)
    line(d, [sh, (sh[0] - 40, sh[1] + 62)])
    line(d, [sh, (sh[0] + 75, sh[1] + 60), (sh[0] + 150, sh[1] + 120)])     # reaching arm
    head(d, x, y, "happy", look=6)
    # burst "咚！"
    cx, cy = mx - 60, slot_y - 175
    pts = []
    for i in range(24):
        r = 80 if i % 2 == 0 else 56
        a = math.pi * 2 * i / 24
        pts.append(((cx + r * math.cos(a)) * S, (cy + r * 0.8 * math.sin(a)) * S))
    d.polygon(pts, fill=WH, outline=R, width=6 * S)
    text(d, cx, cy - 2, "咚！", 48, R)
    paste_bottle(im, mx + 20, slot_y + 2, 0.55, angle=80)
    d = ImageDraw.Draw(im)
    sparkle(d, 120, 200, 26); sparkle(d, 160, 150, 16); sparkle(d, 340, 230, 20)
    return im


# ---------- 4. 擴散：自拍、上傳，按讚一直跳 ----------
def panel4():
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ground(d)
    machine(d, 40, w=200, h=330, nocoin=False)
    # figure holding a bottle, selfie with machine behind
    x, y = 330, 250
    neck, hip = (x, y + 34), (x, y + 160)
    line(d, [neck, hip])
    line(d, [hip, (x - 36, GROUND - 4)]); line(d, [hip, (x + 36, GROUND - 4)])
    sh = (x, neck[1] + 28)
    line(d, [sh, (x + 60, sh[1] - 30), (x + 108, sh[1] - 92)])            # selfie arm up
    line(d, [sh, (x - 45, sh[1] + 45), (x - 62, sh[1] + 95)])             # hand holding bottle
    head(d, x, y, "happy", look=8)
    # V sign-ish sparkle
    # phone
    px, py = x + 120, sh[1] - 128
    d.rounded_rectangle(sc(px - 34, py - 60, px + 34, py + 60), radius=12 * S, fill=WH, outline=N, width=7 * S)
    d.rounded_rectangle(sc(px - 24, py - 46, px + 24, py + 40), radius=6 * S, fill=L)
    heart(d, px, py - 4, 30)
    # upload arrow
    line(d, [(px + 70, py + 10), (px + 70, py - 60)], P, 8)
    line(d, [(px + 50, py - 38), (px + 70, py - 62), (px + 90, py - 38)], P, 8)
    d2 = ImageDraw.Draw(im)
    paste_bottle(im, x - 66, sh[1] + 92, 0.45, angle=-10)
    d = ImageDraw.Draw(im)
    # notification bubbles rising
    for i, (bx, by, t) in enumerate([(655, 470, "+10"), (640, 370, "+100"), (660, 265, "+1K"), (645, 160, "+1萬")]):
        d.rounded_rectangle(sc(bx - 78, by - 34, bx + 78, by + 34), radius=34 * S, fill=WH, outline=N, width=6 * S)
        heart(d, bx - 40, by, 30)
        text(d, bx + 18, by - 2, t, 28, N)
    line(d, [(745, 470), (745, 150)], G, 6)
    line(d, [(732, 168), (745, 148), (758, 168)], G, 6)
    return im


def save(im, path):
    im.resize((W, H), Image.LANCZOS).save(path)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for i, fn in enumerate((panel1, panel2, panel3, panel4), 1):
        save(fn(), f"{out}/p57_storyboard_{i}.png")
    print("ok")
