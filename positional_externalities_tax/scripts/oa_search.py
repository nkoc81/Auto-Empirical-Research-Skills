"""OpenAlex title/abstract search helper. Usage: python3 scripts/oa_search.py <out.tsv> "<label>|<query>|<filter-extra>" ...
Writes one row per hit: label, year, cites, type, source, doi, title. Searches use title_and_abstract.search
(or title.search if the query starts with 'T:'), ordered by relevance."""
import json, sys, time, urllib.parse, urllib.request
UA = {"User-Agent": "academic-literature-search/1.0"}
out = open(sys.argv[1], "a", encoding="utf-8")
for spec in sys.argv[2:]:
    label, q, *extra = spec.split("|")
    field = "title.search" if q.startswith("T:") else "title_and_abstract.search"
    q = q[2:] if q.startswith("T:") else q
    flt = f"{field}:{q}" + ("," + extra[0] if extra and extra[0] else "")
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"filter": flt, "per_page": 25, "sort": "relevance_score:desc",
          "select": "doi,title,publication_year,cited_by_count,type,primary_location"})
    for _ in range(3):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60)); break
        except Exception as e:
            time.sleep(5); r = {"results": [], "meta": {"count": f"ERR {e}"}}
    print(f"== {label} [{r['meta'].get('count')}] {q}")
    for w in r["results"]:
        src = (((w.get("primary_location") or {}).get("source")) or {}).get("display_name") or ""
        doi = (w.get("doi") or "").replace("https://doi.org/", "")
        row = [label, str(w.get("publication_year")), str(w.get("cited_by_count")), w.get("type") or "", src[:45], doi, (w.get("title") or "")[:110]]
        out.write("\t".join(row) + "\n")
        print("  " + " | ".join(row[1:]))
    time.sleep(0.5)
