#!/usr/bin/env python3
"""Importa da Comic Vine volumi raccolti (Graphic Novel, Masterworks, Omnibus) in data/comics.json.
Salva solo metadati e URL delle copertine. Chiave: variabile d'ambiente COMICVINE_API_KEY (mai nel codice).
Rieseguibile: sostituisce gli albi importati (id che iniziano con 'cv-')."""
import json, os, sys, time, urllib.parse, urllib.request
KEY = os.environ.get("COMICVINE_API_KEY") or sys.exit("Imposta COMICVINE_API_KEY")
P = os.path.join(os.path.dirname(__file__), "..", "data")
# (id volume su Comic Vine, nome collana mostrato)
VOLUMES = [(3144, "Marvel Graphic Novel"),
 (3851, "Marvel Masterworks"), (23401, "Marvel Masterworks: Avengers"), (23402, "Marvel Masterworks: The Amazing Spider-Man"),
 (30807, "Marvel Masterworks: The Uncanny X-Men"), (34757, "Marvel Masterworks: Daredevil"), (34760, "Marvel Masterworks: Doctor Strange"),
 (35092, "Marvel Masterworks: Defenders"), (35196, "Marvel Masterworks: The Invincible Iron Man"), (35197, "Marvel Masterworks: The Fantastic Four"),
 (35205, "Marvel Masterworks: The Mighty Thor"), (35207, "Marvel Masterworks: Captain America"), (35210, "Marvel Masterworks: The Incredible Hulk"),
 (35213, "Marvel Masterworks: The X-Men"), (35188, "Marvel Masterworks: The Sub-Mariner"), (34783, "Marvel Masterworks: Captain Marvel"),
 (35186, "Marvel Masterworks: Golden Age Captain America"), (35187, "Marvel Masterworks: Golden Age Marvel Comics"), (59100, "Marvel Masterworks: Marvel Team-Up"),
 (34183, "Amazing Spider-Man Omnibus"), (34278, "Fantastic Four Omnibus"), (45913, "Avengers Omnibus"), (39166, "Mighty Thor Omnibus"),
 (40727, "Captain America Omnibus"), (34246, "Incredible Hulk Omnibus"), (34272, "Wolverine Omnibus"), (27512, "Uncanny X-Men Omnibus"),
 (49871, "Ultimate Spider-Man Omnibus"), (46074, "Tomb of Dracula Omnibus"), (61318, "New Warriors Omnibus"), (27514, "Invincible Iron Man Omnibus")]
# Volumi singoli raggruppati in una collana tematica: (id, titolo, collana)
SINGLES = [(76263, "Thanos: The Infinity Revelation"), (82377, "Thanos: The Infinity Relativity"), (89625, "Thanos: The Infinity Finale"),
 (109630, "Thanos: The Infinity Siblings"), (115282, "Thanos: The Infinity Conflict"), (121745, "Thanos: The Infinity Ending"),
 (118000, "The Thanos Wars: Infinity Origin"), (40977, "Thanos: Infinity Abyss"), (131884, "Thanos: The Infinity Saga Omnibus"),
 (75485, "Infinity Gauntlet Omnibus"), (116972, "The Infinity Gauntlet: Deluxe Edition"), (118131, "The Infinity War Omnibus"),
 (133099, "Infinity Crusade Omnibus"), (101636, "Silver Surfer Epic Collection: The Infinity Gauntlet")]
SINGLES_SERIES = "Thanos e la Saga dell'Infinito"
def get(path, **p):
    p.update(api_key=KEY, format="json")
    req = urllib.request.Request("https://comicvine.gamespot.com/api/" + path + "/?" + urllib.parse.urlencode(p), headers={"User-Agent": "catalogo-fumetti-script"})
    return json.load(urllib.request.urlopen(req, timeout=40))
data = json.load(open(os.path.join(P, "comics.json"), encoding="utf-8"))
data["comics"] = [c for c in data["comics"] if not c["id"].startswith("cv-")]
n = 0
for vid, vname in VOLUMES + [(i, t) for i, t in SINGLES]:
    single = any(i == vid for i, _ in SINGLES)
    try:
        res = get("issues", filter=f"volume:{vid}", limit=100, sort="cover_date:asc", field_list="id,name,issue_number,cover_date,image")["results"]
    except Exception as e:
        print("errore", vid, e); continue
    time.sleep(1)
    for r in res:
        num = str(r.get("issue_number") or "")
        if not num: continue
        gn = vname == "Marvel Graphic Novel"
        title = (r.get("name") or f"{vname} #{num}") if gn else f"{vname} Vol. {num}"
        if gn and r.get("name"): title = f"Marvel Graphic Novel #{num}: {r['name']}"
        if single: title = vname
        img = (r.get("image") or {}).get("super_url") or ""
        date = (r.get("cover_date") or "")[:7] + "-01" if r.get("cover_date") else "2000-01-01"
        data["comics"].append(dict(id=f"cv-{r['id']}", series=SINGLES_SERIES if single else vname, number=num, title=title, date=date, era=None,
            type="Omnibus/Volume raccolto" if not gn else "One-Shot", creators=dict(writer=None, penciler=None, coverArtist=None), characters=[],
            synopsis="", cover=None if "gray_image" in img or not img else img, variants=[], event=None, readingOrder=None, related=[], collection=True))
        n += 1
    print(vname, len(res))
json.dump(data, open(os.path.join(P, "comics.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(os.path.join(P, "comics.js"), "w", encoding="utf-8").write("window.CATALOG_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n")
print(n, "volumi importati; totale", len(data["comics"]))
