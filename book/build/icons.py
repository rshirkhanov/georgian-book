"""Простые SVG-иконки (100x100), одна палитра."""
from geo import INK, BLUE, LBLUE, RUST, LRUST, SAND, GREY, FONT
GREEN = "#7a9a6b"
def S(body, w=100, h=100): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'
def st(f="none", s=INK, w=2): return f'fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
def person(cx, base, hat=None, body=BLUE):
    s = f'<rect x="{cx-9}" y="{base-34}" width="18" height="24" rx="6" {st(body)}/><circle cx="{cx}" cy="{base-42}" r="7.5" {st("#f3dcc4")}/>'
    s += f'<path d="M{cx-5},{base-10}V{base}M{cx+5},{base-10}V{base}" {st(w=3)}/>'
    if hat: s += f'<path d="M{cx-8},{base-46}h16v-4a8,6 0 0 0 -16,0z" {st(hat)}/><path d="M{cx-9},{base-45.5}h18" {st(w=2.4)}/>'
    return s
def win(xs, ys, w=5, h=6): return "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{INK}"/>' for x in xs for y in ys)
I = {}
I["city"] = S(f'<rect x="8" y="46" width="22" height="46" {st(LBLUE)}/><rect x="34" y="26" width="26" height="66" {st(SAND)}/><rect x="64" y="40" width="26" height="52" {st(LRUST)}/>' + win((13, 21), (54, 68, 80)) + win((40, 52), (34, 48, 62, 76)) + win((70, 80), (48, 62, 76)) + f'<path d="M4,92H96" {st()}/>')
I["mountain"] = S(f'<path d="M4,86L38,24L58,56L68,40L96,86Z" {st("#a7b2b8")}/><path d="M38,24L29,40L38,36L45,42L48,38Z" {st("#fff")}/><path d="M68,40L62,50L68,47L73,52Z" {st("#fff")}/><circle cx="82" cy="20" r="7" {st("#f4d27a")}/>')
I["sea"] = S(f'<rect x="4" y="22" width="92" height="66" rx="6" {st(LBLUE)}/>' + "".join(f'<path d="M10,{y}q8,-9 16,0t16,0t16,0t16,0t16,0" {st("none", BLUE)}/>' for y in (44, 62, 78)))
I["river"] = S(f'<rect x="4" y="10" width="92" height="82" rx="6" {st("#dfe8d4", GREEN)}/><path d="M6,24C30,18 30,42 52,46S70,70 62,90" fill="none" stroke="{BLUE}" stroke-width="14" stroke-linecap="round"/><path d="M6,24C30,18 30,42 52,46S70,70 62,90" fill="none" stroke="{LBLUE}" stroke-width="8" stroke-linecap="round"/>')
I["train"] = S(f'<path d="M10,26H64Q92,26 96,58V70H4V32Q4,26 10,26Z" {st(BLUE)}/><path d="M4,56h92" {st("none","#fff",2)}/>' + "".join(f'<rect x="{x}" y="33" width="14" height="14" rx="2" {st("#fff")}/>' for x in (12, 32, 52)) + f'<path d="M72,33H78Q88,35 91,47H72Z" {st("#fff")}/><path d="M2,78H98" {st(w=2.5)}/>' + "".join(f'<circle cx="{x}" cy="74" r="6" {st("#fff")}/>' for x in (22, 36, 66, 80)))
I["wagon"] = S(f'<rect x="4" y="26" width="92" height="44" rx="6" {st(BLUE)}/><path d="M4,56h92" {st("#fff",w=2)}/>' + "".join(f'<rect x="{x}" y="33" width="14" height="14" rx="2" {st("#fff")}/>' for x in (12, 32, 52)) + f'<rect x="76" y="33" width="14" height="30" rx="2" {st(LRUST)}/><path d="M2,78H98" {st(w=2.5)}/>' + "".join(f'<circle cx="{x}" cy="74" r="6" {st("#fff")}/>' for x in (22, 36, 66, 80)))
I["ticket"] = S(f'<path d="M6,22h88v16a8,8 0 0 0 0,16v22H6V54a8,8 0 0 0 0,-16z" {st("#fff7e0")}/><path d="M70,24V76" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 3"/><path d="M14,36h44M14,48h44M14,60h30" {st("none",GREY,3)}/><path d="M76,40h14M76,50h14" {st("none",RUST,3)}/>')
I["passport"] = S(f'<rect x="22" y="10" width="56" height="80" rx="5" {st("#2d4b6b")}/><circle cx="50" cy="42" r="14" fill="none" stroke="#e8c76a" stroke-width="2.4"/><path d="M42,42h16M50,34v16" stroke="#e8c76a" stroke-width="2"/><path d="M34,70h32" stroke="#e8c76a" stroke-width="3"/>')
I["stamp"] = S(f'<rect x="10" y="14" width="80" height="74" rx="4" {st("#fff7e0")}/><path d="M50,14v74" {st("none",GREY,1.2)}/><path d="M16,30h28M16,40h28M16,50h20" {st("none",GREY,2.5)}/><g transform="rotate(-14 70 56)"><circle cx="70" cy="56" r="17" fill="none" stroke="{RUST}" stroke-width="3"/><circle cx="70" cy="56" r="11" fill="none" stroke="{RUST}" stroke-width="1.6"/><path d="M62,56h16" stroke="{RUST}" stroke-width="2.4"/></g>')
I["compartment"] = S(f'<rect x="4" y="6" width="92" height="88" rx="4" {st("#f6f1e6")}/><rect x="40" y="14" width="30" height="26" {st(LBLUE)}/><path d="M55,14V40M40,27H70" {st()}/><rect x="8" y="22" width="26" height="9" rx="2" {st(BLUE)}/><rect x="8" y="58" width="26" height="9" rx="2" {st(BLUE)}/><path d="M8,31v27M34,31v27" {st(w=1.4)}/><rect x="72" y="26" width="20" height="64" rx="2" {st(LRUST)}/><circle cx="76" cy="60" r="2" fill="{INK}"/><path d="M42,64h28v16H42z" {st(SAND)}/>')
I["door"] = S(f'<rect x="26" y="8" width="48" height="86" rx="3" {st(LRUST)}/><rect x="34" y="18" width="32" height="26" {st("#fff")}/><circle cx="64" cy="66" r="3.5" fill="{INK}"/><path d="M12,94H88" {st()}/>')
I["window"] = S(f'<rect x="14" y="14" width="72" height="72" rx="3" {st(LBLUE)}/><path d="M50,14V86M14,50H86" {st(w=3)}/><path d="M24,34l14,-10M60,70l16,-10" {st("none","#fff",2.4)}/>')
I["bed"] = S(f'<path d="M6,78V30M94,78V54" {st(w=3)}/><path d="M6,54H94" {st(w=3)}/><rect x="10" y="40" width="22" height="12" rx="5" {st("#fff")}/><rect x="10" y="50" width="84" height="12" rx="3" {st(BLUE)}/>')
I["tea"] = S(f'<path d="M30,34h34v40a6,6 0 0 1 -6,6H36a6,6 0 0 1 -6,-6z" {st("#e0b88a", INK)}/><path d="M64,42h8a8,8 0 0 1 0,22h-8" {st()}/><path d="M24,84h48" {st(w=3)}/><path d="M42,26q-5,-7 0,-13M52,26q-5,-7 0,-13" {st("none",GREY)}/><path d="M30,48h34" {st(w=1.2)}/>')
I["moon"] = S(f'<rect x="4" y="4" width="92" height="92" rx="8" {st("#2f3f5c")}/><path d="M60,22a26,26 0 1 0 14,46a22,22 0 0 1 -14,-46z" {st("#f4e4a6","#f4e4a6",1)}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff"/>' for x, y in ((20, 24), (30, 72), (78, 30), (82, 62), (66, 80))))
I["sun"] = S(f'<rect x="4" y="4" width="92" height="92" rx="8" {st("#fbe6c8")}/><circle cx="50" cy="64" r="20" {st("#f4b942","#f4b942",1)}/><path d="M50,28V20M22,40l-6,-6M78,40l6,-6M12,64H4M96,64h-8" {st("none","#f4b942",3)}/><path d="M4,70H96V92a8,8 0 0 1 -8,4H12a8,8 0 0 1 -8,-4z" {st("#9bb28a",GREY,1)}/>')
I["border"] = S(f'<rect x="0" y="0" width="50" height="100" fill="{LRUST}"/><rect x="50" y="0" width="50" height="100" fill="{SAND}"/><path d="M50,0V100" stroke="{RUST}" stroke-width="2.4" stroke-dasharray="6 5"/><rect x="20" y="56" width="60" height="8" {st("#fff")}/><path d="M28,56l10,8M44,56l10,8M60,56l10,8" {st("none",RUST,3)}/><path d="M20,48V82M80,48V82" {st(w=4)}/>')
I["guard"] = S(person(50, 92, hat="#46604a", body="#6b8f5c"))
I["conductor"] = S(person(50, 92, hat=RUST, body=RUST))
I["traveler"] = S(person(44, 92, body=BLUE) + f'<rect x="60" y="70" width="22" height="18" rx="3" {st("#c9a46b")}/><path d="M66,70v-5h10v5" {st()}/>')
I["tick"] = S(f'<circle cx="50" cy="50" r="38" {st("#dcebd3", GREEN, 3)}/><path d="M32,52l13,13l24,-28" {st("none", GREEN, 7)}/>')
I["cross"] = S(f'<circle cx="50" cy="50" r="38" {st(LRUST, RUST, 3)}/><path d="M35,35L65,65M65,35L35,65" {st("none", RUST, 7)}/>')
I["up"] = S(f'<path d="M50,88V16M26,40L50,14L74,40" {st("none", RUST, 8)}/>')
I["down"] = S(f'<path d="M50,12V84M26,60L50,86L74,60" {st("none", RUST, 8)}/>')
I["here"] = S(f'<path d="M50,90C28,60 24,50 24,38a26,26 0 0 1 52,0c0,12 -4,22 -26,52z" {st(RUST,"#fff",3)}/><circle cx="50" cy="38" r="9" fill="#fff"/>')
I["nest"] = S(f'<rect x="6" y="14" width="88" height="76" rx="12" {st(LRUST, RUST, 2.5)}/><circle cx="50" cy="56" r="14" {st(RUST,"#fff",2)}/>')
I["from"] = S(f'<circle cx="26" cy="50" r="18" {st(LRUST, RUST, 2.5)}/><circle cx="26" cy="50" r="4" fill="{RUST}"/><path d="M44,50H90M76,36L90,50L76,64" {st("none", INK, 4)}/>')
I["pointer"] = S(f'<path d="M8,8L56,34L36,40L48,64L38,70L26,46L12,60Z" {st(RUST,"#fff",2)}/>')

