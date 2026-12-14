"""C 服務藍圖 storyboard 火柴人（透明 PNG，400x500）。配色同可樂簡報：墨 #3A3334、霧紅 #B04A4F、淡粉 #F6E9E6。
Usage: python3 draw.py OUTDIR"""
import sys
from PIL import Image, ImageDraw
S = 4; W, H = 400, 500
INK = (58, 51, 52, 255); RED = (176, 74, 79, 255); PINK = (246, 233, 230, 255); ROSE = (217, 163, 163, 255); WH = (255, 255, 255, 255)
LW = 10; GROUND = 470

def ln(d, pts, c=INK, w=LW):
    pts = [(x*S, y*S) for x, y in pts]
    d.line(pts, fill=c, width=int(w*S), joint="curve")
    r = w*S/2
    for x, y in (pts[0], pts[-1]): d.ellipse([x-r, y-r, x+r, y+r], fill=c)

def head(d, cx, cy, r=34):
    d.ellipse([(cx-r)*S, (cy-r)*S, (cx+r)*S, (cy+r)*S], fill=WH, outline=INK, width=LW*S)

def rr(d, box, r, fill, outline=INK, w=6):
    d.rounded_rectangle([v*S for v in box], radius=r*S, fill=fill, outline=outline, width=int(w*S))

def ground(d, x0=40, x1=360):
    ln(d, [(x0, GROUND), (x1, GROUND)], ROSE, 7)

def walker():
    im = Image.new("RGBA", (W*S, H*S)); d = ImageDraw.Draw(im); ground(d)
    hx, hy = 175, 150
    head(d, hx, hy)
    ln(d, [(hx, hy+34), (hx+8, 330)])                       # body
    ln(d, [(hx+8, 330), (hx-50, GROUND-6)])                  # back leg
    ln(d, [(hx+8, 330), (hx+70, 400), (hx+80, GROUND-6)])    # front leg
    ln(d, [(hx+3, 230), (hx-55, 300)])                       # back arm
    ln(d, [(hx+3, 225), (hx+70, 250), (hx+105, 215)])        # phone arm
    rr(d, (hx+92, 150, hx+150, 240), 10, INK, INK, 4)        # phone
    rr(d, (hx+100, 162, hx+142, 222), 5, PINK, PINK, 1)
    for i, (px, py) in enumerate([(hx+112, 180), (hx+130, 180), (hx+112, 202), (hx+130, 202)]):
        d.ellipse([(px-7)*S, (py-7)*S, (px+7)*S, (py+7)*S], fill=RED if i < 3 else WH, outline=RED, width=2*S)
    for k, (x, y) in enumerate([(hx-115, 445), (hx-75, 455)]):   # footsteps
        d.ellipse([(x-11)*S, (y-6)*S, (x+11)*S, (y+6)*S], fill=ROSE)
    return im

def restocker():
    im = Image.new("RGBA", (W*S, H*S)); d = ImageDraw.Draw(im); ground(d)
    hx, hy = 105, 160
    head(d, hx, hy)
    ln(d, [(hx, hy+34), (hx+22, 330)])
    ln(d, [(hx+22, 330), (hx-25, GROUND-6)])
    ln(d, [(hx+22, 330), (hx+60, 400), (hx+52, GROUND-6)])
    ln(d, [(hx+8, 235), (hx+90, 265)]); ln(d, [(hx+5, 245), (hx+90, 285)])   # arms to handle
    ln(d, [(hx+95, 215), (hx+105, 445), (hx+250, 445)], INK, 9)              # hand truck
    for cx in (hx+130, hx+225):
        d.ellipse([(cx-18)*S, (450)*S, (cx+18)*S, (486)*S], fill=WH, outline=INK, width=6*S)
    rr(d, (hx+112, 335, hx+240, 440), 8, PINK)                                # boxes
    rr(d, (hx+122, 245, hx+230, 335), 8, PINK)
    for (x0, y0, x1, y1) in [(hx+112, 335, hx+240, 440)]:
        ln(d, [((x0+x1)/2, y0+4), ((x0+x1)/2, y0+30)], RED, 7)
    # bottle icon on top box
    bx, by = hx+176, 290
    d.rounded_rectangle([(bx-10)*S, (by-8)*S, (bx+10)*S, (by+30)*S], radius=5*S, fill=RED)
    d.rectangle([(bx-5)*S, (by-22)*S, (bx+5)*S, (by-6)*S], fill=RED)
    d.rectangle([(bx-10)*S, (by+6)*S, (bx+10)*S, (by+13)*S], fill=WH)
    return im

out = sys.argv[1]
for name, fn in [("c_walker", walker), ("c_restocker", restocker)]:
    fn().resize((W, H), Image.LANCZOS).save(f"{out}/{name}.png")
