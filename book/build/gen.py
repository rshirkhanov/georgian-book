import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import geo, icons, lib, ch0, realia, cover
ROOT = os.path.join(os.path.dirname(__file__), "..")
icons.write_all(os.path.join(ROOT, "figures"), geo)
w = lambda n, s: open(os.path.join(ROOT, "figures", n + ".svg"), "w", encoding="utf8").write(s)
w("map_main", geo.map_main()); w("map_route", geo.map_route())
for n, h in (("ge", "Georgia"), ("az", "Azerbaijan"), ("am", "Armenia"), ("tr", "Turkey"), ("ru", "Russia")): w("mini_" + n, geo.minimap(h))
w("mini_tbilisi", geo.minimap("Georgia", "თბილისი")); w("mini_baku", geo.minimap("Azerbaijan", "ბაქო"))
w("mini_yerevan", geo.minimap("Armenia", "ერევანი")); w("mini_ankara", geo.minimap("Turkey", None, False, 200, 130, None, ("ანკარა", "W"))); w("mini_moscow", geo.minimap("Russia", None, False, 200, 130, None, ("მოსკოვი", "N"))); w("mini_tehran", geo.minimap("Iran", None, False, 200, 130, None, ("თეირანი", "S")))
w("mini_gardabani", geo.minimap("Georgia", "გარდაბანი"))
w("mini_q_tbilisi", geo.minimap((), "თბილისი", True)); w("mini_q_baku", geo.minimap((), "ბაქო", True))
w("ticket", realia.ticket()); w("sign_border", realia.sign_border())
w("platform_day", realia.platform(False)); w("platform_night", realia.platform(True))
w("window_night", realia.window("night")); w("window_morning", realia.window("morning")); w("bunks", realia.bunks()); w("icon_map", realia.map_icon())
for p in range(4): w(f"strip{p}", realia.strip(p))
for p in range(3): w(f"strip3_{p}", realia.strip(p, ("ბაქო", "გარდაბანი", "თბილისი")))
for fn, txt, kind in (("exit","გასასვლელი","exit"),("enter","შესასვლელი","enter"),("ticket","სალარო","ticket"),("info","ინფორმაცია","info"),("metro","მეტრო","metro")): w("sign_"+fn, realia.sign(txt, kind))
w("board", realia.board()); w("platform_arrival", realia.platform_arrival()); w("station_plan", realia.station_plan()); w("metro_lines", realia.metro_lines())
for p in range(4): w(f"strip2_{p}", realia.strip(p, ("ბაქანი", "გასასვლელი", "მოედანი", "მეტრო"), "traveler"))
w("cover", cover.cover()); w("metro_geo", realia.metro_geo_city()); w("route_panels", realia.route_panels())
import importlib
chapters = [("ch0", ch0)]
import wikt
import ch1, ch2, ch3
chapters += [("ch1", ch1), ("ch2", ch2), ("ch3", ch3)]
# прогон 1: собрать слова, подтянуть транскрипцию из Викисловаря
for _m in (ch0, ch1, ch2, ch3): lib.reset_book() if _m is ch0 else None; _m.build(); lib.commit()
wikt.ensure(lib.TOKENS); lib.reload_cache(); lib.MISSING.clear()
stats = ["# Статистика глав (скрипт book/build/gen.py)\n"]
body = '#import "template.typ": *\n'
lib.reset_book()
for name, m in chapters:
    t, log = m.build(); lib.commit()
    t = re.sub(r'(#chapter\([^\n]*\)\n)#pagebreak\(weak: true\)\n', r'\1', t)
    t += "\n#dbg()\n"  # заголовок главы + первый раздел на одной странице
    open(os.path.join(ROOT, name.replace("ch", "ch0") + ".typ" if len(name) == 3 else name + ".typ"), "w", encoding="utf8").write(t)
    n, rows = lib.stats(log, m.NEW)
    nw = len(rows); low = [(l, c) for l, c in rows if c < 3]
    stats.append(f"## {name}\n- токенов: {n}; новых слов: {nw} ({100*nw/n:.0f}% токенов, если считать по одному разу — см. правило §8)\n- реже 3 раз в главе: " + (", ".join(f"{l}({c})" for l, c in low) or "нет") + "\n")
import re as _re
texts = {}
lib.reset_book()
for name, m in chapters:
    t, log = m.build(); lib.commit(); texts[name] = [_re.sub(r"[^ა-ჰ]", "", tk) for l in log for tk in l.split() if _re.sub(r"[^ა-ჰ]", "", tk)]
stats.append("## Повторы слов в двух следующих главах (≥2)\n(Информационно: с 2026-12-12 повторение закрепляется контрольными главами раз в 5 глав, см. decisions.md; в тексте — естественные возвраты.)\n")
for i, (name, m) in enumerate(chapters):
    nxt = [texts[n] for n, _ in chapters[i+1:i+3]]
    if not nxt: continue
    bad = []
    for lem, rx in m.NEW.items():
        cnt = sum(1 for tx in nxt for tk in tx if _re.fullmatch(rx, tk))
        if cnt < 2: bad.append(f"{lem}({cnt})")
    stats.append(f"- {name}: " + (", ".join(bad) or "все ≥2") + "\n")
stats.append("\n## Слова глав с режимом sparse, которых нет ни в прошлых главах, ни в NEW: " + (", ".join(sorted(set(lib.WARN))) or "нет") + "\n")
stats.append("\n## Слова без транскрипции из Викисловаря (запасной вариант): " + (", ".join(sorted(lib.MISSING)) or "нет") + "\n")
open(os.path.join(ROOT, "stats.md"), "w", encoding="utf8").write("\n".join(stats))
print("\n".join(stats))