I["station"] = S(f'<rect x="8" y="34" width="84" height="56" {st(SAND)}/><path d="M4,34L50,10L96,34Z" {st(LRUST)}/><circle cx="50" cy="30" r="8" {st("#fff")}/><path d="M50,30V25M50,30L54,32" {st(w=1.6)}/>' + "".join(f'<rect x="{x}" y="50" width="12" height="16" {st("#fff")}/>' for x in (16, 70)) + f'<rect x="40" y="58" width="20" height="32" {st(BLUE)}/>')
I["staff"] = S(person(50, 92, body="#6b8f5c") + f'<path d="M45,58h10" {st(w=2)}/><rect x="46" y="62" width="8" height="6" rx="1" {st("#fff")}/>')
I["suitcase"] = S(f'<rect x="16" y="34" width="68" height="50" rx="6" {st("#c9a46b")}/><path d="M38,34v-8h24v8" {st()}/><path d="M16,52H84" {st(w=1.6)}/><rect x="45" y="48" width="10" height="8" rx="1" {st("#fff")}/>' + f'<circle cx="26" cy="88" r="3" fill="{INK}"/><circle cx="74" cy="88" r="3" fill="{INK}"/>')
I["stairs"] = S(f'<path d="M8,88V72H28V56H48V40H68V24H92V88Z" {st(SAND)}/><path d="M8,72H28M28,56H48M48,40H68M68,24H92" {st(w=2.4)}/>')
I["lift"] = S(f'<rect x="22" y="8" width="56" height="84" rx="4" {st(LBLUE)}/><path d="M50,8V92" {st(w=1.6)}/><path d="M35,38V24M30,30L35,24L40,30M65,24V38M60,32L65,38L70,32" {st("none",RUST,2.6)}/>')
I["left"] = S(f'<path d="M88,50H14M38,26L14,50L38,74" {st("none", RUST, 8)}/>')
I["right"] = S(f'<path d="M12,50H86M62,26L86,50L62,74" {st("none", RUST, 8)}/>')
I["hotel"] = S(f'<rect x="14" y="20" width="72" height="72" {st(LRUST)}/>' + "".join(f'<rect x="{x}" y="{y}" width="10" height="10" {st("#fff")}/>' for x in (24, 45, 66) for y in (30, 48)) + f'<rect x="40" y="68" width="20" height="24" {st(BLUE)}/><path d="M46,10l4,6l4,-6" {st("#f4d27a")}/>')
I["on"] = S(f'<path d="M6,70H94" {st(w=3)}/><circle cx="50" cy="52" r="10" {st(RUST,"#fff",2)}/><path d="M50,36V24M44,30L50,24L56,30" {st("none",GREY,2.4)}/>')
I["info"] = S(f'<circle cx="50" cy="50" r="38" {st(BLUE,INK,2.5)}/><circle cx="50" cy="30" r="4.5" fill="#fff"/><path d="M50,42V70" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
def write_all(outdir, geo):
    import os
    os.makedirs(outdir, exist_ok=True)
    for k, v in I.items(): open(os.path.join(outdir, f"icon_{k}.svg"), "w", encoding="utf8").write(v)
    open(os.path.join(outdir, "icon_country.svg"), "w", encoding="utf8").write(geo.georgia_icon())
    for _n, _f in (("Azerbaijan", "az"), ("Armenia", "am")): open(os.path.join(outdir, f"icon_country_{_f}.svg"), "w", encoding="utf8").write(geo.georgia_icon(name=_n))
