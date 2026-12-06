from pathlib import Path
from PIL import Image, ImageDraw

size = 256
im = Image.new("RGBA", (size, size))
d = ImageDraw.Draw(im)
d.rounded_rectangle((0, 0, 255, 255), radius=64, fill="#0f172a")
mask = Image.new("L", im.size)
m = ImageDraw.Draw(mask)
m.line([(128,32),(216,96),(184,208),(72,208),(40,96),(128,32)], fill=255, width=16, joint="curve")
m.polygon([(128,64),(176,128),(128,192),(80,128)], fill=255)
gradient = Image.new("RGBA", im.size)
g = ImageDraw.Draw(gradient)
for x in range(size):
    t = x / (size-1)
    g.line((x,0,x,size), fill=tuple(round(a+(b-a)*t) for a,b in zip((6,182,212,255),(139,92,246,255))))
im.paste(gradient, (0,0), mask)
im.save(Path(__file__).with_name("novacode.ico"), sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])
