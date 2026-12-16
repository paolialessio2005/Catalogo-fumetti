#!/usr/bin/env python3
"""Genera data/comics.json e data/comics.js (dati di esempio del catalogo)."""
import json, os
OUT = os.path.join(os.path.dirname(__file__), "..", "data")

ERAS = ["Golden Age", "Silver Age", "Bronze Age", "Modern Age", "Marvel NOW!", "Fresh Start"]
comics = []

def add(id, series, number, title, date, era, type_, writer, penciler, cover, chars, synopsis,
        variants=(), event=None, order=None, colors=None, pages=None):
    comics.append(dict(id=id, series=series, number=number, title=title, date=date, era=era, type=type_,
        creators=dict(writer=writer, penciler=penciler, coverArtist=cover), characters=chars,
        synopsis=synopsis, cover=None, variants=[dict(label=v, cover=None) for v in variants],
        event=event, readingOrder=order, accent=colors))

# --- Albi singoli -----------------------------------------------------------
add("marvel-comics-1","Marvel Comics",1,"Marvel Comics #1","1939-10-01","Golden Age","Serie regolare","Carl Burgos","Bill Everett","Frank R. Paul",["Human Torch","Namor"],"L'albo che ha dato inizio a tutto: la prima apparizione della Torcia Umana originale e di Namor.",["Edizione anastatica"])
add("captain-america-1","Captain America Comics",1,"Captain America Comics #1","1941-03-01","Golden Age","Serie regolare","Joe Simon","Jack Kirby","Jack Kirby",["Captain America","Bucky"],"Steve Rogers diventa il Super Soldato e combatte le forze dell'Asse. Copertina rimasta nella storia.",["Edizione anastatica","Variant Timely"])
add("fantastic-four-1","Fantastic Four",1,"Fantastic Four #1","1961-11-01","Silver Age","Serie regolare","Stan Lee","Jack Kirby","Jack Kirby",["Fantastic Four","Mole Man"],"Quattro astronauti ottengono poteri straordinari dopo un volo spaziale: nasce la prima famiglia Marvel.",["Edizione Golden Record"])
add("hulk-1","The Incredible Hulk",1,"The Incredible Hulk #1","1962-05-01","Silver Age","Serie regolare","Stan Lee","Jack Kirby","Jack Kirby",["Hulk","Bruce Banner"],"Un esperimento con i raggi gamma trasforma lo scienziato Bruce Banner in un gigante verde.")
add("amazing-fantasy-15","Amazing Fantasy",15,"Amazing Fantasy #15","1962-08-01","Silver Age","Serie regolare","Stan Lee","Steve Ditko","Jack Kirby",["Spider-Man","Peter Parker"],"La prima apparizione di Spider-Man: un adolescente, un ragno radioattivo e una grande responsabilità.",["Edizione anastatica","Variant Marvel Tales"])
add("journey-into-mystery-83","Journey into Mystery",83,"Journey into Mystery #83","1962-08-01","Silver Age","Serie regolare","Stan Lee","Jack Kirby","Jack Kirby",["Thor"],"Il dottor Donald Blake trova un bastone misterioso: nasce il possente Thor.")
add("tales-of-suspense-39","Tales of Suspense",39,"Tales of Suspense #39","1963-03-01","Silver Age","Serie regolare","Stan Lee","Don Heck","Jack Kirby",["Iron Man","Tony Stark"],"Tony Stark costruisce un'armatura per sopravvivere alla prigionia: la prima apparizione di Iron Man.")
add("avengers-1","The Avengers",1,"The Avengers #1","1963-09-01","Silver Age","Serie regolare","Stan Lee","Jack Kirby","Jack Kirby",["Avengers","Iron Man","Thor","Hulk"],"Loki spinge alcuni eroi a unire le forze: nascono i Vendicatori.",["Edizione anastatica"])
add("xmen-1","X-Men",1,"X-Men #1","1963-09-01","Silver Age","Serie regolare","Stan Lee","Jack Kirby","Jack Kirby",["X-Men","Professor X"],"Il professor Xavier raccoglie cinque giovani mutanti nella sua scuola per ragazzi dotati.",["Edizione anastatica","Variant Marvel Tales"])
add("daredevil-1","Daredevil",1,"Daredevil #1","1964-04-01","Silver Age","Serie regolare","Stan Lee","Bill Everett","Bill Everett",["Daredevil","Matt Murdock"],"L'avvocato cieco Matt Murdock indossa il costume del Diavolo Rosso di Hell's Kitchen.")
add("asm-121","The Amazing Spider-Man",121,"The Amazing Spider-Man #121","1973-06-01","Bronze Age","Serie regolare","Gerry Conway","Gil Kane","John Romita Sr.",["Spider-Man","Green Goblin","Gwen Stacy"],"Un episodio che ha cambiato per sempre la vita di Peter Parker e l'innocenza dei fumetti di supereroi.")
add("giant-size-xmen-1","Giant-Size X-Men",1,"Giant-Size X-Men #1","1975-05-01","Bronze Age","One-Shot","Len Wein","Dave Cockrum","Gil Kane",["X-Men","Wolverine","Storm","Nightcrawler"],"Una nuova squadra di mutanti internazionali parte per salvare gli X-Men originali.",["Edizione anastatica"])
add("uncanny-xmen-137","Uncanny X-Men",137,"Uncanny X-Men #137","1980-09-01","Bronze Age","Serie regolare","Chris Claremont","John Byrne","John Byrne",["X-Men","Jean Grey","Phoenix"],"Il gran finale della saga della Fenice Nera, tra i racconti più amati dell'intero universo mutante.",["Edizione Marvel Tales"])
add("daredevil-181","Daredevil",181,"Daredevil #181","1982-01-01","Bronze Age","Serie regolare","Frank Miller","Frank Miller","Frank Miller",["Daredevil","Elektra","Bullseye"],"Un duello decisivo tra Daredevil e un assassino implacabile cambia il destino della serie.")
add("wolverine-1","Wolverine",1,"Wolverine #1 (miniserie)","1982-09-01","Bronze Age","Miniserie","Chris Claremont","Frank Miller","Frank Miller",["Wolverine","Mariko Yashida"],"Logan va in Giappone per ritrovare la donna che ama e affronta il suo onore.",["Edizione tascabile"])
add("born-again-227","Daredevil",227,"Daredevil #227 (Born Again)","1986-02-01","Modern Age","Serie regolare","Frank Miller","David Mazzucchelli","David Mazzucchelli",["Daredevil","Kingpin"],"Matt Murdock perde tutto: il Kingpin gli ha scoperto l'identità segreta.")
add("asm-300","The Amazing Spider-Man",300,"The Amazing Spider-Man #300","1988-05-01","Modern Age","Serie regolare","David Michelinie","Todd McFarlane","Todd McFarlane",["Spider-Man","Venom","Eddie Brock"],"La prima apparizione completa di Venom in un albo da collezione firmato da Todd McFarlane.",["Edizione Marvel Tales","Variant argentata"])
add("xmen-1-1991","X-Men (1991)",1,"X-Men #1 (1991)","1991-10-01","Modern Age","Serie regolare","Chris Claremont","Jim Lee","Jim Lee",["X-Men","Magneto","Cyclops"],"Il lancio dell'edizione più venduta di sempre, con cinque copertine che formano un unico disegno.",["Copertina Magneto","Copertina Gambit","Copertina Wolverine","Copertina Storm"])
add("ms-marvel-1","Ms. Marvel",1,"Ms. Marvel #1 (2014)","2014-02-01","Marvel NOW!","Serie regolare","G. Willow Wilson","Adrian Alphona","Jamie McKelvie",["Ms. Marvel","Kamala Khan"],"Kamala Khan è una ragazza di Jersey City che sogna di essere come i suoi eroi. Poi i sogni si avverano.",["Variant Hip-Hop","Variant Women of Marvel"])
add("avengers-2012-1","Avengers (2012)",1,"Avengers #1 (2012)","2012-12-01","Marvel NOW!","Serie regolare","Jonathan Hickman","Jerome Opeña","Jerome Opeña",["Avengers","Captain America","Iron Man"],"Nel Marvel NOW! i Vendicatori crescono: una squadra più grande per minacce più grandi.",["Variant Hip-Hop"])
add("hawkeye-1","Hawkeye",1,"Hawkeye #1 (2012)","2012-11-01","Marvel NOW!","Serie regolare","Matt Fraction","David Aja","David Aja",["Hawkeye","Kate Bishop"],"Cosa fa Clint Barton quando non fa l'Avenger? Una storia di quartiere, di vicini e di guai.",["Variant Sketch"])
add("asm-2018-1","The Amazing Spider-Man (2018)",1,"The Amazing Spider-Man #1 (2018)","2018-07-01","Fresh Start","Serie regolare","Nick Spencer","Ryan Ottley","Ryan Ottley",["Spider-Man","Peter Parker"],"Un nuovo inizio per Peter Parker: la vita da supereroe e quella da persona normale tornano a scontrarsi.",["Variant Spider-Verse","Variant Hip-Hop","Variant Tattoo"])
add("fantastic-four-omnibus-1","Fantastic Four Omnibus",1,"Fantastic Four Omnibus Vol. 1","2005-06-01","Silver Age","Omnibus/Volume raccolto","Stan Lee","Jack Kirby","Jack Kirby",["Fantastic Four","Doctor Doom"],"I primi passi della Prima Famiglia, raccolti in un grande volume cartonato.",["Edizione DM"])
add("avengers-omnibus-1","Avengers Omnibus",1,"Avengers Omnibus Vol. 1","2011-09-01","Silver Age","Omnibus/Volume raccolto","Stan Lee","Don Heck","Jack Kirby",["Avengers","Captain America"],"I primi numeri della squadra più importante della Terra in un unico volume.")

