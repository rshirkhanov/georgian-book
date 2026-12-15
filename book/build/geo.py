"""Карты из реальных контуров (world-atlas 10m, Natural Earth). Схемы маршрутов и гор — условные."""
import json, math, os
HERE = os.path.dirname(__file__)
INK, BLUE, LBLUE, RUST, LRUST, SAND, GREY = "#2f4858", "#4a7396", "#d6e6f0", "#b5623d", "#f1d9c6", "#ece6d8", "#8a8f94"
FONT = "Arial Unicode MS"
_gj = json.load(open(os.path.join(HERE, "cauc.geojson")))
COUNTRIES = {f["properties"]["name"]: f["geometry"] for f in _gj["features"]}

def rings(name):
    g = COUNTRIES[name]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    return [r for p in polys for r in p[:1]]  # внешние контуры

class Proj:
    def __init__(s, lon0, lon1, lat0, lat1, W, H):
        s.lon0, s.lon1, s.lat0, s.lat1, s.W, s.H = lon0, lon1, lat0, lat1, W, H
        s.cx = math.cos(math.radians((lat0 + lat1) / 2))
        dx, dy = (lon1 - lon0) * s.cx, lat1 - lat0
        s.k = min(W / dx, H / dy)
        s.ox = (W - dx * s.k) / 2; s.oy = (H - dy * s.k) / 2
    def __call__(s, lon, lat):
        return (s.ox + (lon - s.lon0) * s.cx * s.k, s.oy + (s.lat1 - lat) * s.k)

def path(P, name, pad=4):
    out = []
    for r in rings(name):
        pts, last = [], None
        for lon, lat in r:
            lon = min(max(lon, P.lon0 - pad), P.lon1 + pad); lat = min(max(lat, P.lat0 - pad), P.lat1 + pad)
            if (lon, lat) == last: continue
            last = (lon, lat); x, y = P(lon, lat); pts.append(f"{x:.1f},{y:.1f}")
        if len(pts) > 2: out.append("M" + "L".join(pts) + "Z")
    return "".join(out)

def inside(ring, lon, lat):
    c = False; j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]; xj, yj = ring[j]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi: c = not c
        j = i
    return c

def in_country(name, lon, lat):
    return any(inside(r, lon, lat) for r in rings(name))

def txt(x, y, s, size=11, fill=INK, anchor="middle", italic=False, bold=False, halo=True):
    st = f'font-family="{FONT}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"' + (' font-style="italic"' if italic else "")
    h = f'<text x="{x:.1f}" y="{y:.1f}" {st} stroke="#fff" stroke-width="3" stroke-opacity=".75" paint-order="stroke">{s}</text>' if halo else ""
    return h or f'<text x="{x:.1f}" y="{y:.1f}" {st}>{s}</text>'

def base(P, hl=(), faded=("Georgia", "Azerbaijan", "Armenia", "Turkey", "Russia", "Iran", "Kazakhstan", "Turkmenistan", "Syria", "Iraq")):
    s = f'<rect width="{P.W}" height="{P.H}" fill="{LBLUE}"/>'
    for n in faded:
        hot = n in hl
        s += f'<path d="{path(P, n)}" fill="{LRUST if hot else SAND}" stroke="{RUST if hot else GREY}" stroke-width="{1.6 if hot else .6}" stroke-linejoin="round"/>'
    return s

