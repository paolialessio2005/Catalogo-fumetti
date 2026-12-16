# Catalogo Marvel

Catalogo digitale interattivo dei fumetti Marvel: griglia di copertine, filtri in tempo reale, scheda di dettaglio, libreria personale e guide di lettura.

## Come si usa
Apri `index.html` nel browser (non serve installare nulla). Per un unico file autosufficiente: `python3 tools/crea_anteprima.py` → `dist/catalogo.html`.

## Struttura
- `index.html`, `css/style.css`, `js/app.js`: interfaccia (HTML/CSS/JS puro, nessuna dipendenza)
- `data/comics.json`: modello dati (albi, variant, autori, guide di lettura); `data/comics.js` è la stessa cosa pronta per il browser
- `tools/genera_dati.py`: rigenera i dati di esempio (66 albi)

## Modello dati (per albo)
`id, series, number, title, date, era, type, creators{writer,penciler,coverArtist}, characters[], synopsis, cover (URL), variants[{label,cover}], event, readingOrder, related[]`

## Copertine
Le copertine ufficiali non sono incluse: ogni albo mostra un segnaposto grafico a tema Marvel. Per usare immagini vere basta inserire l'URL nel campo `cover` (e `variants[].cover`); se un'immagine non si carica, torna il segnaposto.

I dati sono d'esempio: date e sinossi vanno verificate prima di un uso reale. La libreria è salvata nel browser (localStorage).