# --- Eventi (con ordine di lettura) -----------------------------------------
def event(key, name, series, count, start, era, writer, penciler, cover, chars, intro, synopsis, variants_on=(), type_="Evento/Crossover", months_step=1):
    y, m = start
    for i in range(1, count + 1):
        mm = m + (i - 1) * months_step
        yy = y + (mm - 1) // 12
        mm = (mm - 1) % 12 + 1
        add(f"{key}-{i}", series, i, f"{series} #{i}", f"{yy}-{mm:02d}-01", era, type_, writer, penciler, cover, chars,
            synopsis[i - 1] if i - 1 < len(synopsis) else intro,
            variants=["Variant"] * (2 if i in variants_on else 0), event=name, order=i)

event("civil-war","Civil War","Civil War",7,(2006,7),"Modern Age","Mark Millar","Steve McNiven","Steve McNiven",["Iron Man","Captain America","Spider-Man"],
  "La legge sulla registrazione divide gli eroi in due fazioni.",
  ["Un incidente scuote l'opinione pubblica e fa nascere una legge sui superumani.","Gli eroi devono scegliere da che parte stare.","La divisione diventa sempre più profonda.","Nessuno può restare neutrale.","Le conseguenze toccano tutti, anche gli alleati più fidati.","Lo scontro si avvicina.","Il capitolo finale della guerra tra eroi."],variants_on=(1,7))
