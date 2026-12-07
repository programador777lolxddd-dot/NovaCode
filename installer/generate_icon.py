from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
VERSION = json.loads((ROOT / "src-tauri" / "tauri.conf.json").read_text(encoding="utf-8"))["version"]
ICONS = ROOT / "src-tauri" / "icons"
ICONS.mkdir(parents=True, exist_ok=True)
S = 1024
im = Image.new("RGBA", (S, S))
d = ImageDraw.Draw(im)
scale = S / 64
def pts(p):
    return [(round(x * scale), round(y * scale)) for x,y in p]
hexagon = [(32,6),(56,20),(56,44),(32,58),(8,44),(8,20)]
d.polygon(pts(hexagon), fill="#0f172a")
mask = Image.new("L", (S,S))
m = ImageDraw.Draw(mask)
m.line(pts(hexagon+[hexagon[0]]), fill=255, width=round(5*scale), joint="curve")
for x,y in pts(hexagon):
    r = round(2.5*scale)
    m.ellipse((x-r,y-r,x+r,y+r), fill=255)
grad = Image.new("RGBA",(S,S))
g = ImageDraw.Draw(grad)
for x in range(S):
    t = x/(S-1)
    g.line((x,0,x,S), fill=tuple(round(a+(b-a)*t) for a,b in zip((6,182,212,255),(139,92,246,255))))
im.paste(grad,(0,0),mask)
for shape,color in [([(24,24),(16,32),(24,40)],"#22d3ee"), ([(40,24),(48,32),(40,40)],"#a78bfa")]:
    d.line(pts(shape),fill=color,width=round(4*scale),joint="curve")
    for x,y in pts(shape):
        r = round(2*scale)
        d.ellipse((x-r,y-r,x+r,y+r),fill=color)
icon = im.resize((256,256),Image.Resampling.LANCZOS)
for n,f in [(32,"32x32.png"),(128,"128x128.png"),(256,"128x128@2x.png")]:
    icon.resize((n,n),Image.Resampling.LANCZOS).save(ICONS/f)
icon.save(ICONS/"icon.ico",sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])
icon.save(ROOT/"installer"/"novacode.ico",sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])

def font(size):
    try:
        return ImageFont.truetype("DejaVuSans.ttf",size)
    except OSError:
        return ImageFont.load_default(size=size)

def panel(w,h):
    p = Image.new("RGB",(w,h))
    draw = ImageDraw.Draw(p)
    for y in range(h):
        t = y/max(1,h-1)
        draw.line((0,y,w,y),fill=tuple(round(a+(b-a)*t) for a,b in zip((15,23,42),(43,32,75))))
    return p,draw
p,d = panel(150,57)
small=icon.resize((40,40),Image.Resampling.LANCZOS)
p.paste(small,(7,8),small)
d.text((52,12),"NovaCode",font=font(13),fill="#f8fafc")
d.text((52,31),f"IDE {VERSION}",font=font(10),fill="#67e8f9")
p.save(ICONS/"installer-header.bmp")
p,d=panel(164,314)
large=icon.resize((112,112),Image.Resampling.LANCZOS)
p.paste(large,(26,45),large)
d.text((82,178),"NovaCode",font=font(23),fill="#f8fafc",anchor="mm")
d.text((82,204),f"IDE {VERSION}",font=font(13),fill="#67e8f9",anchor="mm")
d.text((82,276),"Apache 2.0",font=font(12),fill="#cbd5e1",anchor="mm")
p.save(ICONS/"installer-sidebar.bmp")
