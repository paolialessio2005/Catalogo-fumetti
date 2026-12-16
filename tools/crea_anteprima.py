#!/usr/bin/env python3
"""Crea un unico file HTML autosufficiente (dist/catalogo.html) per l'anteprima."""
import os, re
r = os.path.join(os.path.dirname(__file__), "..")
rd = lambda p: open(os.path.join(r, p), encoding="utf-8").read()
h = rd("index.html")
h = h.replace('<link rel="stylesheet" href="css/style.css">', "<style>" + rd("css/style.css") + "</style>")
h = h.replace('<script src="data/comics.js"></script>', "<script>" + rd("data/comics.js") + "</script>")
h = h.replace('<script src="js/app.js"></script>', "<script>" + rd("js/app.js") + "</script>")
os.makedirs(os.path.join(r, "dist"), exist_ok=True)
open(os.path.join(r, "dist", "catalogo.html"), "w", encoding="utf-8").write(h)
