"""Retry missing abstracts via Semantic Scholar (slow pace) and Europe PMC; update data/meta_list_all.json in place."""
import json, time, urllib.request, urllib.parse
UA = {"User-Agent": "academic-reference-check/1.0"}
p = "data/meta_list_all.json"; d = json.load(open(p))
dois = dict(l.rstrip("\n").split("\t") for l in open("data/list_all.txt"))
for k, v in d.items():
    if not v or v.get("abstract"): continue
    doi = dois[k]; got = None
    for _ in range(3):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(f"https://api.semanticscholar.org/graph/v1/paper/DOI:{urllib.parse.quote(doi)}?fields=abstract", headers=UA), timeout=40))
            got = r.get("abstract"); break
        except urllib.error.HTTPError as e:
            if e.code == 404: break
            time.sleep(8)
        except Exception: time.sleep(8)
    if not got:
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request("https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode({"query": f'DOI:"{doi}"', "resultType": "core", "format": "json"}), headers=UA), timeout=40))
            res = r.get("resultList", {}).get("result", [])
            if res: got = res[0].get("abstractText")
        except Exception: pass
    if got:
        v["abstract"] = got; v["abstract_source"] = "semanticscholar/europepmc"
    print(k, "OK" if got else "none", flush=True)
    time.sleep(3.5)
json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