def svg(W, H, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><clipPath id="c"><rect width="{W}" height="{H}" rx="6"/></clipPath><g clip-path="url(#c)">{body}</g><rect width="{W}" height="{H}" rx="6" fill="none" stroke="{GREY}" stroke-width=".8"/></svg>'

CITIES = {"თბილისი": (44.79, 41.72), "ბაქო": (49.87, 40.41), "გარდაბანი": (45.09, 41.46), "ერევანი": (44.51, 40.18)}
BOX = {"Georgia": (40.0, 46.8, 41.0, 43.7), "Azerbaijan": (44.6, 51.2, 38.2, 42.0), "Armenia": (43.2, 47.0, 38.7, 41.5)}
RIDGE = [(40.3, 43.35), (41.5, 43.25), (42.5, 43.0), (43.5, 42.75), (44.5, 42.55), (45.6, 42.35), (46.8, 42.1), (47.8, 41.85)]
ROUTE = [(49.87, 40.41), (48.9, 40.45), (47.15, 40.62), (46.36, 40.68), (45.37, 41.09), (45.09, 41.46), (44.79, 41.72)]

def pin(x, y, c=RUST, r=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.4"/>'

def mountains(P, sz=7):
    s = ""
    for (a, b) in zip(RIDGE, RIDGE[1:]):
        for t in (0, .35, .7):
            lon = a[0] + (b[0] - a[0]) * t; lat = a[1] + (b[1] - a[1]) * t; x, y = P(lon, lat)
            s += f'<path d="M{x-sz:.1f},{y+sz*.6:.1f}L{x:.1f},{y-sz*.9:.1f}L{x+sz:.1f},{y+sz*.6:.1f}Z" fill="#9aa5ad" stroke="{INK}" stroke-width=".8"/>'
    return s

def route(P, stops=True, w=3):
    pts = [P(*p) for p in ROUTE]
    d = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    s = f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w+3}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#fff" stroke-width="{w-1.6}" stroke-dasharray="4 5"/>'
    return s

def border_point():
    # первая точка маршрута (мелкий шаг), попавшая в Грузию; условно — вход поезда в Грузию
    pts = []
    for a, b in zip(ROUTE[::-1], ROUTE[::-1][1:]):
        pass
    for a, b in zip(ROUTE, ROUTE[1:]):
        for i in range(200):
            t = i / 200; lon = a[0] + (b[0] - a[0]) * t; lat = a[1] + (b[1] - a[1]) * t
            if in_country("Georgia", lon, lat): return (lon, lat)
    return None

def map_main(W=520, H=330):
    P = Proj(38.2, 51.6, 38.4, 44.6, W, H)
    s = base(P, hl=("Georgia", "Azerbaijan", "Armenia", "Turkey", "Russia"))
    s += mountains(P)
    s += txt(*P(43.4, 43.9), "კავკასიონი", 10, BLUE, italic=True)
    s += txt(*P(38.9, 42.6), "შავი ზღვა", 11, BLUE, italic=True)
    s += txt(*P(50.4, 41.9), "კასპიის ზღვა", 11, BLUE, italic=True)
    for n, (lon, lat), sz in (("საქართველო", (43.3, 42.1), 14), ("აზერბაიჯანი", (47.6, 40.0), 14), ("სომხეთი", (44.8, 39.6), 12), ("თურქეთი", (40.8, 39.5), 14), ("რუსეთი", (43.2, 44.3), 14), ("ირანი", (47.0, 38.9), 12)):
        s += txt(*P(lon, lat), n, sz, RUST if n != "ირანი" else GREY)
    s += route(P)
    for n in ("ბაქო", "გარდაბანი", "თბილისი"):
        x, y = P(*CITIES[n]); s += pin(x, y, RUST if n != "გარდაბანი" else BLUE, 5 if n != "გარდაბანი" else 3.5)
    x, y = P(*CITIES["ბაქო"]); s += txt(x - 18, y + 17, "ბაქო", 11)
    x, y = P(*CITIES["თბილისი"]); s += txt(x - 22, y - 8, "თბილისი", 11)
    x, y = P(*CITIES["გარდაბანი"]); s += txt(x + 28, y + 13, "გარდაბანი", 8.5, BLUE)
    # легенда
    s += f'<rect x="10" y="{H-30}" width="262" height="22" rx="4" fill="#fff" fill-opacity=".85"/>'
    s += f'<path d="M18,{H-19}L52,{H-19}" stroke="{INK}" stroke-width="3"/><path d="M18,{H-19}L52,{H-19}" stroke="#fff" stroke-width="1.4" stroke-dasharray="4 5"/>'
    s += txt(60, H - 15, "მატარებელი: ბაქო → გარდაბანი → თბილისი", 8.5, INK, "start", halo=False)
    return svg(W, H, s)

def map_route(W=520, H=250):
    P = Proj(43.3, 50.6, 39.9, 42.5, W, H)
    s = base(P, hl=("Georgia", "Azerbaijan"))
    s += mountains(P, 6)
    s += txt(*P(44.5, 42.3), "საქართველო", 14, RUST); s += txt(*P(47.6, 40.3), "აზერბაიჯანი", 14, RUST)
    s += txt(*P(50.2, 41.4), "კასპიის ზღვა", 10, BLUE, italic=True)
    s += route(P)
    b = border_point()
    for n in ("ბაქო", "გარდაბანი", "თბილისი"):
        x, y = P(*CITIES[n]); s += pin(x, y, RUST if n != "გარდაბანი" else BLUE, 5 if n != "გარდაბანი" else 3.5)
    x, y = P(*CITIES["ბაქო"]); s += txt(x - 18, y + 16, "ბაქო", 11)
    x, y = P(*CITIES["თბილისი"]); s += txt(x + 4, y - 9, "თბილისი", 11)
    x, y = P(*CITIES["გარდაბანი"]); s += txt(x + 30, y + 14, "გარდაბანი", 9, BLUE)
    if b:
        x, y = P(*b)
        s += f'<g transform="translate({x:.1f},{y:.1f})"><circle r="9" fill="#fff" stroke="{RUST}" stroke-width="2"/><path d="M-5,-5L5,5M5,-5L-5,5" stroke="{RUST}" stroke-width="2"/></g>'
        s += txt(x - 8, y + 24, "საზღვარი", 11, RUST)
        s += txt(x + 30, y + 26, "აქ", 14, INK) + txt(x - 34, y - 22, "იქ", 14, INK)
    return svg(W, H, s)

def minimap(hl, dot=None, q=False, W=200, H=130, label=None, off=None):
    P = Proj(37.5, 51.0, 37.8, 44.6, W, H)
    s = base(P, hl=hl if isinstance(hl, tuple) else (hl,))
    if dot:
        x, y = P(*CITIES[dot]); s += pin(x, y, RUST, 5.5)
        s += txt(x, y - 9, dot, 10)
    if q: s += txt(W - 22, 26, "?", 26, RUST, halo=False)
    if off:  # столица за рамкой: стрелка к краю и название на подложке
        nm, d = off
        pw = len(nm) * 6.6 + 12
        cx, cy, ax, ay, px, py = {"W": (9, H/2, -6, 0, 18 + pw/2, H/2), "N": (W/2, 9, 0, -6, W/2, 28), "S": (W - 22, H - 9, 0, 6, W - 22 - 12 - pw/2, H - 16)}[d]
        s += f'<rect x="{px-pw/2:.1f}" y="{py-9:.1f}" width="{pw:.1f}" height="17" rx="8" fill="#fff" fill-opacity=".92" stroke="{RUST}" stroke-width="1"/>'
        s += f'<text x="{px:.1f}" y="{py+4:.1f}" font-family="{FONT}" font-size="10.5" fill="{INK}" text-anchor="middle">{nm}</text>'
        s += f'<path d="M{cx:.1f},{cy:.1f}l{ax},{ay}" stroke="{RUST}" stroke-width="3.5" stroke-linecap="round"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" fill="{RUST}" stroke="#fff" stroke-width="1.2"/>'
    return svg(W, H, s)

def georgia_icon(S=100, name="Georgia"):
    P = Proj(*BOX[name], S, S)
    return svg(S, S, f'<rect width="{S}" height="{S}" fill="none"/>' + f'<path d="{path(P, name)}" fill="{LRUST}" stroke="{RUST}" stroke-width="2.4" stroke-linejoin="round"/>').replace('stroke="#8a8f94" stroke-width=".8"', 'stroke="none"')
