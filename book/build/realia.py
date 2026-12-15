"""«Реалии»: билет и табличка, свёрстанные как настоящие."""
from geo import INK, BLUE, RUST, GREY, FONT
def t(x, y, s, size=11, fill=INK, anchor="start", bold=False): return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def ticket():
    W, H = 330, 120
    b = f'<path d="M4,4H{W-4}V{H-4}H4z" fill="#fffaf0" stroke="{GREY}" stroke-width="1.2"/><rect x="4" y="4" width="{W-8}" height="22" fill="{BLUE}"/>'
    b += t(14, 20, "მატარებელი · ბილეთი", 11, "#fff") + t(W - 14, 20, "№ 0407", 10, "#fff", "end")
    b += t(14, 48, "საიდან", 8, GREY) + t(14, 66, "ბაქო", 18) + t(150, 48, "სად", 8, GREY) + t(150, 66, "თბილისი", 18)
    b += f'<path d="M118,60H138M132,55L138,60L132,65" stroke="{RUST}" stroke-width="2" fill="none"/>'
    b += t(14, 90, "ვაგონი", 8, GREY) + t(14, 108, "5", 18) + t(88, 90, "ადგილი", 8, GREY) + t(88, 108, "12", 18) + t(170, 90, "ღამე", 8, GREY) + t(170, 108, "21 → 22 XII", 14)
    b += f'<path d="M262,30V{H-6}" stroke="{GREY}" stroke-dasharray="3 3"/>' + "".join(f'<rect x="{272+i*6}" y="44" width="{2+(i%3)}" height="52" fill="{INK}"/>' for i in range(9))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{b}</svg>'
def sign_border():
    W, H = 330, 90
    b = f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="8" fill="#1f5c3a" stroke="#fff" stroke-width="3"/><rect x="2" y="2" width="{W-4}" height="{H-4}" rx="8" fill="none" stroke="#1f5c3a" stroke-width="2"/>'
    b += t(W / 2, 38, "საზღვარი", 22, "#fff", "middle")
    b += t(14, 72, "აზერბაიჯანი", 14, "#fff") + t(W - 14, 72, "საქართველო", 14, "#fff", "end") + f'<path d="M140,66H190M182,60L190,66L182,72" stroke="#fff" stroke-width="2.5" fill="none"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{b}</svg>'

# ---------- сцены и полоса маршрута ----------
import re
from icons import I, GREEN
from geo import LBLUE, SAND, LRUST
def _inner(k): return re.sub(r'^<svg[^>]*>|</svg>$', '', I[k])
def put(k, x, y, size, flip=False):
    tr = f' transform="translate({2*x+size},0) scale(-1,1)"' if flip else ""
    return f'<g{tr}><svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 100 100">{_inner(k)}</svg></g>'
def _wrap(W, H, b, rx=6):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><clipPath id="c"><rect width="{W}" height="{H}" rx="{rx}"/></clipPath><g clip-path="url(#c)">{b}</g><rect width="{W}" height="{H}" rx="{rx}" fill="none" stroke="{GREY}" stroke-width=".8"/></svg>'

def strip(pos, nodes=("ბაქო", "საზღვარი", "გარდაბანი", "თბილისი"), icon="train"):
    """Полоса маршрута: где поезд сейчас (pos — индекс узла)."""
    W, H = 330, 74
    n = len(nodes); xs = [34 + i * (W - 68) / (n - 1) for i in range(n)]
    b = f'<rect width="{W}" height="{H}" fill="#fffaf0"/><path d="M{xs[0]},48H{xs[-1]}" stroke="{GREY}" stroke-width="3"/>'
    b += f'<path d="M{xs[0]},48H{xs[pos]}" stroke="{RUST}" stroke-width="3.5"/>'
    for i, (x, nm) in enumerate(zip(xs, nodes)):
        done = i <= pos
        b += f'<circle cx="{x}" cy="48" r="6" fill="{RUST if done else "#fff"}" stroke="{RUST if done else GREY}" stroke-width="2"/>'
        b += t(x, 68, nm, 9.5, INK if done else GREY, "middle")
    b += put(icon, xs[pos] - 17, 4, 34)
    return _wrap(W, H, b)

def platform(night=False):
    W, H = 330, 150
    sky = "#2f3f5c" if night else "#cfe3f2"
    b = f'<rect width="{W}" height="{H}" fill="{sky}"/>'
    if night:
        b += '<path d="M268,28a16,16 0 1 0 8,28a13,13 0 0 1 -8,-28z" fill="#f4e4a6"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#fff"/>' for x, y in ((30, 20), (80, 40), (140, 18), (210, 34), (300, 70), (60, 70)))
    else:
        b += '<circle cx="282" cy="36" r="16" fill="#f4d27a"/>'
    b += f'<rect y="112" width="{W}" height="38" fill="{"#4a4f57" if night else "#b9b3a6"}"/><path d="M0,112H{W}" stroke="{INK}" stroke-width="2"/>'
    b += put("wagon", 62, 40, 92) + put("wagon", 150, 40, 92) + put("train", 238, 40, 92)
    b += "".join(f'<path d="M{x},96H{x+8}" stroke="{INK}" stroke-width="3"/>' for x in (146, 234))
    b += put("traveler", -8, 58, 82)
    b += f'<rect x="14" y="12" width="64" height="24" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>' + t(46, 30, "ბაქო", 14, INK, "middle")
    return _wrap(W, H, b)

