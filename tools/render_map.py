"""Draw every line in Swiss Freeride 3D's lines.json as the site's opening picture.

    python3 tools/render_map.py path/to/lines.json assets/img/freeride-lines.png
"""
import json, math, sys
import cairocffi as cairo
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from eink import eink

W = 1120
data = json.load(open(sys.argv[1]))
border = data["border"]
lons = [p[0] for p in border]; lats = [p[1] for p in border]
lon0, lon1, lat0, lat1 = min(lons), max(lons), min(lats), max(lats)
k = math.cos(math.radians((lat0 + lat1) / 2))
pad = 24
sx = (W - 2 * pad) / ((lon1 - lon0) * k)
H = round((lat1 - lat0) * sx + 2 * pad)
P = lambda lon, lat: (pad + (lon - lon0) * k * sx, pad + (lat1 - lat) * sx)

parse = lambda r: json.loads(r["line"]) if isinstance(r["line"], str) else r["line"]
routes = [parse(r) for r in data["routes"]]
classics = [parse(r) for r in data["routes"] if r["src"] == "classic"]

# Soft cloud where lines are dense, blurred at quarter size: it dithers into a stipple.
q = 4
dens = np.zeros((H // q + 1, W // q + 1), np.float32)
for line in routes:
    for lon, lat in line[:: max(1, len(line) // 12)]:
        x, y = P(lon, lat); dens[int(y // q), int(x // q)] += 1
dens = np.log1p(dens); dens = dens / dens.max()
cloud = Image.fromarray((dens * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5))
cloud = Image.fromarray(np.clip(np.asarray(cloud, np.float32) * 3.2, 0, 255).astype(np.uint8))
cloud = np.asarray(cloud.resize((W, H), Image.BILINEAR), np.float32) / 255

surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
c = cairo.Context(surf)
c.set_source_rgb(1, 1, 1); c.paint()
c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
# country border
c.set_source_rgb(0.55, 0.55, 0.55); c.set_line_width(1.6)
for i, (lon, lat) in enumerate(border):
    (c.move_to if i == 0 else c.line_to)(*P(lon, lat))
c.close_path(); c.stroke()
# every freeride line, top to bottom
def draw(lines, width):
    c.set_source_rgb(0, 0, 0); c.set_line_width(width)
    for line in lines:
        for i, (lon, lat) in enumerate(line):
            (c.move_to if i == 0 else c.line_to)(*P(lon, lat))
        c.stroke()
draw(routes, 1.4)
draw(classics, 3.2)  # the classic lift-served descents, drawn heavier
surf.flush()
buf = np.frombuffer(surf.get_data(), np.uint8).reshape(H, surf.get_stride() // 4, 4)[:, :W, :3]
grey = buf.mean(axis=2) / 255
grey = np.minimum(grey, 1 - 0.42 * cloud)  # darken the paper under the cloud
img = Image.fromarray((grey * 255).astype(np.uint8)).convert("RGB")
eink(img).save(sys.argv[2])
print(W, H, len(routes))
