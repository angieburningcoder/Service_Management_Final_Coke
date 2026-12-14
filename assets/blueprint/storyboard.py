"""C 服務藍圖 storyboard 六格插圖（透明 PNG 300x250）。配色：墨 #3A3334、霧紅 #B04A4F、淡粉 #F6E9E6、玫瑰 #D9A3A3、銀 #D6D7DC。
Usage: python3 storyboard.py OUTDIR"""
import sys, math
from PIL import Image, ImageDraw, ImageFont
S = 4; W, H = 300, 250
INK=(58,51,52,255); RED=(176,74,79,255); PINK=(246,233,230,255); ROSE=(217,163,163,255); SIL=(214,215,220,255); WH=(255,255,255,255)
LW = 7
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def f(sz): return ImageFont.truetype(FONT, int(sz*S), index=3)
def new():
    im = Image.new("RGBA", (W*S, H*S)); return im, ImageDraw.Draw(im)
def ln(d, pts, c=INK, w=LW):
    pts=[(x*S,y*S) for x,y in pts]; d.line(pts, fill=c, width=int(w*S), joint="curve"); r=w*S/2
    for x,y in (pts[0],pts[-1]): d.ellipse([x-r,y-r,x+r,y+r], fill=c)
def rr(d, b, r, fill, out=INK, w=5): d.rounded_rectangle([v*S for v in b], radius=r*S, fill=fill, outline=out, width=int(w*S))
def circ(d, cx, cy, r, fill=WH, out=INK, w=LW): d.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S], fill=fill, outline=out, width=int(w*S) if out else 0)
def txt(d, x, y, t, sz, c=INK): d.text((x*S,y*S), t, font=f(sz), fill=c, anchor="mm")
def ground(d, x0=20, x1=280, y=235): ln(d, [(x0,y),(x1,y)], ROSE, 5)
def figure(d, hx, hy, r=22, legs="walk"):
    circ(d, hx, hy, r); ln(d, [(hx, hy+r), (hx+4, hy+r+80)])
    by = hy+r+80
    if legs=="walk": ln(d, [(hx+4,by),(hx-32,232)]); ln(d, [(hx+4,by),(hx+38,by+40),(hx+42,232)])
    else: ln(d, [(hx+4,by),(hx-18,232)]); ln(d, [(hx+4,by),(hx+24,232)])
    return hy+r+22
def phone(d, x, y, w=40, h=64):
    rr(d, (x,y,x+w,y+h), 7, INK, INK, 3); rr(d, (x+5,y+7,x+w-5,y+h-9), 3, PINK, PINK, 1)
def bottle(d, cx, cy, k=1.0, c=RED):
    d.rounded_rectangle([(cx-9*k)*S,(cy-6*k)*S,(cx+9*k)*S,(cy+30*k)*S], radius=int(5*k*S), fill=c)
    d.rectangle([(cx-4*k)*S,(cy-20*k)*S,(cx+4*k)*S,(cy-4*k)*S], fill=c)
    d.rectangle([(cx-9*k)*S,(cy+6*k)*S,(cx+9*k)*S,(cy+13*k)*S], fill=WH)
def machine(d, x, y, w=96, h=150):
    rr(d, (x,y,x+w,y+h), 10, PINK, INK, 6); rr(d, (x+12,y+14,x+w-12,y+74), 6, WH, INK, 4)
    for i in range(3):
        for j in range(2): bottle(d, x+26+i*22, y+28+j*28, 0.45)
    rr(d, (x+18,y+h-36,x+w-18,y+h-16), 4, INK, INK, 2)

def s1():
    im,d=new(); ground(d)
    ay = figure(d, 120, 48)
    ln(d, [(124,ay),(84,ay+55)]); ln(d, [(124,ay-4),(168,ay+12),(188,ay-14)])
    phone(d, 180, 46)
    for (px,py) in [(192,64),(208,64),(192,82)]: circ(d, px, py, 6, RED, None)
    circ(d, 208, 82, 6, WH, RED, 2)
    for x,y in [(48,224),(70,230)]: d.ellipse([(x-9)*S,(y-5)*S,(x+9)*S,(y+5)*S], fill=ROSE)
    return im