def window(kind="night"):
    W, H = 220, 150
    night = kind == "night"
    b = f'<rect width="{W}" height="{H}" fill="#6f5a47"/>'
    x0, y0, w, h = 28, 18, 164, 112
    b += f'<clipPath id="w"><rect x="{x0}" y="{y0}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#w)">'
    if night:
        b += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#1f2b44"/><path d="M150,34a14,14 0 1 0 7,25a11,11 0 0 1 -7,-25z" fill="#f4e4a6"/>'
        b += f'<rect x="{x0}" y="96" width="{w}" height="40" fill="#25456b"/>' + "".join(f'<path d="M{x0},{y}q10,-7 20,0t20,0t20,0t20,0t20,0t20,0t20,0t20,0t20,0" fill="none" stroke="#6d94bd" stroke-width="1.6"/>' for y in (104, 116))
        b += "".join(f'<rect x="{x}" y="{y}" width="3" height="3" fill="#f4d27a"/>' for x, y in ((46, 88), (58, 84), (72, 90), (88, 86), (104, 90), (120, 85)))
    else:
        b += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#f6e3c3"/><circle cx="160" cy="48" r="13" fill="#f4b942"/>'
        b += f'<path d="M{x0},96L62,46L80,72L98,40L130,96Z" fill="#a7b2b8" stroke="{INK}" stroke-width="1.5"/><path d="M62,46l-8,12l8,-4l6,5zM98,40l-9,14l9,-5l7,6z" fill="#fff"/>'
        b += f'<rect x="{x0}" y="96" width="{w}" height="40" fill="#9bb28a"/><path d="M{x0},118C70,100 90,128 130,112S180,108 192,114" fill="none" stroke="{BLUE}" stroke-width="10"/><path d="M{x0},118C70,100 90,128 130,112S180,108 192,114" fill="none" stroke="{LBLUE}" stroke-width="5"/>'
    b += f'</g><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="4"/><path d="M{x0+w/2},{y0}V{y0+h}" stroke="{INK}" stroke-width="3"/>'
    b += f'<path d="M0,0H34V150H0z" fill="#b5623d" opacity=".85"/><path d="M186,0H220V150H186z" fill="#b5623d" opacity=".85"/>'
    return _wrap(W, H, b)

def bunks(night=True):
    W, H = 220, 150
    b = f'<rect width="{W}" height="{H}" fill="#e9e1d1"/><rect x="132" y="14" width="64" height="52" fill="#1f2b44" stroke="{INK}" stroke-width="3"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="1.4" fill="#fff"/>' for x, y in ((146, 26), (170, 22), (182, 44), (154, 54)))
    b += f'<rect x="10" y="50" width="108" height="9" rx="3" fill="{BLUE}"/><rect x="10" y="108" width="108" height="9" rx="3" fill="{BLUE}"/><path d="M10,50V120M118,50V120" stroke="{INK}" stroke-width="3"/>'
    def sleeper(y, col):
        return f'<rect x="16" y="{y-12}" width="24" height="12" rx="6" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="30" cy="{y-9}" r="8" fill="#f3dcc4" stroke="{INK}" stroke-width="2"/><rect x="38" y="{y-14}" width="66" height="14" rx="7" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    b += sleeper(50, "#6b8f5c") + sleeper(108, RUST)
    b += f'<path d="M150,100V130M138,112L150,100L162,112" fill="none" stroke="{RUST}" stroke-width="3"/>'
    return _wrap(W, H, b)

def map_icon():
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><path d="M8,24L34,16L66,26L92,18V76L66,84L34,74L8,82Z" fill="#fffaf0" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/><path d="M34,16V74M66,26V84" stroke="{INK}" stroke-width="1.6"/><path d="M14,64C28,40 46,60 58,44S80,36 86,32" fill="none" stroke="{RUST}" stroke-width="2.6" stroke-dasharray="4 3"/><circle cx="86" cy="32" r="4.5" fill="{RUST}"/></svg>'

# ---------- глава 2: вокзал ----------
def sign(txt, kind):
    W, H = 168, 58
    col = {"exit": "#1f6b43", "enter": "#1f6b43", "ticket": "#1f4f8a", "info": "#1f4f8a", "metro": "#7b2230"}[kind]
    b = f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="7" fill="{col}" stroke="#fff" stroke-width="2.5"/>'
    if kind in ("exit", "enter"):
        b += f'<path d="M16,40V16H34V40" fill="none" stroke="#fff" stroke-width="2.6"/><path d="M{10 if kind=="exit" else 46},28H{46 if kind=="exit" else 10}M{38 if kind=="exit" else 18},21L{46 if kind=="exit" else 10},28L{38 if kind=="exit" else 18},35" fill="none" stroke="#fff" stroke-width="2.6"/>'
    elif kind == "ticket":
        b += '<rect x="10" y="16" width="30" height="22" rx="3" fill="#fff"/><path d="M16,24h18M16,30h12" stroke="#1f4f8a" stroke-width="2.4"/>'
    elif kind == "info":
        b += '<circle cx="26" cy="28" r="14" fill="#fff"/><circle cx="26" cy="22" r="2.4" fill="#1f4f8a"/><path d="M26,27V36" stroke="#1f4f8a" stroke-width="4"/>'
    else:
        b += '<rect x="10" y="12" width="32" height="32" rx="6" fill="#fff"/>' + t(26, 38, "M", 24, col, "middle")
    b += t(110, 35, txt, 14 if len(txt) > 8 else 17, "#fff", "middle")
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{b}</svg>'

