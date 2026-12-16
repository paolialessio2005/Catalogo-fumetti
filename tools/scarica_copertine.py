#!/usr/bin/env python3
"""Cerca su Comic Vine le copertine degli albi e salva SOLO gli URL in data/comics.json.
La chiave NON va scritta nel codice: usa la variabile d'ambiente COMICVINE_API_KEY.
Uso: COMICVINE_API_KEY=... python3 tools/scarica_copertine.py
"""
import json, os, re, sys, time, urllib.parse, urllib.request
KEY = os.environ.get("COMICVINE_API_KEY")
if not KEY: sys.exit("Imposta COMICVINE_API_KEY")
P = os.path.join(os.path.dirname(__file__), "..", "data")
data = json.load(open(os.path.join(P, "comics.json"), encoding="utf-8"))
norm = lambda s: re.sub(r"[^a-z0-9]+", " ", re.sub(r"\(\d{4}\)", "", s.lower())).replace(" the ", " ").strip().removeprefix("the ").strip()
def search(q, offset=0):
    url = "https://comicvine.gamespot.com/api/search/?" + urllib.parse.urlencode(dict(api_key=KEY, format="json", resources="issue", query=q, limit=100, offset=offset, field_list="id,issue_number,volume,image,cover_date"))
    req = urllib.request.Request(url, headers={"User-Agent": "catalogo-fumetti-script"})
    return json.load(urllib.request.urlopen(req, timeout=30)).get("results", [])
found = 0
for c in data["comics"]:
    if c["type"].startswith("Omnibus") or "Omnibus" in c["series"]: continue
    name = norm(c["series"]); year = int(c["date"][:4])
    if c.get("cover"): continue
    q = f'{c["series"].split(" (")[0]} {c["number"]}'
    res = []
    try:
        for off in (0, 100, 200): res += search(q, off); time.sleep(1)
    except Exception as e: print("errore", c["id"], e)
    best = None
    for r in res:
        v = (r.get("volume") or {}).get("name") or ""
        if str(r.get("issue_number")) != str(c["number"]) or norm(v) != name: continue
        y = int((r.get("cover_date") or "0000")[:4] or 0)
        if abs(y - year) <= 1 and (r.get("image") or {}).get("super_url") and "gray_image" not in r["image"]["super_url"]:
            best = r; break
    if best:
        c["cover"] = best["image"]["super_url"]; found += 1; print("OK ", c["id"], c["cover"].split("/")[-1])
    else: print("-- ", c["id"])
    time.sleep(1)
json.dump(data, open(os.path.join(P, "comics.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(os.path.join(P, "comics.js"), "w", encoding="utf-8").write("window.CATALOG_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n")
print(found, "copertine trovate su", len(data["comics"]))
