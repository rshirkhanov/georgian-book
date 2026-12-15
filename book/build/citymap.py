"""Фон городской карты Тбилиси: растровые тайлы OpenStreetMap (z13) + проекция Web Mercator.
© участники OpenStreetMap (ODbL). Тайлы лежат в data/tiles."""
import base64, math, os
HERE = os.path.dirname(__file__)
Z = 13
LON0, LON1, LAT0, LAT1 = 44.700, 44.975, 41.650, 41.800
def _px(lat, lon):
    n = 2 ** Z * 256
    return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
X0, Y1 = _px(LAT0, LON0); X1, Y0 = _px(LAT1, LON1)
class CityProj:
    def __init__(s, W):
        s.k = W / (X1 - X0); s.W = W; s.H = (Y1 - Y0) * s.k
    def __call__(s, lat, lon):
        x, y = _px(lat, lon); return ((x - X0) * s.k, (y - Y0) * s.k)
def base(P, veil=0.42):
    out = ""
    for f in sorted(os.listdir(os.path.join(HERE, "data", "tiles"))):
        z, tx, ty = (int(v) for v in f[:-4].split("_"))
        b64 = base64.b64encode(open(os.path.join(HERE, "data", "tiles", f), "rb").read()).decode()
        x = (tx * 256 - X0) * P.k; y = (ty * 256 - Y0) * P.k; sz = 256 * P.k + 0.6
        out += f'<image x="{x:.2f}" y="{y:.2f}" width="{sz:.2f}" height="{sz:.2f}" href="data:image/png;base64,{b64}"/>'
    out += f'<rect width="{P.W}" height="{P.H:.1f}" fill="#fff" fill-opacity="{veil}"/>'
    return out
