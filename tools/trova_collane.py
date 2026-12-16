#!/usr/bin/env python3
"""Cerca su Comic Vine le collane Marvel in copertina rigida e le salva in data/collane.json.
Chiave: variabile d'ambiente COMICVINE_API_KEY."""
import json, os, re, sys, time, urllib.parse, urllib.request
KEY = os.environ.get("COMICVINE_API_KEY") or sys.exit("Imposta COMICVINE_API_KEY")
# parola cercata -> formato mostrato nel catalogo
FORMATS = {"Omnibus": "Omnibus", "Masterworks": "Masterworks", "Deluxe": "Deluxe Edition", "Hardcover": "Cartonato",
  "Oversized": "Oversized", "Gallery Edition": "Gallery Edition", "Marvel Select": "Marvel Select", "Slipcase": "Cofanetto",
  "Anniversary Edition": "Edizione speciale", "Graphic Novel": "Graphic Novel"}
def ok(name, kw):
    n = name.lower()
    if kw == "Marvel Select": return "selects" not in n
    if kw == "Deluxe": return "deluxe edition" in n
    if kw == "Graphic Novel": return bool(re.match(r"(marvel|epic) graphic novel|the inhumans a marvel graphic novel|amazing spider-man: the graphic novels", n)) and "preview" not in n
    return True
def get(path, **p):
    p.update(api_key=KEY, format="json")
    req = urllib.request.Request("https://comicvine.gamespot.com/api/" + path + "/?" + urllib.parse.urlencode(p), headers={"User-Agent": "catalogo-fumetti-script"})
    return json.load(urllib.request.urlopen(req, timeout=40))
out = {}
for kw, fmt in FORMATS.items():
    off = 0
    while True:
        r = get("volumes", filter=f"name:{kw}", limit=100, offset=off, field_list="id,name,start_year,count_of_issues,publisher")
        for v in r["results"]:
            if (v.get("publisher") or {}).get("id") == 31 and ok(v["name"], kw) and v["id"] not in out:
                out[v["id"]] = dict(id=v["id"], name=v["name"].strip(), year=v["start_year"], issues=v["count_of_issues"], format=fmt)
        off += 100; time.sleep(1)
        if off >= r["number_of_total_results"]: break
    print(fmt, sum(1 for v in out.values() if v["format"] == fmt), flush=True)
P = os.path.join(os.path.dirname(__file__), "..", "data", "collane.json")
json.dump(sorted(out.values(), key=lambda v: v["name"]), open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "collane")
