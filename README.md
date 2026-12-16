# Catalogo Marvel

Catalogo digitale interattivo dei fumetti Marvel: griglia di copertine, filtri in tempo reale, scheda di dettaglio, libreria personale e guide di lettura.

## Come si usa
Apri `index.html` nel browser (non serve installare nulla). Per un unico file autosufficiente: `python3 tools/crea_anteprima.py` → `dist/catalogo.html`.

## Struttura
- `index.html`, `css/style.css`, `js/app.js`: interfaccia (HTML/CSS/JS puro, nessuna dipendenza)
- `data/comics.json`: modello dati (albi, variant, autori, guide di lettura); `data/comics.js` è la stessa cosa pronta per il browser
- `tools/genera_dati.py`: rigenera i dati di esempio (66 albi)
- `tools/scarica_copertine.py`: cerca su Comic Vine le copertine degli albi di esempio
- `tools/importa_raccolte.py`: importa da Comic Vine i volumi raccolti (Marvel Graphic Novel, Masterworks, Omnibus, raccolte di Thanos e della Saga dell'Infinito). Per aggiungere una collana basta aggiungere il suo id Comic Vine alla lista `VOLUMES`.

Gli script Comic Vine leggono la chiave dalla variabile d'ambiente `COMICVINE_API_KEY`: non scriverla mai nel codice. Ordine: `genera_dati.py`, poi `scarica_copertine.py`, poi `importa_raccolte.py`.

## Modello dati (per albo)
`id, series, number, title, date, era, type, creators{writer,penciler,coverArtist}, characters[], synopsis, cover (URL), variants[{label,cover}], event, readingOrder, related[]`

## Copertine
Le copertine sono indirizzi di immagini di Comic Vine (non sono copiate nel progetto). Dove manca, o se un'immagine non si carica, si vede un segnaposto grafico a tema Marvel. Le immagini restano dei loro autori: uso personale.

I dati sono d'esempio: date e sinossi vanno verificate prima di un uso reale. La libreria è salvata nel browser (localStorage).
