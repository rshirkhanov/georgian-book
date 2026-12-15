"""Общие функции: транскрипция, Typst-хелперы, статистика."""
import re
LET = {"ა":"ɑ","ბ":"b","გ":"g","დ":"d","ე":"ɛ","ვ":"v","ზ":"z","თ":"tʰ","ი":"i","კ":"kʼ","ლ":"l","მ":"m","ნ":"n","ო":"ɔ","პ":"pʼ","ჟ":"ʒ","რ":"r","ს":"s","ტ":"tʼ","უ":"u","ფ":"pʰ","ქ":"kʰ","ღ":"ʁ","ყ":"qʼ","შ":"ʃ","ჩ":"tʃʰ","ც":"tsʰ","ძ":"dz","წ":"tsʼ","ჭ":"tʃʼ","ხ":"χ","ჯ":"dʒ","ჰ":"h"}
OVERRIDE = {}  # слово -> транскрипция (если автомат ошибается)
VOICED = set("bdgzʒvʁ") ; 
import wikt as _wikt
_CACHE = _wikt.load()
TOKENS = set()
MISSING = set()
def ipa(word):
    w = re.sub(r"[^ა-ჰ]", "", word)
    if not w: return ""
    TOKENS.add(w)
    if _CACHE.get(w): return _CACHE[w]
    MISSING.add(w)
    return "".join(LET.get(c, c) for c in w)  # запасной вариант (не из Викисловаря)
def reload_cache():
    global _CACHE
    _CACHE = _wikt.load()
def tokens(line):
    return line.split()
def isgeo(t): return bool(re.search(r"[ა-ჰ]", t))

LOG = []
CTX = {"new": {}, "gloss": {}, "seen": set(), "tok": {}, "sparse": False}
KNOWN = set()   # слова всех предыдущих глав (для режима sparse)
WARN = []       # слова режима sparse, которых нет ни в предыдущих главах, ни в NEW
_cur = set()
_shown = set()   # формы, уже показанные с транскрипцией в этом проходе
def start(new, gloss, tok=None, sparse=False, ipa=False):
    CTX["new"], CTX["gloss"], CTX["seen"], CTX["tok"], CTX["sparse"] = new, gloss, set(), dict(tok or {}), sparse
    CTX["lectio_open"] = False; CTX["ipa"] = ipa
    _cur.clear(); _shown.clear()
def commit():
    """Конец главы: её слова становятся известными."""
    KNOWN.update(_cur); _cur.clear()
def reset_book():
    KNOWN.clear(); WARN.clear(); _cur.clear(); _shown.clear()
def _first(t):
    """(первое ли вхождение новой леммы в главе, перевод)."""
    w = re.sub(r"[^ა-ჰ]", "", t)
    if w in CTX["tok"]: return True, CTX["tok"].pop(w)
    for lem, rx in CTX["new"].items():
        if lem.startswith("-"): continue
        if re.fullmatch(rx, w):
            if lem in CTX["seen"]: return False, ""
            CTX["seen"].add(lem); return True, CTX["gloss"].get(lem, "")
    return False, ""
def _gloss(t): return _first(t)[1]
def _is_new_lemma(w): return any(re.fullmatch(rx, w) for lem, rx in CTX["new"].items() if not lem.startswith("-"))
def L(line, cls=None):
    """Строка Lectio -> Typst: чистый грузинский текст, без подстрочных перевода и транскрипции.
    Перевод и транскрипция новых слов — только в блоках лексики (vocab, cards)."""
    LOG.append(line)
    for t in tokens(line):
        if not isgeo(t): continue
        w = re.sub(r"[^ა-ჰ]", "", t); _cur.add(w)
        first, _ = _first(t)
        seen_form = w in KNOWN or w in _shown
        if first or (_is_new_lemma(w) and not seen_form): _shown.add(w)
        elif not seen_form and not _is_new_lemma(w) and CTX["sparse"]: WARN.append(w)
    if CTX.get("ipa"):
        parts = []
        for t in tokens(line):
            g = t.replace('"', '\\"')
            parts.append(f'("{g}", "{ipa(t) if isgeo(t) else ""}", "")')
        return "#L(" + ", ".join(parts) + ")"
    g = line.replace("\\", "\\\\").replace('"', '\\"')
    return f'#Lp("{g}")'

def lines(*ls): return "\n".join(L(x) for x in ls)
def scene(pic, wd, *ls, gap="10pt"):
    return f'#scene("{pic}", {wd}, [\n{lines(*ls)}\n])\n'
def scene2(a, b, wd, *ls):
    return f'#scene2("{a}", "{b}", {wd}, [\n{lines(*ls)}\n])\n'
