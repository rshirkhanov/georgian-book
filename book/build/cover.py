"""Обложка: виды Грузии (Кавказ, церковь на холме, дома Тбилиси с балконами, Мтквари)."""
INK = "#2f4858"
def st(f, s=INK, w=1.6): return f'fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
def fir(x, y, h, c="#5f8a5a"):
    out = f'<path d="M{x},{y-h}L{x+h*.32:.1f},{y-h*.45:.1f}H{x+h*.18:.1f}L{x+h*.42:.1f},{y}H{x-h*.42:.1f}L{x-h*.18:.1f},{y-h*.45:.1f}H{x-h*.32:.1f}Z" {st(c, INK, 1.3)}/>'
    return out + f'<path d="M{x},{y}V{y+5}" {st("none", INK, 1.6)}/>'
def house(x, y, w, h, col, roof="#b5623d"):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {st(col)}/><path d="M{x-3},{y}L{x+w/2:.1f},{y-9}L{x+w+3},{y}Z" {st(roof)}/>'
    s += f'<rect x="{x+w*.15:.1f}" y="{y+h*.18:.1f}" width="{w*.22:.1f}" height="{h*.26:.1f}" {st("#fff7e0", INK, 1)}/>'
    s += f'<rect x="{x+w*.62:.1f}" y="{y+h*.18:.1f}" width="{w*.22:.1f}" height="{h*.26:.1f}" {st("#fff7e0", INK, 1)}/>'
    # деревянный балкон — примета старого Тбилиси
    s += f'<rect x="{x-4}" y="{y+h*.55:.1f}" width="{w+8}" height="{h*.2:.1f}" {st("#8a5a3a", INK, 1.2)}/><path d="M{x-4},{y+h*.75:.1f}v5M{x+w+4},{y+h*.75:.1f}v5" {st("none", INK, 1.2)}/>'
    return s
def cover():
    b = '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe3ee"/><stop offset="1" stop-color="#fbe6c8"/></linearGradient></defs>'
    b += '<rect width="420" height="300" rx="10" fill="url(#sky)"/>'
    b += f'<circle cx="332" cy="62" r="24" {st("#f7c85a", "#f4b942", 1)}/>'
    # дальний хребет
    b += f'<path d="M0,170L40,120L66,142L104,88L140,134L176,104L214,150L252,96L290,140L332,110L372,148L420,118V190H0Z" {st("#b8c7d3", "#8aa0b2", 1.4)}/>'
    for (x, y, w) in ((104, 88, 16), (252, 96, 16), (176, 104, 12), (332, 110, 12), (40, 120, 12)):
        b += f'<path d="M{x},{y}L{x-w},{y+w*1.35:.1f}L{x-w*.35:.1f},{y+w:.1f}L{x},{y+w*1.45:.1f}L{x+w*.4:.1f},{y+w:.1f}L{x+w},{y+w*1.35:.1f}Z" {st("#fff", "#8aa0b2", 1)}/>'
    # Казбек — главная вершина
    b += f'<path d="M110,200L196,64L222,106L246,84L330,200Z" {st("#9fb0bf", INK, 1.8)}/>'
    b += f'<path d="M196,64L172,112L190,104L204,124L216,100L222,106L206,84Z" {st("#fff", INK, 1.4)}/><path d="M246,84L232,112L246,106L258,122L268,104Z" {st("#fff", INK, 1.4)}/>'
    # предгорья
    b += f'<path d="M0,214C60,190 120,206 180,200S300,184 420,204V300H0Z" {st("#9bb28a", "#6c8a5c", 1.6)}/>'
    for x, y, h in ((300, 224, 26), (318, 230, 20), (338, 222, 30), (360, 232, 22), (22, 222, 24), (44, 228, 18)):
        b += fir(x, y, h)
    # холм с церковью (по мотивам Гергети)
    b += f'<path d="M30,262C60,214 120,212 164,238C190,252 214,262 230,270V300H30Z" {st("#c8b27a", "#9a8450", 1.6)}/>'
    b += f'<rect x="92" y="204" width="38" height="24" {st("#e6d9bf")}/><rect x="102" y="192" width="18" height="14" {st("#e6d9bf")}/><path d="M99,192L111,178L123,192Z" {st("#b5623d")}/><path d="M111,178V170M107,173h8" {st("none", INK, 1.6)}/><path d="M104,228v-10a6,6 0 0 1 12,0v10Z" {st("#6b4f3a", INK, 1.2)}/>'
    b += fir(70, 246, 22) + fir(150, 250, 18)
    # дома Тбилиси на правом берегу
    b += f'<path d="M230,270C270,250 330,236 420,240V300H230Z" {st("#d9c7a0", "#b09a6a", 1.4)}/>'
    for x, y, w, h, c in ((262, 246, 22, 22, "#e8b9a0"), (292, 240, 24, 26, "#9fc3d6"), (324, 238, 22, 28, "#f2dba0"), (354, 242, 24, 24, "#c9d8a8"), (386, 246, 22, 22, "#e8b9a0")):
        b += house(x, y, w, h, c)
    # река
    b += f'<path d="M0,282C80,270 150,292 240,280S360,280 420,270V300H0Z" {st("#8cc0dc", "#4c83a8", 1.6)}/>'
    for y in (288, 294):
        b += f'<path d="M20,{y}q8,-5 16,0t16,0M190,{y-4}q8,-5 16,0t16,0M330,{y-2}q8,-5 16,0t16,0" {st("none", "#fff", 1.6)}/>'
    # пешеходный мостик
    b += f'<path d="M196,276Q250,252 304,276" {st("none", INK, 3)}/><path d="M196,278H304" {st("none", INK, 2)}/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 300" width="420" height="300">{b}</svg>'
