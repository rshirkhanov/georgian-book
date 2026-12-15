"""Фонетическая транскрипция из Викисловаря (шаблон ka-IPA, en.wiktionary.org), с кэшем."""
import json, os, re, urllib.request, urllib.parse, time
CACHE = os.path.join(os.path.dirname(__file__), "data", "ipa_cache.json")
def load():
    return json.load(open(CACHE, encoding="utf8")) if os.path.exists(CACHE) else {}
def ensure(tokens):
    c = load(); todo = sorted(t for t in set(tokens) if t and t not in c)
    for i in range(0, len(todo), 40):
        part = todo[i:i + 40]
        text = "".join(f"@@{k}@@{{{{ka-IPA|{w}}}}}" for k, w in enumerate(part))
        u = "https://en.wiktionary.org/w/api.php?" + urllib.parse.urlencode({"action": "expandtemplates", "text": text, "prop": "wikitext", "format": "json", "formatversion": 2})
        r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "personal-study-book/1.0"}), timeout=60))
        out = r["expandtemplates"]["wikitext"]
        for k, w in enumerate(part):
            m = re.search(rf"@@{k}@@(.*?)(?=@@{k+1}@@|$)", out, re.S)
            seg = m.group(1) if m else ""
            s = re.search(r'<span class="IPA nowrap">(.*?)</span>', seg, re.S)
            c[w] = re.sub(r"^\[|\]$", "", re.sub(r"<[^>]+>", "", s.group(1))).strip() if s else ""
        time.sleep(0.3)
    json.dump(c, open(CACHE, "w", encoding="utf8"), ensure_ascii=False, indent=0)
    return c
