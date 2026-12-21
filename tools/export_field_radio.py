"""Reproduce the finite cover from the approved master. Requires Pillow 10+.
Run: python tools/export_field_radio.py (from any directory).
Geometry is authored in the master 2172 × 724 coordinate space.
"""
from pathlib import Path
from math import hypot
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / 'assets/field-radio.png'
SIZE = (1086, 362)
ORANGE, MINT, IVORY, PETROL = '#ff641d', '#80e4bb', '#fff6d7', '#041d20'
# Existing external dashed route, stopping at the failed illustrated relay.
INBOUND = [(458,724),(480,694),(535,666),(579,654),(624,649),(654,634),(689,604),(737,583),(781,571),(815,558),(847,533),(872,494),(909,458)]
# Alternate hugs the contour below that relay; the device masks the hidden middle.
BRANCH = [(689,604),(743,614),(794,596),(850,575),(904,547),(947,507),(985,479),(1035,472)]
# Visible OLED route, aligned to the actual illustrated screen.
OLED = [(1327,350),(1360,347),(1395,341),(1426,337),(1443,325),(1461,304),(1481,301),(1506,305),(1528,296),(1544,277),(1563,262)]

def part(points, fraction):
    lengths = [hypot(b[0]-a[0], b[1]-a[1]) for a,b in zip(points, points[1:])]
    remaining = sum(lengths)*max(0,min(1,fraction)); out=[points[0]]
    for a,b,length in zip(points,points[1:],lengths):
        if remaining >= length: out.append(b); remaining-=length
        else:
            out.append((a[0]+(b[0]-a[0])*remaining/length,a[1]+(b[1]-a[1])*remaining/length)); break
    return out

def line(draw, points, color, width=5):
    if len(points)>1: draw.line(points,fill=color,width=width,joint='curve')

def dot(draw,point,r,color):
    x,y=point;draw.ellipse((x-r,y-r,x+r,y+r),fill=color)

base=Image.open(MASTER).convert('RGB')
# A single palette keeps all lettering and the artwork stable between frames.
palette=base.resize(SIZE,Image.Resampling.LANCZOS).quantize(colors=248)
pal=palette.getpalette(); pal[248*3:252*3]=[255,100,29,128,228,187,255,246,215,4,29,32];palette.putpalette(pal)
frames=[]
for n in range(48):
    t=n/10; im=base.copy(); d=ImageDraw.Draw(im)
    if .1 <= t < 1.5:
        path=part(INBOUND,(t-.1)/1.4);line(d,path,IVORY,5);dot(d,path[-1],8,IVORY)
    if t>=1.5:
        # One quiet relay loss, held without flashing.
        dot(d,(909,458),17,PETROL)
        d.ellipse((892,441,926,475),outline=ORANGE,width=4)
        d.line((900,449,918,467),fill=ORANGE,width=4);d.line((900,467,918,449),fill=ORANGE,width=4)
    if 2.2<=t:
        branch=part(BRANCH,(t-2.2)/.7);line(d,branch,MINT,5)
        if t<2.9: dot(d,branch[-1],7,IVORY)
    if 2.9<=t:
        path=part(OLED,(t-2.9)/1.1);line(d,path,MINT,5)
        if t<4: dot(d,path[-1],7,IVORY)
    if t>=4:
        dot(d,(1563,262),10,MINT)
        d.line((1531,238,1540,246,1556,226),fill=MINT,width=4)
    im=im.resize(SIZE,Image.Resampling.LANCZOS).quantize(palette=palette,dither=Image.Dither.NONE)
    frames.append(im)
# No loop extension: play once, then hold the acknowledgement as a readable cover.
frames[0].save(ROOT/'assets/field-radio-route-v1.gif',save_all=True,append_images=frames[1:],duration=100,optimize=True,disposal=1)
base.resize((1440,480),Image.Resampling.LANCZOS).save(ROOT/'assets/field-radio-poster-v1.webp',quality=90)
print('48 authored frames, 4.8 seconds, single play')

# Optional website outputs: pass --website /path/to/Tech-Portfolio-Website.
import argparse
parser=argparse.ArgumentParser();parser.add_argument('--website',type=Path);args=parser.parse_args()
if args.website:
    target=args.website/'assets'; target.mkdir(exist_ok=True)
    device=base.copy();draw=ImageDraw.Draw(device)
    # Remove only a residual fragment of the master headline, outside the device.
    device.paste(base.crop((760,310,915,409)),(760,205))
    device.crop((760,0,2172,724)).save(target/'field-radio-device-v1.webp',quality=88)
    base.resize((1200,400),Image.Resampling.LANCZOS).save(target/'field-radio-social-v1.webp',quality=87)