def board():
    W, H = 330, 96
    b = f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="6" fill="#16202e" stroke="{GREY}" stroke-width="1.5"/>'
    b += t(16, 26, "ჩამოსვლა", 12, "#f4d27a") + t(130, 26, "ბაქანი", 12, "#f4d27a") + t(206, 26, "მატარებელი", 12, "#f4d27a")
    b += '<path d="M10,34H320" stroke="#4a5a70"/>'
    b += t(16, 64, "08:41", 20, "#fff") + t(146, 64, "1", 22, "#fff", "middle") + t(206, 64, "ბაქო → თბილისი", 14, "#fff")
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{b}</svg>'

def platform_arrival():
    W, H = 330, 150
    b = f'<rect width="{W}" height="{H}" fill="#f6e3c3"/><circle cx="286" cy="38" r="15" fill="#f4b942"/><rect y="112" width="{W}" height="38" fill="#b9b3a6"/><path d="M0,112H{W}" stroke="{INK}" stroke-width="2"/>'
    b += put("wagon", 62, 40, 92) + put("wagon", 150, 40, 92) + put("train", 238, 40, 92)
    b += "".join(f'<path d="M{x},96H{x+8}" stroke="{INK}" stroke-width="3"/>' for x in (146, 234))
    b += put("traveler", -8, 58, 82)
    b += f'<rect x="14" y="12" width="74" height="24" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>' + t(51, 29, "ბაქანი 1", 12, INK, "middle")
    return _wrap(W, H, b)

def station_plan():
    W, H = 330, 230
    b = f'<rect width="{W}" height="{H}" fill="#f4efe4"/>'
    for y in (14, 30, 46):
        b += f'<rect x="20" y="{y}" width="200" height="9" rx="3" fill="{BLUE}"/>'
    b += t(236, 32, "ბაქანი", 11, BLUE, "start")
    b += f'<rect x="20" y="66" width="200" height="70" rx="6" fill="{SAND}" stroke="{INK}" stroke-width="2"/>' + t(120, 106, "სადგური", 15, INK, "middle")
    b += f'<rect x="58" y="132" width="42" height="8" fill="{GREEN}"/>' + t(79, 154, "გასასვლელი", 9, "#1f6b43", "middle")
    b += f'<rect x="150" y="132" width="42" height="8" fill="{GREEN}"/>' + t(171, 154, "შესასვლელი", 9, "#1f6b43", "middle")
    b += f'<rect x="20" y="170" width="290" height="50" rx="8" fill="#e6eadf" stroke="{GREY}" stroke-width="1.5"/>' + t(70, 200, "მოედანი", 13, INK, "middle")
    b += f'<path d="M79,142V160Q79,196 170,196H236" fill="none" stroke="{RUST}" stroke-width="3" stroke-dasharray="6 4"/><path d="M228,190L238,196L228,202" fill="none" stroke="{RUST}" stroke-width="3"/>'
    b += f'<rect x="246" y="178" width="52" height="34" rx="6" fill="#7b2230"/>' + t(272, 200, "მეტრო", 12, "#fff", "middle")
    return _wrap(W, H, b)

def metro_lines():
    W, H = 330, 150
    R, Gc = "#c0392b", "#2e8b57"
    b = f'<rect width="{W}" height="{H}" fill="#fffaf0"/>'
    b += f'<path d="M190,10V140" stroke="{R}" stroke-width="7" stroke-linecap="round"/><path d="M190,76H40" stroke="{Gc}" stroke-width="7" stroke-linecap="round"/>'
    for y in (28, 52, 100, 124): b += f'<circle cx="190" cy="{y}" r="4" fill="#fff" stroke="{R}" stroke-width="2"/>'
    for x in (70, 100, 130, 160): b += f'<circle cx="{x}" cy="76" r="4" fill="#fff" stroke="{Gc}" stroke-width="2"/>'
    b += f'<circle cx="190" cy="76" r="10" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += t(206, 80, "სადგურის მოედანი", 12, INK, "start")
    b += t(196, 20, "წითელი ხაზი", 11, R, "start") + t(40, 62, "მწვანე ხაზი", 11, Gc, "start")
    return _wrap(W, H, b)