def cols(*ls, n=2):
    """Строки Lectio в сетке из n колонок."""
    return f'#grid(columns: (1fr,) * {n}, column-gutter: 8pt, row-gutter: 4pt, ' + ", ".join("[" + L(x) + "]" for x in ls) + ')\n#v(GAP)\n'
def pairs(rows, n=5):
    """Слово + подпись (цифра, перевод) под ним, в сетке из n колонок."""
    cs = ", ".join(f'[{L(ge)}#v(-4pt)#text(size: HINT, fill: rgb("#7a5a3a"))[{ru}]]' for ge, ru in rows)
    return f'#grid(columns: (1fr,) * {n}, column-gutter: 6pt, row-gutter: 6pt, {cs})\n#v(GAP)\n'
def tiles(wd, *cells):
    """cells: (картинка, строка1, строка2, …); по два в ряд, картинка над текстом."""
    cs = ", ".join(f'tile("{c[0]}", {wd}, [\n{lines(*c[1:])}\n])' for c in cells)
    return f'#tiles({cs})\n#v(GAP)\n'
def info(txt): return "#v(GAP)\n#info[" + txt + "]\n"
def fill(*blocks):
    """Заполнитель конца страницы: варианты от большего к меньшему (Typst-код)."""
    return "#fill(" + ", ".join("[\n" + b + "\n]" for b in blocks) + ")\n"
def sec(t, brk=True):
    """Блок = с новой страницы. Подразделы Lectio идут потоком внутри блока Lectio (кроме первого в главе)."""
    CTX["lectio_open"] = t.startswith("Lectio")
    return f'#pagebreak(weak: true)\n#sec("{t}")\n'
def vocab(n=4, rowgap=6):
    """Словарик главы: слова, впервые введённые в этой главе (в порядке появления), с транскрипцией и переводом."""
    seen, out = set(), []
    for line in LOG:
        for t in tokens(line):
            w = re.sub(r"[^ა-ჰ]", "", t)
            for lem, rx in CTX["new"].items():
                if lem.startswith("-") or lem in seen: continue
                if re.fullmatch(rx, w):
                    seen.add(lem)
                    gl = CTX["gloss"].get(lem, "")
                    if gl: out.append((lem, gl))
                    break
    cs = ", ".join(f'[#text(size: GINL)[{g}] #h(3pt) #text(size: TINY, fill: grey)[[{ipa(g)}]] \\ #text(size: HINT, fill: rgb("#7a5a3a"))[{ru}]]' for g, ru in out)
    return f'#grid(columns: (1fr,) * {n}, column-gutter: 6pt, row-gutter: {rowgap}pt, {cs})\n'
def phrases(rows, ru_first=False):
    """Таблица «грузинская фраза | перевод» (для блоков «Что ты услышишь», сопоставлений)."""
    cs = ", ".join(f'[{L(ge)}], [#hint[{ru}]]' for ge, ru in rows)
    return f'#grid(columns: (1fr, 1fr), row-gutter: 9pt, column-gutter: 8pt, align: horizon, {cs})\n#v(GAP)\n'
def task(txt, *items, answers=None):
    """Задание: подсказка, пронумерованные строки по-грузински, ответы мелко."""
    rows = []
    for i, x in enumerate(items, 1):
        rows.append(L(f"{i}. {x}") if isgeo(x) else f'#block(below: LINEGAP, text(size: BODY, [{i}. {x}]))')
    t = f'#hint[{txt}]\n#v(4pt)\n' + "\n".join(rows) + "\n"
    if answers: t += f'#v(2pt)\n#tiny[Ответы: {answers}]\n'
    return t + '#v(GAP)\n'
def brk():
    """Явный перенос на следующую страницу внутри раздела (продолжение того же блока)."""
    return "#pagebreak(weak: true)\n"
def secfig(t, fig, gap=4, wd="100%"):
    """Раздел с картинкой в начале (с новой страницы)."""
    return sec(t) + f'#align(center, fig("{fig}", wd: {wd}))\n#v({gap}pt)\n'
def cards(items, cols=3):
    """items: (иконка, грузинское слово, рус. пояснение или '')"""
    cs = ", ".join(f'card("{i}", "{g}", "{r}")' for i, g, r in items)
    return f'#grid(columns: (1fr,) * {cols}, row-gutter: 14pt, column-gutter: 6pt, {cs})\n'

def stats(chapter_text, newwords, prev=None):
    """newwords: {лемма: regex}. Возвращает таблицу."""
    toks = [re.sub(r"[^ა-ჰ]", "", t) for l in chapter_text for t in tokens(l)]
    toks = [t for t in toks if t]
    rows = []
    for lem, rx in newwords.items():
        n = sum(1 for t in toks if re.fullmatch(rx, t))
        rows.append((lem, n))
    return len(toks), rows