event("infinity-gauntlet","Infinity Gauntlet","Infinity Gauntlet",6,(1991,7),"Modern Age","Jim Starlin","George Pérez","George Pérez",["Thanos","Avengers","Adam Warlock"],
  "Thanos possiede il Guanto dell'Infinito.",
  ["Il Titano Pazzo riunisce le sei Gemme dell'Infinito.","L'universo cambia e gli eroi della Terra reagiscono.","Una resistenza disperata prende forma.","Gli dèi cosmici scendono in campo.","Tutto è in gioco.","Lo scontro finale per il destino dell'universo."],variants_on=(1,))
event("house-of-m","House of M","House of M",8,(2005,8),"Modern Age","Brian Michael Bendis","Olivier Coipel","Esad Ribić",["X-Men","Scarlet Witch","Magneto"],
  "La realtà è stata cambiata e nessuno ricorda come fosse prima.",
  ["Gli Avengers e gli X-Men devono decidere cosa fare di una persona fuori controllo.","Un mondo nuovo si presenta ai nostri eroi.","Qualcosa non quadra in questa realtà.","Un piccolo gruppo comincia a ricordare.","La verità emerge a poco a poco.","Una squadra improvvisata cerca di riparare la realtà.","Lo scontro decisivo si avvicina.","Il capitolo finale, dalle conseguenze enormi."])
event("secret-wars-1984","Secret Wars (1984)","Secret Wars (1984)",12,(1984,5),"Modern Age","Jim Shooter","Mike Zeck","Mike Zeck",["Avengers","Doctor Doom","Spider-Man","X-Men"],
  "Un essere cosmico porta eroi e cattivi su un pianeta lontano.",
  ["Un potente Essere rapisce eroi e cattivi e li porta su un mondo costruito per la battaglia."],variants_on=(1,),months_step=1)
event("secret-wars-2015","Secret Wars (2015)","Secret Wars (2015)",9,(2015,7),"Marvel NOW!","Jonathan Hickman","Esad Ribić","Alex Ross",["Doctor Doom","Avengers","Fantastic Four"],
  "Gli universi sono finiti: sopravvive solo il Mondo Battaglia.",
  ["L'ultimo capitolo dell'universo Marvel classico e l'inizio di qualcosa di nuovo."],variants_on=(1,),months_step=2)

# --- Guide di lettura -------------------------------------------------------
guides = [
 dict(event="Civil War", tagline="Eroe contro eroe. Da che parte stai?", era="Modern Age"),
 dict(event="Infinity Gauntlet", tagline="Sei Gemme, un solo Titano.", era="Modern Age"),
 dict(event="House of M", tagline="Una realtà che non è quella giusta.", era="Modern Age"),
 dict(event="Secret Wars (1984)", tagline="Il primo grande crossover Marvel.", era="Modern Age"),
 dict(event="Secret Wars (2015)", tagline="La fine di tutti gli universi.", era="Marvel NOW!"),
]
for g in guides:
    g["comics"] = [c["id"] for c in sorted([c for c in comics if c["event"] == g["event"]], key=lambda c: c["readingOrder"])]

# "Leggi anche" per le serie
for c in comics:
    same = [x for x in comics if x["series"] == c["series"] and x["id"] != c["id"] and not x["event"]]
    c["related"] = [x["id"] for x in same][:3]

data = dict(version=1, note="Dati di esempio. Le copertine sono segnaposto grafici: inserisci gli URL reali nel campo cover.",
            eras=ERAS, comics=comics, guides=guides)
with open(os.path.join(OUT, "comics.json"), "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
with open(os.path.join(OUT, "comics.js"), "w", encoding="utf-8") as f:
    f.write("window.CATALOG_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n")
print(len(comics), "albi")