def s2():
    im,d=new()
    rr(d, (70,14,190,236), 16, INK, INK, 4); rr(d, (80,34,180,214), 8, PINK, PINK, 1)
    for r in range(5):
        for c in range(3):
            cx, cy = 102+c*28, 52+r*30
            if r==4 and c==2: circ(d, cx, cy, 11, WH, RED, 3); continue
            circ(d, cx, cy, 10, RED, None)
    ln(d, [(196,122),(226,122)], RED, 6); ln(d, [(216,110),(228,122),(216,134)], RED, 6)
    bottle(d, 256, 108, 1.4)
    return im
def s3():
    im,d=new(); ground(d)
    machine(d, 176, 82)
    ay = figure(d, 92, 54, legs="stand")
    ln(d, [(96,ay),(66,ay+52)]); ln(d, [(96,ay-4),(136,ay+4),(152,ay-18)])
    phone(d, 144, 50, 34, 54)
    rr(d, (18,6,112,40), 17, RED, RED, 1); txt(d, 65, 22, "Pass", 20, WH)
    return im
def s4():
    im,d=new(); ground(d)
    machine(d, 40, 82)
    for i,r in enumerate([22,38,54]):
        d.arc([(150-r)*S,(96-r)*S,(150+r)*S,(96+r)*S], 300, 60, fill=RED, width=6*S)
    circ(d, 150, 96, 6, RED, None)
    # cloud
    for cx,cy,r in [(228,80,26),(256,88,22),(206,92,20),(238,100,24)]: circ(d, cx, cy, r, WH, None)
    for cx,cy,r in [(228,80,26),(256,88,22),(206,92,20),(238,100,24)]:
        d.arc([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S], 0, 360, fill=INK, width=5*S)
    for cx,cy,r in [(228,80,21),(256,88,17),(206,92,15),(238,100,19)]: circ(d, cx, cy, r, WH, None)
    for i,h in enumerate([14,24,34]): d.rectangle([(216+i*14)*S,(104-h)*S,(226+i*14)*S,104*S], fill=RED)
    return im
def s5():
    im,d=new()
    rr(d, (20,30,230,230), 16, PINK, INK, 5)
    for x in (90,160): ln(d, [(x,36),(x,224)], WH, 5)
    for y in (100,164): ln(d, [(26,y),(224,y)], WH, 5)
    route=[(50,200),(90,164),(150,170),(160,100),(205,70)]
    ln(d, route, RED, 6)
    for x,y in [(50,200),(150,170),(205,70)]:
        circ(d, x, y-12, 12, RED, INK, 3); circ(d, x, y-12, 4, WH, None)
    rr(d, (214,8,292,78), 10, INK, INK, 3); txt(d, 253, 43, "AI", 26, WH)
    for i in range(3):
        ln(d, [(226+i*26,0+4),(226+i*26,8)], INK, 4); ln(d, [(226+i*26,78),(226+i*26,86)], INK, 4)
    return im
def s6():
    im,d=new(); ground(d)
    ay = figure(d, 70, 50, legs="walk")
    ln(d, [(74,ay+6),(126,ay+20)]); ln(d, [(74,ay+14),(126,ay+34)])
    ln(d, [(128,ay-6),(134,224),(236,224)], INK, 6)
    for cx in (152,220): circ(d, cx, 230, 11, WH, INK, 5)
    rr(d, (142,156,232,220), 6, PINK); rr(d, (150,98,226,156), 6, PINK)
    bottle(d, 188, 116, 0.8)
    ln(d, [(187,158),(187,176)], RED, 5)
    return im
out=sys.argv[1]
for i,fn in enumerate([s1,s2,s3,s4,s5,s6],1):
    fn().resize((W,H), Image.LANCZOS).save(f"{out}/sb_{i}.png")
