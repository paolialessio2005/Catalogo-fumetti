#!/usr/bin/env python3
"""Importa da Comic Vine i volumi in copertina rigida elencati in data/collane.json
(creato da tools/trova_collane.py) e li aggiunge a data/comics.json.
Salva solo metadati e URL delle copertine. Chiave: variabile d'ambiente COMICVINE_API_KEY (mai nel codice).
Rieseguibile: sostituisce gli albi importati (id che iniziano con 'cv-')."""
import json, os, sys, time, urllib.parse, urllib.request
KEY = os.environ.get("COMICVINE_API_KEY") or sys.exit("Imposta COMICVINE_API_KEY")
P = os.path.join(os.path.dirname(__file__), "..", "data")
COLLANE = json.load(open(os.path.join(P, "collane.json"), encoding="utf-8"))
# Volumi singoli raggruppati in una collana tematica
SINGLES = {76263: "Graphic Novel", 82377: "Graphic Novel", 89625: "Graphic Novel", 109630: "Graphic Novel", 115282: "Graphic Novel",
  121745: "Graphic Novel", 118000: "Graphic Novel", 40977: "Cartonato", 131884: "Omnibus", 75485: "Omnibus", 116972: "Deluxe Edition",
  118131: "Omnibus", 133099: "Omnibus", 101636: "Epic Collection"}
SINGLES_SERIES = "Thanos e la Saga dell'Infinito"
vols = {v["id"]: v for v in COLLANE}
for vid, fmt in SINGLES.items():
    vols.setdefault(vid, dict(id=vid, name=None, format=fmt, issues=1))
    vols[vid]["group"] = SINGLES_SERIES
def get(path, **p):
    p.update(api_key=KEY, format="json")
    req = urllib.request.Request("https://comicvine.gamespot.com/api/" + path + "/?" + urllib.parse.urlencode(p), headers={"User-Agent": "catalogo-fumetti-script"})
    for attempt in range(3):
        try: return json.load(urllib.request.urlopen(req, timeout=60))
        except Exception as e: print("riprovo", e); time.sleep(5)
    raise RuntimeError("Comic Vine non risponde")
data = json.load(open(os.path.join(P, "comics.json"), encoding="utf-8"))
data["comics"] = [c for c in data["comics"] if not c["id"].startswith("cv-")]
ids = list(vols); issues = []
for i in range(0, len(ids), 40):
    chunk = ids[i:i + 40]; off = 0
    while True:
        r = get("issues", filter="volume:" + "|".join(map(str, chunk)), limit=100, offset=off, field_list="id,name,issue_number,cover_date,image,volume")
        issues += r["results"]; off += 100; time.sleep(1)
        if off >= r["number_of_total_results"]: break
    print(f"{min(i + 40, len(ids))}/{len(ids)} collane, {len(issues)} volumi", flush=True)
for r in issues:
    v = vols.get((r.get("volume") or {}).get("id"))
    if not v: continue
    vname = (r["volume"].get("name") or v["name"] or "").strip()
    num = str(r.get("issue_number") or "1")
    single = v.get("issues", 1) <= 1 or v.get("group")
    if v["format"] == "Graphic Novel" and not single:
        title = f"{vname} #{num}" + (f": {r['name']}" if r.get("name") else "")
    else:
        title = vname if single else f"{vname} Vol. {num}"
    img = (r.get("image") or {}).get("super_url") or ""
    date = (r.get("cover_date") or "2000-01-01")[:7] + "-01"
    data["comics"].append(dict(id=f"cv-{r['id']}", series=v.get("group") or (vname if not single else v["format"]), number=num, title=title,
        date=date, era=None, type=v["format"], creators=dict(writer=None, penciler=None, coverArtist=None), characters=[], synopsis="",
        cover=None if not img or "gray_image" in img else img, variants=[], event=None, readingOrder=None, related=[], collection=True))
json.dump(data, open(os.path.join(P, "comics.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(os.path.join(P, "comics.js"), "w", encoding="utf-8").write("window.CATALOG_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n")
print(len(issues), "volumi importati; totale", len(data["comics"]))
