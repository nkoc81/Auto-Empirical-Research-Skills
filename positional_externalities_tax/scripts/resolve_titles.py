"""Resolve 'key<TAB>title<TAB>first-author surname' to a DOI via OpenAlex title search; the hit is accepted only if
the normalised title matches closely and the first author's surname appears among the authorships.
Writes data/resolved_<name>.tsv: key, status, doi, year, type, source, title_found, authors."""
import json, re, sys, time, unicodedata, urllib.parse, urllib.request
from difflib import SequenceMatcher
UA = {"User-Agent": "academic-literature-search/1.0"}
def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]", " ", s).split()
inp = sys.argv[1]; out = open(inp.replace("candidates", "resolved"), "w", encoding="utf-8")
for line in open(inp, encoding="utf-8"):
    key, title, author = line.rstrip("\n").split("\t")
    q = " ".join(norm(title)[:12])
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"filter": f"title.search:{q}", "per_page": 10,
          "select": "doi,title,publication_year,type,primary_location,authorships,cited_by_count"})
    res = []
    for _ in range(3):
        try: res = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))["results"]; break
        except Exception: time.sleep(5)
    best = None
    for w in res:
        sim = SequenceMatcher(None, " ".join(norm(title)), " ".join(norm(w.get("title")))).ratio()
        names = " ".join(" ".join(norm(a["author"]["display_name"])) for a in w.get("authorships", []))
        aok = all(t in names for t in norm(author))
        score = sim + (0.5 if aok else 0) + (0.2 if w.get("type") == "article" else 0) + (0.1 if w.get("doi") and "ssrn" not in w["doi"] and "nber" not in w["doi"] else 0)
        if sim > 0.8 and aok and (best is None or score > best[0]): best = (score, w)
    if best:
        w = best[1]; src = (((w.get("primary_location") or {}).get("source")) or {}).get("display_name") or ""
        au = "; ".join(a["author"]["display_name"] for a in w["authorships"][:6])
        out.write("\t".join([key, "FOUND", (w.get("doi") or "").replace("https://doi.org/", ""), str(w["publication_year"]), w["type"], src, w["title"], au]) + "\n")
    else:
        out.write("\t".join([key, "NOT_FOUND", "", "", "", "", title, author]) + "\n")
    time.sleep(0.3)