# ---------- метро: два вида схемы (координаты — Wikipedia/Wikidata) ----------
RED, GRN = "#ff505b", "#5ca330"   # цвета линий по Wikipedia (шаблон rcr: Tbilisi Metro 1 = ff505b, 2 = 5ca330)
L1 = [("ახმეტელის თეატრი", 41.791762, 44.815913), ("სარაჯიშვილი", 41.78315, 44.799053), ("გურამიშვილი", 41.775009, 44.79511), ("ღრმაღელე", 41.765543, 44.789869), ("დიდუბე", 41.74987, 44.780047), ("გოცირიძე", 41.742519, 44.784554), ("ნაძალადევი", 41.730094, 44.796222), ("სადგურის მოედანი 1", 41.722627, 44.797493), ("მარჯანიშვილი", 41.709625, 44.797981), ("რუსთაველი", 41.70361, 44.79), ("თავისუფლების მოედანი", 41.694722, 44.799722), ("ავლაბარი", 41.692335, 44.815094), ("300 არაგველი", 41.687516, 44.826981), ("ისანი", 41.68655, 44.840929), ("სამგორი", 41.685621, 44.854474), ("ვარკეთილი", 41.691606, 44.869685)]
L2 = [("სადგურის მოედანი 2", 41.7232, 44.7962), ("წერეთელი", 41.7277, 44.787928), ("ტექნიკური უნივერსიტეტი", 41.718335, 44.778138), ("სამედიცინო უნივერსიტეტი", 41.72722, 44.7625), ("დელისი", 41.72544, 44.74624), ("ვაჟა-ფშაველა", 41.72417, 44.73083), ("სახელმწიფო უნივერსიტეტი", 41.72278, 44.7175)]
def _dot(x, y, col, r=4): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{col}" stroke-width="2.2"/>'
def metro_geo():
    W, H = 345, 330
    from geo import Proj
    P = Proj(44.705, 44.875, 41.678, 41.8, W, 312)
    b = f'<rect width="{W}" height="{H}" fill="#fffaf0"/>'
    for st_, col in ((L1, RED), (L2, GRN)):
        pts = [P(lo, la) for _, la, lo in st_]
        if col == GRN: pts = [P(44.7975, 41.7226)] + pts[1:]
        b += f'<path d="M' + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{col}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>'
    n = 0; legend = []
    for st_, col in ((L1, RED), (L2, GRN)):
        for nm, la, lo in st_:
            n += 1; x, y = P(lo, la)
            if nm.endswith(" 2"): x, y = P(44.7975, 41.7226); x -= 3; y -= 3
            b += _dot(x, y, col, 3.6) + t(x, y + 2.6, str(n), 5.2, INK, "middle")
            legend.append((n, nm, col))
    b += put("station", 168, 168, 18) + t(190, 180, "სადგური", 8.5, INK, "start")
    b += f'<rect x="8" y="8" width="94" height="38" rx="4" fill="#fff" fill-opacity=".9"/><path d="M14,20H34" stroke="{RED}" stroke-width="4.5"/>' + t(40, 23, "წითელი ხაზი", 8.5, INK, "start") + f'<path d="M14,36H34" stroke="{GRN}" stroke-width="4.5"/>' + t(40, 39, "მწვანე ხაზი", 8.5, INK, "start")
    cols = 3; per = 8
    for i, (k, nm, col) in enumerate(legend):
        cx, cy = 8 + (i // per) * 108, 322 - 0
    # легенда: 3 колонки × 8 строк внизу — рисуем отдельным блоком ниже карты
    return b, legend
def metro_geo_svg():
    W = 330
    b, legend = metro_geo()
    Hmap = 312
    rows = 12; H = Hmap + 6 + rows * 11 + 8
    lg = ""
    for i, (k, nm, col) in enumerate(legend):
        cx = 6 + (i // rows) * 164; cy = Hmap + 14 + (i % rows) * 11
        lg += f'<circle cx="{cx+4}" cy="{cy-2.5}" r="4" fill="{col}"/>' + t(cx + 4, cy - 0.4, str(k), 5.2, "#fff", "middle") + t(cx + 11, cy, nm, 7.6, INK, "start")
    return _wrap(W, H, b.replace('height="330"', f'height="{H}"') + lg)
def metro_topo():
    W, H = 345, 330
    b = f'<rect width="{W}" height="{H}" fill="#fffaf0"/>'
    x1, y0, dy = 196, 24, 19
    b += f'<path d="M{x1},{y0}V{y0+15*dy}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    ys = 0
    for i, (nm, _, _) in enumerate(L1):
        y = y0 + i * dy; hub = nm.endswith(" 1")
        if hub: ys = y
        b += _dot(x1, y, RED, 5 if not hub else 7) + t(x1 + 12, y + 3.2, nm, 8.4 if not hub else 9.2, INK, "start")
    step = 30
    b += f'<path d="M{x1},{ys}H{x1-6*step}" stroke="{GRN}" stroke-width="6" stroke-linecap="round"/>'
    for j, (nm, _, _) in enumerate(L2):
        x = x1 - j * step
        if j == 0:
            b += f'<circle cx="{x1}" cy="{ys}" r="10" fill="none" stroke="{INK}" stroke-width="2.5"/>'
            continue
        b += _dot(x, ys, GRN, 5) + f'<text transform="translate({x+2:.1f},{ys-9}) rotate(-72)" font-family="{FONT}" font-size="7.8" fill="{INK}">{nm}</text>'
    # вокзал над хабом
    b += put("station", x1 - 50, ys + 26, 24) + t(x1 - 38, ys + 62, "სადგური", 8.5, INK, "middle")
    b += f'<path d="M{x1-30},{ys+30}L{x1-9},{ys+9}" stroke="{GREY}" stroke-width="1.2" stroke-dasharray="3 3"/>'
    # легенда и север в свободном углу
    b += f'<path d="M12,{H-44}H32" stroke="{RED}" stroke-width="5"/>' + t(38, H - 40.5, "წითელი ხაზი", 9, INK, "start") + f'<path d="M12,{H-26}H32" stroke="{GRN}" stroke-width="5"/>' + t(38, H - 22.5, "მწვანე ხაზი", 9, INK, "start")
    b += t(12, 16, "↑ ჩრდილოეთი", 8, GREY, "start")
    return _wrap(W, H, b)

def route_panels():
    W, H = 330, 232
    b = f'<rect width="{W}" height="{H}" fill="#fffaf0"/>'
    pw, ph = 104, 106
    def panel(i, label, drawing):
        cx = 6 + (i % 3) * (pw + 4); cy = 6 + (i // 3) * (ph + 6)
        s = f'<rect x="{cx}" y="{cy}" width="{pw}" height="{ph}" rx="6" fill="#fff" stroke="{GREY}" stroke-width="1"/>' + drawing(cx, cy)
        s += f'<circle cx="{cx+13}" cy="{cy+13}" r="9" fill="{RUST}"/>' + t(cx + 13, cy + 17, str(i + 1), 12, "#fff", "middle") + t(cx + pw / 2, cy + ph - 7, label, 10.5, INK, "middle")
        return s
    b += panel(0, "ბაქანი", lambda x, y: put("train", x + 18, y + 24, 80) + f'<path d="M{x+6},{y+86}H{x+pw-6}" stroke="{INK}" stroke-width="2"/>' + put("traveler", x - 4, y + 46, 42))
    b += panel(1, "სადგური", lambda x, y: put("station", x + 22, y + 18, 60) + put("traveler", x + 52, y + 44, 46))
    b += panel(2, "გასასვლელი", lambda x, y: f'<g transform="translate({x+8},{y+24}) scale(.56)">{_inner_sign("exit")}</g>' + f'<path d="M{x+14},{y+76}H{x+90}M{x+80},{y+68}L{x+90},{y+76}L{x+80},{y+84}" stroke="{RUST}" stroke-width="3" fill="none"/>')
    b += panel(3, "მოედანი", lambda x, y: f'<rect x="{x+6}" y="{y+52}" width="{pw-12}" height="30" rx="5" fill="#e6eadf"/>' + put("traveler", x + 8, y + 24, 56) + f'<rect x="{x+66}" y="{y+40}" width="30" height="30" rx="6" fill="#7b2230"/>' + t(x + 81, y + 62, "M", 20, "#fff", "middle"))
    b += panel(4, "მეტრო", lambda x, y: put("stairs", x + 20, y + 18, 60) + f'<rect x="{x+68}" y="{y+22}" width="26" height="26" rx="5" fill="#7b2230"/>' + t(x + 81, y + 42, "M", 18, "#fff", "middle"))
    b += panel(5, "სასტუმრო", lambda x, y: put("hotel", x + 22, y + 18, 60))
    return _wrap(W, H, b)

def _inner_sign(kind):
    return re.sub(r'^<svg[^>]*>|</svg>$', '', sign("გასასვლელი" if kind == "exit" else "", kind))

# ---------- метро: географическая схема на фоне карты города (OSM) ----------
import citymap as _cm
LANDMARKS = [  # (название, lat, lon, dx, dy, anchor)
    ("ძველი თბილისი", 41.6905, 44.8085, -4, 16, "end"),
    ("სამების ტაძარი", 41.6975, 44.8167, 10, -6, "start"),
    ("მთაწმინდა", 41.6933, 44.7802, -8, 10, "end"),
    ("ვაკის პარკი", 41.7089, 44.7514, 0, 12, "middle"),
]
DISTRICTS = [("საბურთალო", 41.738, 44.740), ("ვაკე", 41.7125, 44.7330), ("ჩუღურეთი", 41.7138, 44.8345), ("კრწანისი", 41.677, 44.810)]
LABEL_POS = {  # станция -> (dx, dy, anchor, rotate)
    "ახმეტელის თეატრი": (-7, 3, "end", 0), "სარაჯიშვილი": (7, 3, "start", 0), "გურამიშვილი": (-7, 3, "end", 0), "ღრმაღელე": (7, 3, "start", 0), "დიდუბე": (-7, 3, "end", 0), "გოცირიძე": (7, 3, "start", 0), "ნაძალადევი": (7, 3, "start", 0),
    "სადგურის მოედანი 1": (8, 0, "start", 0), "მარჯანიშვილი": (7, 3, "start", 0), "რუსთაველი": (-7, 3, "end", 0), "თავისუფლების მოედანი": (-7, 10, "end", 0), "ავლაბარი": (4, -7, "middle", 0), "300 არაგველი": (0, 13, "middle", 0), "ისანი": (0, -8, "middle", 0), "სამგორი": (0, 13, "middle", 0), "ვარკეთილი": (0, -8, "middle", 0),
    "სადგურის მოედანი 2": (-8, -5, "end", 0), "წერეთელი": (3, -6, "start", -40), "ტექნიკური უნივერსიტეტი": (3, 11, "start", 35), "სამედიცინო უნივერსიტეტი": (3, -6, "start", -40), "დელისი": (3, 11, "start", 35), "ვაჟა-ფშაველა": (3, -6, "start", -40), "სახელმწიფო უნივერსიტეტი": (3, 11, "start", 35)}
POIS = [  # ключ, название, по-русски, lat, lon, тип (T — транспорт, H — жильё, S — достопримечательность); порядок = порядок в легенде
    ("airport", "აეროპორტი", "аэропорт", 41.6692, 44.9547, "T"),
    ("station", "რკინიგზის სადგური", "железнодорожный вокзал", 41.720953, 44.799339, "T"),
    ("hotel1", "მამკოდას ქ. 1", "отель 1: 22.12–01.01", 41.6964570, 44.8242004, "H"),
    ("hotel2", "აბდუშელიშვილის ქ. 14", "отель 2: 02–05.01", 41.6967606, 44.8120836, "H"),
    ("narikala", "ნარიყალა", "крепость Нарикала", 41.6878, 44.8086, "S"),
    ("peace", "მშვიდობის ხიდი", "мост Мира", 41.69298, 44.80806, "S"),
    ("sioni", "სიონი", "собор Сиони", 41.6914, 44.8075, "S"),
    ("baths", "აბანოთუბანი", "серные бани", 41.6878, 44.8111, "S"),
    ("sameba", "სამების ტაძარი", "собор Святой Троицы", 41.6975, 44.8167, "S"),
    ("mtatsminda", "მთაწმინდის პარკი", "парк Мтацминда", 41.6933, 44.7802, "S"),
    ("vake", "ვაკის პარკი", "парк Ваке", 41.7089, 44.7514, "S"),
    ("drybridge", "მშრალი ხიდი", "блошиный рынок «Сухой мост»", 41.70124, 44.80331, "S"),
]
LETTERS = "აბგდევზთიკლმნო"
PCOL = {"T": ("#3d7fb5", "#fff"), "S": ("#f4b942", INK), "H": ("#c0392b", "#fff")}
POI_OFF = {"station": (18, -10), "narikala": (-24, 22), "sioni": (-8, 25), "peace": (9, 25), "baths": (26, 22), "sameba": (-22, -8), "mtatsminda": (-14, 8), "hotel1": (18, -14), "hotel2": (6, -26), "drybridge": (-20, -4)}
def metro_geo_city(W=420):
    P = _cm.CityProj(W); MH = round(P.H)
    b = _cm.base(P, 0.5)
    for st_, col in ((L1, RED), (L2, GRN)):
        pts = [P(la, lo) for _, la, lo in st_]
        d = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        b += f'<path d="{d}" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"/>'
    n = 0; legend = []
    for st_, col in ((L1, RED), (L2, GRN)):
        for nm, la, lo in st_:
            n += 1; x, y = P(la, lo)
            b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="#fff" stroke="{col}" stroke-width="1.8"/>' + t(x, y + 2.2, str(n), 5.8, INK, "middle")
            legend.append((n, nm, col))
    for nm, la, lo in DISTRICTS:
        x, y = P(la, lo); b += t(x, y, nm, 8.4, "#555", "middle")
    x, y = P(41.757, 44.846); b += t(x, y, "თბილისის ზღვა", 8, "#2c6a9a", "middle")
    # раскладка маркеров мест: отталкиваем друг от друга и от станций метро, чтобы ничто не накладывалось
    anchors = [P(la, lo) for _, _, _, la, lo, _ in POIS]
    pos = [[ax + POI_OFF.get(POIS[i][0], (0, 0))[0], ay + POI_OFF.get(POIS[i][0], (0, 0))[1]] for i, (ax, ay) in enumerate(anchors)]
    sts = [P(la, lo) for st_ in (L1, L2) for _, la, lo in st_]
    segs = [[P(la, lo) for _, la, lo in st_] for st_ in (L1, L2)]
    # старый город: ряд маркеров под линией, по порядку x, выноски не пересекаются
    CL = ["narikala", "sioni", "peace", "baths"]
    idx = sorted((i for i, q in enumerate(POIS) if q[0] in CL), key=lambda i: anchors[i][0])
    ry = max(anchors[i][1] for i in idx) + 42; rx0 = sum(anchors[i][0] for i in idx) / len(idx) - 12 * (len(idx) - 1)
    fixed = set(idx)
    import itertools
    def _cross(a1, a2, b1, b2):
        def o(p, q, r): return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        return o(a1, a2, b1) * o(a1, a2, b2) < 0 and o(b1, b2, a1) * o(b1, b2, a2) < 0
    best = None
    for perm in itertools.permutations(idx):
        tg = [(rx0 + 24 * n_, ry) for n_ in range(len(perm))]
        if any(_cross(anchors[perm[a]], tg[a], anchors[perm[b]], tg[b]) for a in range(len(perm)) for b in range(a + 1, len(perm))): continue
        cost = sum(((anchors[perm[a]][0] - tg[a][0]) ** 2 + (anchors[perm[a]][1] - tg[a][1]) ** 2) ** .5 for a in range(len(perm)))
        if best is None or cost < best[0]: best = (cost, perm)
    perm = best[1] if best else idx
    for n_, i in enumerate(perm): pos[i] = [rx0 + 24 * n_, ry]
    for _ in range(1500):
        moved = False
        for i in range(len(pos)):
            if i in fixed: continue
            for j in range(len(pos)):
                if i != j:
                    dx, dy = pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]; d = (dx * dx + dy * dy) ** .5 or .01
                    if d < 23:
                        k2 = (23 - d) / d * (.5 if j not in fixed else 1); pos[i][0] += dx * k2; pos[i][1] += dy * k2; moved = True
            for sx, sy in sts:
                dx, dy = pos[i][0] - sx, pos[i][1] - sy; d = (dx * dx + dy * dy) ** .5 or .01
                if d < 17:
                    k2 = (17 - d) / d; pos[i][0] += dx * k2; pos[i][1] += dy * k2; moved = True
            for (ax, ay) in anchors:
                dx, dy = pos[i][0] - ax, pos[i][1] - ay; d = (dx * dx + dy * dy) ** .5 or .01
                if d < 15:
                    k2 = (15 - d) / d; pos[i][0] += dx * k2; pos[i][1] += dy * k2; moved = True
            for seg in segs:
                for (x1, y1), (x2, y2) in zip(seg, seg[1:]):
                    vx, vy = x2 - x1, y2 - y1; LL = vx * vx + vy * vy or .01
                    tt = max(0, min(1, ((pos[i][0] - x1) * vx + (pos[i][1] - y1) * vy) / LL)); cx, cy = x1 + tt * vx, y1 + tt * vy
                    dx, dy = pos[i][0] - cx, pos[i][1] - cy; d = (dx * dx + dy * dy) ** .5 or .01
                    if d < 19:
                        k2 = (19 - d) / d; pos[i][0] += dx * k2; pos[i][1] += dy * k2; moved = True
            pos[i][0] = min(max(pos[i][0], 12), W - 12); pos[i][1] = min(max(pos[i][1], 12), MH - 12)
        if not moved: break
    for i, (key, nm, ru, la, lo, kind) in enumerate(POIS):
        k = LETTERS[i]
        x, y = anchors[i]; fill, tc = PCOL[kind]; r = 7 if kind != "S" else 5.6
        ox, oy = pos[i][0] - x, pos[i][1] - y
        if abs(ox) > 1 or abs(oy) > 1:
            b += f'<path d="M{x:.1f},{y:.1f}L{x+ox:.1f},{y+oy:.1f}" stroke="{INK}" stroke-width=".8"/><circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="{INK}"/>'
            x, y = x + ox, y + oy
        b += f'<rect x="{x-r:.1f}" y="{y-r:.1f}" width="{2*r}" height="{2*r}" rx="2" transform="rotate(45 {x:.1f} {y:.1f})" fill="{fill}" stroke="{INK}" stroke-width="1"/>' + t(x, y + 2.6, k, 7.4, tc, "middle")
    b += f'<path d="M{W-18},34V12M{W-23},19L{W-18},12L{W-13},19" stroke="{INK}" stroke-width="1.6" fill="none"/>' + t(W - 18, 44, "N", 8, INK, "middle")
    b += t(W - 4, MH - 4, "© OpenStreetMap contributors", 5.5, GREY, "end")
    # легенда
    lg = ""; y = MH + 16
    lg += t(8, y, "მეტრო · Метро", 8.5, RUST, "start")
    lg += f'<path d="M110,{y-3}H128" stroke="{RED}" stroke-width="4"/>' + t(133, y, "წითელი ხაზი · красная", 7.5, INK, "start")
    lg += f'<path d="M250,{y-3}H268" stroke="{GRN}" stroke-width="4"/>' + t(273, y, "მწვანე ხაზი · зелёная", 7.5, INK, "start")
    y += 8; rows = 8; cw = W // 3
    for i, (k, nm, col) in enumerate(legend):
        cx = 8 + (i // rows) * cw; cy = y + 8 + (i % rows) * 11.5
        lg += f'<circle cx="{cx+5}" cy="{cy-2.6}" r="4.8" fill="{col}"/>' + t(cx + 5, cy - 0.4, str(k), 5.8, "#fff", "middle") + t(cx + 14, cy, nm, 7.5, INK, "start")
    y += 8 + rows * 11.5 + 12
    lg += t(8, y, "ადგილები · Места", 8.5, RUST, "start")
    rows2 = 4; cw2 = W // 3
    for i, (key, nm, ru, la, lo, kind) in enumerate(POIS):
        k = LETTERS[i]; cx = 8 + (i // rows2) * cw2; cy = y + 16 + (i % rows2) * 19
        fill, tc = PCOL[kind]
        lg += f'<rect x="{cx+0.5}" y="{cy-9}" width="10" height="10" rx="1.5" transform="rotate(45 {cx+5.5} {cy-4})" fill="{fill}" stroke="{INK}" stroke-width=".8"/>' + t(cx + 5.5, cy - 1.6, k, 6.4, tc, "middle") + t(cx + 16, cy - 1.5, nm, 7.6, INK, "start") + t(cx + 16, cy + 7, ru, 6.2, GREY, "start")
    y += 16 + rows2 * 19 + 2
    lg += f'<rect x="8" y="{y-6}" width="9" height="9" rx="1.5" transform="rotate(45 12.5 {y-1.5})" fill="#3d7fb5" stroke="{INK}" stroke-width=".8"/>' + t(24, y, "транспорт", 7, GREY, "start") + f'<rect x="78" y="{y-6}" width="9" height="9" rx="1.5" transform="rotate(45 82.5 {y-1.5})" fill="#f4b942" stroke="{INK}" stroke-width=".8"/>' + t(94, y, "достопримечательности", 7, GREY, "start") + f'<rect x="198" y="{y-6}" width="9" height="9" rx="1.5" transform="rotate(45 202.5 {y-1.5})" fill="#c0392b" stroke="{INK}" stroke-width=".8"/>' + t(214, y, "жильё", 7, GREY, "start")
    H = round(y + 8)
    return _wrap(W, H, b + f'<rect y="{MH}" width="{W}" height="{H-MH}" fill="#fffaf0"/>' + lg)

def metro_topo():
    W, H = 345, 330
    b = f'<rect width="{W}" height="{H}" fill="#fffaf0"/>'
    x1, y0, dy = 196, 24, 19
    b += f'<path d="M{x1},{y0}V{y0+15*dy}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    ys = 0
    for i, (nm, _, _) in enumerate(L1):
        y = y0 + i * dy; hub = nm.endswith(" 1")
        if hub: ys = y
        b += _dot(x1, y, RED, 5 if not hub else 7) + t(x1 + 12, y + 3.2, nm, 8.4 if not hub else 9.2, INK, "start")
    step = 30
    b += f'<path d="M{x1},{ys}H{x1-6*step}" stroke="{GRN}" stroke-width="6" stroke-linecap="round"/>'
    for j, (nm, _, _) in enumerate(L2):
        x = x1 - j * step
        if j == 0:
            b += f'<circle cx="{x1}" cy="{ys}" r="10" fill="none" stroke="{INK}" stroke-width="2.5"/>'
            continue
        b += _dot(x, ys, GRN, 5) + f'<text transform="translate({x+2:.1f},{ys-9}) rotate(-72)" font-family="{FONT}" font-size="7.8" fill="{INK}">{nm}</text>'
    # вокзал над хабом
    b += put("station", x1 - 50, ys + 26, 24) + t(x1 - 38, ys + 62, "სადგური", 8.5, INK, "middle")
    b += f'<path d="M{x1-30},{ys+30}L{x1-9},{ys+9}" stroke="{GREY}" stroke-width="1.2" stroke-dasharray="3 3"/>'
    # легенда и север в свободном углу
    b += f'<path d="M12,{H-44}H32" stroke="{RED}" stroke-width="5"/>' + t(38, H - 40.5, "წითელი ხაზი", 9, INK, "start") + f'<path d="M12,{H-26}H32" stroke="{GRN}" stroke-width="5"/>' + t(38, H - 22.5, "მწვანე ხაზი", 9, INK, "start")
    b += t(12, 16, "↑ ჩრდილოეთი", 8, GREY, "start")
    return _wrap(W, H, b)

def route_panels():
    W, H = 330, 232
    b = f'<rect width="{W}" height="{H}" fill="#fffaf0"/>'
    pw, ph = 104, 106
    def panel(i, label, drawing):
        cx = 6 + (i % 3) * (pw + 4); cy = 6 + (i // 3) * (ph + 6)
        s = f'<rect x="{cx}" y="{cy}" width="{pw}" height="{ph}" rx="6" fill="#fff" stroke="{GREY}" stroke-width="1"/>' + drawing(cx, cy)
        s += f'<circle cx="{cx+13}" cy="{cy+13}" r="9" fill="{RUST}"/>' + t(cx + 13, cy + 17, str(i + 1), 12, "#fff", "middle") + t(cx + pw / 2, cy + ph - 7, label, 10.5, INK, "middle")
        return s
    b += panel(0, "ბაქანი", lambda x, y: put("train", x + 18, y + 24, 80) + f'<path d="M{x+6},{y+86}H{x+pw-6}" stroke="{INK}" stroke-width="2"/>' + put("traveler", x - 4, y + 46, 42))
    b += panel(1, "სადგური", lambda x, y: put("station", x + 22, y + 18, 60) + put("traveler", x + 52, y + 44, 46))
    b += panel(2, "გასასვლელი", lambda x, y: f'<g transform="translate({x+8},{y+24}) scale(.56)">{_inner_sign("exit")}</g>' + f'<path d="M{x+14},{y+76}H{x+90}M{x+80},{y+68}L{x+90},{y+76}L{x+80},{y+84}" stroke="{RUST}" stroke-width="3" fill="none"/>')
    b += panel(3, "მოედანი", lambda x, y: f'<rect x="{x+6}" y="{y+52}" width="{pw-12}" height="30" rx="5" fill="#e6eadf"/>' + put("traveler", x + 8, y + 24, 56) + f'<rect x="{x+66}" y="{y+40}" width="30" height="30" rx="6" fill="#7b2230"/>' + t(x + 81, y + 62, "M", 20, "#fff", "middle"))
    b += panel(4, "მეტრო", lambda x, y: put("stairs", x + 20, y + 18, 60) + f'<rect x="{x+68}" y="{y+22}" width="26" height="26" rx="5" fill="#7b2230"/>' + t(x + 81, y + 42, "M", 18, "#fff", "middle"))
    b += panel(5, "სასტუმრო", lambda x, y: put("hotel", x + 22, y + 18, 60))
    return _wrap(W, H, b)

def _inner_sign(kind):
    return re.sub(r'^<svg[^>]*>|</svg>$', '', sign("გასასვლელი" if kind == "exit" else "", kind))

# ---------- метро: географическая схема на фоне карты города (OSM) ----------
import citymap as _cm
LANDMARKS = [  # (название, lat, lon, dx, dy, anchor)
    ("ძველი თბილისი", 41.6905, 44.8085, -4, 16, "end"),
    ("სამების ტაძარი", 41.6975, 44.8167, 10, -6, "start"),
    ("მთაწმინდა", 41.6933, 44.7802, -8, 10, "end"),
    ("ვაკის პარკი", 41.7089, 44.7514, 0, 12, "middle"),
]
DISTRICTS = [("საბურთალო", 41.738, 44.740), ("ვაკე", 41.7125, 44.7330), ("ჩუღურეთი", 41.7138, 44.8345), ("კრწანისი", 41.677, 44.810)]
LABEL_POS = {  # станция -> (dx, dy, anchor, rotate)
    "ახმეტელის თეატრი": (-7, 3, "end", 0), "სარაჯიშვილი": (7, 3, "start", 0), "გურამიშვილი": (-7, 3, "end", 0), "ღრმაღელე": (7, 3, "start", 0), "დიდუბე": (-7, 3, "end", 0), "გოცირიძე": (7, 3, "start", 0), "ნაძალადევი": (7, 3, "start", 0),
    "სადგურის მოედანი 1": (8, 0, "start", 0), "მარჯანიშვილი": (7, 3, "start", 0), "რუსთაველი": (-7, 3, "end", 0), "თავისუფლების მოედანი": (-7, 10, "end", 0), "ავლაბარი": (4, -7, "middle", 0), "300 არაგველი": (0, 13, "middle", 0), "ისანი": (0, -8, "middle", 0), "სამგორი": (0, 13, "middle", 0), "ვარკეთილი": (0, -8, "middle", 0),
    "სადგურის მოედანი 2": (-8, -5, "end", 0), "წერეთელი": (3, -6, "start", -40), "ტექნიკური უნივერსიტეტი": (3, 11, "start", 35), "სამედიცინო უნივერსიტეტი": (3, -6, "start", -40), "დელისი": (3, 11, "start", 35), "ვაჟა-ფშაველა": (3, -6, "start", -40), "სახელმწიფო უნივერსიტეტი": (3, 11, "start", 35)}
