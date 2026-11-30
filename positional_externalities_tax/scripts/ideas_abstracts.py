"""Fill missing abstracts from RePEc/IDEAS: search the title, open the matching article page, read the abstract
block. Saves raw pages in data/cache/ideas_<key>.html. Updates data/meta_list_all.json (abstract_source='ideas')."""
import json, re, html, time, urllib.parse, urllib.request
from difflib import SequenceMatcher
UA = {"User-Agent": "academic-reference-check/1.0"}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read().decode("utf-8", "ignore")
p = "data/meta_list_all.json"; d = json.load(open(p))
for k, v in d.items():
    if not v or v.get("abstract"): continue
    title = v["title"]
    try:
        s = get("https://ideas.repec.org/cgi-bin/htsearch?" + urllib.parse.urlencode({"q": title, "ul": "", "cmd": "Search!", "wf": "4BFF", "s": "R"}))
    except Exception as e:
        print(k, "search-fail", e); time.sleep(2); continue
    cands = re.findall(r'<a href="(https?://ideas\.repec\.org/a/[^"]+\.html)"[^>]*>(.*?)</a>', s)
    best = None
    for u, t in cands:
        t = html.unescape(re.sub(r"<[^>]+>", "", t))
        r = SequenceMatcher(None, t.lower(), title.lower()).ratio()
        if r > 0.85 and (best is None or r > best[0]): best = (r, u)
    if not best: print(k, "no-match"); time.sleep(1.5); continue
    try: pg = get(best[1])
    except Exception as e: print(k, "page-fail"); continue
    open(f"data/cache/ideas_{k}.html", "w").write(pg)
    m = re.search(r'<div id="abstract-body">(.*?)</div>', pg, flags=re.S)
    ab = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(1)))).strip() if m else ""
    if ab and "No abstract is available" not in ab:
        v["abstract"] = ab; v["abstract_source"] = "ideas (" + best[1] + ")"; print(k, "OK")
    else: print(k, "page-no-abstract")
    time.sleep(1.5)
json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
